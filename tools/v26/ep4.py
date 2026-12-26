# Épisode 4 « explication » AMD Parfum : C'EST QUOI UNE DÉCANTE ? (Imagination décante 50 ml) + les 3 questions à poser.
# Scènes : scenes4.py. Lancer depuis tools/v26/wd (avec voix.mp3) : python3 ../ep4.py [preview t1 t2...]
import sys, os, wave, subprocess
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
SPEED = 1.10
P = [
 [("Ce parfum est authentique !", 0, 1.44)],
 [("Mais ce flacon, c'est pas le sien ?!", 1.72, 3.10)],
 [("Ça s'appelle une décante !", 3.47, 4.64)],
 [("Reste jusqu'à la fin, je te donne les trois questions à poser avant d'en acheter une.", 4.88, 8.53)],
 [("On prend le flacon d'origine, et on transvase le parfum dans un autre vaporisateur.", 8.91, 12.75)],
 [("Même parfum, juste un autre habit !", 13.07, 15.03)],
 [("Comme notre Imagination, en décante de 50 millilitres.", 15.27, 18.12)],
 [("Bergamote, gingembre, thé noir.", 18.46, 20.61)],
 [("Et là-dedans, t'as des centaines de pschitts !", 20.96, 23.01)],
 [("Attention, c'est pas un dupe !", 23.32, 24.82)],
 [("Un dupe, ça imite l'odeur.", 25.08, 26.64)],
 [("Une décante, c'est le parfum original.", 26.98, 28.90)],
 [("Et c'est pas un testeur non plus.", 29.21, 30.51)],
 [("Le testeur, c'est le flacon de la marque, prévu pour l'essai en boutique.", 30.76, 33.99)],
 [("Le vrai plus de la décante ?", 34.33, 35.64)],
 [("Tu profites du parfum, sans payer le grand flacon !", 35.94, 38.18)],
 [("Le moins ?", 38.52, 38.94), ("Tu n'as pas le bel objet de la marque.", 39.23, 40.54)],
 [("Maintenant, les trois questions promises !", 40.92, 42.72)],
 [("Un,", 43.09, 43.30), ("d'où vient le parfum ?", 43.52, 44.33)],
 [("Il doit sortir du flacon d'origine.", 44.67, 46.25)],
 [("Deux,", 46.59, 46.89), ("combien au millilitre ?", 47.13, 48.07)],
 [("Divise le prix par la contenance, et compare !", 48.35, 50.53)],
 [("Trois,", 50.88, 51.16), ("qui te la vend ?", 51.45, 51.96)],
 [("Un vrai site, avec un vrai contact.", 52.23, 54.17)],
 [("Enregistre ça avant ton prochain achat !", 54.46, 56.36)],
 [("Et toi, t'es plutôt décante, ou flacon entier ?", 56.68, 59.14)],
 [("Dis-le en commentaire !", 59.41, 60.29)],
 [("Prochain épisode : pourquoi ton parfum ne tient pas !", 60.65, 63.20)],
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
import scenes4 as S
from explain import *
from scenes4 import SC, SECS, wt
EXTRA = {i for _, i in SECS[1:]}
cur = 0.1
for i, (s, a, b) in enumerate(SRC, 1):
    if i in EXTRA: cur += 0.12
    d = (b - a) / SPEED; E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED
TOTAL = round(E.PHR[-1][2] + 0.9, 2)
STARTS = [0.0] + [T(i) - 0.3 for _, i in SECS[1:]]
CHAP = "ÉPISODE 4 · LA DÉCANTE"

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.035 * clamp((gt - s0) / max(1, s1 - s0)); w2, h2 = int(W * z), int(H * z)
    return L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))

