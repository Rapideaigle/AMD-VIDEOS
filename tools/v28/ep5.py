# Épisode 5 « explication » AMD Parfum : POURQUOI TON PARFUM NE TIENT PAS (nez qui s'habitue, 3 coupables, routine en 4 gestes).
# Scènes : scenes5.py. Lancer depuis tools/v28/wd (avec voix.mp3) : python3 ../ep5.py [preview t1 t2...]
import sys, os, wave, subprocess
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
SPEED = 1.10
P = [
 [("Ton parfum ne tient pas ?!", 0, 1.13)],
 [("Et si c'était ton nez qui te mentait ?!", 1.44, 3.11)],
 [("En une minute, il peut déjà le sentir deux fois moins fort !", 3.43, 6.25)],
 [("Reste jusqu'à la fin, je te donne la routine en quatre gestes pour le faire durer.", 6.61, 10.05)],
 [("Ton cerveau s'habitue à l'odeur, et il", 10.42, 12.14), ("coupe le son !", 12.24, 12.80)],
 [("Mais les autres, eux, te sentent encore !", 13.13, 14.95)],
 [("Alors avant d'en remettre dix pschitts, demande à quelqu'un.", 15.27, 17.70)],
 [("Mais parfois, il s'envole vraiment !", 18.10, 19.78)],
 [("Coupable numéro un :", 20.12, 21.10), ("les notes légères !", 21.25, 22.23)],
 [("Les agrumes s'évaporent vite.", 22.55, 23.99)],
 [("Les bois et les muscs s'accrochent bien plus longtemps.", 24.29, 26.51)],
 [("Comme le fond de notre Lettre de Pushkar :", 26.85, 28.55), ("patchouli,", 28.83, 29.32), ("vétiver,", 29.46, 30.11), ("musc.", 30.27, 30.68)],
 [("Coupable numéro deux :", 31.0, 32.03), ("la peau sèche !", 32.19, 33.11)],
 [("Elle retient moins bien le parfum.", 33.37, 34.71)],
 [("Coupable numéro trois :", 35.04, 36.16), ("tu frottes tes poignets !", 36.38, 37.38)],
 [("Et ça peut abîmer les premières notes.", 37.67, 39.01)],
 [("Maintenant, la routine promise !", 39.32, 40.94)],
 [("Un,", 41.28, 41.53), ("hydrate ta peau avec une crème sans parfum.", 41.76, 43.68)],
 [("Deux,", 43.99, 44.35), ("vaporise,", 44.56, 45.26), ("et laisse sécher sans frotter !", 45.36, 46.72)],
 [("Trois,", 47.05, 47.38), ("un petit pschitt sur l'écharpe.", 47.63, 48.99)],
 [("Teste sur un coin d'abord, ça peut tacher !", 49.33, 51.19)],
 [("Quatre,", 51.53, 51.87), ("garde un roll-on dans ton sac pour la retouche.", 52.0, 53.97)],
 [("Enregistre ça,", 54.28, 55.10), ("et teste demain matin !", 55.23, 56.29)],
 [("Et toi,", 56.67, 57.03), ("ton parfum tient combien d'heures ?", 57.21, 58.46)],
 [("Écris juste le chiffre en commentaire !", 58.77, 60.28)],
 [("Prochain épisode :", 60.65, 61.50), ("les familles olfactives,", 61.61, 62.82), ("trouve la tienne !", 62.97, 63.71)],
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
import scenes5 as S
from explain import *
from scenes5 import SC, SECS, wt
EXTRA = {i for _, i in SECS[1:]}
cur = 0.1
for i, (s, a, b) in enumerate(SRC, 1):
    if i in EXTRA: cur += 0.12
    d = (b - a) / SPEED; E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED
TOTAL = round(E.PHR[-1][2] + 0.9, 2)
STARTS = [0.0] + [T(i) - 0.3 for _, i in SECS[1:]]
CHAP = "ÉPISODE 5 · LA TENUE"

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.035 * clamp((gt - s0) / max(1, s1 - s0)); w2, h2 = int(W * z), int(H * z)
    return L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))

