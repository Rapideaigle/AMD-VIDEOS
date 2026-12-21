# Épisode 2 de la série « explication » AMD Parfum : 0 % D'ALCOOL, LES HUILES PARFUMÉES (les Muscs AMD).
# Changements demandés après l'épisode 1 (stats du 21 déc.) : voix plus dynamique (tags [excited], x1.10),
# promesse dès l'accroche (« reste jusqu'à la fin »), produits montrés vers 15-20 s, ~55 s, une image toutes les 3-4 s.
# Moteur : tools/v23/explain.py (helpers) ; scènes toutes nouvelles. Lancer depuis tools/v24/wd : python3 ../ep2.py [preview t...]
import sys, os, math, random, wave, subprocess
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
from explain import *

SPEED = 1.10
SRC = [  # (texte du sous-titre, début, fin) dans voix.mp3
 ("Un parfum... avec 0 % d'alcool ?!", 0.0, 2.25), ("Reste jusqu'à la fin : je te montre le combo qui tient toute la journée.", 2.59, 5.84),
 ("Dans l'épisode 1, on a vu que l'alcool s'envole en quelques minutes.", 6.24, 9.26), ("Alors... et si on l'enlevait ?", 9.61, 11.33),
 ("Voilà l'huile parfumée !", 11.64, 12.80), ("Du parfum concentré, dans une huile légère.", 13.11, 15.31), ("Pas une goutte d'alcool.", 15.62, 16.68),
 ("Et c'est exactement ce que sont nos Muscs !", 17.00, 18.88), ("Musc Blanc, Musc Sucré, Musc Fruité, Musc Floral.", 19.18, 22.74),
 ("En roll-on de 3 ml, à 10 €.", 23.00, 25.08),
 ("Sans alcool, rien ne s'évapore d'un coup.", 25.42, 27.43), ("C'est la chaleur de ta peau qui libère l'odeur, petit à petit.", 27.73, 30.53),
 ("Résultat : ça tient souvent bien plus longtemps.", 30.87, 33.19),
 ("Mais ça reste près de toi.", 33.50, 34.53), ("On te sent quand on s'approche.", 34.83, 36.11),
 ("Et si ta peau est sèche, l'alcool peut tirailler.", 36.44, 38.60), ("L'huile, elle, est plus douce.", 38.93, 40.49),
 ("Maintenant, le combo promis !", 40.79, 42.34), ("Un :", 42.74, 42.93), ("une touche de musc sur les poignets et le cou.", 43.24, 45.21),
 ("Sans frotter.", 45.50, 46.03), ("Deux :", 46.33, 46.61), ("tu laisses pénétrer une minute.", 46.96, 48.43),
 ("Trois :", 48.72, 49.04), ("ton parfum habituel par-dessus.", 49.38, 50.82),
 ("L'huile tient, le spray diffuse. Le meilleur des deux !", 51.13, 54.02),
 ("Au Moyen-Orient, on fait comme ça depuis des siècles.", 54.36, 56.73),
 ("Prochain épisode : pourquoi ton parfum change d'odeur au bout d'une heure.", 57.06, 60.48),
]
SECS = [('hook', 1), ('rappel', 3), ('huile', 5), ('muscs', 8), ('chaleur', 11), ('sillage', 14), ('peau', 16),
        ('combo', 18), ('step2', 22), ('step3', 24), ('duo', 26), ('orient', 27), ('outro', 28)]
EXTRA = {i for _, i in SECS[1:]}
cur = 0.15
for i, (s, a, b) in enumerate(SRC, 1):
    if i in EXTRA: cur += 0.2
    d = (b - a) / SPEED
    E.PHR.append((s, cur, cur + d))
    if i < len(SRC): cur += d + (SRC[i][1] - b) / SPEED
TOTAL = round(E.PHR[-1][2] + 0.8, 2)
STARTS = [0.0] + [T(i) - 0.3 for _, i in SECS[1:]]
CHAP = "ÉPISODE 2 · 0 % D'ALCOOL"
ROSE, AMBER = (240, 170, 175), (226, 150, 70)

