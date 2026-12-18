# Épisode 1 de la série « explication » AMD Parfum : LES CONCENTRATIONS (Cologne, EDT, EDP, Extrait).
# Voix Kev (ElevenLabs, un seul appel), accélérée x1.08 ; découpée en phrases via les silences (pas d'horodatage de mots).
# Lancer depuis tools/v23/wd : python3 ../ep1.py [preview t1 t2 ...]
import sys, os, math, random, wave, subprocess
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explain as E
from explain import *

SPEED = 1.08
SRC = [  # (texte, début, fin) dans voix.mp3 (vitesse normale)
 ("Ton eau de toilette ?", 0.0, 0.83), ("Jusqu'à 95 % d'alcool.", 1.12, 3.03), ("Et c'est normal.", 3.42, 4.10), ("Je t'explique.", 4.37, 4.88),
 ("Dans un parfum, il y a deux choses.", 5.32, 7.04), ("L'huile parfumée :", 7.42, 8.14), ("c'est elle, l'odeur.", 8.48, 9.47),
 ("Et l'alcool :", 9.93, 10.46), ("il la transporte, puis il s'envole.", 10.70, 12.70),
 ("Tout se joue sur un seul chiffre :", 13.13, 14.71), ("la part d'huile.", 14.98, 15.78),
 ("Eau de Cologne :", 16.28, 16.91), ("2 à 5 %.", 17.15, 18.37), ("Environ 2 heures sur la peau.", 18.75, 20.05),
 ("Eau de toilette : 5 à 15 %.", 20.52, 22.67), ("3 à 4 heures.", 23.06, 24.05),
 ("Eau de parfum :", 24.48, 25.05), ("15 à 20 %.", 25.44, 26.61), ("6 à 8 heures.", 26.91, 28.10),
 ("Extrait de parfum :", 28.50, 29.33), ("20 à 40 %.", 29.65, 30.92), ("Du matin...", 31.25, 31.87), ("jusqu'au soir.", 32.11, 32.91),
 ("Pourquoi ?", 33.37, 33.74), ("Quand tu vaporises, l'alcool s'évapore en quelques minutes.", 34.21, 36.95),
 ("L'huile, elle, s'accroche à ta peau.", 37.28, 39.06), ("C'est elle que tu sens toute la journée.", 39.36, 40.83),
 ("Le piège :", 41.25, 41.84), ("plus concentré, ça ne veut pas dire plus fort.", 42.18, 44.41),
 ("C'est l'alcool qui propulse l'odeur autour de toi.", 44.63, 46.86), ("Un extrait reste souvent plus près de la peau...", 47.21, 49.19),
 ("mais il tient beaucoup plus longtemps.", 49.55, 50.91),
 ("Petit conseil :", 51.35, 52.02), ("le cou, les poignets...", 52.35, 53.70), ("et ne frotte jamais tes poignets.", 54.09, 55.90),
 ("Chez AMD Parfum, Rosa Vento, Fragamour, Cœur Blanc et Ultimate Seduction sont des extraits de parfum.", 56.29, 62.25),
 ("Et il existe encore plus concentré :", 62.63, 64.23), ("0 % d'alcool.", 64.47, 65.74), ("Ça, c'est pour le prochain épisode.", 66.13, 67.84),
]
EXTRA = {5, 10, 12, 15, 17, 20, 24, 28, 33, 36, 37}
cur = 0.2
for i, (s, a, b) in enumerate(SRC, 1):
    if i in EXTRA: cur += 0.4
    d = (b - a) / SPEED
    E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED
TOTAL = round(E.PHR[-1][2] + 0.9, 2)
SECS = [('hook', 1), ('deux', 5), ('chiffre', 10), ('conc', 12), ('pourquoi', 24), ('piege', 28), ('conseil', 33), ('amd', 36), ('outro', 37)]
STARTS = [0.0] + [T(i) - 0.35 for _, i in SECS[1:]]
CHAP = 'ÉPISODE 1 · LES CONCENTRATIONS'

