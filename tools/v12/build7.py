# python3 build7.py <video> <workdir> [preview t1 t2 ...]
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/home/claude/amd-videos/tools/v10'); sys.path.insert(0, '/home/claude/amd-videos/tools/v11')
import jour7 as J
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'escalator': [('e_hook', ['k_e1'], {}), ('e_ride', [('k_e2', 0.1), ('_', 0.25)], {'r1': ('k_e2', 0.0), 'r2': ('k_e2', 0.85), 'r3': ('k_e2', 1.78)}),
               ('e_top', [('c_e', 0.15)], {}), ('e_down', [('_', 1.25)], {})],
 'boulangerie': [('b_hook', ['k_b1'], {}), ('b_sniff', [('a_b', 0.15), ('_', 0.45)], {}), ('b_end', [('k_b2', 0.2), ('_', 0.7)], {'vit': ('k_b2', 0.95)})],
 'controle': [('p_hook', ['k_p1'], {}), ('p_prof', [('m_p', 0.8), ('_', 0.35)], {}), ('p_end', [('k_p2', 0.2), ('_', 1.2)], {'note': ('k_p2', 0.78)})],
}
WHO = {'c_e': 'fille', 'a_b': 'mom', 'm_p': 'mehdi'}
CAMO = {}
# musique de fond générée (style, graine) : afro, trap, pop, lofi, funk, suspense
MUSIC = {'escalator': ('funk', 7), 'boulangerie': ('lofi', 3), 'controle': ('suspense', 5)}
SPRAY = {'e_hook', 'b_hook', 'p_hook'}

name, wd = sys.argv[1], sys.argv[2]
clips = json.load(open(f'{wd}/clips.json'))
spec = SPECS[name]
t = 0.1; GAP = 0.12
starts = {}; scene_t = []
for sc, cl, cf in spec:
    scene_t.append(0 if not scene_t else t - 0.04)
    for c in cl:
        if isinstance(c, tuple):
            if c[0] == '_': t += c[1]; continue
            t += c[1]; c = c[0]
        starts[c] = t; t += clips[c]['dur'] + GAP
total = round(t - GAP + 0.35, 2)
cams = [{'z0': 1.2, 'z1': 1.0, 'x0': 540, 'y0': 1000, 'dur': 1.4}]
pat = [{'z0': 1.0, 'z1': 1.15, 'x1': 640, 'y1': 980}, {'z0': 1.15, 'z1': 1.0}, {'z0': 1.0, 'z1': 1.2, 'x1': 460, 'y1': 1000}, {'z0': 1.18, 'z1': 1.02, 'x0': 600}]
tl, cfg, talk, segs = [], {}, [], []
for i, (sc, cl, cf) in enumerate(spec):
    s = scene_t[i]; e = scene_t[i + 1] if i + 1 < len(spec) else total
    tl.append([round(s, 3), round(e, 3), sc, cams[0] if i == 0 else CAMO.get(sc, pat[(i - 1) % len(pat)])])
    for k, (c, rel) in cf.items(): cfg[k] = round(starts[c] + rel - s, 3)
    for c in cl:
        c = c[0] if isinstance(c, tuple) else c
        if c == '_': continue
        a, b = starts[c], starts[c] + clips[c]['dur']
        segs.append([round(a, 3), round(b - 0.05, 3), clips[c]['txt']])
        if c in WHO: talk.append([a, b - 0.1, WHO[c]])
cfg['talk'] = talk
json.dump({'timeline': tl, 'segs': segs, 'cfg': cfg, 'total': total}, open(f'{wd}/{name}.json', 'w'), ensure_ascii=False, indent=1)

B.CFG.update(cfg); B.TL[:] = tl
B.POST.append(lambda c: c.alpha_composite(ST.vignette())); R.SUBBOX = True
B.ORIG.update(R.SCENES)
for e in tl: R.SCENES[e[2]] = B.make_wrapper(e[2], B.ORIG[e[2]])
tl3 = [e[:3] for e in tl]
if len(sys.argv) > 3 and sys.argv[3] == 'preview':
    os.chdir(wd); R.render(tl3, segs, None, only_frames=[float(x) for x in sys.argv[4:]]); sys.exit()

# ---- audio ----
SR = 44100
voice = np.zeros(int(total * SR) + SR)
for c, a in starts.items():
    w = wave.open(f'{wd}/c_{c}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
    p = int(a * SR); voice[p:p + len(x)] += x
fx = np.zeros_like(voice)
SX.place(fx, SX.hit(), 0)
for i, (s, e, sc, _) in enumerate(tl):
    if i: SX.place(fx, SX.whoosh() * 0.8, max(0, s - 0.12))
    SX.place(fx, SX.pop(), s + 0.15)
    if sc in SPRAY: SX.place(fx, SX.spray(), s + 0.2); SX.place(fx, SX.spray(), s + 0.8)
for i, (sc, cl, cf) in enumerate(spec):
    for k in cf: SX.place(fx, SX.pop(1200), tl[i][0] + cfg[k])
SX.place(fx, SX.ding(), tl[-1][0] + 0.15)
st, sd = MUSIC.get(name, ('afro', 1))
mus = np.zeros_like(voice); m0 = MU.track(total, st, sd); mus[:len(m0)] = m0
mus = MU.duck(mus, voice, 0.4)
mix = voice * 1.0 + fx * 0.5 + mus * 0.3
mix = mix[:int(total * SR)]
mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
w = wave.open(f'{wd}/{name}_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
rc = R.render(tl3, segs, f'{wd}/{name}_v.mp4', 0, total)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/{name}_v.mp4', '-i', f'{wd}/{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{wd}/{name}.mp4'], check=True)
print('OK', name, total)
