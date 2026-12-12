# v16 (13 déc. 2026) : marché de Noël + porté sur l'épaule. Build SANS VOIX (texte + bulles + musique + bruitages), utilisé quand les crédits ElevenLabs sont épuisés.
# python3 build8.py <video> <workdir> [preview t1 t2 ...]
# Chaque scène : (nom, durée, {événements relatifs à la scène}). Sous-titres : (début absolu, fin absolue, texte).
# TALK : (début, fin, qui) en temps absolu -> la bouche du perso bouge pendant que sa bulle apparaît.
import sys, json, wave, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jour11 as J11
import render as R, bise as B, style2 as ST
sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); import sfx as SX, music as MU

SPECS = {
 'marche': {
   'scenes': [('m_hook', 2.8, {}), ('m_crepe', 3.0, {'c': 0.9}), ('m_vin', 2.9, {'f': 1.4}), ('m_santa', 2.9, {'s': 1.0, 'b': 1.2}),
              ('m_ask', 2.8, {'q': 0.3}), ('m_liste', 3.0, {}), ('m_end', 3.0, {})],
   'subs': ['Un pschitt de Cœur Blanc. Marché de Noël.', 'Le crêpier lève la tête.', 'Elle verse. Elle verse encore.', 'Même le Père Noël s\'arrête.',
            'Il sort de son chalet.', 'Il rajoute un truc sur SA liste.', 'Désolé les enfants.'],
   'talk': {'m_santa': (1.2, 2.6, 'santa'), 'm_ask': (0.3, 1.8, 'santa'), 'm_liste': (0.0, 0.9, 'hero')},
   'music': ('funk', 23), 'spray': {'m_hook': [0.3, 0.7]},
   'extra': {'m_crepe': [('boing', 0.9), ('pop', 1.9)], 'm_vin': [('tick', 0.3), ('tick', 0.7), ('tick', 1.1), ('blast', 1.4)],
             'm_santa': [('ding', 1.0)], 'm_ask': [('pop', 0.3), ('ding', 1.6)], 'm_liste': [('ding', 0.0), ('pop', 0.9)],
             'm_end': [('boing', 0.4)]},
 },
 'porte': {
   'scenes': [('p_hook', 2.8, {}), ('p_fail', 3.0, {'d': 2.0}), ('p_sniff', 2.8, {'q': 0.3}), ('p_rep', 2.6, {'p': 0.8}),
              ('p_swap', 2.9, {'f': 1.6}), ('p_mom', 3.2, {'l': 1.3}), ('p_end', 2.9, {})],
   'subs': ['Elle veut faire la tendance du selfie.', 'Il essaie de la porter.', 'Elle s\'approche de son cou.', 'Lui, fier :',
            'Changement de plan.', 'Ta mère passe dans l\'entrée.', 'La photo de famille.'],
   'talk': {'p_sniff': (0.3, 2.2, 'fille'), 'p_rep': (0.0, 1.0, 'hero')},
   'music': ('trap', 17), 'spray': {'p_rep': [0.1]},
   'extra': {'p_hook': [('pop', 0.5)], 'p_fail': [('tick', 0.6), ('tick', 1.0), ('tick', 1.4), ('tick', 1.8), ('boing', 2.0)],
             'p_sniff': [('pop', 0.3)], 'p_rep': [('ding', 0.0), ('ding', 0.8)], 'p_swap': [('pop', 0.6), ('blast', 1.6)],
             'p_mom': [('ding', 0.7), ('boing', 1.3), ('pop', 1.5)], 'p_end': [('blast', 0.05)]},
 },
}
CAMO = {'m_end': {'z0': 1.0, 'z1': 1.06}, 'p_end': {'z0': 1.0, 'z1': 1.06}, 'm_liste': {'z0': 1.0, 'z1': 1.08}}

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
