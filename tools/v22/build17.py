# v22 (19 déc. 2026) : même moteur que build16 (v21), scènes de jour17.py.
# v21 (18 déc. 2026) : retour des VOIX (crédits ElevenLabs rechargés). Combine la timeline de build15 (scènes à durée fixe,
# bruitages par scène) et les voix de build7 (clips découpés par cut_voix.py, sous-titres calés sur les voix, bouche qui parle,
# musique qui baisse quand quelqu'un parle).
# python3 build16.py <video> <workdir> [preview t1 t2 ...]   (workdir contient clips.json et les c_<clip>.wav)
# Chaque scène : (nom, durée mini, [(clip, départ dans la scène), ...], {événements relatifs à la scène}).
# La durée de la scène s'allonge si la dernière réplique dépasse.
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour17 as J17
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'patin': {
   'scenes': [('p_hook', 4.1, [('k_p1', 0.1)], {}),
              ('p_mur', 2.1, [('k_p2', 0.15)], {}),
              ('p_spray', 2.7, [('k_p3', 0.1)], {'s': 1.45}),
              ('p_ask', 2.4, [('c_p1', 0.1)], {}),
              ('p_rep', 3.6, [('k_p4', 0.1), ('k_p5', 2.45)], {'g': 1.15, 'e': 2.45}),
              ('p_chen', 2.6, [('k_p6', 0.1), ('c_p2', 1.45)], {'a': 1.45}),
              ('p_end', 3.4, [('k_p7', 0.25)], {'f': 1.8})],
   'who': {'c_p1': 'girl', 'c_p2': 'girl'},
   'music': ('afro', 79), 'mgain': 0.24,
   'spray': {'p_spray': [1.45, 1.8]},
   'extra': {'p_hook': [('boing', 0.6), ('boing', 1.6)], 'p_mur': [('tick', 0.3), ('tick', 0.8), ('tick', 1.3), ('tick', 1.8)],
             'p_ask': [('blast', 0.25), ('ding', 0.6)], 'p_rep': [('pop', 1.45), ('boing', 1.2), ('blast', 2.45)],
             'p_chen': [('pop', 0.3), ('pop', 0.6), ('pop', 0.9), ('ding', 1.45)], 'p_end': [('blast', 0.0), ('boing', 0.3), ('pop', 1.8)]},
 },
 'brr': {
   'scenes': [('b_hook', 3.2, [('k_b1', 0.15)], {}),
              ('b_1', 2.4, [('n_b1', 0.15)], {}),
              ('b_2', 2.5, [('n_b2', 0.1)], {}),
              ('b_3', 2.7, [('n_b3', 0.1)], {}),
              ('b_4', 2.8, [('k_b2', 0.1)], {}),
              ('b_twist', 3.2, [('n_b4', 0.3)], {'g': 0.25, 's': 1.6}),
              ('b_end', 3.5, [('k_b3', 0.3)], {'f': 1.85})],
   'who': {'n_b1': 'gf', 'n_b2': 'gf', 'n_b3': 'gf', 'n_b4': 'gf'},
   'music': ('lofi', 83), 'mgain': 0.22,
   'spray': {'b_twist': [1.6, 1.95]},
   'extra': {'b_hook': [('ding', 0.5), ('pop', 1.3)], 'b_1': [('boing', 0.65)], 'b_2': [('boing', 0.55), ('boing', 1.25)],
             'b_3': [('boing', 0.55), ('ding', 1.3)], 'b_4': [('ding', 0.4), ('ding', 1.1)], 'b_twist': [('pop', 0.45)],
             'b_end': [('boing', 1.85)]},
 },
}
CAMO = {'p_end': {'z0': 1.0, 'z1': 1.06}, 'b_end': {'z0': 1.0, 'z1': 1.06}, 'p_chen': {'z0': 1.0, 'z1': 1.05}, 'b_4': {'z0': 1.0, 'z1': 1.12, 'y1': 1000}}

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
mix = voice * 1.0 + fx * 0.45 + mus * sp.get('mgain', 0.32)
mix = mix[:int(total * SR)]
mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
w = wave.open(f'{wd}/{name}_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
rc = R.render(tl3, segs, f'{wd}/{name}_v.mp4', 0, total)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/{name}_v.mp4', '-i', f'{wd}/{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{wd}/{name}.mp4'], check=True)
print('OK', name, total)