def two(a, b, sa=SANS_M, fa=30, sb=SERIF_I, fb=44, ca=GOLD, cb=IVORY):
    A, B = txt(a, sa, fa, ca, 6), txt(b, sb, fb, cb)
    im = Image.new('RGBA', (max(A.width, B.width), A.height + B.height), (0, 0, 0, 0))
    im.alpha_composite(A, ((im.width - A.width) // 2, 0)); im.alpha_composite(B, ((im.width - B.width) // 2, A.height))
    return im

def punch(gt, t0, amp=0.12, dur=0.35):
    # petit « coup de zoom » sur un mot fort
    u = (gt - t0) / dur
    return 1.0 + amp * (1 - ease(u)) if u >= 0 else 1.0

def ring(img, cx, cy, gt, t0, rmax=420, col=GOLD, life=0.9, w=4):
    u = (gt - t0) / life
    if not 0 <= u < 1: return
    r = 40 + ease(u) * rmax; d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (int(230 * (1 - u)),), width=w)

def teardrop(img, cx, cy, r, col=(226, 176, 90), a=1.0):
    S = 2; n = int(r * 3.2)
    L = Image.new('RGBA', (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = n * S / 2; R_ = r * S; by = c + R_ * 0.45
    d.polygon([(c, by - R_ * 2.3), (c - R_ * 0.93, by - R_ * 0.35), (c + R_ * 0.93, by - R_ * 0.35)], fill=col + (255,))
    d.ellipse([c - R_, by - R_, c + R_, by + R_], fill=col + (255,))
    d.ellipse([c - R_ * 0.55, by - R_ * 0.75, c - R_ * 0.2, by - R_ * 0.2], fill=(255, 245, 220, 150))
    L = L.resize((n, n), Image.LANCZOS)
    put(img, glow(int(r * 1.6), GOLD, 0.45), cx, cy + r * 0.2, a)
    put(img, L, cx, cy, a)

def rollon(img, cx, cy, col, s=1.0, a=1.0, rot=0):
    S = 2; w, h = int(130 * s), int(360 * s)
    L = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    bx0, bx1, by0, by1 = 14 * S * s, (w - 14 * s) * S, 120 * S * s, (h - 4 * s) * S
    d.rounded_rectangle([bx0, by0, bx1, by1], int(26 * S * s), fill=col + (215,), outline=IVORY + (170,), width=max(2, int(3 * S * s)))
    d.rounded_rectangle([bx0 + 14 * S * s, by0 + 20 * S * s, bx0 + 26 * S * s, by1 - 24 * S * s], int(6 * S * s), fill=(255, 255, 255, 70))
    d.rectangle([bx0 + 6 * S * s, by0 + 70 * S * s, bx1 - 6 * S * s, by0 + 150 * S * s], fill=(246, 238, 224, 230))
    for i in range(int(32 * S * s), int(118 * S * s)):  # capot doré
        k = 0.75 + 0.35 * math.sin((i / (118 * S * s)) * 3.14)
        d.line([bx0 + 6 * S * s, i, bx1 - 6 * S * s, i], fill=tuple(min(255, int(c * k)) for c in GOLD) + (255,))
    d.ellipse([w * S / 2 - 26 * S * s, 6 * S * s, w * S / 2 + 26 * S * s, 58 * S * s], fill=(235, 235, 240, 255), outline=GOLD_D + (255,), width=S)
    L = L.resize((w, h), Image.LANCZOS)
    if rot: L = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    put(img, glow(int(90 * s), col, 0.35), cx, cy + 60 * s, a)
    put(img, L, cx, cy, a)

def particles_up(img, gt, t0, x0, x1, y, col, n=24, life=2.0, sp=520, seed=3, size=12, spread_t=1.2, alpha=0.9):
    if gt < t0: return
    rng = random.Random(seed)
    for i in range(n):
        st = t0 + rng.random() * spread_t; u = (gt - st) / life
        if not 0 <= u < 1: continue
        x = lerp(x0, x1, rng.random()) + math.sin(gt * 2.4 + i) * 22
        put(img, glow(int(size * (0.6 + rng.random())), col, 0.95), x, y - u * sp * (0.6 + rng.random() * 0.8), (1 - u) * alpha)

def slots(img, gt, y, filled, t_in, sc=1.0):
    d = ImageDraw.Draw(img)
    for j in range(3):
        x = 540 + (j - 1) * 170 * sc; k = ease((gt - t_in - j * 0.12) / 0.4)
        if k <= 0: continue
        r = 56 * sc
        on = j < filled
        if on: put(img, glow(int(r * 1.5), GOLD, 0.5), x, y, k)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(GOLD if on else IVORY) + (int(255 * k) if on else int(120 * k),), width=4)
        put(img, txt(str(j + 1), SERIF, int(64 * sc), GOLD if on else IVORY), x, y - 4, k * (1 if on else 0.55))

# ---------------- scènes ----------------
def s_hook(img, gt):
    t2 = T(2)
    up = ease((gt - t2) / 0.6)
    y = lerp(640, 470, up); sc = lerp(1.0, 0.62, up)
    k = back(gt / 0.4)
    reveal(img, txt('UN PARFUM AVEC', SANS_M, 44, IVORY, 10), 540, lerp(330, 300, up), gt, 0.0, 0.3)
    put(img, glow(int(300 * sc), GOLD, 0.35), 540, y)
    put(img, txt('0 %', SERIF, 300, GOLD), 540, y, clamp(k * 3), sc * (1.5 - 0.5 * clamp(k)))
    ring(img, 540, y, gt, 0.25, 520); ring(img, 540, y, gt, 0.45, 380, IVORY, 0.8, 3)
    put(img, txt("D'ALCOOL", SANS_L, 42, IVORY, 18), 540, y + 190 * sc, ease((gt - 0.5) / 0.4) * (1 - up))
    if gt > t2:
        reveal(img, txt("RESTE JUSQU'À LA FIN", SANS_M, 40, GOLD, 10), 540, 720, gt, t2 + 0.1)
        reveal(img, txt('le combo qui tient', SERIF_I, 80, IVORY), 540, 830, gt, t2 + 0.9)
        reveal(img, txt('toute la journée.', SERIF_I, 80, IVORY), 540, 930, gt, t2 + 1.6)
        slots(img, gt, 1180, 0, t2 + 1.2)
        put(img, txt('?', SERIF_I, 120, GOLD), 540 + math.sin(gt * 6) * 4, 1180, 0)

def s_rappel(img, gt):
    t3, t4 = T(3), T(4)
    reveal(img, txt('RAPPEL · ÉPISODE 1', SANS_L, 30, GOLD, 10), 540, 300, gt, t3 - 0.2)
    drain = ease((gt - t4 - 0.5) / 1.1)
    bottle(img, 540, 1000, oil=0.2, alc=lerp(0.86, 0.2, drain), s=0.8, t=gt)
    particles_up(img, gt, t3 + 0.6, 400, 680, 760, IVORY, 30, 1.8, 600, 5, 10, 2.0, 0.8)
    if gt < t4 - 0.1:
        reveal(img, two('ALCOOL', "s'envole en quelques minutes", ca=IVORY), 540, 450, gt, t3 + 1.0)
    else:
        put(img, txt('et si on', SERIF_I, 70, IVORY), 540, 400, ease((gt - t4) / 0.4))
        sp = txt("l'enlevait ?", SERIF_I, 110, GOLD)
        put(img, sp, 540, 510, ease((gt - t4 - 0.4) / 0.4), punch(gt, t4 + 0.4, 0.15))
        al = txt('ALCOOL', SANS_M, 40, IVORY, 12)
        put(img, al, 540, 1390 - 60, ease((gt - t4) / 0.3))
        u = ease((gt - t4 - 0.5) / 0.5)
        if u > 0:
            d = ImageDraw.Draw(img); x0 = 540 - al.width / 2 - 10
            d.line([x0, 1330, x0 + (al.width + 20) * u, 1330], fill=GOLD, width=5)

def s_huile(img, gt):
    t5, t6, t7 = T(5), T(6), T(7)
    reveal(img, txt("L'HUILE PARFUMÉE", SANS_M, 44, GOLD, 12), 540, 310, gt, t5 - 0.2)
    u = (gt - t5 + 0.1) / 0.5
    yd = lerp(120, 640, clamp(u) ** 2) if u < 1 else 640 + math.sin(gt * 2.2) * 10
    if u > 0: teardrop(img, 540, yd, 90)
    ring(img, 540, 760, gt, t5 + 0.45, 300); ring(img, 540, 760, gt, t5 + 0.6, 200, IVORY, 0.7, 3)
    ws = words_of(6)
    ta = ws[0][1]; tb = [w for w in ws if w[0] == 'dans'][0][1]
    k1, k2 = ease((gt - ta) / 0.4), ease((gt - tb) / 0.4)
    put(img, glow(60, GOLD, 1.0), 300, 960, k1); put(img, two('PARFUM', 'concentré', fb=38), 300, 1075, k1)
    put(img, txt('+', SERIF, 90, IVORY), 540, 950, k2)
    put(img, glow(60, (250, 240, 215), 0.8), 780, 960, k2); put(img, two('HUILE', 'légère', fb=38, ca=IVORY), 780, 1075, k2)
    if gt > t7 - 0.05:
        k = back((gt - t7 + 0.05) / 0.45)
        st = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
        d.rounded_rectangle([4, 4, 556, 146], 22, outline=GOLD, width=5)
        s1 = txt("0 GOUTTE D'ALCOOL", SANS_B, 46, GOLD, 4); st.alpha_composite(s1, ((560 - s1.width) // 2, (150 - s1.height) // 2))
        st = st.rotate(-6, resample=Image.BICUBIC, expand=True)
        put(img, st, 540, 1260, clamp(k * 2), 1.5 - 0.5 * clamp(k))

MUSCS = [('Blanc,', 'BLANC', (244, 240, 232)), ('Sucré,', 'SUCRÉ', (248, 186, 202)), ('Fruité,', 'FRUITÉ', (255, 160, 108)), ('Floral.', 'FLORAL', (200, 168, 236))]
def s_muscs(img, gt):
    t8, t10 = T(8), T(10)
    reveal(img, txt('NOS MUSCS', SANS_M, 48, GOLD, 14), 540, 300, gt, t8 - 0.2)
    reveal(img, txt('= des huiles parfumées', SERIF_I, 58, IVORY), 540, 385, gt, t8 + 0.6)
    ws = words_of(9)
    for j, (key, lab, col) in enumerate(MUSCS):
        t0 = [w for w in ws if w[0] == key][0][1] - 0.25
        k = ease((gt - t0) / 0.45)
        x = 165 + j * 250
        if k <= 0:
            g = ease((gt - t8 - 0.2 - j * 0.12) / 0.5) * 0.28
            if g > 0: rollon(img, x, 820 + math.sin(gt * 1.6 + j) * 6, (120, 110, 105), 0.95, g)
            continue
        y = 820 + (1 - k) * 240 + math.sin(gt * 1.6 + j) * 6
        rollon(img, x, y, col, 0.95, k)
        put(img, txt('MUSC', SANS_L, 24, IVORY, 6), x, 1060, k); put(img, txt(lab, SANS_M, 30, IVORY, 6), x, 1098, k)
        if gt - t0 < 0.5: put(img, glow(130, col, 0.6 * (1 - (gt - t0) / 0.5)), x, y)
    if gt > t10 - 0.1:
        k = ease((gt - t10 + 0.1) / 0.45)
        put(img, txt('ROLL-ON 3 ML', SANS_M, 32, IVORY, 10), 540, 1215, k)
        put(img, txt('10 €', SERIF, 110, GOLD), 540, 1320, k, punch(gt, [w for w in words_of(10) if w[0] == '10'][0][1], 0.18))

def s_chaleur(img, gt):
    t11, t12, t13 = T(11), T(12), T(13)
    d = ImageDraw.Draw(img)
    if gt < t13 - 0.1:
        reveal(img, txt('SANS ALCOOL', SANS_M, 44, GOLD, 12), 540, 300, gt, t11 - 0.2)
        reveal(img, txt("rien ne s'évapore d'un coup", SERIF_I, 58, IVORY), 540, 385, gt, t11 + 0.5)
        # avant-bras stylisé (vue de profil)
        d.rounded_rectangle([90, 960, 990, 1130], 85, fill=(58, 42, 36), outline=IVORY + (120,), width=3)
        d.line([140, 1000, 940, 1000], fill=(80, 60, 52), width=2)
        put(img, glow(40, GOLD, 1.0), 540, 965, 0.9 + 0.1 * math.sin(gt * 3))
        if gt > t12:
            for j in range(3):  # ondes de chaleur
                pts = []
                for yy in range(940, 560, -12):
                    ph = gt * 4 + yy / 30 + j * 2
                    pts.append((540 + (j - 1) * 70 + math.sin(ph) * 16 * (940 - yy) / 380, yy))
                a = ease((gt - t12 - j * 0.15) / 0.5)
                col = tuple(int(lerp(c1, c2, 0.5)) for c1, c2 in zip(AMBER, (220, 90, 70)))
                d.line(pts, fill=col + (int(170 * a),), width=4)
            particles_up(img, gt, t12 + 0.3, 470, 610, 930, GOLD, 14, 2.6, 430, 8, 14, 2.4, 1.0)
            reveal(img, two('LA CHALEUR DE TA PEAU', "libère l'odeur, petit à petit", fb=42), 540, 1265, gt, t12 + 0.2)
    else:
        reveal(img, txt('LA TENUE', SANS_M, 44, GOLD, 12), 540, 300, gt, t13 - 0.1)
        u = ease((gt - t13 - 0.1) / 2.2)
        for j, (lab, col, rate) in enumerate((('SPRAY', IVORY, 1.0), ('HUILE', GOLD, 0.35))):
            y = 660 + j * 220
            put(img, txt(lab, SANS_M, 34, col, 10), 200, y - 60, 1.0)
            d.rounded_rectangle([110, y, 970, y + 26], 13, fill=(60, 52, 48))
            ln = max(0.0, 1 - u * rate)
            d.rounded_rectangle([110, y, 110 + 860 * ln, y + 26], 13, fill=col)
        reveal(img, txt('souvent bien', SERIF_I, 78, IVORY), 540, 1110, gt, t13 + 0.7)
        reveal(img, txt('plus longtemps.', SERIF_I, 96, GOLD), 540, 1220, gt, t13 + 1.1)

def s_sillage(img, gt):
    t14, t15 = T(14), T(15)
    reveal(img, txt('LE SILLAGE', SANS_M, 44, GOLD, 12), 540, 300, gt, t14 - 0.2)
    reveal(img, txt('intime.', SERIF_I, 90, IVORY), 540, 400, gt, t14 + 0.3)
    cx, cy = 540, 860
    put(img, glow(170, GOLD, 0.6 + 0.1 * math.sin(gt * 2.5)), cx, cy)
    d = ImageDraw.Draw(img)
    for j in range(2):
        r = ((gt * 0.5 + j / 2) % 1) * 110 + 70
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD + (int(180 * (1 - (r - 70) / 110)),), width=3)
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=IVORY)  # toi (vue de dessus)
    put(img, txt('TOI', SANS_M, 24, IVORY, 6), cx, cy + 70, 0.8)
    # quelqu'un s'approche
    u = ease((gt - t15 + 0.3) / 1.3)
    vx = lerp(1000, cx + 150, u); vy = lerp(1250, cy + 90, u)
    near = u > 0.85
    if gt > t15 - 0.6:
        if near: put(img, glow(50, GOLD, 1.0), vx, vy, ease((u - 0.85) / 0.15))
        d.ellipse([vx - 24, vy - 24, vx + 24, vy + 24], fill=GOLD if near else (130, 120, 112))
    reveal(img, txt("on te sent quand on s'approche", SERIF_I, 52, IVORY), 540, 1290, gt, t15 + 0.2)

def s_peau(img, gt):
    t16, t17 = T(16), T(17)
    reveal(img, txt('PEAU SÈCHE ?', SANS_M, 48, GOLD, 12), 540, 310, gt, t16 - 0.2)
    d = ImageDraw.Draw(img)
    for j, (cx, t0, lab, sub) in enumerate(((300, t16 + 0.2, 'ALCOOL', 'peut tirailler'), (780, t17 - 0.1, 'HUILE', 'plus douce'))):
        k = ease((gt - t0) / 0.45)
        if k <= 0: continue
        r = 190; cy = 830
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(66, 48, 41), outline=(IVORY if j == 0 else GOLD) + (int(200 * k),), width=4)
        if j == 0:
            rng = random.Random(4); c = ease((gt - t0 - 0.3) / 1.2)
            for i in range(9):
                x, y = cx + (rng.random() - 0.5) * 240, cy + (rng.random() - 0.5) * 240
                pts = [(x, y)]
                for s in range(4):
                    x += (rng.random() - 0.5) * 70; y += (rng.random() - 0.5) * 70; pts.append((x, y))
                n = max(2, int(len(pts) * c))
                if c > 0: d.line(pts[:n], fill=(150, 120, 108), width=3)
        else:
            sh = ease((gt - t0 - 0.2) / 0.8)
            put(img, glow(150, GOLD, 0.35 * sh), cx, cy)
            sx = lerp(cx - 260, cx + 260, ((gt - t0) * 0.5) % 1)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.polygon([(sx - 30, cy - 200), (sx + 20, cy - 200), (sx - 40, cy + 200), (sx - 90, cy + 200)], fill=(255, 245, 225, int(60 * sh)))
            m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], fill=255)
            lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', (W, H), 0), m)); img.alpha_composite(lay)
        put(img, two(lab, sub, fb=44, ca=IVORY if j == 0 else GOLD), cx, 1120, k)