def two(a, b, sa=SANS_M, fa=30, sb=SERIF_I, fb=40, ca=GOLD, cb=IVORY):
    A, B = txt(a, sa, fa, ca, 6), txt(b, sb, fb, cb)
    im = Image.new('RGBA', (max(A.width, B.width), A.height + B.height), (0, 0, 0, 0))
    im.alpha_composite(A, ((im.width - A.width) // 2, 0)); im.alpha_composite(B, ((im.width - B.width) // 2, A.height))
    return im

# ---------------- scènes ----------------
def s_hook(img, gt):
    put(img, txt('TON EAU DE TOILETTE', SANS_M, 46, IVORY, 8), 540, 330, 1.0, 1.0 + 0.04 * (1 - ease(gt / 0.5)))
    t2 = T(2)
    if gt < t2 + 0.05:
        put(img, glow(220, GOLD, 0.35), 540, 570)
        put(img, txt('?', SERIF_I, 340, GOLD), 540, 560, 1.0, 1.0 + 0.03 * math.sin(gt * 5))
    else:
        v = int(round(95 * ease((gt - t2) / 1.3)))
        put(img, glow(260, GOLD, 0.25 + 0.2 * ease((gt - t2) / 1.3)), 540, 570)
        put(img, txt('%d %%' % v, SERIF, 230, GOLD), 540, 560, 1.0, 1.0 + 0.06 * (1 - ease((gt - t2) / 0.4)))
        reveal(img, txt("D'ALCOOL", SANS_L, 40, IVORY, 14), 540, 760, gt, t2 + 1.0)
    reveal(img, txt('Et c\'est normal.', SERIF_I, 64, IVORY), 540, 870, gt, T(3))
    bottle(img, 540, 1110, oil=0.085, alc=0.86, s=0.62, t=gt)

def drop(img, gt, t0, x, y1):
    u = (gt - t0) / 0.55
    if u < 0: return
    if u < 1:
        y = lerp(260, y1, u * u)
        put(img, glow(26, GOLD, 1.0), x, y); ImageDraw.Draw(img).ellipse([x - 10, y - 14, x + 10, y + 12], fill=(235, 190, 110))
    else:
        k = (u - 1) * 0.55
        d = ImageDraw.Draw(img)
        for j in range(3):
            r = 20 + (k - j * 0.15) * 260
            if 0 < r < 220: d.ellipse([x - r, y1 - r * 0.18, x + r, y1 + r * 0.18], outline=GOLD + (int(200 * (1 - r / 220)),), width=3)

def rise(img, gt, t0, x0, x1, y, col=IVORY, n=22, life=2.2, sp=420, seed=4):
    if gt < t0: return
    rng = random.Random(seed)
    for i in range(n):
        st = t0 + rng.random() * 1.2; u = (gt - st) / life
        if not 0 <= u < 1: continue
        x = lerp(x0, x1, rng.random()) + math.sin(gt * 2 + i) * 18
        put(img, glow(int(10 + rng.random() * 12), col, 0.9), x, y - u * sp * (0.6 + rng.random() * 0.8), (1 - u) * 0.9)

def s_deux(img, gt):
    reveal(img, txt('DANS UN PARFUM', SANS_M, 40, IVORY, 8), 540, 320, gt, T(5) - 0.1)
    reveal(img, txt('deux choses.', SERIF_I, 96, GOLD), 540, 430, gt, T(5) + 0.9)
    bottle(img, 540, 1060, oil=0.2, alc=0.84, s=0.78, t=gt)
    drop(img, gt, T(6) - 0.35, 540, 1250)
    label_line(img, 450, 1262, 230, 1180, two('HUILE', "= l'odeur"), (gt - T(6) - 0.1) / 0.6, 'left')
    label_line(img, 630, 1020, 700, 860, two('ALCOOL', '= le transport', ca=IVORY, cb=IVORY), (gt - T(8)) / 0.6, 'right', IVORY)
    rise(img, gt, T(9) + 0.9, 420, 660, 760)

def s_chiffre(img, gt):
    t0 = T(10)
    reveal(img, txt('TOUT SE JOUE SUR', SANS_M, 40, IVORY, 8), 540, 330, gt, t0 - 0.1)
    reveal(img, txt('un seul chiffre', SERIF_I, 70, IVORY), 540, 420, gt, t0 + 0.8)
    k = back((gt - t0 - 0.2) / 0.7)
    put(img, glow(330, GOLD, 0.3 * clamp(k)), 540, 870)
    if gt > t0 + 0.2:
        spr = txt('%', SERIF_I, 560, GOLD).rotate(math.sin(gt * 1.2) * 4, resample=Image.BICUBIC, expand=True)
        put(img, spr, 540, 860, clamp(k), 0.6 + 0.4 * k)
    reveal(img, txt("la part d'huile.", SERIF_I, 88, IVORY), 540, 1260, gt, T(11))

STEPS = [(12, 'Eau de Cologne', '2 – 5 %', 0.05, 2 / 14, '≈ 2 H', '', (238, 214, 150)),
         (15, 'Eau de toilette', '5 – 15 %', 0.15, 3.5 / 14, '3 – 4 H', '', (226, 182, 98)),
         (17, 'Eau de parfum', '15 – 20 %', 0.20, 7 / 14, '6 – 8 H', '', (206, 146, 62)),
         (20, 'Extrait de parfum', '20 – 40 %', 0.40, 1.0, 'SOIR', 'DU MATIN AU', (168, 98, 36))]

def s_conc(img, gt):
    k = 0
    for j, st in enumerate(STEPS):
        if gt >= T(st[0]) - 0.1: k = j
    p, name, rng_, oil, frac, lab, sub, col = STEPS[k]
    t0 = T(p) - 0.1
    prev = STEPS[k - 1] if k else (0, '', '', 0.0, 0.0, '', '', col)
    u = ease((gt - t0 - 0.3) / 0.9)
    put(img, txt('%02d / 04' % (k + 1), SANS_L, 30, GOLD, 8), 540, 300, 1.0)
    reveal(img, txt(name, SERIF_I, 96, IVORY), 540, 410, gt, t0, 0.45)
    # concentration en grand (arrive avec la 2e phrase de l'étape)
    tr = t0 + (0.9 if k in (0, 2, 3) else 0.6)
    reveal(img, txt(rng_, SERIF, 150, GOLD), 540, 585, gt, tr, 0.45, 60)
    put(img, txt("D'HUILE", SANS_L, 28, IVORY, 10), 540, 700, ease((gt - tr - 0.3) / 0.4) * 0.8)
    o = lerp(prev[3], oil, u)
    bottle(img, 300, 1065, oil=o * 0.86 + 0.012, alc=0.86, s=0.62, t=gt, oil_col=tuple(int(lerp(a, b, u)) for a, b in zip(prev[7], col)))
    dial(img, 790, 1040, lerp(prev[4], frac, ease((gt - t0 - 1.0) / 1.2)), lab if gt > t0 + 1.0 else (prev[5] or ''), sub if gt > t0 + 1.0 else prev[6], R=165)
    put(img, txt('TENUE SUR LA PEAU', SANS_L, 22, IVORY, 6), 790, 1255, 0.7)
    # mini jauge des 4 étapes
    d = ImageDraw.Draw(img)
    for j in range(4):
        x = 390 + j * 100
        d.rounded_rectangle([x - 34, 1325, x + 34, 1331], 3, fill=GOLD if j <= k else (90, 80, 72))

def skin(img):
    d = ImageDraw.Draw(img)
    pts = [(x, 1180 - 70 * math.sin(x / W * math.pi)) for x in range(-20, W + 40, 20)]
    d.polygon(pts + [(W + 40, 1400), (-20, 1400)], fill=(52, 38, 33))
    d.line(pts, fill=IVORY, width=3)
    put(img, txt('TA PEAU', SANS_L, 24, IVORY, 8), 540, 1200, 0.6)

def s_pourquoi(img, gt):
    reveal(img, txt('Pourquoi ?', SERIF_I, 120, GOLD), 540, 400, gt, T(24) - 0.1)
    skin(img)
    xs = [330, 410, 480, 560, 640, 720]
    t1, t2 = T(25), T(26)
    for i, x in enumerate(xs):
        y = 1180 - 70 * math.sin(x / W * math.pi) - 10
        if gt > t1 + 0.1 * i:
            put(img, glow(16, IVORY, 0.9), x, y, clamp(1 - (gt - t1 - 1.6) / 1.2))
        if gt > t2:
            pul = 0.75 + 0.25 * math.sin(gt * 3 + i)
            put(img, glow(int(30 + 10 * ease((gt - T(27)) / 1)), GOLD, 1.0), x, y, ease((gt - t2 - 0.08 * i) / 0.4) * pul)
    rise(img, gt, t1 + 0.6, 320, 740, 1080, IVORY, 30, 2.4, 520, 9)
    reveal(img, two('ALCOOL', 's\'évapore en quelques minutes', ca=IVORY, fb=44), 540, 720, gt, t1 + 0.8, out=t2 - 0.1)
    reveal(img, two('HUILE', 'elle reste.', fb=56), 540, 700, gt, t2 + 0.1)
    reveal(img, txt('TOUTE LA JOURNÉE', SANS_M, 34, GOLD, 10), 540, 860, gt, T(27) + 0.6)

def halo(img, gt, x, y, wide):
    if wide:
        put(img, glow(300, GOLD, 0.12), x, y)
        d = ImageDraw.Draw(img)
        for j in range(4):
            r = ((gt * 0.6 + j / 4) % 1) * 300 + 40
            d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD + (int(170 * (1 - r / 340)),), width=3)
    else:
        put(img, glow(120, GOLD, 0.9 + 0.1 * math.sin(gt * 3)), x, y)
        d = ImageDraw.Draw(img)
        for j in range(2):
            r = ((gt * 0.45 + j / 2) % 1) * 90 + 50
            d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 230, 180, int(200 * (1 - r / 140))), width=3)

