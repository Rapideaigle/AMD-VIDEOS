# v21 (18 déc. 2026) : retour des VOIX (crédits ElevenLabs rechargés). Combine la timeline de build15 (scènes à durée fixe,
# bruitages par scène) et les voix de build7 (clips découpés par cut_voix.py, sous-titres calés sur les voix, bouche qui parle,
# musique qui baisse quand quelqu'un parle).
# python3 build16.py <video> <workdir> [preview t1 t2 ...]   (workdir contient clips.json et les c_<clip>.wav)
# Chaque scène : (nom, durée mini, [(clip, départ dans la scène), ...], {événements relatifs à la scène}).
# La durée de la scène s'allonge si la dernière réplique dépasse.
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour16 as J16
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'tele': {
   'scenes': [('tc_hook', 3.7, [('k_t1', 0.15)], {}),
              ('tc_gene', 2.6, [('k_t2', 0.2)], {}),
              ('tc_spray', 3.3, [('k_t3', 0.1)], {'s': 1.7}),
              ('tc_ask', 3.0, [('m_t1', 0.1), ('k_t4', 1.85)], {'r': 1.85}),
              ('tc_restart', 2.9, [('m_t2', 1.05)], {'p': 0.9}),
              ('tc_end', 3.8, [('k_t5', 0.15)], {'v': 2.0})],
   'who': {'m_t1': 'moni', 'm_t2': 'moni', 'k_t4': 'hero'},
   'music': ('pop', 67),
   'spray': {'tc_spray': [1.7, 2.1]},
   'extra': {'tc_hook': [('boing', 0.6), ('bip', 1.0), ('bip', 1.6)], 'tc_gene': [('tick', 0.4), ('tick', 0.9), ('tick', 1.4), ('tick', 1.9)],
             'tc_ask': [('ding', 1.85)], 'tc_restart': [('ding', 0.1), ('blast', 0.9), ('boing', 1.0)], 'tc_end': [('pop', 2.0), ('boing', 2.6)]},
 },
 'yeux': {
   'scenes': [('y_hook', 3.6, [('k_y1', 0.15)], {}),
              ('y_m1', 2.5, [('k_y2', 0.2)], {}),
              ('y_m2', 2.4, [('k_y3', 0.2)], {}),
              ('y_m3', 2.8, [('k_y4', 0.15)], {}),
              ('y_cri', 2.6, [('c_y1', 0.1)], {}),
              ('y_prof', 3.0, [('m_y1', 0.1)], {'e': 1.6}),
              ('y_end', 4.5, [('m_y2', 0.1), ('k_y5', 1.95)], {'f': 2.0})],
   'who': {'c_y1': 'girl', 'm_y1': 'mehdi', 'm_y2': 'mehdi'},
   'music': ('trap', 71),
   'spray': {'y_hook': [0.3]},
   'extra': {'y_m1': [('ding', 0.9)], 'y_m2': [('bip', 0.9)], 'y_m3': [('pop', 1.3), ('boing', 2.3)],
             'y_cri': [('blast', 0.05), ('pop', 1.3)], 'y_prof': [('boing', 0.9), ('ding', 1.6)], 'y_end': [('pop', 2.0), ('ding', 2.6)]},
 },
}
CAMO = {'tc_end': {'z0': 1.0, 'z1': 1.06}, 'y_end': {'z0': 1.0, 'z1': 1.08}, 'y_m1': {'z0': 1.0, 'z1': 1.1}, 'y_m2': {'z0': 1.1, 'z1': 1.0},
        'y_m3': {'z0': 1.0, 'z1': 1.1}, 'tc_hook': None}

name, wd = sys.argv[1], sys.argv[2]
sp = SPECS[name]
clips = json.load(open(f'{wd}/clips.json'))
cams = [{'z0': 1.2, 'z1': 1.0, 'x0': 540, 'y0': 1000, 'dur': 1.4}]
pat = [{'z0': 1.0, 'z1': 1.15, 'x1': 640, 'y1': 980}, {'z0': 1.15, 'z1': 1.0}, {'z0': 1.0, 'z1': 1.2, 'x1': 460, 'y1': 1000}, {'z0': 1.18, 'z1': 1.02, 'x0': 600}]
tl, cfg, talk, segs, starts = [], {}, [], [], {}
t = 0.0
for i, (sc, dmin, vl, ev) in enumerate(sp['scenes']):
    dur = dmin
    for c, off in vl:
        a = t + off; starts[c] = a; b = a + clips[c]['dur']
        segs.append([round(a, 3), round(b - 0.03, 3), clips[c]['txt']])
        if c in sp['who']: talk.append([a, b - 0.08, sp['who'][c]])
        dur = max(dur, off + clips[c]['dur'] + 0.25)
    tl.append([round(t, 3), round(t + dur, 3), sc, cams[0] if i == 0 else (CAMO.get(sc) or pat[(i - 1) % len(pat)])])
    cfg.update(ev)
    t += dur
total = round(t, 2)
cfg['talk'] = talk
json.dump({'timeline': tl, 'segs': segs, 'cfg': cfg, 'total': total}, open(f'{wd}/{name}.json', 'w'), ensure_ascii=False, indent=1)
print('durée', total)

B.CFG.update(cfg); B.TL[:] = tl
B.POST.append(lambda c: c.alpha_composite(ST.vignette())); R.SUBBOX = True
B.ORIG.update(R.SCENES)
for e in tl: R.SCENES[e[2]] = B.make_wrapper(e[2], B.ORIG[e[2]])
tl3 = [e[:3] for e in tl]
if len(sys.argv) > 3 and sys.argv[3] == 'preview':
    os.chdir(wd); R.render(tl3, segs, None, only_frames=[float(x) for x in sys.argv[4:]]); sys.exit()

# ---- audio ----
SR = 44100
def beep(f=1800, d=0.16):
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * tt)) * 0.35 * np.minimum(1, (d - tt) * 60)
EXTRA = {'ding': lambda: SX.ding(), 'bip': lambda: beep(), 'boing': lambda: SX.boing(), 'pop': lambda: SX.pop(1400),
         'tick': lambda: SX.pop(700, 0.12) * 1.3, 'blast': lambda: SX.hit()}
voice = np.zeros(int(total * SR) + SR)
for c, a in starts.items():
    w = wave.open(f'{wd}/c_{c}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
    p = int(a * SR); voice[p:p + len(x)] += x
fx = np.zeros_like(voice)
SX.place(fx, SX.hit(), 0)
for i, (s, e, sc, _) in enumerate(tl):
    if i: SX.place(fx, SX.whoosh() * 0.8, max(0, s - 0.12))
    SX.place(fx, SX.pop(), s + 0.15)
    for x in sp['spray'].get(sc, []): SX.place(fx, SX.spray(), s + x)
    for k, x in sp['extra'].get(sc, []):
        SX.place(fx, EXTRA[k](), s + x)
        if k == 'blast': SX.place(fx, SX.spray() * 0.8, s + x + 0.02)
SX.place(fx, SX.ding(), tl[-1][0] + 0.15)
st, sd = sp['music']
mus = np.zeros_like(voice); m0 = MU.track(total, st, sd); mus[:len(m0)] = m0
mus = MU.duck(mus, voice, 0.4)
mix = voice * 1.0 + fx * 0.45 + mus * 0.32
mix = mix[:int(total * SR)]
mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
w = wave.open(f'{wd}/{name}_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
rc = R.render(tl3, segs, f'{wd}/{name}_v.mp4', 0, total)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/{name}_v.mp4', '-i', f'{wd}/{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{wd}/{name}.mp4'], check=True)
print('OK', name, total)