def neck_wrist(img, gt, t0, alpha=1.0):
    # silhouette minimale (tête, cou, bras) pour l'étape 1
    d = ImageDraw.Draw(img); c = IVORY + (int(130 * alpha),)
    d.ellipse([480, 560, 600, 690], outline=c, width=3)
    d.line([520, 690, 520, 740], fill=c, width=3); d.line([560, 690, 560, 740], fill=c, width=3)
    d.line([520, 740, 380, 790], fill=c, width=3); d.line([560, 740, 700, 790], fill=c, width=3)
    d.line([380, 790, 300, 1080], fill=c, width=3); d.line([700, 790, 780, 1080], fill=c, width=3)
    pts = [(300, 1070, t0 + 0.2, 'POIGNET'), (780, 1070, t0 + 0.75, 'POIGNET'), (540, 735, t0 + 1.3, 'COU')]
    for i, (x, y, ts, lab) in enumerate(pts):
        if gt < ts - 0.4: continue
        u = ease((gt - ts + 0.4) / 0.4)
        rx, ry = lerp(x + 160, x + 40, u), lerp(y - 140, y - 70, u)
        if gt < ts + 0.35: rollon(img, rx, ry, (244, 240, 232), 0.38, 1.0, rot=35)
        if gt > ts:
            put(img, glow(46, GOLD, 1.0), x, y, ease((gt - ts) / 0.3) * (0.8 + 0.2 * math.sin(gt * 4 + i)))
            ring(img, x, y, gt, ts, 90)
            if lab == 'COU': put(img, txt('COU', SANS_M, 28, GOLD, 8), x + 120, y, ease((gt - ts) / 0.3))
            if i == 0: put(img, txt('POIGNETS', SANS_M, 28, GOLD, 8), 540, 1080, ease((gt - ts) / 0.3))