def s_piege(img, gt):
    reveal(img, txt('LE PIÈGE', SANS_M, 44, GOLD, 12), 540, 320, gt, T(28) - 0.1)
    o = T(30) - 0.1
    reveal(img, txt('plus concentré', SERIF_I, 92, IVORY), 540, 560, gt, T(29), out=o)
    k = back((gt - T(29) - 1.0) / 0.5)
    if gt > T(29) + 1.0: put(img, txt('≠', SERIF, 170, GOLD), 540, 700, clamp(k) * (1 - ease((gt - o) / 0.35)), 0.7 + 0.3 * k)
    reveal(img, txt('plus fort', SERIF_I, 92, IVORY), 540, 850, gt, T(29) + 1.3, out=o)
    if gt > T(30):
        a = ease((gt - T(30)) / 0.6)
        tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        halo(tmp, gt, 290, 800, True); halo(tmp, gt, 790, 800, False)
        put(img, tmp, 540, 960, a)
        put(img, txt('EAU DE TOILETTE', SANS_M, 26, IVORY, 6), 290, 1130, a)
        put(img, txt("ça part loin", SERIF_I, 40, IVORY), 290, 1180, a * 0.8)
        put(img, txt('EXTRAIT', SANS_M, 26, GOLD, 6), 790, 1130, ease((gt - T(31)) / 0.5))
        put(img, txt("ça reste près", SERIF_I, 40, IVORY), 790, 1180, ease((gt - T(31)) / 0.5) * 0.8)
    if gt > T(32) - 0.1:
        u = ease((gt - T(32) + 0.1) / 1.2); d = ImageDraw.Draw(img)
        put(img, txt('TENUE', SANS_L, 24, IVORY, 8), 540, 1255, u)
        for j, (ln, c) in enumerate(((0.32, IVORY), (1.0, GOLD))):
            y = 1300 + j * 46
            d.rounded_rectangle([150, y, 930, y + 14], 7, fill=(60, 52, 48))
            d.rounded_rectangle([150, y, 150 + 780 * ln * u, y + 14], 7, fill=c)