def frame(gt):
    img = E.BG.copy(); idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    dust(img, gt); cur = scene_layer(idx, gt); k = (gt - STARTS[idx]) / 0.24
    if idx > 0 and k < 1:   # transition : balayage vertical, l'ancienne scène file vers le haut, la nouvelle monte
        k = ease(k); prev = scene_layer(idx - 1, gt); o, n = Image.new('RGBA', (W, H)), Image.new('RGBA', (W, H)); dy = int(260 * k); o.paste(prev, (0, -dy)); n.paste(cur, (0, int(260 * (1 - k))))
        img.alpha_composite(S.fade(o, 1 - min(1, k * 1.5))); img.alpha_composite(S.fade(n, k))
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
    pl(SX.hit(), 0, .7); pl(SX.hit(), wt(1, 'authentique') + .1, .9)
    for st in STARTS[1:]: pl(SX.whoosh(), st - .05, .35)
    pl(SX.whoosh(.6), T(2) - .1, .7); pl(SX.hit(), T(2) + .45, .7); pl(SX.ding(1046), wt(3, 'décante') - .1, .3)
    for j in range(3): pl(SX.pop(500 + 120 * j), T(3) - .05 + j * .2, .4)
    for j in range(3): pl(SX.pop(800 + 200 * j), T(4) - .05 + j * .16, .4)
    pl(SX.ding(1318), wt(4, 'trois') - .1, .25)
    for j in range(12): pl(SX.pop(300 + 30 * j), T(5) + j * .11, .16)
    for j in range(10): pl(SX.pop(620 - 25 * j), wt(5, 'dans') - .3 + j * .12, .16)
    pl(SX.scratch(.2), T(6) + .1, .2); pl(SX.ding(1568), wt(7, 'Imagination') - .1, .3)
    for q in ('Bergamote', 'gingembre', 'thé'): pl(SX.pop(1000), wt(8, q) - .12, .45)
    for j in range(8): pl(SX.spray(.2), T(9) - .1 + j * .22, .32)
    pl(SX.hit(), T(10) + .5, .8); pl(SX.ding(1568), T(12) + .2, .35); pl(SX.hit(), wt(12, 'parfum') - .1, .4); pl(SX.pop(700), T(13) + .4, .5)
    for j in range(14): pl(SX.pop(1500), T(15) - .05 + j * .07, .1)
    pl(SX.ding(1318), wt(16, 'profites'), .3); pl(SX.scratch(.25), wt(16, 'sans') + .1, .3); pl(SX.hit(), wt(17, 'bel') - .1, .45)
    for j in range(3): pl(SX.whoosh(.25), T(18) + .1 + j * .25, .35); pl(SX.pop(900 + 200 * j), T(18) + .35 + j * .25, .45)
    for i in (19, 21, 23): pl(SX.hit(), T(i) - .1, .45)
    pl(SX.ding(1568), T(20) + .75, .3)
    for q in ('prix', 'contenance'): pl(SX.pop(1200), wt(22, q) - .2, .5)
    pl(SX.ding(1760), wt(22, 'compare') - .2, .35)
    for j in range(3): pl(SX.pop(900 + 200 * j), T(24) - .15 + j * .42, .45)
    pl(SX.scratch(.12), wt(25, 'Enregistre') + .3, .5); pl(SX.ding(1760), wt(25, 'Enregistre') + .35, .3)
    pl(SX.pop(700), wt(26, 'décante') - .15, .6); pl(SX.pop(950), wt(26, 'flacon') - .15, .6); pl(SX.ding(1318), T(27) - .1, .25)
    for j in range(5): pl(SX.pop(700 - 100 * j), T(28) + .2 + j * .42, .4)
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=14, bpm=104); n = min(len(m0), len(mus)); mus[:n] = m0[:n]; mus = AM.duck(mus, voice, .5)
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
    name = 'ep4_decante'; audio(name)
    if sys.argv[1:2] == ['audio']: sys.exit()
    nf = int(TOTAL * FPS); k = 2
    with Pool(k) as pool: pool.map(render_chunk, [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)])
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    # volume réseaux sociaux (-15 LUFS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{name}.mp4', '-c:v', 'copy', '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{name}_final.mp4'], check=True)
    print('OK', name, TOTAL)
