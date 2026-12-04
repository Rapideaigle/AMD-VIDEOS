# python3 build.py <video> <workdir> [preview t1 t2 ...]
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour as J
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX

SPECS = {
 'zombie': [('z_hook', ['k_z1', 'k_z2'], {}), ('z_spray', ['k_z3'], {}), ('z_run', ['k_z4'], {'nopas': ('k_z4', 0.9)}),
            ('z_ask', ['m_z'], {}), ('z_horde', ['k_z5'], {'lien': ('k_z5', 1.16)})],
 'vtc': [('u_hook', ['k_u1'], {'amber': ('k_u1', 1.89)}), ('u_sniff', ['a_u1'], {}), ('u_tour', ['a_u2'], {}),
         ('u_map', ['k_u2', 'k_u3'], {}), ('u_end', ['a_u3'], {'desc': ('a_u3', 1.2)})],
 'petit_frere': [('f_hook', ['k_f1'], {}), ('f_spray', ['k_f2'], {'lui': ('k_f2', 0.99), 'cana': ('k_f2', 1.44), 'chien': ('k_f2', 2.18)}),
                 ('f_mere', ['a_f1'], {}), ('f_bottle', ['k_f3'], {}), ('f_dog', ['k_f4'], {'zero': ('k_f4', 1.66)})],
 'belle_mere': [('b_hook', ['k_b1'], {}), ('b_sniff', ['a_b1'], {}), ('b_bottle', ['k_b2'], {}), ('b_epouse', ['a_b2'], {}),
                ('b_copine', ['c_b'], {}), ('b_mariage', ['k_b3'], {})],
}
WHO = {'a_u1': 'cli', 'a_u2': 'cli', 'a_u3': 'cli', 'a_f1': 'mom', 'a_b1': 'mom', 'a_b2': 'mom', 'c_b': 'fille', 'm_z': 'zomb'}
CAMO = {'u_map': {'z0': 1.0, 'z1': 1.0}}
SPRAY = {'z_spray', 'f_spray'}

name, wd = sys.argv[1], sys.argv[2]
clips = json.load(open(f'{wd}/clips.json'))
spec = SPECS[name]
t = 0.1; GAP = 0.12
starts = {}; scene_t = []
for sc, cl, cf in spec:
    scene_t.append(0 if not scene_t else t - 0.04)
    for c in cl:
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
SX.place(fx, SX.beat(total), 0)
SX.place(fx, SX.hit(), 0)
for i, (s, e, sc, _) in enumerate(tl):
    if i: SX.place(fx, SX.whoosh() * 0.8, max(0, s - 0.12))
    SX.place(fx, SX.pop(), s + 0.15)
    if sc in SPRAY: SX.place(fx, SX.spray(), s + 0.2); SX.place(fx, SX.spray(), s + 0.8)
for i, (sc, cl, cf) in enumerate(spec):
    for k in cf: SX.place(fx, SX.pop(1200), tl[i][0] + cfg[k])
SX.place(fx, SX.ding(), tl[-1][0] + 0.15)
mix = voice * 1.0 + fx * 0.55
mix = mix[:int(total * SR)]
mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
w = wave.open(f'{wd}/{name}_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
rc = R.render(tl3, segs, f'{wd}/{name}_v.mp4', 0, total)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/{name}_v.mp4', '-i', f'{wd}/{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{wd}/{name}.mp4'], check=True)
print('OK', name, total)
