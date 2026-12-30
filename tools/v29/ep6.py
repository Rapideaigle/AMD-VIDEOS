# Épisode 6 « explication » AMD Parfum : LES FAMILLES OLFACTIVES (fougère ≠ fougère, les 7 familles en cartes, 3 questions + plan de métro).
# Scènes : scenes6.py. Lancer depuis tools/v29/wd (avec voix.mp3) : python3 ../ep6.py [preview t1 t2...]
import sys, os, wave, subprocess
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
SPEED = 1.11; GAP = .8   # GAP : silences entre phrases légèrement resserrés
P = [
 [("Les parfums fougère ne sentent pas la fougère ?!", 0, 2.18)],
 [("Eh non, la plante n'a presque pas d'odeur !", 2.53, 4.84)],
 [("Reste jusqu'à la fin,", 5.21, 6.24), ("en trois questions, tu trouves ta famille de parfum !", 6.36, 8.54)],
 [("On les range souvent en sept grandes familles.", 8.88, 10.90)],
 [("Un,", 11.37, 11.61), ("les hespéridés :", 11.72, 12.62), ("citron,", 12.84, 13.44), ("orange, bergamote,", 13.54, 14.99), ("ça pétille !", 15.10, 15.59)],
 [("Deux,", 15.97, 16.29), ("les floraux :", 16.45, 17.06), ("rose, jasmin,", 17.38, 18.35), ("la famille la plus vaste !", 18.40, 19.79)],
 [("Comme notre Divin Jasmin.", 20.14, 21.30)],
 [("Trois,", 21.76, 22.09), ("les boisés :", 22.25, 22.89), ("cèdre, santal, vétiver !", 23.12, 25.04)],
 [("Comme Imagination,", 25.34, 26.42), ("un boisé frais,", 26.59, 27.36), ("en décante.", 27.54, 28.16)],
 [("Quatre,", 28.55, 28.89), ("les ambrés :", 29.01, 29.65), ("vanille, résines,", 29.96, 31.16), ("épices,", 31.28, 31.80), ("ça enveloppe !", 31.89, 32.75)],
 [("Comme notre Amber K.", 33.06, 33.98)],
 [("Cinq,", 34.38, 34.85), ("les fameuses fougères :", 34.97, 36.12), ("lavande, mousse de chêne,", 36.32, 37.67), ("et une note de foin coupé !", 37.80, 39.16)],
 [("Le nom vient d'un parfum de 1882,", 39.56, 41.78), ("Fougère Royale !", 41.99, 42.87)],
 [("Six,", 43.27, 43.71), ("les chyprés :", 43.85, 44.49), ("bergamote,", 44.81, 45.51), ("patchouli, mousse,", 45.63, 46.74), ("un vrai sous-bois !", 46.90, 47.79)],
 [("Sept,", 48.18, 48.62), ("les cuirs :", 48.74, 49.41), ("secs, fumés,", 49.60, 50.64), ("et plutôt rares !", 50.79, 51.72)],
 [("Maintenant, tes trois questions !", 52.09, 53.41)],
 [("Tu veux de la fraîcheur ?", 53.80, 54.60), ("Hespéridé", 54.84, 55.46), ("ou fougère !", 55.59, 56.18)],
 [("De la douceur ?", 56.55, 57.24), ("Floral ou", 57.48, 58.11), ("ambré !", 58.22, 58.67)],
 [("Du caractère ?", 59.12, 59.88), ("Boisé, chypré", 60.10, 61.23), ("ou cuir !", 61.37, 61.94)],
 [("Enregistre ce plan", 62.34, 63.25), ("avant ton prochain achat !", 63.37, 64.34)],
 [("Et toi,", 64.73, 65.08), ("t'es quelle famille ?", 65.24, 65.91)],
 [("Écris juste un mot en commentaire !", 66.29, 67.66)],
 [("Prochain épisode :", 68.05, 68.87), ("le layering,", 68.98, 69.79), ("deux parfums en même temps !", 69.89, 70.93)],
]
SRC = [(' '.join(x[0] for x in p), p[0][1], p[-1][2]) for p in P]
def words_of(i):
    out = []; off = E.PHR[i - 1][1]; s0 = P[i - 1][0][1]
    for s, a, b in P[i - 1]:
        ws = []
        for w in s.split(' '):  # « ? » et « : » restent collés au mot précédent
            if w in ('?', '!', ':', '?!') and ws: ws[-1] += ' ' + w
            else: ws.append(w)
        L = [max(2, len(w.strip('.,:?! '))) + 1.5 for w in ws]; acc = off + (a - s0) / SPEED
        for w, l in zip(ws, L): d = (b - a) / SPEED * l / sum(L); out.append((w, acc, acc + d)); acc += d
    return out