def s_conseil(img, gt):
    reveal(img, txt('PETIT CONSEIL', SANS_M, 44, GOLD, 12), 540, 320, gt, T(33) - 0.1)
    d = ImageDraw.Draw(img); c = IVORY + (150,)
    d.ellipse([460, 520, 620, 700], outline=c, width=3)
    d.line([505, 690, 505, 780], fill=c, width=3); d.line([575, 690, 575, 780], fill=c, width=3)
    d.arc([300, 760, 505, 980], 180, 270, fill=c, width=3); d.arc([575, 760, 780, 980], 270, 360, fill=c, width=3)
    d.line([300, 870, 330, 1230], fill=c, width=3); d.line([780, 870, 750, 1230], fill=c, width=3)
    d.line([360, 940, 380, 1230], fill=c, width=3); d.line([720, 940, 700, 1230], fill=c, width=3)
    d.line([360, 940, 720, 940], fill=IVORY + (60,), width=2)
    for (x, y, t0, lab, side) in ((540, 790, T(34) + 0.1, 'COU', 1), (355, 1215, T(34) + 0.75, 'POIGNETS', 0), (725, 1215, T(34) + 0.75, '', 0)):
        if gt > t0:
            k = ease((gt - t0) / 0.4); pul = 0.8 + 0.2 * math.sin(gt * 4)
            put(img, glow(46, GOLD, 1.0), x, y, k * pul)
            r = ((gt - t0) * 0.8 % 1) * 70 + 20
            d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD + (int(220 * (1 - r / 90)),), width=3)
            if lab == 'COU': put(img, txt('COU', SANS_M, 30, GOLD, 8), 680, 790, k)
            if lab == 'POIGNETS': put(img, txt('POIGNETS', SANS_M, 30, GOLD, 8), 540, 1215, k)
    t3 = T(35) + 0.7
    if gt > t3:
        u = ease((gt - t3) / 0.5)
        for (ax, ay, bx, by) in ((450, 1080, 630, 1340), (630, 1080, 450, 1340)):
            d.line([ax, ay, lerp(ax, bx, u), lerp(ay, by, u)], fill=(235, 110, 100), width=9)
        reveal(img, txt('NE FROTTE PAS', SANS_M, 36, IVORY, 10), 540, 430, gt, t3)