def s_combo(img, gt):
    t18, t19, t21 = T(18), T(19), T(21)
    if gt < t19 - 0.15:
        reveal(img, txt('LE COMBO', SANS_M, 50, GOLD, 16), 540, 520, gt, t18 - 0.2)
        reveal(img, txt('promis.', SERIF_I, 110, IVORY), 540, 650, gt, t18 + 0.4)
        slots(img, gt, 900, 0, t18 + 0.3)
    else:
        put(img, txt('1', SERIF, 150, GOLD), 130, 330, 1.0, punch(gt, t19 - 0.15, 0.25))
        reveal(img, two('UNE TOUCHE DE MUSC', 'poignets + cou', fb=46), 600, 360, gt, t19)
        neck_wrist(img, gt, T(20))
        if gt > t21 - 0.05:
            k = ease((gt - t21 + 0.05) / 0.35)
            put(img, txt('SANS FROTTER', SANS_B, 48, IVORY, 10), 540, 1270, k, punch(gt, t21, 0.2))
            d = ImageDraw.Draw(img)
            for sx in (-1, 1):  # petites flèches « frotter » barrées
                d.line([540 - 70, 1340, 540 + 70, 1340], fill=IVORY + (int(160 * k),), width=4)
            d.line([480, 1365, 600, 1315], fill=(235, 110, 100), width=6)