def frame(gt):
    img = E.BG.copy(); idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    dust(img, gt); cur = scene_layer(idx, gt); k = (gt - STARTS[idx]) / 0.24
    if idx > 0 and k < 1:   # transition : zoom avant, l'ancienne scène grossit et s'efface, la nouvelle arrive de loin
        k = ease(k); prev = scene_layer(idx - 1, gt); z = 1 + .35 * k; w2, h2 = int(W * z), int(H * z); o = prev.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
        img.alpha_composite(S.fade(o, 1 - min(1, k * 1.6))); put(img, S.fade(cur, k), W / 2, H / 2, 1, .8 + .2 * k)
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
    pl(SX.hit(), 0, .7); q = wt(1, 'tient') + .22; pl(SX.scratch(.15), q, .7); pl(SX.whoosh(.6), q + .02, .8)
    for st in STARTS[1:]: pl(SX.whoosh(), st - .05, .35)
    pl(SX.boing(), wt(2, 'mentait') - .25, .7); n = wt(3, 'moins') - T(3)
    for j in range(14): pl(SX.pop(1500 if j % 2 else 1200), T(3) + j * n / 14, .2)
    pl(SX.hit(), wt(3, 'deux') - .1, .8)
    for j in range(4):
        pl(SX.pop(700 + 120 * j), T(4) + 1.1 + j * .35, .5)
        for z in range(4): pl(SX.pop(1700), T(4) + z * .09 + j * .3, .1)
    pl(SX.ding(1318), wt(4, 'quatre') - .1, .25); pl(SX.pop(300), wt(5, 'coupe') - .05, .9); pl(SX.hit(), wt(5, 'coupe'), .5)
    for j in range(6): pl(SX.pop(600 + 90 * j), T(6) + .3 + j * .16, .3)
    n = wt(7, 'pschitts') - T(7)
    for j in range(10): pl(SX.spray(.18), T(7) + j * n / 10, .35)
    pl(SX.scratch(.2), T(7) + n, .5); pl(SX.ding(1175), wt(7, 'demande'), .3)
    for j in range(7): pl(SX.whoosh(.2), T(8) + j * .2, .35)
    pl(SX.whoosh(.7), wt(8, "s'envole") + .5, .7)
    for i in (9, 13, 15): pl(SX.hit(), T(i) - .05, .8)
    for j in range(3): pl(SX.pop(900 + 200 * j), T(10) + j * .14, .5)
    pl(SX.hit(), T(11) + .2, .5); pl(SX.ding(1568), wt(12, 'Lettre') - .1, .35)
    for q in ('patchouli', 'vétiver', 'musc'): pl(SX.pop(800), wt(12, q) - .12, .5)
    for j in range(5): pl(SX.scratch(.08), T(13) + .1 + j * .15, .3)
    for j in range(3): pl(SX.pop(500 - 60 * j), T(14) + .4 + j * .22, .5)
    q = wt(15, 'frottes') - .15
    for j in range(int((T(16) - q) / .165)): pl(SX.scratch(.13), q + j * .165, .4)
    for j in range(3): pl(SX.ding(1568 - 330 * j, .4), wt(16, 'abîmer') + j * .09, .3)
    pl(SX.hit(), wt(17, 'routine') - .1, .7); pl(SX.ding(1568), wt(17, 'routine') - .05, .45)
    for i in (18, 19, 20, 22): pl(SX.pop(700), T(i) - .1, .7)
    pl(SX.whoosh(1.2), wt(18, 'hydrate'), .3)
    for j in range(2): pl(SX.spray(.35), wt(19, 'vaporise') + j * .28, .6)
    pl(SX.hit(), wt(19, 'sans') - .1, .5); pl(SX.spray(.45), wt(20, 'pschitt') - .05, .7); pl(SX.hit(), wt(21, 'tacher') - .3, .5); pl(SX.pop(350), wt(22, 'sac') - .05, .8)
    for j in range(4): pl(SX.pop(900 + 130 * j), T(23) + .05 + j * .2, .6)
    pl(SX.ding(1760), T(23) + .75, .3); pl(SX.ding(1318), T(25) - .1, .35)
    for j in range(12): pl(SX.pop(1300), T(26) + .1 * j * (1 + j * .07), .22)
    pl(SX.ding(1568), wt(26, 'trouve') - .1, .3)
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=19, bpm=106); n = min(len(m0), len(mus)); mus[:n] = m0[:n]; mus = AM.duck(mus, voice, .5)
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
    name = 'ep5_tenue'; audio(name)
    if sys.argv[1:2] == ['audio']: sys.exit()
    nf = int(TOTAL * FPS); k = 2
    with Pool(k) as pool: pool.map(render_chunk, [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)])
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    # volume réseaux sociaux (-15 LUFS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{name}.mp4', '-c:v', 'copy', '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{name}_final.mp4'], check=True)
    print('OK', name, TOTAL)