AMDB = [('ROSA', 'VENTO', (245, 150, 170), 'Rosa'), ('FRAGA-', 'MOUR', (238, 112, 140), 'Fragamour,'),
        ('CŒUR', 'BLANC', (246, 240, 232), 'Cœur'), ('ULTIMATE', 'SEDUCTION', (95, 45, 75), 'Ultimate')]
def s_amd(img, gt):
    reveal(img, txt('CHEZ AMD PARFUM', SANS_M, 44, GOLD, 12), 540, 320, gt, T(36) - 0.1)
    ws = words_of(36)
    for j, (a, b, col, key) in enumerate(AMDB):
        t0 = [w for w in ws if w[0] == key][0][1] - 0.1
        x = 165 + j * 250; k = ease((gt - t0) / 0.5)
        if k <= 0: continue
        tmp = Image.new('RGBA', (300, 520), (0, 0, 0, 0))
        bottle(tmp, 150, 210, oil=0.84, alc=0.86, s=0.5, oil_col=col, t=gt + j)
        put(img, tmp, x, 900 + (1 - k) * 60, k)
        put(img, txt(a, SANS_M, 26, IVORY, 4), x, 1190, k); put(img, txt(b, SANS_M, 26, IVORY, 4), x, 1228, k)
    t1 = TE(36) - 1.3
    reveal(img, txt('4 extraits de parfum', SERIF_I, 78, IVORY), 540, 470, gt, t1)
    if gt > t1:
        u = (gt - t1) / 1.2
        if u < 1:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            x = -300 + u * 1700
            dl.polygon([(x, 600), (x + 120, 600), (x - 180, 1260), (x - 300, 1260)], fill=(255, 245, 225, 60))
            img.alpha_composite(lay)