def s_step2(img, gt):
    t22, t23 = T(22), T(23)
    put(img, txt('2', SERIF, 150, GOLD), 130, 330, 1.0, punch(gt, t22 - 0.3, 0.25))
    reveal(img, two('LAISSE PÉNÉTRER', 'une minute', fb=46), 600, 360, gt, t22 - 0.1)
    u = ease((gt - t23) / 1.4)
    d = ImageDraw.Draw(img); cx, cy, r = 540, 880, 220
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=IVORY + (60,), width=4)
    for k in range(12):
        a = math.radians(-90 + k * 30)
        d.line([cx + math.cos(a) * (r - 20), cy + math.sin(a) * (r - 20), cx + math.cos(a) * (r - 4), cy + math.sin(a) * (r - 4)], fill=IVORY + (120,), width=3)
    if u > 0:
        d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * u, fill=GOLD, width=10)
        a = math.radians(-90 + 360 * u)
        d.line([cx, cy, cx + math.cos(a) * (r - 50), cy + math.sin(a) * (r - 50)], fill=GOLD, width=6)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=GOLD)
    put(img, txt('0:%02d' % int(round(60 * u)) if u < 0.999 else '1:00', SERIF, 84, IVORY), cx, cy + 320)
    if u > 0.99: put(img, glow(240, GOLD, 0.3), cx, cy, ease((gt - t23 - 1.4) / 0.4))

