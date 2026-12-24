# Épisode 3 « explication » AMD Parfum : POURQUOI TON PARFUM CHANGE D'ODEUR (tête, cœur, fond) + le test avant d'acheter.
# Scènes : scenes3.py. Lancer depuis tools/v25/wd (avec voix.mp3) : python3 ../ep3.py [preview t1 t2...]
# Nouveau : chaque phrase peut contenir plusieurs morceaux [(texte, début, fin)] pour caler les sous-titres sur les pauses internes.
import sys, os, wave, subprocess
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
SPEED = 1.10
P = [
 [("L'odeur qui t'a fait craquer en magasin ?!", 0, 1.81)],
 [("Une heure après, elle a souvent disparu !", 2.25, 4.18)],
 [("Reste jusqu'à la fin, je te donne le test à faire avant d'acheter.", 4.57, 7.45)],
 [("Parce qu'un parfum, c'est pas une odeur.", 7.87, 9.69)],
 [("C'est trois odeurs qui se relaient !", 9.94, 11.52)],
 [("Regarde, avec notre Fragamour.", 11.88, 13.56)],
 [("Premier pschitt,", 13.95, 14.63), ("poire blanche !", 14.84, 15.49)],
 [("C'est la note de tête.", 15.75, 16.65)],
 [("Des molécules légères, qui s'envolent en quelques minutes.", 16.96, 19.53)],
 [("Ensuite, le cœur se réveille, rose de Damas !", 19.9, 22.52)],
 [("Lui, il reste souvent quelques heures.", 22.83, 24.63)],
 [("Et puis, tout au fond, vanille bourbon et fève tonka.", 24.98, 27.94)],
 [("Des molécules plus lourdes, qui s'accrochent à ta peau.", 28.26, 30.47)],
 [("C'est ça que tu sens encore le soir !", 30.8, 32.37)],
 [("Et parfois, le changement est énorme !", 32.76, 34.7)],
 [("Amber K, ça démarre sur le cigare.", 35.03, 37.1)],
 [("Et ça finit sur l'ambre et la vanille !", 37.4, 39.33)],
 [("Maintenant, le test promis !", 39.73, 41.13)],
 [("Un, vaporise sur ta peau,", 41.57, 43.02), ("pas juste sur le papier.", 43.23, 44.23)],
 [("Deux,", 44.6, 44.95), ("attends au moins une heure.", 45.21, 46.37)],
 [("Trois,", 46.75, 47.08), ("sens encore.", 47.31, 48.11)],
 [("Ce que tu sens là, c'est ce que tu vas vraiment porter !", 48.46, 50.83)],
 [("Enregistre ça pour ta prochaine visite en parfumerie.", 51.18, 53.38)],
 [("Et toi, ton parfum, il sent quoi au bout d'une heure ?", 53.81, 55.93)],
 [("Dis-le en commentaire !", 56.23, 57.09)],
 [("Prochain épisode : c'est quoi, une décante ?", 57.45, 59.70)],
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
import scenes3 as S
from explain import *
from scenes3 import SC, SECS, wt, PEAR, ROSE, AMBER
EXTRA = {i for _, i in SECS[1:]}
cur = 0.1
for i, (s, a, b) in enumerate(SRC, 1):
    if i in EXTRA: cur += 0.12
    d = (b - a) / SPEED; E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED
TOTAL = round(E.PHR[-1][2] + 0.9, 2)
STARTS = [0.0] + [T(i) - 0.3 for _, i in SECS[1:]]
CHAP = "ÉPISODE 3 · LA PYRAMIDE"

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.035 * clamp((gt - s0) / max(1, s1 - s0)); w2, h2 = int(W * z), int(H * z)
    return L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))