def s_outro(img, gt):
    reveal(img, txt('ENCORE PLUS CONCENTRÉ ?', SANS_M, 40, IVORY, 8), 540, 330, gt, T(37) - 0.1)
    t0 = T(38) - 0.05
    if gt > t0:
        k = back((gt - t0) / 0.6)
        put(img, glow(320, GOLD, 0.35 * clamp(k)), 540, 820)
        put(img, txt('0 %', SERIF, 320, GOLD), 540, 800, clamp(k), 0.7 + 0.3 * k)
        reveal(img, txt("D'ALCOOL", SANS_L, 42, IVORY, 16), 540, 1020, gt, t0 + 0.4)
    reveal(img, txt('ÉPISODE 2 · BIENTÔT', SANS_M, 30, GOLD, 10), 540, 1230, gt, T(39) + 0.3)

SC = {'hook': s_hook, 'deux': s_deux, 'chiffre': s_chiffre, 'conc': s_conc, 'pourquoi': s_pourquoi, 'piege': s_piege,
      'conseil': s_conseil, 'amd': s_amd, 'outro': s_outro}

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.035 * clamp((gt - s0) / max(1, s1 - s0))
    if z > 1.001:
        w2, h2 = int(W * z), int(H * z)
        L = L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
    return L

def frame(gt):
    img = E.BG.copy()
    dust(img, gt)
    idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    cur = scene_layer(idx, gt)
    ft = 0.4
    if idx > 0 and gt - STARTS[idx] < ft:
        k = ease((gt - STARTS[idx]) / ft)
        prev = scene_layer(idx - 1, gt)
        a = prev.getchannel('A').point(lambda v: int(v * (1 - k))); prev.putalpha(a)
        img.alpha_composite(prev)
        a = cur.getchannel('A').point(lambda v: int(v * k)); cur.putalpha(a)
    img.alpha_composite(cur)
    img.alpha_composite(E.GRAIN[int(gt * FPS) % 3])
    captions(img, gt)
    overlay(img, gt, TOTAL, CHAP)
    return img.convert('RGB')

def init():
    import render as R
    E.BG = make_bg(); make_grain()
    lg = R.logo_pill(); E.LOGO = lg.resize((int(lg.width * 0.8), int(lg.height * 0.8)), Image.LANCZOS)

def render_chunk(args):
    i, f0, f1 = args
    init()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'part{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()
    return i

def audio(name):
    SR = 44100
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'voix.mp3', '-af', f'atempo={SPEED}', '-ar', str(SR), '-ac', '1', 'voix_fast.wav'], check=True)
    w = wave.open('voix_fast.wav'); src = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
    voice = np.zeros(int((TOTAL + 1) * SR))
    for (s, a, b), (_, t0, t1) in zip(SRC, E.PHR):
        seg = src[int((a / SPEED) * SR):int((b / SPEED) * SR) + int(0.06 * SR)].copy()
        n = len(seg); f = int(0.015 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        p = int(t0 * SR); voice[p:p + n] += seg
    fx = np.zeros_like(voice)
    for st in STARTS[1:]: SX.place(fx, SX.whoosh() * 0.35, st)
    for j in range(12): SX.place(fx, SX.pop(900 + j * 60) * 0.18, T(2) + j * 0.1)
    for p_ in (12, 15, 17, 20): SX.place(fx, SX.ding() * 0.22, T(p_))
    SX.place(fx, SX.pop(700) * 0.4, T(6) - 0.35 + 0.55)
    SX.place(fx, SX.hit() * 0.35, T(38) - 0.05)
    SX.place(fx, SX.ding(1568) * 0.2, T(29) + 1.0)
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=5); mus[:len(m0)] = m0
    mus = AM.duck(mus, voice, 0.5)
    mix = voice + fx * 0.5 + mus * 0.2
    mix = mix[:int(TOTAL * SR)]
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    o = wave.open(f'{name}_mix.wav', 'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR)
    o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

if __name__ == '__main__':
    print('durée', TOTAL)
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        init()
        for t in sys.argv[2:]: frame(float(t)).save(f'pv_{float(t):05.2f}.png')
        sys.exit()
    name = 'ep1_concentrations'
    audio(name)
    nf = int(TOTAL * FPS); k = 2
    parts = [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)]
    with Pool(k) as pool: pool.map(render_chunk, parts)
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    print('OK', name, TOTAL)