def s_step3(img, gt):
    t24, t25 = T(24), T(25)
    put(img, txt('3', SERIF, 150, GOLD), 130, 330, 1.0, punch(gt, t24 - 0.3, 0.25))
    reveal(img, two('TON PARFUM HABITUEL', 'par-dessus', fb=46), 600, 360, gt, t24 - 0.1)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([140, 1150, 940, 1210], 30, fill=(60, 44, 38))
    put(img, glow(240, GOLD, 0.35), 540, 1170)
    d.rounded_rectangle([170, 1158, 910, 1182], 12, fill=(214, 160, 70))
    put(img, txt('HUILE', SANS_M, 24, GOLD, 8), 540, 1250, 0.9)
    bx = 780; bottle(img, bx, 690, oil=0.18, alc=0.75, s=0.48, t=gt)
    if gt > t25:
        rng = random.Random(6)
        for i in range(60):
            st = t25 + rng.random() * 1.4; u = (gt - st) / 1.3
            if not 0 <= u < 1: continue
            a = math.radians(200 + rng.random() * 40); v = 300 + rng.random() * 380
            x = bx - 130 + math.cos(a) * v * u; y = 640 - math.sin(a) * v * u * 0.3 + u * u * 420
            put(img, glow(int(9 + rng.random() * 10), IVORY, 0.9), x, y, (1 - u) * 0.9)
        put(img, txt('PSCHH', SANS_L, 34, IVORY, 14), 430, 560, ease((gt - t25) / 0.3) * (1 - ease((gt - t25 - 1.2) / 0.4)))