E.words_of = words_of
import scenes6 as S
from explain import *
from scenes6 import SC, SECS, wt
cur = 0.1
for i, (s, a, b) in enumerate(SRC, 1):
    d = (b - a) / SPEED; E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED * GAP
TOTAL = round(E.PHR[-1][2] + 0.9, 2)
STARTS = [0.0] + [T(i) - 0.24 for _, i in SECS[1:]]
CHAP = "ÉPISODE 6 · LES FAMILLES"

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.035 * clamp((gt - s0) / max(1, s1 - s0)); w2, h2 = int(W * z), int(H * z)
    return L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))

def frame(gt):
    img = E.BG.copy(); idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    dust(img, gt); cur = scene_layer(idx, gt); k = (gt - STARTS[idx]) / 0.24
    if idx > 0 and k < 1:   # transition : l'ancienne scène est jetée sur le côté comme une carte, la nouvelle monte du paquet
        k = ease_io(k); d = -1 if idx % 2 else 1; prev = scene_layer(idx - 1, gt); put(img, S.fade(cur, k), W / 2, H / 2 + 160 * (1 - k), 1, .86 + .14 * k)
        o = prev.resize((W // 2, H // 2)).rotate(-d * 20 * k, resample=Image.BILINEAR, expand=True); o = o.resize((o.width * 2, o.height * 2), Image.BILINEAR); put(img, S.fade(o, 1 - k ** 3), W / 2 + d * 1250 * k, H / 2 + 120 * k * k)
    else: img.alpha_composite(cur)
    img.alpha_composite(E.GRAIN[int(gt * FPS) % 3]); captions(img, gt); overlay(img, gt, TOTAL, CHAP)
    return img.convert('RGB')

def init(): E.BG = make_bg(); make_grain(); E.LOGO = E.logo_clean()
def render_chunk(a):
    i, f0, f1 = a; init()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', f'part{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0

def audio(name):
    SR = 44100
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'voix.mp3', '-af', f'atempo={SPEED}', '-ar', str(SR), '-ac', '1', 'voix_fast.wav'], check=True)
    w = wave.open('voix_fast.wav'); src = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
    voice = np.zeros(int((TOTAL + 1) * SR))
    for (s, a, b), (_, t0, t1) in zip(SRC, E.PHR):
        seg = src[max(0, int((a / SPEED - .03) * SR)):int((b / SPEED + .08) * SR)].copy(); f = int(.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        p = int((t0 - min(.03, a / SPEED)) * SR); voice[p:p + len(seg)] += seg
    fx = np.zeros_like(voice); pl = lambda s, t, g: SX.place(fx, s * g, max(0, t))
    pl(SX.hit(), 0, .7); pl(SX.hit(), wt(1, 'pas') - .1, .9); pl(SX.scratch(.15), wt(1, 'pas') - .12, .5)
    for st in STARTS[1:]: pl(SX.whoosh(), st - .03, .4)
    for j in range(5): pl(SX.pop(1500), T(2) + .1 + j * .13, .2)
    pl(SX.boing(), wt(2, 'presque') - .1, .5)
    for j in range(7): pl(SX.pop(600 + 90 * j), T(3) - .1 + j * .07, .35); pl(SX.whoosh(.15), T(4) - .1 + j * (TE(4) - T(4)) / 8, .4); pl(SX.pop(500 + 60 * j), T(4) + .12 + j * (TE(4) - T(4)) / 8, .4)
    pl(SX.ding(1568), wt(3, 'trois') - .1, .35)
    for i, ws in ((5, ('citron', 'orange', 'bergamote')), (6, ('rose', 'jasmin', 'vaste')), (8, ('cèdre', 'santal', 'vétiver')), (10, ('vanille', 'résines', 'épices', 'enveloppe')), (12, ('lavande', 'mousse', 'foin')), (14, ('bergamote', 'patchouli', 'mousse', 'sous')), (15, ('secs', 'fumés', 'rares'))):
        pl(SX.hit(), T(i) - .05, .45)
        for j, w in enumerate(ws): pl(SX.pop(700 + 130 * j), wt(i, w) - .12, .6)
    for j in range(16): pl(SX.pop(1700 + 90 * (j * 7 % 5)), wt(5, 'pétille') - .1 + j * .045, .16)
    for j in range(3): pl(SX.pop(300), wt(5, ('citron', 'orange', 'bergamote')[j]) + .2, .5)
    for i, w in ((7, 'Divin'), (9, 'Imagination'), (11, 'Amber')): pl(SX.ding(1318), wt(i, w) - .1, .35); pl(SX.ding(1760), wt(i, w) + .02, .22)
    pl(SX.pop(400), wt(9, 'décante') - .08, .7); pl(SX.whoosh(.8), wt(12, 'foin') - .25, .5)
    q = wt(13, '1882') + .25
    for j in range(int((q - T(13)) / .07)): pl(SX.pop(1100 if j % 2 else 900), T(13) - .05 + j * .07, .22)
    pl(SX.hit(), q, .7); pl(SX.ding(1175), wt(13, 'Fougère') - .1, .35)
    for j in range(11): pl(SX.scratch(.06), T(15) + j * .28, .16)
    q = wt(16, 'trois') - .1; pl(SX.pop(220), q, 1.0); pl(SX.hit(), q + .04, .9); pl(SX.ding(988, .6), q + .05, .4)
    for i, w in ((17, ('Hespéridé', 'fougère')), (18, ('Floral', 'ambré')), (19, ('Boisé', 'chypré', 'cuir'))):
        pl(SX.whoosh(.3), T(i), .3)
        for j, x in enumerate(w): pl(SX.ding(1047 * (1.12 ** j), .5), wt(i, x) - .1, .3)
    pl(SX.ding(1568), T(20) - .12, .35); pl(SX.ding(1976), T(20), .25)
    pl(SX.scratch(.2), T(21) + .1, .4); q = T(22) - .1 - T(21) - .3
    for j in range(16): pl(SX.pop(1200), T(21) + .3 + q * (j / 16) ** 1.3, .25)
    pl(SX.hit(), T(22) - .1, .7); pl(SX.ding(1318), T(22) - .05, .3)
    for q in range(2): pl(SX.spray(.35), wt(23, 'deux') - .05 + q * .3, .5)
    pl(SX.ding(1568), wt(23, 'même'), .3)
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=23, bpm=108); n = min(len(m0), len(mus)); mus[:n] = m0[:n]; mus = AM.duck(mus, voice, .5)
    v = np.abs(voice) > .02; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x[v] ** 2)) + 1e-9)
    print('voix dB', db(voice), 'musique dB', db(mus * .24), 'bruitages dB', db(fx * .5))
    mix = (voice + fx * .5 + mus * .24)[:int(TOTAL * SR)]; e = int(.5 * SR); mix[-e:] *= np.linspace(1, 0, e); mix = np.clip(mix / max(1.0, np.abs(mix).max() / .95), -1, 1)
    o = wave.open(f'{name}_mix.wav', 'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

if __name__ == '__main__':
    print('durée', TOTAL, [round(s, 1) for s in STARTS])
    if sys.argv[1:2] == ['preview']:
        init(); ims = [frame(float(t)).resize((270, 480), Image.LANCZOS) for t in sys.argv[2:]]; c = 6; sh = Image.new('RGB', (270 * c, 480 * -(-len(ims) // c)))
        for i, im in enumerate(ims): sh.paste(im, (270 * (i % c), 480 * (i // c)))
        sh.save('sheet.png'); sys.exit()
    name = 'ep6_familles'; audio(name)
    if sys.argv[1:2] == ['audio']: sys.exit()
    nf = int(TOTAL * FPS); k = 2
    with Pool(k) as pool: pool.map(render_chunk, [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)])
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    # volume réseaux sociaux (-15 LUFS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{name}.mp4', '-c:v', 'copy', '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{name}_final.mp4'], check=True)
    print('OK', name, TOTAL)
