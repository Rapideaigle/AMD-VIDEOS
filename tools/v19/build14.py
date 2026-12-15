# v19 (16 déc. 2026) : laverie (Amber K) + lutin de Noël (tendance Elf on the Shelf, Instant Crush). Build SANS VOIX (texte + bulles + musique + bruitages), utilisé quand les crédits ElevenLabs sont épuisés.
# python3 build14.py <video> <workdir> [preview t1 t2 ...]
# Chaque scène : (nom, durée, {événements relatifs à la scène}). Sous-titres : (début absolu, fin absolue, texte).
# TALK : (début, fin, qui) en temps absolu -> la bouche du perso bouge pendant que sa bulle apparaît.
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour14 as J14
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'laverie': {
   'scenes': [('l_hook', 2.8, {}), ('l_spray', 2.9, {'s': 0.9}), ('l_voisine', 3.0, {'q': 1.2}), ('l_rep', 3.0, {}),
              ('l_rush', 2.9, {}), ('l_machine', 2.8, {}), ('l_end', 3.1, {})],
   'subs': ['Tu viens juste laver 3 t-shirts.', 'Un pschitt d\'Amber K en attendant.', 'La voisine relève la tête.', 'Toi, tranquille :',
            'Et là, c\'est la ruée.', 'Résultat :', 'Et pour finir :'],
   'talk': {'l_voisine': (1.2, 2.8, 'lady'), 'l_rep': (0.0, 1.6, 'hero'), 'l_end': (0.2, 1.6, 'lady')},
   'music': ('afro', 47), 'spray': {'l_spray': [0.9], 'l_rep': [0.2]},
   'extra': {'l_hook': [('bip', 0.8)], 'l_spray': [('blast', 0.9)], 'l_voisine': [('boing', 0.6), ('pop', 1.2)],
             'l_rep': [('pop', 0.0), ('ding', 0.9), ('pop', 1.7)], 'l_rush': [('pop', 0.2), ('pop', 0.6), ('pop', 1.0), ('pop', 1.4), ('pop', 1.8), ('pop', 2.2)],
             'l_machine': [('bip', 0.2), ('boing', 0.6), ('tick', 0.8), ('tick', 1.0), ('blast', 1.1)], 'l_end': [('pop', 0.2), ('ding', 1.2)]},
 },
 'lutin': {
   'scenes': [('e_hook', 2.8, {}), ('e_j2', 2.7, {}), ('e_j3', 2.8, {}), ('e_cam', 2.9, {'s': 0.6}),
              ('e_date', 3.4, {'q': 0.9, 'r': 2.0}), ('e_matin', 2.8, {}), ('e_end', 3.0, {})],
   'subs': ['Jour 1 : il est trop mignon.', 'Jour 2 : il a bougé.', 'Jour 3 : là, ça va plus.', 'Alors tu installes une caméra.',
            '3 h 14 du matin...', 'Le lendemain matin.', 'Bilan de Noël :'],
   'talk': {'e_date': (0.9, 2.0, 'elfg')},
   'music': ('suspense', 53), 'spray': {'e_cam': [0.6, 1.0, 1.4]},
   'extra': {'e_hook': [('ding', 0.4)], 'e_j2': [('boing', 0.3)], 'e_j3': [('bip', 0.5), ('blast', 1.5)],
             'e_cam': [('bip', 0.1), ('blast', 0.6), ('tick', 1.8), ('tick', 2.1)], 'e_date': [('pop', 0.9), ('ding', 2.0)],
             'e_matin': [('ding', 0.2), ('blast', 1.3)], 'e_end': [('pop', 0.1), ('boing', 1.0)]},
 },
}
CAMO = {'l_end': {'z0': 1.0, 'z1': 1.06}, 'e_end': {'z0': 1.0, 'z1': 1.06}, 'e_cam': {'z0': 1.0, 'z1': 1.12}, 'e_date': {'z0': 1.12, 'z1': 1.0}}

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