def frame(gt):
    img = E.BG.copy(); idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    dust(img, gt); cur = scene_layer(idx, gt); k = (gt - STARTS[idx]) / 0.24
    if idx > 0 and k < 1:   # transition : l'ancienne scène s'agrandit et s'efface, la nouvelle arrive derrière
        k = ease(k); prev = scene_layer(idx - 1, gt); z = 1 + .18 * k; w2, h2 = int(W * z), int(H * z)
        prev = prev.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
        img.alpha_composite(S.fade(cur, k)); img.alpha_composite(S.fade(prev, 1 - k))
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
    pl(SX.hit(), 0, .7); pl(SX.spray(), .05, .35)
    for st in STARTS[1:]: pl(SX.whoosh(), st - .05, .4)
    pl(SX.whoosh(1.2), T(2) + .1, .5); pl(SX.hit(), wt(2, 'disparu') - .05, .45); pl(SX.hit(), T(5) - .1, .5)
    for j in range(3): pl(SX.pop(800 + 250 * j), T(5) + .35 + j * .75, .35)
    pl(SX.spray(), T(7) - .05, .7); pl(SX.pop(1100), wt(7, 'poire') - .1, .4); pl(SX.ding(), T(8) - .1, .2)
    for j in range(5): pl(SX.pop(1300 + 130 * j), wt(9, "s'envolent") + j * .13, .2)
    pl(SX.ding(1568), wt(10, 'rose') - .1, .25); pl(SX.hit(), wt(12, 'vanille') - .1, .35); pl(SX.hit(), wt(12, 'fève') - .1, .35)
    for j in range(8): pl(SX.pop(260 + 25 * (j % 3)), T(13) + .3 + j * .14, .5)
    pl(SX.ding(1046), T(14), .22); pl(SX.hit(), wt(15, 'énorme') - .05, .9); pl(SX.whoosh(.7), T(17) - .1, .5)
    pl(SX.hit(), T(18) - .1, .6)
    for i in (19, 20, 21): pl(SX.ding(1318), T(i) - .15, .28)
    pl(SX.spray(), T(19) + .1, .5); pl(SX.pop(400), wt(19, 'pas') + .2, .5); pl(SX.hit(), wt(22, 'vraiment') - .3, .5)
    for j in range(3): pl(SX.pop(900 + 200 * j), T(23) + .05 + j * .3, .35)
    pl(SX.ding(1760), wt(23, 'Enregistre') + .45, .3)
    for j in range(12): pl(SX.pop(1700), T(24) + .55 + j * .13, .1)
    pl(SX.ding(1318), wt(26, 'décante') - .2, .3)
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=11, bpm=100); n = min(len(m0), len(mus)); mus[:n] = m0[:n]; mus = AM.duck(mus, voice, .5)
    v = np.abs(voice) > .02; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x[v] ** 2)) + 1e-9)
    print('voix dB', db(voice), 'musique dB', db(mus * .24), 'bruitages dB', db(fx * .5))
    mix = (voice + fx * .5 + mus * .24)[:int(TOTAL * SR)]; e = int(.5 * SR); mix[-e:] *= np.linspace(1, 0, e); mix = np.clip(mix / max(1.0, np.abs(mix).max() / .95), -1, 1)
    o = wave.open(f'{name}_mix.wav', 'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

if __name__ == '__main__':
    print('durée', TOTAL, [round(s, 1) for s in STARTS])
    if sys.argv[1:2] == ['preview']:
        init(); ims = [frame(float(t)).resize((270, 480), Image.LANCZOS) for t in sys.argv[2:]]; c = 7; sh = Image.new('RGB', (270 * c, 480 * -(-len(ims) // c)))
        for i, im in enumerate(ims): sh.paste(im, (270 * (i % c), 480 * (i // c)))
        sh.save('sheet.png'); sys.exit()
    name = 'ep3_pyramide'; audio(name)
    if sys.argv[1:2] == ['audio']: sys.exit()
    nf = int(TOTAL * FPS); k = 2
    with Pool(k) as pool: pool.map(render_chunk, [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)])
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    # volume réseaux sociaux (-15 LUFS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{name}.mp4', '-c:v', 'copy', '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{name}_final.mp4'], check=True)
    print('OK', name, TOTAL)
