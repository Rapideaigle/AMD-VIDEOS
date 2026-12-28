# Scènes de l'épisode 5 « pourquoi ton parfum ne tient pas » (toutes nouvelles) : flacon suspendu dont la corde lâche, nez qui s'allonge,
# chrono à rayons, cadenas à 4 chiffres, cerveau + interrupteur, foule, compteur de pschitts, flacon ailé, mur de suspects,
# ballons d'agrumes / ancres, racines de Pushkar, peau craquelée, poignets + notes cassées, pot de crème, écharpe, sac, miroir + post-it, curseur d'heures, roue des familles.
import sys, math, random
import numpy as np
for v in ('v23', 'v25', 'v26'): sys.path.insert(0, '/home/claude/amd-videos/tools/' + v)
import explain as E
from explain import *
from scenes3 import wt, punch, mix, lay, fade
from scenes4 import ctext, big, spr, citrus, check, drop, AMB, RED, PAPER, DARK
SKIN, SKIN_D = (196, 142, 110), (142, 96, 72)

class C:  # calque dessiné en x2 (bords lisses), coordonnées écran
    def __init__(s, x0=0, y0=0, x1=W, y1=H): s.o = (x0, y0); s.L = Image.new('RGBA', ((x1 - x0) * 2, (y1 - y0) * 2), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.L)
    def p(s, pts): return [((x - s.o[0]) * 2, (y - s.o[1]) * 2) for x, y in pts]
    def ln(s, pts, c, w=6, a=255, cap=False):
        q = s.p(pts); s.d.line(q, fill=c + (a,), width=int(w * 2), joint='curve')
        if cap:
            for x, y in (q[0], q[-1]): s.d.ellipse([x - w, y - w, x + w, y + w], fill=c + (a,))
    def po(s, pts, c, a=255, ol=None, w=5):
        s.d.polygon(s.p(pts), fill=c + (a,))
        if ol: q = s.p(pts); s.d.line(q + q[:2], fill=ol + (255,), width=w * 2, joint='curve')
    def el(s, x, y, rx, ry=None, c=None, a=255, ol=None, w=5): ry = ry or rx; s.d.ellipse(sum(s.p([(x - rx, y - ry), (x + rx, y + ry)]), ()), fill=c and c + (a,), outline=ol and ol + (255,), width=w * 2)
    def rr(s, x0, y0, x1, y1, r, c=None, a=255, ol=None, w=5): s.d.rounded_rectangle(sum(s.p([(x0, y0), (x1, y1)]), ()), r * 2, fill=c and c + (a,), outline=ol and ol + (255,), width=w * 2)
    def arc(s, x, y, r, a0, a1, c, w=6): s.d.arc(sum(s.p([(x - r, y - r), (x + r, y + r)]), ()), a0, a1, fill=c + (255,), width=int(w * 2))
    def t(s, st, p, sz, x, y, c): x, y = s.p([(x, y)])[0]; ctext(s.d, st, p, sz * 2, x, y, c)
    def spr(s): return s.L.resize((s.L.width // 2, s.L.height // 2), Image.BOX)
    def to(s, img, a=1.0, rot=0, piv=None, dx=0, dy=0, sc=1.0):
        L = s.spr()
        if rot: L = L.rotate(rot, resample=Image.BICUBIC, center=piv and (piv[0] - s.o[0], piv[1] - s.o[1]))
        put(img, L, s.o[0] + L.width / 2 + dx, s.o[1] + L.height / 2 + dy, a, sc)
def smooth(pts, n=10, closed=False):   # courbe de Catmull-Rom
    P = np.array(pts, float); N = len(P); out = []
    for i in range(N if closed else N - 1):
        p0, p1, p2, p3 = (P[(i + k) % N] if closed else P[min(max(i + k, 0), N - 1)] for k in (-1, 0, 1, 2))
        for j in range(n): t = j / n; out.append(tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
    return out if closed else out + [tuple(P[-1])]
def flac(s, fill, gt, label=None):   # flacon seul, en image à faire tourner (centre = centre de l'image)
    L = Image.new('RGBA', (int(480 * s), int(780 * s)), (0, 0, 0, 0)); E.bottle(L, L.width / 2, L.height / 2 + 10 * s, oil=fill, alc=0, s=s, oil_col=AMB, t=gt, label=label); return L
def cap_(img, gt, t0, s, y=325, sz=50, c=IVORY, tr=8): put(img, txt(s, SANS_M, sz, c, tr), 540, y, ease((gt - t0) / .22), min(1, 1000 / txt(s, SANS_M, sz, c, tr).width))
def mist(img, gt, t0, x, y, dx, dy, n=46, seed=1, life=1.1):
    rg = random.Random(seed)
    for i in range(n):
        b, a, sp = rg.random() * .25, rg.gauss(0, .24), .5 + rg.random() * .6; u = (gt - t0 - b) / life
        if 0 < u < 1: k = ease(u) * sp; c, s = math.cos(a), math.sin(a); put(img, glow(12 + i % 5 * 5, (255, 236, 200), 1), x + (dx * c - dy * s) * k, y + (dx * s + dy * c) * k + 60 * u * u, .85 * (1 - u))
def bust(c, x, y, s, col, a=255): c.el(x, y - 78 * s, 46 * s, 54 * s, col, a); c.d.pieslice(sum(c.p([(x - 100 * s, y - 8 * s), (x + 100 * s, y + 210 * s)]), ()), 180, 360, fill=col + (a,))
def num(img, gt, t0, n, a, b, y=330):   # en-tête de geste : grand chiffre cerclé + deux lignes
    k = back((gt - t0 + .15) / .4) if gt > t0 - .15 else 0; c = C(110, 230, 350, 470); c.el(230, 350, 104, c=GOLD); c.t(str(n), SANS_B, 130, 230, 252, INK); L = c.spr(); put(img, L, 230, 350, clamp(k), max(.05, k))
    for j, (s, p, z, cc) in enumerate(((a, SANS_M, 48, IVORY), (b, SERIF_I, 104, GOLD))):
        S = txt(s, p, z, cc); q = min(1, 620 / S.width); put(img, S, 375 + S.width * q / 2, 295 + j * 95, ease((gt - t0 - .1 - j * .12) / .25), q)
def wall(img, gt, t0, n, lab=None):   # mur d'identification + pancarte
    c = C(0, 560, W, 1400)
    for i in range(6): y = 620 + i * 140; c.ln([(60, y), (1020, y)], (92, 74, 62), 3); c.t(str(180 - i * 20), SANS_M, 26, 990, y - 40, (150, 124, 100))
    c.to(img, ease((gt - t0 + .2) / .25)); k = back((gt - t0 + .1) / .4) if gt > t0 - .1 else 0
    P = C(200, 270, 880, 400); P.rr(206, 276, 874, 394, 16, (30, 24, 23), ol=GOLD, w=5); P.t(lab or f'COUPABLE N° {n}', SANS_B, 66, 540, 284, (190, 214, 140) if lab else GOLD); put(img, P.spr().rotate(-2 + 3 * math.sin(gt * 2.2), resample=Image.BICUBIC, expand=True), 540, 335 - (1 - k) * 260, clamp(k))
def arm(c, x0, y0, x1, y1, w, col, edge):   # avant-bras + poing, du coin (x0,y0) vers la main (x1,y1)
    a = math.atan2(y1 - y0, x1 - x0); u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); P = lambda r, s: (x1 + u[0] * r + v[0] * s, y1 + u[1] * r + v[1] * s); D = math.hypot(x1 - x0, y1 - y0)
    pts = smooth([P(-D, -w * 1.0), P(-D * .5, -w * .82), P(-w * 1.6, -w * .6), P(-w * .7, -w * .85), P(w * .1, -w * 1.02), P(w * .95, -w * .8), P(w * 1.25, 0), P(w * .95, w * .75), P(w * .1, w * .95), P(-w * .7, w * .72), P(-w * 1.6, w * .6), P(-D * .5, w * .82), P(-D, w * 1.0)]); c.po(pts, col, ol=edge, w=4)
    for q in (-.38, 0, .38): c.ln(smooth([P(w * 1.12, w * q), P(w * .75, w * q * 1.05), P(w * .35, w * q)]), edge, 4)
    c.ln(smooth([P(-w * .1, -w * .55), P(w * .3, -w * .72), P(w * .62, -w * .45)]), edge, 4)

# ================= SCÈNES =================
def s_hook(img, gt):
    tn = -.3; ts = wt(1, 'tient') + .22; put(img, glow(430, GOLD, .34), 540, 1000)
    put(img, txt('TON PARFUM', SANS_B, 104, IVORY, 5), 540, 330, 1, punch(gt, 0, .05)); big(img, gt, tn, 'ne tient pas ?!', 480, 152, RED if gt > ts else GOLD)
    u = max(0, gt - ts); a = 9 * math.sin(gt * 5) if u == 0 else 9 * math.sin(ts * 5) + 70 * u; fall = 1500 * u * u; fr = clamp(gt / ts)
    c = C(300, 560, 780, 980); c.ln([(330, 625), (750, 625)], GOLD, 14, cap=True)
    for j in range(5):   # corde qui s'effiloche
        if u == 0 and j / 5 < 1.05 - .85 * fr: c.ln([(540, 625), (540 + (j - 2) * 14 * fr, 700), (540, 770)], (214, 190, 150), 5)
        else: s = 1 if j % 2 else -1; w = 30 + 10 * j; c.ln(smooth([(540, 625), (540 + s * w * .4, 662), (540 + s * w, 692 + 4 * j + 6 * math.sin(gt * 9 + j))]), (214, 190, 150), 5)
    c.to(img); B = flac(.92, .74, gt); x0 = 540 + (0 if u else math.sin(math.radians(a)) * 220)
    put(img, B.rotate(a, resample=Image.BICUBIC, expand=True), x0, 1065 + fall)
    if 0 < u < .35: put(img, glow(260, (255, 246, 226), 1), 540, 720, 1 - u / .35)

def s_nez(img, gt):
    t = T(2); tm = wt(2, 'mentait') - .25; e = back((gt - tm) / .6) if gt > tm else 0; x = 330 * e; cap_(img, gt, t - .2, "ET SI C'ÉTAIT", 325, 54); big(img, gt, wt(2, 'ton') - .05, 'ton nez qui ment ?!', 460, 122)
    if x > 0: put(img, glow(200, RED, .6), 480 + x, 930, clamp(e))
    P = [(150, 1420), (150, 1180), (110, 1000), (130, 760), (260, 610), (400, 620), (470, 700), (478, 800), (470, 850)]; N = [(540 + x * .6, 905 + 10 * e), (598 + x, 945), (602 + x, 978), (560 + x, 992), (490 + x * .3, 990)]
    F = [(484, 1030), (520, 1062), (486, 1088), (512, 1122), (482, 1150), (498, 1205), (450, 1270), (370, 1290), (356, 1420)]
    c = C(60, 560, 1040, 1420); c.po(smooth(P + N + F), (58, 43, 37), ol=GOLD, w=7)
    ey = 810; c.ln(smooth([(362, ey), (396, ey - 26), (440, ey - 4)]), IVORY, 7); c.el(412 + 8 * math.sin(gt * 5), ey - 4, 11, c=IVORY); c.ln(smooth([(345, ey - 66), (395, ey - 92), (448, ey - 62 - 22 * e)]), IVORY, 10); c.arc(250, 900, 46, 60, 300, GOLD, 7); c.arc(250, 900, 22, 80, 290, GOLD, 5)
    c.to(img); bx = max(840, 700 + x + 80); put(img, flac(.42, .7, gt).rotate(-14 * clamp(e), resample=Image.BICUBIC, expand=True), bx, 940, ease((gt - t + .2) / .3))

def s_minute(img, gt):
    t = T(3); u = ease_io((gt - t + .05) / (wt(3, 'moins') - t + .1)); cx, cy = 540, 900; tf = wt(3, 'deux') - .1; cap_(img, gt, t - .25, 'EN', 300, 44); big(img, gt, wt(3, 'minute') - .15, '1 minute', 400, 150)
    c = C(0, 480, W, 1400)
    for i in range(60):
        a = math.radians(i * 6 - 90); on = i / 60 < u; n = 130 * (.5 if on else 1) + 10 * math.sin(gt * 9 + i * .9); q = lambda r: (cx + math.cos(a) * r, cy + math.sin(a) * r); c.ln([q(250), q(250 + n)], (150, 96, 60) if on else GOLD, 9, cap=True)
    a = math.radians(360 * u - 90); c.el(cx, cy, 226, ol=IVORY, w=4); c.ln([(cx + math.cos(a) * 150, cy + math.sin(a) * 150), (cx + math.cos(a) * 240, cy + math.sin(a) * 240)], IVORY, 10, cap=True); c.to(img, ease((gt - t + .3) / .25)); put(img, glow(240, GOLD, .5), cx, cy, 1 - .5 * u)
    put(img, txt(f"{int(60 * u):02d} s", SANS_M, 48, IVORY), cx, cy - 100); put(img, txt('÷ 2', SANS_B, 150, RED), cx, cy + 15, ease((gt - tf) / .15), punch(gt, tf, .5)); put(img, txt('ENVIRON', SANS_M, 30, IVORY, 5), cx, cy + 125, ease((gt - tf) / .3)); put(img, txt("l'intensité que tu perçois", SERIF_I, 62, IVORY), 540, 1355, ease((gt - tf + .2) / .3))

def lock(img, gt, spin, opening, cy=930, a=1.0):   # cadenas à 4 molettes ; spin(j) = position, opening 0..1
    c = C(180, 460, 900, 1390); up = 90 * opening; h = 190
    if opening < .5: sh = [(390, cy - 90), (390, cy - 230 - up), (430, cy - 330 - up), (540, cy - 370 - up), (650, cy - 330 - up), (690, cy - 230 - up), (690, cy - 90)]
    else: sh = [(390, cy - 90), (390, cy - 230 - up), (430, cy - 330 - up), (540, cy - 370 - up), (650, cy - 330 - up), (690, cy - 230 - up), (690, cy - 165 - up)]
    c.ln(smooth(sh), (210, 204, 196), 40, cap=True); c.ln([(x - 9, y) for x, y in smooth(sh)], (250, 246, 240), 7); c.rr(230, cy - 150, 850, cy + 290, 60, (164, 122, 66), ol=GOLD, w=8); c.rr(256, cy - 124, 824, cy + 264, 42, (52, 40, 34))
    for j in range(4):
        x = 324 + j * 144; c.rr(x - 58, cy - 90, x + 58, cy + 230, 18, (24, 19, 19), ol=GOLD_D, w=3); v = spin(j); b = math.floor(v)
        for q in (-1, 0, 1, 2):
            y = cy + 70 + (q - (v - b)) * 130
            if cy - 60 < y < cy + 200: c.t(str((b + q) % 10), SANS_B, 100, x, y - 75, mix(GOLD, (70, 56, 46), abs(y - cy - 70) / 130))
    c.ln([(262, cy + 5), (818, cy + 5)], GOLD, 3); c.ln([(262, cy + 135), (818, cy + 135)], GOLD, 3); c.to(img, a)

def s_promise(img, gt):
    t = T(4); tq = wt(4, 'quatre') - .1; cap_(img, gt, t - .25, "RESTE JUSQU'À LA FIN", 310, 52); big(img, gt, tq, 'la routine en 4 gestes', 430, 100); put(img, glow(420, GOLD, .4), 540, 930)
    lock(img, gt, lambda j: (j + 1) - 13 * (1 - ease((gt - t + .2) / (1.3 + j * .35))), 0, a=ease((gt - t + .3) / .25)); td = wt(4, 'faire') - .1; put(img, txt('pour le faire durer', SERIF_I, 80, IVORY), 540, 1345, ease((gt - td) / .3))

def s_cerveau(img, gt):
    t = T(5); tc = wt(5, 'coupe') - .1; off = ease((gt - tc) / .25); A = 62 * (1 - .55 * clamp((gt - t) / (tc - t))) * (1 - off); cap_(img, gt, t - .25, "TON CERVEAU S'HABITUE", 320, 52); big(img, gt, tc, 'il coupe le son !', 440, 122, RED)
    bx, by = 660, 800; col = mix((224, 150, 140), (92, 80, 78), off); put(img, glow(300, GOLD, .7), bx, by, 1 - off); c = C(0, 560, W, 1380)
    c.ln([(x, by + 20 + A * math.sin(x * .035 - gt * 13)) for x in range(0, 440, 8)], mix(GOLD, (100, 84, 70), off), 9); c.ln(smooth([(bx + 60, by + 150), (bx + 75, by + 215), (bx + 60, by + 270)]), col, 46)
    R = [(-160, 30, 100), (-105, -70, 105), (10, -110, 115), (120, -60, 108), (170, 35, 92), (95, 95, 88), (-40, 70, 110)]
    for d, k in ((7, DARK), (0, col)): [c.el(bx + x, by + y, r + d, c=k) for x, y, r in R]
    dk = mix(col, DARK, .55)
    for s in ([(-210, 0), (-150, -30), (-120, 20), (-60, 0)], [(-130, -130), (-80, -80), (-90, -40), (-30, -50)], [(-10, -190), (0, -130), (50, -120), (40, -70), (90, -60)], [(150, -120), (130, -70), (180, -30), (150, 20)], [(-90, 110), (-40, 60), (20, 90), (60, 50), (120, 70)], [(10, 0), (50, -10), (70, 20)]): c.ln(smooth([(bx + x, by + y) for x, y in s]), dk, 9, cap=True)
    c.rr(370, 1130, 710, 1290, 80, mix(GOLD, (70, 46, 44), off), ol=mix((255, 226, 170), RED, off), w=6); x = lerp(630, 450, off); c.el(x, 1210, 64, c=IVORY); c.to(img, ease((gt - t + .25) / .25))
    put(img, txt('ODEUR', SANS_M, 36, IVORY, 5), 160, 680, 1 - .6 * off); put(img, txt('OFF' if off > .5 else 'ON', SANS_B, 62, RED if off > .5 else INK), 610 if off > .5 else 470, 1210)

def s_autres(img, gt):
    t = T(6); te = wt(6, 'encore') - .1; cap_(img, gt, t - .25, 'MAIS LES AUTRES', 320, 54); big(img, gt, wt(6, 'te') - .1, 'te sentent encore !', 440, 116); c = C(0, 540, W, 1400); cx, cy = 540, 1010; v = (gt - t + .3)
    for q in range(5):
        r = (v * 330 - q * 150)
        if 60 < r < 620: c.el(cx, cy, r, r * .72, ol=mix(GOLD, INK, r / 640), w=6)
    P = [(170, 800), (400, 700), (690, 700), (915, 800), (150, 1180), (930, 1180), (350, 1290), (735, 1290)]
    for i, (x, y) in enumerate(P):
        k = ease((v * 330 - math.hypot(x - cx, (y - cy) / .72)) / 90); bust(c, x, y - 16 * math.sin(clamp(k) * 3.14), .82, mix((74, 60, 54), (240, 206, 146), k))
        if k > .5: [c.ln([(x + s * 26, y - 160), (x + s * 40, y - 192)], GOLD, 7, cap=True) for s in (-1, 0, 1)]
    bust(c, cx, cy, 1.15, IVORY); c.to(img); put(img, txt('TOI', SANS_B, 46, DARK), cx, cy + 75)

def s_dix(img, gt):
    t = T(7); td = wt(7, 'demande') - .15; n = 1 + int(9 * clamp((gt - t) / (wt(7, 'pschitts') - t)))
    if gt < td:
        cap_(img, gt, t - .25, "AVANT D'EN REMETTRE", 320, 52); put(img, flac(.8, .8 - .05 * n, gt), 540, 1080 + 12 * math.sin(gt * 40)); rg = random.Random(4)
        for i in range(n * 9): put(img, glow(70 + i % 4 * 30, (236, 220, 196), .5), 540 + rg.gauss(0, 260), 830 + rg.gauss(0, 170), .5)
        put(img, txt(f'×{n}', SANS_B, 250, GOLD), 540, 560, 1, punch(gt, t + (n - 1) * (wt(7, 'pschitts') - t) / 9, .12))
        if n >= 10: c = C(200, 400, 880, 720); c.ln([(270, 660), (810, 450)], RED, 22, cap=True); c.to(img)
        return
    big(img, gt, td, "demande à quelqu'un", 400, 112); c = C(0, 560, W, 1400); k = ease((gt - td) / .35); bust(c, 300 - 200 * (1 - k), 1080, 1.9, IVORY); bust(c, 780 + 200 * (1 - k), 1080, 1.9, GOLD)
    for q in range(3): v = (gt * 1.3 + q / 3) % 1; c.arc(300, 980, 150 + 210 * v, -28, 28, mix(GOLD, INK, v), 8)
    c.to(img); put(img, txt('« tu me sens ? »', SERIF_I, 76, IVORY), 540, 640, ease((gt - td - .2) / .25))

def wing(c, x, y, s, f):   # aile : f = battement -1..1
    for i in range(6):
        a = math.radians(-12 - i * 17 - 26 * f); n = 330 - i * 34; ex, ey = x + s * math.cos(a) * n, y + math.sin(a) * n; nx, ny = -math.sin(a) * 30 * s, math.cos(a) * 30; mx, my = (x + ex) / 2, (y + ey) / 2
        c.po(smooth([(x, y), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)], closed=True), mix(IVORY, GOLD, i / 6), ol=GOLD_D, w=3)
def s_envole(img, gt):
    t = T(8); te = wt(8, "s'envole") - .05; cap_(img, gt, t - .25, 'MAIS PARFOIS', 320, 54); big(img, gt, te, "il s'envole vraiment", 440, 112); u = clamp((gt - te - .25) / 1.0); y = 1010 - 60 * math.sin(gt * 6) - 1500 * u ** 2.6
    c = C(0, 540, W, 1400); rg = random.Random(8)
    for i in range(16): yy = 560 + (rg.random() * 840 + gt * (300 + 900 * u)) % 840; x = rg.random() * W; c.ln([(x, yy), (x, min(1398, yy + 40 + 120 * u))], (120, 98, 78), 4)
    c.to(img); w = C(80, int(y) - 420, 1000, int(y) + 330); f = math.sin(gt * 17)
    for s in (-1, 1): wing(w, 540 + s * 120, y + 40, s, f)
    w.to(img); put(img, glow(300, GOLD, .5), 540, y); put(img, flac(.72, .5, gt), 540, y)

def s_c1(img, gt):
    t, t2, t3 = T(9), T(10) - .1, T(11) - .15; wall(img, gt, t, 1, 'INNOCENTS' if gt > t3 else None); e = ease_io((gt - t3) / .4)
    if gt < t2: big(img, gt, wt(9, 'notes') - .1, 'les notes légères', 485, 116)
    elif gt < t3: put(img, txt('AGRUMES', SANS_B, 88, (222, 226, 120), 5), 540, 485, 1, punch(gt, t2, .15))
    else: put(img, txt('BOIS ET MUSCS', SANS_B, 84, GOLD, 5), 540, 485, 1, punch(gt, t3, .15))
    c = C(0, 540, W, 1400); up = max(0, gt - t2)
    for j, x in enumerate((250, 540, 830)):
        k = back((gt - t + .15 - j * .12) / .45); y = 870 + 50 * (j % 2) + (1 - k) * 700 - 14 * math.sin(gt * 3 + j) - (330 * max(0, up - .1 - j * .3) ** 2)
        a = clamp((y - 560) / 110) * (1 - e)
        if a > 0: c.ln(smooth([(x, y + 90), (x + 14 * math.sin(gt * 4 + j), y + 200), (x, y + 320)]), IVORY, 4, a=int(255 * a)); put(img, spr(citrus, 210, 210).rotate(gt * 30 + 40 * j, resample=Image.BICUBIC), x, y, a)
    if e > 0:
        for j, x in enumerate((320, 760)):
            y = 1500 - 660 * e + 12 * math.sin(gt * 2.4 + j); c.ln([(x, y + 100), (x, 1230)], (190, 170, 140), 8)
            for q in range(int(max(0, (1230 - y - 100) // 44))): c.el(x, y + 125 + q * 44, 13, 20, ol=(214, 190, 150), w=4)
            if j == 0: [c.el(x, y, r, c=cc) for r, cc in ((128, (92, 62, 42)), (114, (198, 150, 100)), (90, (168, 120, 76)), (76, (206, 160, 110)), (52, (168, 120, 76)), (38, (206, 160, 110)), (14, (150, 104, 64)))]
            else: [c.el(x + dx, y + dy, r, c=(244, 236, 226)) for dx, dy, r in ((-70, 25, 66), (0, -30, 84), (72, 22, 68), (0, 45, 72))]
            ay = 1230 + 400 * (1 - e); c.el(x, ay, 22, ol=GOLD, w=7); c.ln([(x, ay + 22), (x, ay + 145)], GOLD, 16, cap=True); c.ln([(x - 48, ay + 48), (x + 48, ay + 48)], GOLD, 12, cap=True); c.ln(smooth([(x - 88, ay + 75), (x - 60, ay + 125), (x, ay + 148), (x + 60, ay + 125), (x + 88, ay + 75)]), GOLD, 15, cap=True)
    c.to(img)

def s_push(img, gt):
    t = T(12); tp = wt(12, 'Lettre') - .1; big(img, gt, tp, 'Lettre de Pushkar', 340, 122); cap_(img, gt, tp + .15, 'EAU DE PARFUM · 100 ML', 450, 38, IVORY, 5); put(img, glow(380, GOLD, .5), 540, 760)
    k = back((gt - t + .25) / .5); put(img, flac(.78, .72, gt, 'LETTRE DE PUSHKAR'), 540, 745 + (1 - k) * 200, clamp(k)); c = C(0, 960, W, 1400); c.ln([(70, 1003), (1010, 1003)], GOLD_D, 6, cap=True); c.to(img, clamp(k))
    for key, lab, x in (('patchouli', 'patchouli', 205), ('vétiver', 'vétiver', 540), ('musc', 'musc', 865)):
        t0 = wt(12, key) - .45; u = ease_io((gt - t0) / .5)
        if u <= 0: continue
        c = C(0, 1000, W, 1330); rg = random.Random(lab)
        for q in range(4): pts = smooth([(540 + (x - 540) * .08 + q * 8 - 12, 1003), (540 + (x - 540) * .45 + rg.gauss(0, 24), 1080), (x + rg.gauss(0, 30), 1160), (x + (q - 1.5) * 34, 1255)], 14); c.ln(pts[:max(2, int(len(pts) * u))], mix(GOLD, (140, 98, 58), q / 4), 10 - 2 * q)
        c.to(img); put(img, txt(lab, SERIF_I, 70, IVORY), x, 1320, ease((gt - t0 - .3) / .2), punch(gt, t0 + .35, .2))

_V = []
def cracks():
    if not _V:
        from scipy.spatial import Voronoi
        rg = np.random.default_rng(5); pts = np.stack([rg.uniform(-100, 1180, 95), rg.uniform(500, 1500, 95)], 1); v = Voronoi(pts)
        for a, b in v.ridge_vertices:
            if a >= 0 and b >= 0:
                p, q = v.vertices[a], v.vertices[b]; m = (p + q) / 2 + rg.normal(0, 9, 2); _V.append((smooth([tuple(p), tuple(m), tuple(q)], 5), rg.uniform(.5, 1.2)))
    return _V
def s_c2(img, gt):
    t = T(13); tm = T(14) - .15; g = ease_io((gt - t + .1) / .9); h = ease_io((gt - tm) / .5); wall(img, gt, t, 2); big(img, gt, wt(13, 'peau') - .1, 'la peau sèche', 485, 140); xs = int(lerp(1000, 540, h))
    c = C(80, 620, 1000, 1330); c.rr(80, 620, 1000, 1330, 46, (178, 126, 96)); cx = [([(clamp(x, 60, 1020), clamp(y, 600, 1350)) for x, y in p], w) for p, w in cracks()]
    for p, w in cx: c.ln(p, (84, 52, 38), 11 * g * w + 1)
    M = Image.new('L', c.L.size, 0); ImageDraw.Draw(M).rounded_rectangle([0, 0, c.L.width - 1, c.L.height - 1], 92, fill=255)
    if h > 0: x = (xs - 80) * 2; c.d.rectangle([x, 0, c.L.width, c.L.height], fill=(214, 158, 124, 255)); c.d.rectangle([x - 5, 0, x + 5, c.L.height], fill=IVORY + (255,)); c.d.ellipse([x + 90, 120, x + 720, 330], fill=(232, 182, 148, 255))
    c.L.putalpha(Image.composite(c.L.getchannel('A'), Image.new('L', M.size, 0), M)); c.to(img, ease((gt - t + .2) / .25))
    if gt > tm:
        put(img, txt('SÈCHE', SANS_B, 50, IVORY, 4), 310, 690, h); put(img, txt('HYDRATÉE', SANS_B, 50, DARK, 4), 770, 690, h)
        for j in range(3):
            for s, x in ((0, 180 + j * 130), (1, 640 + j * 130)):
                u = (gt - tm - .25 - j * .22) / .3; y = 860 + 110 * j
                if u > 0: v = clamp((u - 1) / 2.0); drop(img, x, lerp(y - 380, y, min(1, u * u)), 34 * ((1 - .8 * v) if s == 0 else 1), 1 - v if s == 0 else 1)

def note(c, x, y, s, rot, col, brk):   # note de musique, qui casse en deux
    f = lambda a, b: (x + (a * math.cos(rot) - b * math.sin(rot)) * s, y + (a * math.sin(rot) + b * math.cos(rot)) * s); q = brk * 60
    c.po([f(-30 + 34 * math.cos(i * .3) - q, 60 + 25 * math.sin(i * .3) + q) for i in range(21)], col); c.ln([f(2 - q, 58 + q), f(2 - q, -5 + q)], col, 10 * s); c.ln([f(2 + q, -8), f(2 + q, -90)], col, 10 * s); c.ln(smooth([f(2 + q, -88), f(40 + q, -60), f(48 + q, -20)]), col, 12 * s)
def s_c3(img, gt):
    t = T(15); tf = wt(15, 'frottes') - .15; tb = wt(16, 'abîmer') - .1; wall(img, gt, t, 3); on = gt > tf
    if gt < T(16) - .1: big(img, gt, tf, 'tu frottes !', 485, 146)
    else: put(img, txt('les premières notes', SERIF_I, 104, IVORY), 540, 485, 1, punch(gt, T(16) - .1, .1))
    o = 46 * math.sin((gt - tf) * 19) if on else 0; k = ease((gt - t + .25) / .3); put(img, glow(330, RED, .9), 540, 1040, clamp((gt - tf) / .8) * (.7 + .3 * math.sin(gt * 20))); c = C(0, 560, W, 1420)
    arm(c, -60 - 300 * (1 - k), 1330, 620 + o, 990 - o * .5, 84, SKIN, SKIN_D); arm(c, 1140 + 300 * (1 - k), 1330, 460 - o, 1010 - o * .5, 84, (212, 158, 124), SKIN_D)
    if on:
        for i in range(10): a = i * .63 + int(gt * 15) * .3; r = 180 + 40 * (int(gt * 15 + i) % 3); c.ln([(540 + math.cos(a) * r, 1040 + math.sin(a) * r * .8), (540 + math.cos(a) * (r + 46), 1040 + math.sin(a) * (r + 46) * .8)], (255, 190, 110), 7, cap=True)
    b = clamp((gt - tb) / .9)
    for j in range(3): n = ease((gt - tf - .3 - j * .15) / .3) if gt > tf + .3 else 0; (note(c, 290 + j * 250, 740 + 30 * (j % 2) + 10 * math.sin(gt * 4 + j) + 900 * b * b, 1.05 * n, .1 * (j - 1) + b * (j - 1), mix(GOLD, RED, b * 3), min(1, b * 3)) if n > .02 else None)
    c.to(img)

def s_ouvre(img, gt):
    t = T(17); to = wt(17, 'routine') - .1; o = back((gt - to) / .35) if gt > to else 0; cap_(img, gt, t - .25, 'MAINTENANT', 310, 52); big(img, gt, to, 'la routine promise', 430, 122); c = C(0, 500, W, 1400)
    if o > 0:
        for i in range(14): a = i * math.pi / 7 + gt * .5; c.po([(540, 930), (540 + math.cos(a - .09) * 900 * o, 930 + math.sin(a - .09) * 900 * o), (540 + math.cos(a + .09) * 900 * o, 930 + math.sin(a + .09) * 900 * o)], (255, 214, 140), 46)
    c.to(img); put(img, glow(420, GOLD, .7), 540, 1010, .5 + .5 * clamp(o)); lock(img, gt, lambda j: j + 1, clamp(o, 0, 1.1), cy=1010, a=1)

def s_g1(img, gt):
    t = T(18); num(img, gt, t, 1, 'HYDRATE TA PEAU', 'crème sans parfum'); th = wt(18, 'hydrate') - .1; u = ease_io((gt - th) / 1.5); c = C(0, 540, W, 1400); k = ease((gt - t + .25) / .3)
    c.po(smooth([(-40, 660), (300, 620), (700, 650), (1130, 610), (1130, 930), (700, 960), (300, 930), (-40, 980)], closed=True), (188, 136, 106)); pts = smooth([(110, 760), (230, 700), (330, 860), (450, 700), (560, 870), (680, 700), (790, 860), (890, 720), (980, 800)], 14); m = max(2, int(len(pts) * u)); q = pts[:m]
    if u > 0: c.ln([(x + 4, y + 10) for x, y in q], (150, 104, 80), 78, cap=True); c.ln(q, (250, 244, 236), 74, cap=True); c.ln([(x, y - 16) for x, y in q], (255, 255, 255), 14, cap=True)
    x, y = q[-1]
    if u < 1: c.ln([(x + 10, y + 10), (x + 120, y + 210)], SKIN_D, 82, cap=True); c.ln([(x + 10, y + 10), (x + 120, y + 210)], (222, 170, 138), 72, cap=True); c.el(x + 6, y + 2, 22, 26, (244, 206, 184))
    jy = 1180 + 300 * (1 - k); c.rr(350, jy, 730, jy + 190, 40, PAPER, ol=GOLD, w=5); c.rr(335, jy - 46, 745, jy + 14, 18, GOLD); c.el(540, jy - 50, 150, 34, (250, 244, 236)); c.t('CRÈME', SANS_B, 46, 540, jy + 34, DARK); c.t('SANS PARFUM', SANS_M, 36, 540, jy + 100, (140, 95, 40)); c.to(img)

def s_g2(img, gt):
    t = T(19); num(img, gt, t, 2, 'VAPORISE', 'laisse sécher'); tv = wt(19, 'vaporise') - .05; tl = wt(19, 'laisse'); ts = wt(19, 'sans') - .1; c = C(0, 540, W, 1400); k = ease((gt - t + .25) / .3); arm(c, 1140, 1010, 480 + 400 * (1 - k), 900, 100, (212, 158, 124), SKIN_D); c.to(img)
    put(img, flac(.5, .7, gt), 210, 790, k); [mist(img, gt, tv + q * .28, 250, 640, 380, 190, seed=q + 1) for q in range(2)]
    dry = ease_io((gt - tl) / 1.3); rg = random.Random(6)
    for i in range(16): put(img, glow(15, (255, 240, 205), 1), 650 + rg.random() * 290, 885 + rg.random() * 100, clamp((gt - tv - .45) * 4) * (1 - dry * .85))
    c = C(0, 540, W, 1400)
    for q in range(4): v = (gt * .9 + q * .25) % 1; a = clamp((gt - tl) * 4); (c.ln(smooth([(620 + q * 95 + 16 * math.sin(i * 1.5 + gt * 5), 850 - i * 42 - 60 * v) for i in range(5)]), mix(IVORY, INK, v * .8), 6) if a > 0 else None)
    if gt > ts: z = 1; arm(c, 330, 1330, 530, 1230, 42, SKIN, SKIN_D); arm(c, 750, 1330, 550, 1230, 42, (212, 158, 124), SKIN_D); p = punch(gt, ts, .5); c.el(540, 1240, 140 * p, ol=RED, w=14); c.ln([(540 - 99 * p, 1240 - 99 * p), (540 + 99 * p, 1240 + 99 * p)], RED, 14)
    c.to(img); put(img, txt('SANS', SANS_B, 60, RED, 4), 240, 1240, ease((gt - ts) / .2)); put(img, txt('FROTTER', SANS_B, 60, RED, 4), 850, 1240, ease((gt - ts) / .2))

def s_g3(img, gt):
    t, t2 = T(20), T(21) - .1; num(img, gt, t, 3, 'UN PETIT PSCHITT', "sur l'écharpe"); z = ease_io((gt - t2) / .4); c = C(100, 540, 1000, 1400); sw = lambda y: 26 * math.sin(gt * 2.6 + y * .006) * ((y - 600) / 700)
    c.ln([(300, 600), (900, 600)], GOLD, 16, cap=True)
    for x0, w, y1, base in ((430, 190, 1140, (150, 52, 58)), (610, 200, 1240, (176, 64, 68))):
        n = 22; ys = [600 + (y1 - 600) * i / n for i in range(n + 1)]
        for i in range(n):
            a, b = ys[i], ys[i + 1] + 1; col = PAPER if i % 7 in (4, 5) else base; c.po([(x0 + sw(a), a), (x0 + w + sw(a), a), (x0 + w + sw(b), b), (x0 + sw(b), b)], col)
            for q in range(1, 10): xx = x0 + w * q / 10; c.ln([(xx + sw(a) - 6, a), (xx + sw(b), b)], mix(col, DARK, .22), 2)
        for q in range(11): xx = x0 + 6 + (w - 12) * q / 10 + sw(y1); c.ln(smooth([(xx, y1), (xx + 6 * math.sin(gt * 5 + q), y1 + 35), (xx + 9 * math.sin(gt * 4 + q), y1 + 72)]), PAPER if q % 2 else base, 7)
    c.to(img, ease((gt - t + .25) / .3)); put(img, flac(.46, .7, gt), 235, 1010, 1 - .6 * z); tp = wt(20, 'pschitt') - .05; mist(img, gt, tp, 270, 870, 330, 20, n=60)
    if z > 0:
        c = C(500, 1020, 1000, 1400); x, y = 730 + sw(1180), 1180; c.el(x, y, 120 * back(z), ol=IVORY, w=13); c.ln([(x + 88, y + 88), (x + 165, y + 165)], GOLD, 26, cap=True); c.to(img); put(img, txt('teste', SERIF_I, 76, IVORY), 235, 1130, z); put(img, txt('un coin', SERIF_I, 76, IVORY), 235, 1215, z); tt = wt(21, 'tacher') - .3; put(img, txt('ÇA PEUT TACHER', SANS_B, 58, RED, 3), 540, 1375, ease((gt - tt) / .2), punch(gt, tt, .15))

def s_g4(img, gt):
    t = T(22); num(img, gt, t, 4, 'POUR LA RETOUCHE', 'un roll-on'); ts = wt(22, 'sac') - .45; u = clamp((gt - ts) / .45); k = back((gt - t + .2) / .45); put(img, glow(380, GOLD, .4), 540, 950); by = 1400 * (1 - clamp(k)) * .3
    c = C(100, 540, 980, 1400); c.ln(smooth([(370, 1000 + by), (390, 800 + by), (540, 730 + by), (690, 800 + by), (710, 1000 + by)]), (150, 104, 62), 22); c.po([(270, 985 + by), (810, 985 + by), (840, 1040 + by), (240, 1040 + by)], (46, 32, 27)); c.to(img, clamp(k))
    r = C(440, 0, 640, 480); r.rr(490, 20, 590, 160, 18, GOLD); [r.ln([(490 + i * 14, 30), (490 + i * 14, 150)], GOLD_D, 2) for i in range(1, 7)]; r.rr(500, 160, 580, 460, 26, AMB, a=235, ol=IVORY, w=5); r.rr(500, 220, 580, 400, 4, PAPER); L = r.spr(); lb = txt('MUSC 3 ML', SANS_B, 32, DARK).rotate(90, expand=True); L.alpha_composite(lb, (100 - lb.width // 2, 310 - lb.height // 2))
    bounce = 14 * math.sin(gt * 4); y = lerp(790 + bounce, 1130, ease_io(u)); put(img, L.rotate(lerp(12, 0, u), resample=Image.BICUBIC, expand=True), 540, y, ease((gt - t - .05) / .25))
    sq = 1 + .05 * math.sin(clamp((gt - ts - .4) / .3) * math.pi); c = C(100, 960, 980, 1400); c.po(smooth([(240, 1030 + by), (540, 1050 + by), (840, 1030 + by), (880, 1330 + by), (820, 1385 + by), (540, 1392 + by), (260, 1385 + by), (200, 1330 + by)], closed=True), (112, 74, 46), ol=(170, 118, 72), w=6)
    c.rr(495, 1070 + by, 585, 1170 + by, 14, GOLD, ol=GOLD_D); c.el(540, 1120 + by, 14, c=DARK); c.ln([(262, 1075 + by), (470, 1090 + by)], (196, 146, 96), 3); c.ln([(610, 1090 + by), (818, 1075 + by)], (196, 146, 96), 3); c.to(img, clamp(k), sc=sq); put(img, txt('NOS MUSCS · ROLL-ON 3 ML', SANS_M, 40, PAPER, 3), 540, 1270 + by, ease((gt - t - .4) / .3))

def s_save(img, gt):
    t = T(23); cap_(img, gt, t - .25, 'ENREGISTRE', 300, 60, GOLD, 10); put(img, txt('ta routine en 4 gestes', SERIF_I, 88, IVORY), 540, 400, ease((gt - t + .15) / .25)); c = C(60, 470, 1020, 1410); c.rr(90, 490, 990, 1390, 60, (62, 66, 74), ol=GOLD, w=14)
    for x in (260, 420, 800): c.po([(x, 510), (x + 90, 510), (x - 60, 1370), (x - 150, 1370)], (92, 98, 108), 110)
    c.to(img, ease((gt - t + .3) / .2))
    for j, (a, b, col, rot) in enumerate((('Crème', 'sans parfum', (250, 222, 140), -4), ('Sécher', 'sans frotter', (246, 196, 170), 3), ('Écharpe', '1 pschitt', (206, 222, 170), 3), ('Roll-on', 'dans le sac', (190, 212, 226), -3))):
        k = clamp((gt - t + .1 - j * .2) / .18)
        if k <= 0: continue
        n = C(0, 0, 390, 390); n.rr(6, 6, 384, 384, 8, col); n.po([(330, 384), (384, 330), (384, 384)], mix(col, DARK, .3)); n.t(str(j + 1), SANS_B, 78, 195, 14, (150, 90, 40)); n.t(a, SERIF_I, 84, 195, 120, DARK); n.t(b, SANS_M, 48, 195, 250, DARK); put(img, n.spr().rotate(rot, resample=Image.BICUBIC, expand=True), 325 + 430 * (j % 2), 720 + 430 * (j // 2), k, 1.6 - .6 * ease(k))

def s_question(img, gt):
    t, t2 = T(24), T(25) - .1; cap_(img, gt, t - .25, 'ET TOI, TON PARFUM TIENT', 320, 52); v = 6 + 5.4 * math.sin((gt - t) * 2.6 - .6); put(img, glow(360, mix(RED, GOLD, v / 8), .7), 540, 690); n = int(round(v)); put(img, txt(f'{n} h' if gt < t2 else '? h', SANS_B, 330, IVORY), 540, 690, 1, punch(gt, t2, .2) if gt > t2 else 1)
    c = C(60, 920, 1020, 1180); c.rr(120, 1010, 960, 1040, 15, (66, 52, 45)); x = 120 + 840 * clamp(v / 12); c.rr(120, 1010, max(151, x), 1040, 15, mix(RED, GOLD, v / 8)); [c.ln([(120 + 70 * i, 1062), (120 + 70 * i, 1062 + (26 if i % 3 == 0 else 14))], IVORY, 4) for i in range(13)]; [c.t(f'{i} h', SANS_M, 36, 120 + 70 * i, 1096, IVORY) for i in (0, 3, 6, 9, 12)]; c.el(x, 1025, 42, c=IVORY, ol=GOLD, w=8); c.to(img, ease((gt - t + .2) / .25))
    put(img, txt('ÉCRIS LE CHIFFRE', SANS_B, 84, GOLD, 3), 540, 1270, ease((gt - t2) / .2), punch(gt, t2, .2) * (1 + .02 * math.sin(gt * 9))); put(img, txt('en commentaire', SERIF_I, 76, IVORY), 540, 1360, ease((gt - t2 - .15) / .2))

FAM = [('floral', (226, 130, 150)), ('boisé', (150, 104, 68)), ('ambré', (222, 150, 66)), ('hespéridé', (206, 204, 96)), ('fougère', (110, 146, 96)), ('chypré', (96, 112, 84)), ('cuir', (112, 66, 48))]
def s_outro(img, gt):
    t = T(26); put(img, txt('ÉPISODE 6', SANS_M, 46, GOLD, 12), 540, 310, ease((gt - t + .3) / .2)); big(img, gt, wt(26, 'familles') - .15, 'les familles olfactives', 420, 98); k = 'wheel5'
    if k not in E._S:
        c = C(0, 0, 800, 800)
        for i, (n, col) in enumerate(FAM): a = i * 360 / 7; c.d.pieslice([20, 20, 1580, 1580], a, a + 360 / 7, fill=col + (255,), outline=PAPER + (255,), width=8)
        L = c.spr()
        for i, (n, col) in enumerate(FAM):
            a = (i + .5) * 360 / 7; q = Image.new('RGBA', (800, 800), (0, 0, 0, 0)); s = txt(n, SANS_B, 38, DARK if i in (0, 2, 3) else IVORY); q.alpha_composite(s, (int(646 - s.width / 2), 400 - s.height // 2)); L.alpha_composite(q.rotate(-a, resample=Image.BICUBIC))
        E._S[k] = L
    rot = 700 * ease((gt - t + .2) / (TE(26) - t + .7)); s = back((gt - t + .3) / .45); put(img, glow(420, GOLD, .5), 540, 910); put(img, E._S[k].rotate(rot, resample=Image.BICUBIC), 540, 910, clamp(s), max(.05, s)); c = C(380, 470, 700, 1080); c.po([(500, 480), (580, 480), (540, 570)], IVORY, ol=GOLD_D); c.el(540, 910, 105, c=(24, 19, 19), ol=GOLD, w=8); c.to(img, clamp(s)); put(img, txt('?', SERIF, 150, GOLD), 540, 895, clamp(s)); tr = wt(26, 'trouve') - .1; put(img, txt('trouve la tienne !', SERIF_I, 84, IVORY), 540, 1375, ease((gt - tr) / .2), punch(gt, tr, .15))

SC = {k[2:]: v for k, v in list(globals().items()) if k.startswith('s_')}
SECS = [('hook', 1), ('nez', 2), ('minute', 3), ('promise', 4), ('cerveau', 5), ('autres', 6), ('dix', 7), ('envole', 8), ('c1', 9), ('push', 12), ('c2', 13), ('c3', 15), ('ouvre', 17), ('g1', 18), ('g2', 19), ('g3', 20), ('g4', 22), ('save', 23), ('question', 24), ('outro', 26)]