def s_duo(img, gt):
    t26 = T(26); ws = words_of(26)
    tb = [w for w in ws if w[0] == 'spray'][0][1]; tc = [w for w in ws if w[0] == 'meilleur'][0][1]
    d = ImageDraw.Draw(img)
    k1 = ease((gt - t26) / 0.4)
    d.rounded_rectangle([200, 1000, 880, 1080], 40, fill=(214, 160, 70, int(255 * k1)))
    put(img, glow(260, GOLD, 0.4 * k1), 540, 1040)
    put(img, two('HUILE', 'tient', fb=46), 540, 1160, k1)
    k2 = ease((gt - tb) / 0.4)
    rng = random.Random(9)
    for i in range(40):
        ph = (gt * 0.25 + rng.random()) % 1
        x = 540 + (rng.random() - 0.5) * 2 * (120 + ph * 360); y = 960 - ph * 300 - rng.random() * 60
        put(img, glow(int(8 + rng.random() * 12), IVORY, 0.9), x, y, k2 * (1 - ph) * 0.8)
    put(img, two('SPRAY', 'diffuse', fb=46, ca=IVORY), 540, 560, k2)
    if gt > tc - 0.2:
        put(img, txt('le meilleur des deux.', SERIF_I, 76, GOLD), 540, 1320, ease((gt - tc + 0.2) / 0.4), punch(gt, tc, 0.12))

def star8(img, cx, cy, r, rot, col, w=3, a=1.0):
    d = ImageDraw.Draw(img)
    for off in (0, 45):
        pts = [(cx + math.cos(math.radians(rot + off + 45 + 90 * k)) * r, cy + math.sin(math.radians(rot + off + 45 + 90 * k)) * r) for k in range(4)]
        d.line(pts + [pts[0]], fill=col + (int(255 * a),), width=w)

def s_orient(img, gt):
    t27 = T(27)
    k = ease((gt - t27 + 0.2) / 0.8)
    for j, (r, sp, a) in enumerate(((330, 6, 0.9), (240, -9, 0.6), (150, 12, 0.45))):
        star8(img, 540, 800, r * (0.8 + 0.2 * k), gt * sp, GOLD, 3, a * k)
    put(img, glow(160, GOLD, 0.35 * k), 540, 800)
    teardrop(img, 540, 790, 38, a=k)
    reveal(img, txt('MOYEN-ORIENT', SANS_M, 46, GOLD, 14), 540, 330, gt, t27 - 0.1)
    reveal(img, txt('depuis des siècles.', SERIF_I, 84, IVORY), 540, 1260, gt, t27 + 1.0)

def s_outro(img, gt):
    t28 = T(28)
    reveal(img, txt('ÉPISODE 3', SANS_M, 40, GOLD, 14), 540, 320, gt, t28 - 0.1)
    reveal(img, txt('pourquoi ton parfum', SERIF_I, 70, IVORY), 540, 420, gt, t28 + 0.5)
    reveal(img, txt("change d'odeur ?", SERIF_I, 96, GOLD), 540, 520, gt, t28 + 1.0)
    u = ease((gt - t28 - 0.6) / 2.4)
    cols = [GOLD, ROSE, AMBER]
    seg = u * 2; i0 = min(1, int(seg)); f = seg - i0
    col = tuple(int(lerp(a, b, f)) for a, b in zip(cols[i0], cols[i0 + 1]))
    cx, cy, r = 540, 920, 210
    put(img, glow(170, col, 0.7), cx, cy)
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=IVORY + (90,), width=4)
    a = math.radians(-90 + 360 * u)
    d.line([cx, cy, cx + math.cos(a) * (r - 40), cy + math.sin(a) * (r - 40)], fill=IVORY, width=5)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=IVORY)
    put(img, txt('+1 H' if u > 0.98 else '%d MIN' % int(60 * u), SERIF, 70, IVORY), cx, cy + 300)

