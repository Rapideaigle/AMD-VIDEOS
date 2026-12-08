# Build SANS VOIX (texte + bulles + musique + bruitages), utilisé quand les crédits ElevenLabs sont épuisés.
# python3 build8.py <video> <workdir> [preview t1 t2 ...]
# Chaque scène : (nom, durée, {événements relatifs à la scène}). Sous-titres : (début absolu, fin absolue, texte).
# TALK : (début, fin, qui) en temps absolu -> la bouche du perso bouge pendant que sa bulle apparaît.
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour8 as J8
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'aeroport': {
   'scenes': [('a_hook', 2.9, {}), ('a_scan', 3.0, {'q': 0.5}), ('a_reply', 3.0, {'ok': 1.3}), ('a_sniff', 3.0, {'v': 0.4}),
              ('a_queue', 2.8, {'f': 0.8}), ('a_board', 2.5, {'r': 0.5}), ('a_end', 2.8, {})],
   'subs': ["6 h du mat'. Contrôle de sécurité.", 'Le scanner trouve un flacon.', 'Toi, tranquille :', 'Il ouvre. Il sent.',
            'Toute la file veut sentir.', 'Ton avion ? Parti.', 'Mais la sécu a commandé trois décantes.'],
   'talk': {'a_scan': (0.5, 2.2, 'agent'), 'a_reply': (0.0, 1.8, 'hero'), 'a_sniff': (0.4, 2.0, 'agent')},
   'music': ('trap', 9), 'spray': {'a_hook': [0.2, 0.8], 'a_sniff': [0.3, 0.9]},
   'extra': {'a_scan': [('ding', 0.15)], 'a_queue': [('bip', 0.0), ('bip', 0.35), ('bip', 0.7), ('bip', 1.05), ('bip', 1.4)],
             'a_board': [('boing', 0.5)], 'a_end': [('pop', 0.25), ('pop', 0.45), ('pop', 0.65)]},
 },
 'confetti': {
   'scenes': [('c_hook', 2.9, {}), ('c_count', 2.7, {'n2': 0.9, 'n1': 1.8}), ('c_fail', 3.1, {'r': 0.35, 'q': 1.0}),
              ('c_gift', 2.9, {'p': 0.7}), ('c_spray', 3.3, {'pop': 1.5, 'b': 1.7}), ('c_story', 2.6, {}), ('c_end', 2.7, {})],
   'subs': ['Elle rentre dans trois secondes.', 'Trois... deux... un...', "Le canon part à l'envers.", 'Plan B : le cadeau.',
            'Elle sent. Elle craque.', 'Sa story ce soir :', 'Toi ? Même pas dans la photo.'],
   'talk': {'c_fail': (1.0, 2.6, 'fille'), 'c_spray': (1.7, 3.1, 'fille')},
   'music': ('pop', 4), 'spray': {'c_spray': [0.2, 0.7]},
   'extra': {'c_count': [('tick', 0.0), ('tick', 0.9), ('tick', 1.8)], 'c_fail': [('blast', 0.0), ('boing', 0.4)],
             'c_gift': [('ding', 0.6)], 'c_spray': [('blast', 1.5)], 'c_story': [('pop', 0.0)]},
 },
}
CAMO = {'a_board': {'z0': 1.0, 'z1': 1.0}, 'c_story': {'z0': 1.0, 'z1': 1.06}, 'c_count': {'z0': 1.0, 'z1': 1.18, 'x1': 420, 'y1': 1050}}

name, wd = sys.argv[1], sys.argv[2]
os.makedirs(wd, exist_ok=True)
sp = SPECS[name]
cams = [{'z0': 1.2, 'z1': 1.0, 'x0': 540, 'y0': 1000, 'dur': 1.4}]
pat = [{'z0': 1.0, 'z1': 1.15, 'x1': 640, 'y1': 980}, {'z0': 1.15, 'z1': 1.0}, {'z0': 1.0, 'z1': 1.2, 'x1': 460, 'y1': 1000}, {'z0': 1.18, 'z1': 1.02, 'x0': 600}]
tl, cfg, talk, segs = [], {}, [], []
t = 0.0
for i, (sc, dur, ev) in enumerate(sp['scenes']):
    tl.append([round(t, 3), round(t + dur, 3), sc, cams[0] if i == 0 else CAMO.get(sc, pat[(i - 1) % len(pat)])])
    cfg.update(ev)
    segs.append([round(t + 0.12, 3), round(t + dur - 0.1, 3), sp['subs'][i]])
    if sc in sp['talk']:
        a, b, who = sp['talk'][sc]; talk.append([t + a, t + b, who])
    t += dur
total = round(t, 2)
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
def beep(f=1800, d=0.16):
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * tt)) * 0.35 * np.minimum(1, (d - tt) * 60)
def blast():
    return np.concatenate([SX.hit()[:int(0.5 * SR)] * 0.9]) + 0
EXTRA = {'ding': lambda: SX.ding(), 'bip': lambda: beep(), 'boing': lambda: SX.boing(), 'pop': lambda: SX.pop(1400),
         'tick': lambda: SX.pop(700, 0.12) * 1.3, 'blast': lambda: SX.hit()}
fx = np.zeros(int(total * SR) + SR)
SX.place(fx, SX.hit(), 0)
for i, (s, e, sc, _) in enumerate(tl):
    if i: SX.place(fx, SX.whoosh() * 0.8, max(0, s - 0.12))
    SX.place(fx, SX.pop(), s + 0.15)
    for x in sp['spray'].get(sc, []): SX.place(fx, SX.spray(), s + x)
    for k, x in sp['extra'].get(sc, []):
        snd = EXTRA[k]()
        SX.place(fx, snd, s + x)
        if k == 'blast': SX.place(fx, SX.spray() * 0.8, s + x + 0.02)
SX.place(fx, SX.ding(), tl[-1][0] + 0.15)
st, sd = sp['music']
mus = np.zeros_like(fx); m0 = MU.track(total, st, sd); mus[:len(m0)] = m0
mix = fx * 0.55 + mus * 0.6
mix = mix[:int(total * SR)]
mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
w = wave.open(f'{wd}/{name}_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
rc = R.render(tl3, segs, f'{wd}/{name}_v.mp4', 0, total)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{wd}/{name}_v.mp4', '-i', f'{wd}/{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{wd}/{name}.mp4'], check=True)
print('OK', name, total)