SC = {'hook': s_hook, 'rappel': s_rappel, 'huile': s_huile, 'muscs': s_muscs, 'chaleur': s_chaleur, 'sillage': s_sillage,
      'peau': s_peau, 'combo': s_combo, 'step2': s_step2, 'step3': s_step3, 'duo': s_duo, 'orient': s_orient, 'outro': s_outro}

def scene_layer(idx, gt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    SC[SECS[idx][0]](L, gt)
    s0 = STARTS[idx]; s1 = STARTS[idx + 1] if idx + 1 < len(STARTS) else TOTAL
    z = 1.0 + 0.05 * clamp((gt - s0) / max(1, s1 - s0))
    w2, h2 = int(W * z), int(H * z)
    return L.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))

def frame(gt):
    img = E.BG.copy(); dust(img, gt)
    idx = max(i for i, s in enumerate(STARTS) if gt >= s)
    cur = scene_layer(idx, gt)
    ft = 0.3
    if idx > 0 and gt - STARTS[idx] < ft:
        k = ease((gt - STARTS[idx]) / ft)
        prev = scene_layer(idx - 1, gt)
        off = int(-140 * k)
        prev.putalpha(prev.getchannel('A').point(lambda v: int(v * (1 - k))))
        img.alpha_composite(prev, (0, 0)) if off == 0 else img.alpha_composite(prev.crop((0, -off, W, H)), (0, 0))
        cur.putalpha(cur.getchannel('A').point(lambda v: int(v * k)))
        img.alpha_composite(cur.crop((0, 0, W, H - int(140 * (1 - k)))), (0, int(140 * (1 - k))))
    else:
        img.alpha_composite(cur)
    img.alpha_composite(E.GRAIN[int(gt * FPS) % 3])
    captions(img, gt)
    overlay(img, gt, TOTAL, CHAP)
    return img.convert('RGB')

def init():
    E.BG = make_bg(); make_grain(); E.LOGO = E.logo_clean()

def render_chunk(args):
    i, f0, f1 = args
    init()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'part{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()
    return i

def audio(name):
    SR = 44100
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'voix.mp3', '-af', f'atempo={SPEED}', '-ar', str(SR), '-ac', '1', 'voix_fast.wav'], check=True)
    w = wave.open('voix_fast.wav'); src = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
    voice = np.zeros(int((TOTAL + 1) * SR))
    for (s, a, b), (_, t0, t1) in zip(SRC, E.PHR):
        seg = src[int((a / SPEED) * SR):int((b / SPEED) * SR) + int(0.06 * SR)].copy()
        n = len(seg); f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        p = int(t0 * SR); voice[p:p + n] += seg
    fx = np.zeros_like(voice)
    SX.place(fx, SX.hit() * 0.7, 0.2)
    for st in STARTS[1:]: SX.place(fx, SX.whoosh() * 0.45, st - 0.05)
    ws = words_of(9)
    for key, _, _ in MUSCS: SX.place(fx, SX.pop(1100) * 0.35, [w for w in ws if w[0] == key][0][1] - 0.2)
    SX.place(fx, SX.hit() * 0.35, T(7) - 0.05)
    SX.place(fx, SX.ding() * 0.25, [w for w in words_of(10) if w[0] == '10'][0][1])
    for i in (19, 22, 24): SX.place(fx, SX.ding(1568) * 0.25, T(i) - 0.2)
    for k in range(6): SX.place(fx, SX.pop(1500) * 0.15, T(23) + k * 0.24)
    SX.place(fx, SX.spray() * 0.5, T(25))
    SX.place(fx, SX.hit() * 0.3, T(21))
    mus = np.zeros_like(voice); m0 = AM.track(TOTAL, seed=8, bpm=92); mus[:len(m0)] = m0
    mus = AM.duck(mus, voice, 0.5)
    mix = voice + fx * 0.5 + mus * 0.24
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
    name = 'ep2_huiles'
    audio(name)
    nf = int(TOTAL * FPS); k = 2
    parts = [(i, nf * i // k, nf * (i + 1) // k) for i in range(k)]
    with Pool(k) as pool: pool.map(render_chunk, parts)
    open('parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(k)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-i', f'{name}_mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{name}.mp4'], check=True)
    print('OK', name, TOTAL)
