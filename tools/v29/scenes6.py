# Scènes de l'épisode 6 « les familles olfactives » (toutes nouvelles) : flacon ≠ fougère, aiguille d'odeur, éventail de 7 cartes, donne des cartes,
# une grande carte illustrée par famille (verre qui pétille, champ de fleurs, forêt en parallaxe, dunes, lavande + botte de foin, sous-bois sous la pluie,
# cuir cousu), guirlande de jasmin, cernes de bois, éclipse, tableau à palettes 1882, buzzer, plan de métro des familles, machine à sous, deux nuages qui se croisent.
import sys, math, random
import numpy as np
for v in ('v23', 'v25', 'v26', 'v28'): sys.path.insert(0, '/home/claude/amd-videos/tools/' + v)
import explain as E
from explain import *
from scenes3 import wt, punch, mix, fade
from scenes4 import big, vapo, RED, PAPER, DARK
from scenes5 import C, smooth, flac, cap_, mist
FERN, WHITE = (112, 158, 92), (255, 252, 244)
FAM = [('hespéridé', (214, 196, 60)), ('floral', (222, 112, 140)), ('boisé', (146, 98, 62)), ('ambré', (224, 140, 52)), ('fougère', (138, 116, 190)), ('chypré', (84, 122, 78)), ('cuir', (128, 66, 44))]
sin, cos, pi = math.sin, math.cos, math.pi
def k_(gt, t0, d=.35): return back((gt - t0) / d) if gt > t0 else 0

# ---------- grande carte « famille » ----------
CX0, CY0, CX1, CY1 = 100, 260, 980, 1400
def grad(c0, c1):
    k = ('grad6', c0, c1)
    if k not in E._S:
        w, h = (CX1 - CX0) * 2, (CY1 - CY0) * 2; u = np.linspace(0, 1, h)[:, None, None]; a = np.array(c0) * (1 - u) + np.array(c1) * u
        E._S[k] = Image.fromarray(np.repeat(a, w, 1).astype(np.uint8), 'RGB').convert('RGBA')
    return E._S[k]
def cmask():
    if 'cm6' not in E._S:
        m = Image.new('L', ((CX1 - CX0) * 2, (CY1 - CY0) * 2), 0); ImageDraw.Draw(m).rounded_rectangle([4, 4, m.width - 5, m.height - 5], 120, fill=255); E._S['cm6'] = m
    return E._S['cm6']
def card(img, gt, t, n, name, c0, c1, draw, labels):
    c = C(CX0, CY0, CX1, CY1); c.L.paste(grad(c0, c1), (0, 0)); draw(c, c.d); over(c, lambda o: o.rr(CX0, CY0, CX1, 444, 0, (16, 11, 12), a=120))
    c.L.putalpha(cmask()); c.d.rounded_rectangle([10, 10, c.L.width - 11, c.L.height - 11], 112, outline=GOLD + (255,), width=12)
    for s, t0, x, y in labels:   # étiquettes qui sautent au moment du mot
        q = k_(gt, t0, .3)
        if q > .05:
            f = font(SERIF_I, int(76 * min(1, q) * 2)); w = f.getlength(s) / 4 + 34; h = 56 * min(1, q); c.rr(x - w, y - h, x + w, y + h, h, (18, 13, 13), a=225, ol=GOLD, w=2); c.t(s, SERIF_I, int(76 * min(1, q)), x, y - 50 * min(1, q), IVORY)
    c.el(192, 352, 58, c=INK, ol=GOLD, w=4); c.t(str(n), SANS_B, 74, 192, 298, GOLD)
    f = font(SERIF, 224); s = min(112, int(112 * 1160 / max(1, f.getlength(name)))); c.t(name, SERIF, s, 590, 352 - s * .64, WHITE)
    c.to(img)
def over(c, fn):   # dessin semi-transparent fondu proprement dans la carte
    o = C(CX0, CY0, CX1, CY1); fn(o); c.L.alpha_composite(o.L)
def slice_(c, x, y, r, rind, pulp, rot=0):
    c.el(x, y, r, c=rind); c.el(x, y, r * .88, c=(255, 250, 226)); 
    for i in range(8):
        a = rot + i * pi / 4; P = lambda rr, b: (x + cos(a + b) * rr, y + sin(a + b) * rr); c.po(smooth([P(r * .12, pi / 8), P(r * .74, .08), P(r * .8, pi / 8), P(r * .74, pi / 4 - .08)], 5, True), pulp)
def flower(c, x, y, r, k, col, n=5, mid=(250, 206, 90), rot=0, w=.42):
    if k <= .03: return
    r *= k
    for i in range(n):
        a = rot + i * 2 * pi / n; u, v = (cos(a), sin(a)), (-sin(a), cos(a)); P = lambda f, s: (x + (u[0] * f + v[0] * s) * r, y + (u[1] * f + v[1] * s) * r)
        c.po(smooth([P(.05, 0), P(.55, -w), P(1, -.06), P(1, .06), P(.55, w)], 6, True), mix(col, DARK, .06 * (i % 2)), ol=mix(col, DARK, .22), w=2)
    c.el(x, y, r * .2, c=mid)
def rosette(c, x, y, r, k, col):
    if k <= .03: return
    r *= k
    for j, f in enumerate((1, .8, .6, .4, .2)):
        for i in range(5): a = i * 2 * pi / 5 + j * .63; c.el(x + cos(a) * r * f * .45, y + sin(a) * r * f * .45, r * f * .55, c=mix(col, (110, 24, 50), .16 * j + .05 * (i % 2)))
def frond(c, x, y, h, lean, k, col, sway=0, n=15):   # fronde de fougère qui se déroule
    pts = []; a = -pi / 2 + lean; px, py = x, y; m = 26
    for i in range(m): u = i / m; b = a + lean * u * 1.3 + sway * u + (1 - k) * 5 * max(0, u - .35 * k) ** 1.2; px += cos(b) * h / m * (.5 + .5 * k); py += sin(b) * h / m * (.5 + .5 * k); pts.append((px, py, b))
    c.ln([(p[0], p[1]) for p in pts], mix(col, DARK, .35), max(3, h * .012))
    for i in range(3, m - 1):
        u = i / m; L = h * .27 * sin(pi * min(1, .16 + u * .86)) ** .8 * k; qx, qy, b = pts[i]
        for s in (-1, 1):
            e = b + s * 1.12; ex, ey = qx + cos(e) * L, qy + sin(e) * L; nx, ny = -sin(e), cos(e); pp = [(qx, qy)]
            for z in (range(1, 7)): v = z / 7; w = h * .024 * (1 - v * .75) * (1.25 if z % 2 else .55); pp.append((lerp(qx, ex, v) + nx * w, lerp(qy, ey, v) + ny * w))
            pp.append((ex, ey))
            for z in range(6, 0, -1): v = z / 7; w = h * .024 * (1 - v * .75) * (1.25 if z % 2 else .55); pp.append((lerp(qx, ex, v) - nx * w, lerp(qy, ey, v) - ny * w))
            c.po(pp, mix(col, WHITE, .14 if s > 0 else 0))

# ================= SCÈNES =================
def s_hook(img, gt):
    tp = wt(1, 'pas') - .1; e = ease((gt - tp) / .3); put(img, txt('LES PARFUMS FOUGÈRE', SANS_B, 74, IVORY, 3), 540, 320, 1, punch(gt, 0, .04)); big(img, gt, tp, 'ne sentent pas la fougère ?!', 440, 90, RED)
    put(img, glow(380, FERN, .75), 790, 960, 1 - .6 * e); put(img, glow(330, GOLD, .5), 270, 1000); c = C(440, 500, W, 1420); col = mix(FERN, (112, 106, 100), e); g = .45 + .55 * ease((gt + .5) / 1.0)
    for l, h in ((-.5, 500), (.36, 470), (-.06, 730)): frond(c, 775, 1390, h, l * .8, g, mix(col, INK, .18 if h < 600 else 0), .06 * sin(gt * 3 + l * 4) + .12 * e * (1 if l > 0 else -1))
    c.to(img); put(img, flac(.88, .74, gt, 'FOUGÈRE'), 270, 1000 + 10 * sin(gt * 3))
    if e > 0:
        q = 1 + 1.2 * (1 - e); c = C(340, 740, 740, 1140); c.el(540, 940, 150, c=(20, 14, 14), ol=RED, w=10); [c.ln([(470, 940 + y), (610, 940 + y)], RED, 24) for y in (-34, 34)]; c.ln([(590, 835), (490, 1045)], RED, 24); c.to(img, e, sc=q)

def s_odeur(img, gt):
    t = T(2); tp = wt(2, 'presque') - .1; cap_(img, gt, t - .25, 'LA PLANTE', 315, 54); big(img, gt, tp, "presque pas d'odeur", 435, 112); c = C(100, 520, 980, 1400); cx, cy = 540, 1060
    for i in range(41):
        u = i / 40; a = pi + u * pi; r0 = 330 if i % 5 else 300; c.ln([(cx + cos(a) * r0, cy + sin(a) * r0), (cx + cos(a) * 385, cy + sin(a) * 385)], mix((120, 170, 96), RED, u), 7)
    u = .05 + .035 * sin(gt * 13) + .32 * max(0, 1 - abs((gt - t - .15) / .4)); a = pi + u * pi; c.ln([(cx, cy), (cx + cos(a) * 300, cy + sin(a) * 300)], IVORY, 11, cap=True); c.el(cx, cy, 40, c=GOLD, ol=GOLD_D, w=6)
    c.t('0', SANS_B, 58, 180, 1085, IVORY); c.t('FORT', SANS_B, 50, 890, 1090, RED); c.t('ODEUR', SANS_M, 44, 540, 820, (190, 176, 160)); frond(c, 540, 1400, 270, -.12 + .1 * sin(gt * 4), 1, FERN); c.to(img, ease((gt - t + .25) / .25))

def back_card(col, w=250, h=380, name=None, num=None):
    k = ('bc6', col, w, h, name)
    if k not in E._S:
        c = C(0, 0, w + 20, h + 20); c.rr(10, 10, w + 10, h + 10, 30, col, ol=GOLD, w=5); c.rr(26, 26, w - 6, h - 6, 20, ol=mix(col, WHITE, .4), w=2); X, Y = w / 2 + 10, h / 2 + 10
        if name:
            c.el(X, Y - 34, 60, c=INK, ol=GOLD, w=3); c.t(str(num), SANS_B, 74, X, Y - 90, GOLD); c.t(name, SERIF_I, min(56, int(56 * (w - 34) * 2 / font(SERIF_I, 112).getlength(name))), X, Y + 62, WHITE)
        else:
            for r in (92, 66, 40): c.po([(X, Y - r * 1.4), (X + r, Y), (X, Y + r * 1.4), (X - r, Y)], mix(col, WHITE if r == 66 else INK, .3), ol=GOLD, w=2)
        E._S[k] = c.spr()
    return E._S[k]
def s_promise(img, gt):
    t = T(3); tq = wt(3, 'trois') - .1; tr = wt(3, 'trouves') - .1; cap_(img, gt, t - .25, "RESTE JUSQU'À LA FIN", 310, 52); big(img, gt, tq, '3 questions', 435, 150); o = k_(gt, t - .2, .6); put(img, glow(430, GOLD, .5), 540, 1000)
    for i, (n, col) in enumerate(FAM):   # éventail dans la main
        a = (i - 3) * 11.5 * o + 1.5 * sin(gt * 3 + i); up = 60 * max(0, sin(gt * 5 - i * .8)) * clamp((gt - t - .4) * 3); L = back_card(col); r = math.radians(a); R = 560 + up; x, y = 540 + sin(r) * R, 1490 - cos(r) * R
        put(img, L.rotate(-a, resample=Image.BICUBIC, expand=True), x, y, 1, .92)
    put(img, txt('trouve ta famille', SERIF_I, 92, IVORY), 540, 1355, ease((gt - tr) / .25), punch(gt, tr, .1))

def s_seven(img, gt):
    t = T(4); ts = wt(4, 'sept') - .1; big(img, gt, ts, '7 grandes familles', 345, 122); t0 = t - .1; dt = (TE(4) - t) / 8
    for i, (n, col) in enumerate(FAM):
        u = ease((gt - t0 - i * dt) / .32); x = 540 + ((i - 1.5) * 246 if i < 4 else (i - 5) * 246); y = 690 if i < 4 else 1120
        if u > 0: put(img, back_card(col, name=n, num=i + 1).rotate(-220 * (1 - u) + 2 * sin(gt * 2 + i), resample=Image.BICUBIC, expand=True), lerp(540, x, u), lerp(1700, y, u), 1, .93)

def s_hesp(img, gt):
    A = [wt(5, w) - .15 for w in ('citron', 'orange', 'bergamote')]; tf = wt(5, 'pétille') - .15
    def dr(c, d):
        rg = random.Random(3)
        over(c, lambda o: [o.po([(540, 960), (540 + cos(a) * 1200, 960 + sin(a) * 1200), (540 + cos(a + .26) * 1200, 960 + sin(a + .26) * 1200)], (238, 214, 96), 60) for a in (i * pi / 6 + gt * .25 for i in range(12))])
        lv = 830; over(c, lambda o: (o.po([(330, 640), (750, 640), (700, 1310), (380, 1310)], (255, 255, 255), 50), o.po([(330 + 15, lv)] + [(345 + i * 390 / 20, lv + 7 * sin(gt * 9 + i)) for i in range(21)] + [(735, lv), (694, 1296), (386, 1296)], (246, 196, 50), 225)))
        for (tw, x, y, rd, pp) in zip(A, (450, 630, 520), (1180, 1080, 930), ((236, 206, 44), (240, 138, 40), (150, 176, 60)), ((250, 226, 96), (250, 168, 66), (206, 218, 120))):
            u = (gt - tw) / .4
            if u > 0: b = clamp(u); slice_(c, x, lerp(420, y, b * b) + (10 * sin(gt * 3 + x) if u > 1 else 0), 98, rd, pp, gt * 1.2 + x)
            if 1 < u < 2.2:
                for j in range(9): q = u - 1; a = -pi / 2 + (j - 4) * .24; c.el(x + cos(a) * 330 * q, lv + sin(a) * 330 * q + 330 * q * q, 13 * (1.2 - q), c=(255, 236, 140))
        fz = clamp((gt - tf) * 4)
        for i in range(70): v = (rg.random() + gt * (.5 + rg.random() * .6)) % 1; x = 400 + rg.random() * 280; y = 1290 - v * (460 + 330 * fz * (i % 2)); x += 10 * sin(gt * 6 + i) + (x - 540) * (.9 * max(0, lv - y) / 330); c.el(x, y, 5 + i % 4 * 3, ol=WHITE, w=3)
        c.ln([(330, 640), (380, 1310), (700, 1310), (750, 640)], WHITE, 9); over(c, lambda o: o.ln([(372, 700), (404, 1120)], WHITE, 7, a=120))
    card(img, gt, T(5), 1, 'hespéridés', (120, 128, 34), (54, 66, 26), dr, [('citron', A[0], 250, 560), ('orange', A[1], 800, 560), ('bergamote', A[2], 540, 1235)] )

def s_floral(img, gt):
    t = T(6); tr, tj, tv = (wt(6, w) - .15 for w in ('rose', 'jasmin', 'vaste')); GR = (86, 126, 70)
    def dr(c, d):
        c.el(800, 610, 90, c=(255, 226, 190)); rg = random.Random(7); far = ease((gt - tv) / .6)
        c.el(300, 1500, 900, 620, c=(92, 92, 74))
        for i in range(64):   # champ au loin, qui se remplit sur « la plus vaste »
            x = 110 + rg.random() * 860; yy = 920 + rg.random() * 130; k = clamp(far * 1.8 - rg.random() * .8); col = ((240, 150, 170), (252, 240, 226), (236, 110, 130), (246, 200, 120))[i % 4]; flower(c, x, yy, 34, k, col, 5, rot=i)
        c.el(760, 1640, 1000, 600, c=(66, 84, 58))
        for i, x in enumerate((195, 330, 470, 610, 745, 875)):
            ro = i % 2 == 0; tb = tr if ro else tj; g = ease((gt - t + .2 - i * .05) / .5); top = 1390 - (330 + 70 * (i * 7 % 3)) * g; sw = 14 * sin(gt * 2.4 + i); c.ln(smooth([(x, 1420), (x - 12, (1420 + top) / 2), (x + sw, top)]), GR, 11)
            for s in (-1, 1): yb = lerp(1400, top, .4 + .12 * s); c.po(smooth([(x - 6, yb), (x + s * 42, yb - 42), (x + s * 88, yb - 40), (x + s * 48, yb - 6)], 6, True), GR)
            k = k_(gt, tb + (i // 2) * .1, .4)
            if k <= .03: c.el(x + sw, top, 20, 28, c=(232, 90, 120) if ro else WHITE)
            elif ro: rosette(c, x + sw, top, 92, k, (236, 96, 124))
            else: flower(c, x + sw, top, 96, k, WHITE, 5, rot=.3 * i + .1 * sin(gt * 2), w=.3)
    card(img, gt, t, 2, 'floraux', (180, 92, 122), (84, 52, 74), dr, [('rose', tr, 300, 620), ('jasmin', tj, 560, 760), ('la plus vaste', tv, 640, 560)])

def s_jasmin(img, gt):
    t = T(7); td = wt(7, 'Divin') - .1; big(img, gt, td, 'Divin Jasmin', 345, 140); cap_(img, gt, td + .1, 'FLORAL · EAU DE PARFUM', 455, 42, IVORY, 5); put(img, glow(430, (255, 214, 220), .5), 540, 950); u = ease_io((gt - t + .25) / 1.1); pts = []
    for i in range(121): v = i / 120; a = v * 4.6 * pi + 3.2; pts.append((540 + cos(a) * (290 - 60 * v), 1330 - 760 * v + sin(a) * 46, sin(a), v))
    for front in (0, 1):   # guirlande qui s'enroule derrière puis devant le flacon
        c = C(160, 480, 920, 1410); m = int(120 * u)
        for i in range(m):
            if (pts[i][2] > 0) == bool(front): c.ln([pts[i][:2], pts[i + 1][:2]], (96, 138, 78), 9, cap=True)
        for i in range(4, m, 9):
            if (pts[i][2] > 0) == bool(front):
                x, y = pts[i][:2]; c.po(smooth([(x, y), (x + 30, y + 14), (x + 62, y + 44), (x + 18, y + 40)], 5, True), (112, 156, 88)); flower(c, x, y, 58, clamp((u * 120 - i) / 14), WHITE, 5, rot=i, w=.3)
        c.to(img)
        if not front: put(img, flac(1.02, .72, gt, 'DIVIN JASMIN'), 540, 940, ease((gt - t + .3) / .25))

def s_bois(img, gt):
    t = T(8); W3 = [wt(8, w) - .15 for w in ('cèdre', 'santal', 'vétiver')]
    def dr(c, d):
        c.el(600, 700, 250, c=(226, 178, 110), a=255); c.el(600, 700, 180, c=(246, 214, 150))
        for j, (n, sp, w, col, g) in enumerate(((9, 40, 34, (122, 86, 60), 1180), (7, 90, 56, (84, 56, 40), 1250), (4, 190, 96, (48, 32, 26), 1330))):
            step = 1300 / n
            for i in range(n):
                x = (i * step + 70 * ((i * 5 + j) % 3) - gt * sp) % 1300 - 60; c.po([(x - w * .42, 380), (x + w * .42, 380), (x + w * .55, g - 40), (x + w * .95, g + 40), (x - w * .95, g + 40), (x - w * .55, g - 40)], col)
                for q in range(4): yy = 450 + q * 170 + 40 * (i % 3); s = 1 if (q + i) % 2 else -1; c.ln([(x, yy), (x + s * w * 1.7, yy - w * .9)], col, w * .11, cap=True); c.el(x + s * w * 2.0, yy - w * 1.05, w * 1.0, w * .5, c=mix((70, 98, 62), col, .25 + .25 * j))
                if j == 2: [c.ln(smooth([(x + dx, 600 + q * 160), (x + dx + 9, 660 + q * 160), (x + dx - 5, 720 + q * 160)]), (84, 60, 46), 4) for q in range(4) for dx in (-22, 14)]
            c.po([(90, g)] + [(90 + i * 90, g + 14 * sin(i * 1.7 + j)) for i in range(11)] + [(990, 1410), (90, 1410)], mix(col, (54, 62, 40), .5))
        over(c, lambda o: [o.po([(x, 380), (x + 90, 380), (x - 160, 1400), (x - 330, 1400)], (255, 222, 160), 44) for x in (330 + i * 230 + 20 * sin(gt) for i in range(3))])
    card(img, gt, t, 3, 'boisés', (184, 128, 78), (70, 46, 36), dr, [('cèdre', W3[0], 300, 640), ('santal', W3[1], 740, 830), ('vétiver', W3[2], 400, 1030)])

def s_imag(img, gt):
    t = T(9); ti = wt(9, 'Imagination') - .1; tf = wt(9, 'frais') - .2; td = wt(9, 'décante') - .1; big(img, gt, ti, 'Imagination', 345, 150); put(img, txt('un boisé frais', SERIF_I, 84, IVORY), 540, 1365, ease((gt - tf) / .25), punch(gt, tf, .1)); c = C(100, 480, 980, 1320); u = ease((gt - t + .25) / 1.0)
    for j in range(13, 0, -1):   # cernes de l'arbre qui poussent
        r = 32 * j * u; c.po([(540 + cos(a) * r * (1 + .03 * sin(3 * a + j) + .02 * sin(5 * a)), 895 + sin(a) * r * .98 * (1 + .03 * sin(3 * a + j))) for a in (i * pi / 40 + gt * .06 for i in range(80))], (74, 48, 34) if j == 13 else ((206, 158, 104) if j % 2 else (178, 128, 80)))
    c.to(img); put(img, glow(300, INK, .9), 540, 910); vapo(img, 540, 905 + (1 - ease((gt - t + .2) / .35)) * 500, 1.02, .8, gt, label='IMAGINATION', sub='décante 50 ml')
    if gt > td: q = punch(gt, td, .3); L = txt('DÉCANTE 50 ML', SANS_B, 50, INK, 3); c = C(300, 440, 780, 540); c.rr(320, 446, 760, 530, 42, GOLD); c.to(img, 1, sc=q); put(img, L, 540, 488, 1, q * .92)

def s_ambre(img, gt):
    t = T(10); W3 = [wt(10, w) - .15 for w in ('vanille', 'résines', 'épices')]; te = wt(10, 'enveloppe') - .25
    def dr(c, d):
        sy = 800 + 25 * (gt - t)
        for j in range(5, 0, -1): c.el(540, sy, 150 + 62 * j + 14 * sin(gt * 3 - j), c=mix((250, 190, 90), (196, 84, 44), j / 6))
        c.el(540, sy, 158, c=(255, 232, 170))
        for j, (y, col) in enumerate(((1010, (176, 84, 48)), (1110, (140, 62, 40)), (1230, (96, 42, 32)))):
            pt = [(90 + i * 45, y + 58 * sin(i * .33 + j * 2.1 + gt * .12 * (j + 1)) + 20 * sin(i * .7 + j)) for i in range(21)]; c.po(pt + [(990, 1410), (90, 1410)], col); c.ln(pt, mix(col, (255, 200, 120), .45), 5)
        rg = random.Random(5); [c.el(100 + (rg.random() * 900 + gt * 60) % 900, 460 + rg.random() * 800 + 12 * sin(gt * 2 + i), 3 + i % 3 * 2, c=(255, 216, 140), a=200) for i in range(40)]
        e = clamp((gt - te) / .8)
        if e > 0:   # rubans chauds qui enveloppent
            for j in range(4): p = [(90 + i * 24, 620 + j * 190 + 70 * sin(i * .24 + gt * 3 + j * 1.5)) for i in range(int(38 * e))]; (c.ln(p, mix((255, 206, 120), (240, 130, 70), j / 4), 17, a=215, cap=True) if len(p) > 1 else None)
    card(img, gt, t, 4, 'ambrés', (150, 66, 44), (96, 40, 32), dr, [('vanille', W3[0], 290, 600), ('résines', W3[1], 770, 720), ('épices', W3[2], 400, 1060), ('ça enveloppe', te, 610, 1240)])

def s_amberk(img, gt):
    t = T(11); ta = wt(11, 'Amber') - .1; big(img, gt, ta, 'Amber K', 345, 160); cap_(img, gt, ta + .1, 'AMBRÉ · EAU DE PARFUM', 460, 42, IVORY, 5); c = C(0, 500, W, 1420); u = ease((gt - t + .2) / .5)
    for i in range(48):   # couronne d'éclipse
        a = i * pi / 24 + gt * .15; r = (350 + 60 * sin(gt * 5 + i * 2.3) + (60 if i % 4 == 0 else 0)) * u; c.po([(540 + cos(a - .05) * 285, 950 + sin(a - .05) * 285), (540 + cos(a) * r, 950 + sin(a) * r), (540 + cos(a + .05) * 285, 950 + sin(a + .05) * 285)], (250, 166, 70), 210)
    c.el(540, 950, 300, c=(255, 206, 120)); c.el(540, 950, 284, c=(36, 20, 16)); put(img, glow(470, (240, 140, 60), .9), 540, 950, u); c.to(img, ease((gt - t + .3) / .2)); put(img, flac(.92, .75, gt, 'AMBER K'), 540, 945, ease((gt - t + .25) / .25), .8 + .2 * k_(gt, t - .2, .4))

def s_foug(img, gt):
    t = T(12); tl, tm, tf = wt(12, 'lavande') - .15, wt(12, 'mousse') - .15, wt(12, 'foin') - .25
    def dr(c, d):
        c.el(760, 640, 86, c=(255, 226, 176)); c.po([(90, 850), (260, 760), (430, 830), (640, 730), (830, 820), (990, 760), (990, 900), (90, 900)], (96, 84, 136)); hz = 860; c.po([(90, hz), (990, hz), (990, 1410), (90, 1410)], (88, 104, 66))
        for r in range(-7, 8):   # rangs de lavande en perspective, qui défilent
            for j in range(16):
                z = ((j + gt * 1.6) % 16) / 16; q = z ** 2.2; y = hz + 8 + q * 560; x = 540 + r * (26 + 210 * q); s = 6 + 60 * q
                if 60 < x < 1020: c.el(x + 5 * sin(gt * 3 + j + r), y, s * .55, s, c=mix((120, 92, 190), (186, 152, 236), ((j * 7 + r) % 5) / 5))
        u = (gt - tf) / 1.3
        if u > 0:   # botte de foin qui roule
            x = lerp(1150, 610, ease(u)); y = 1130; a = -(1150 - x) / 150; c.el(x, y, 172, c=(196, 150, 66)); c.el(x, y, 150, c=(228, 186, 92)); pt = [(x + cos(a + i * .3) * i * 2.6, y + sin(a + i * .3) * i * 2.6) for i in range(56)]; c.ln(pt, (178, 130, 56), 7)
            for i in range(18): b = a + i * .35; c.ln([(x + cos(b) * 160, y + sin(b) * 160), (x + cos(b + .06) * 192, y + sin(b + .06) * 192)], (228, 186, 92), 5)
    card(img, gt, t, 5, 'fougères', (142, 116, 180), (60, 62, 60), dr, [('lavande', tl, 300, 590), ('mousse de chêne', tm, 530, 735), ('foin coupé', tf + .2, 380, 1310)])

def s_1882(img, gt):
    t = T(13); ty = wt(13, '1882'); tr = wt(13, 'Fougère') - .1; cap_(img, gt, t - .25, 'LE NOM VIENT D\'UN PARFUM DE', 320, 46, IVORY, 5); u = clamp((gt - t + .1) / (ty - t + .35)); yr = int(round(lerp(2026, 1882, ease_io(u)))); c = C(60, 430, 1020, 900); c.rr(70, 440, 1010, 890, 40, (30, 24, 24), ol=GOLD_D, w=6)
    for j, ch in enumerate(str(yr)):   # tableau à palettes
        x = 195 + j * 230; c.rr(x - 102, 490, x + 102, 840, 20, (54, 44, 42)); jit = 0 if u >= 1 or j < 2 else 12 * sin(gt * 60 + j); c.t(ch, SANS_B, 270, x, 462 + jit, IVORY if u < 1 else GOLD); c.ln([(x - 102, 665), (x + 102, 665)], (20, 15, 15), 6)
        if u < 1 and j > 1: h = 175 * abs(cos(gt * 26 + j)); c.po([(x - 102, 665), (x + 102, 665), (x + 96, 665 - h), (x - 96, 665 - h)], (74, 60, 56), 235)
        [c.rr(x + s * 108 - 8, 640, x + s * 108 + 8, 690, 5, GOLD_D) for s in (-1, 1)]
    c.to(img, ease((gt - t + .25) / .2)); k = k_(gt, tr, .4)
    if k > .05:
        c = C(110, 930, 970, 1400); c.rr(130, 960, 950, 1370, 14, (236, 222, 190), ol=(120, 84, 44), w=5); c.rr(152, 982, 928, 1348, 8, ol=(150, 108, 60), w=3); f = 'Fougère Royale'; c.t(f, SERIF_I, 104, 540, 1040, (62, 44, 30)); c.t('LE PREMIER DU GENRE', SANS_M, 40, 540, 1235, (120, 84, 44))
        for s in (-1, 1): c.ln(smooth([(540 + s * 40, 1205), (540 + s * 130, 1190), (540 + s * 220, 1212), (540 + s * 310, 1198)]), (150, 108, 60), 4); frond(c, 540 + s * 340, 1335, 120, s * .15, 1, (110, 124, 74))
        c.to(img, clamp(k * 2), sc=max(.05, k))

def s_chypre(img, gt):
    t = T(14); W3 = [wt(14, w) - .15 for w in ('bergamote', 'patchouli', 'mousse')]; ts = wt(14, 'sous') - .15
    def dr(c, d):
        for i, (x, w) in enumerate(((170, 70), (420, 44), (690, 58), (900, 90))): c.po([(x - w / 2, 380), (x + w / 2, 380), (x + w * .8, 1200), (x - w * .8, 1200)], (44, 52, 40))
        over(c, lambda o: o.po([(420, 380), (560, 380), (860, 1400), (300, 1400)], (206, 226, 150), 60))
        for x, y, h, l in ((210, 1230, 330, -.3), (330, 1240, 260, .35), (850, 1240, 360, .3), (720, 1250, 260, -.3)): frond(c, x, y, h, l, 1, (74, 112, 66), .05 * sin(gt * 2.4 + x))
        for x, y, rx, ry, col in ((230, 1330, 300, 150, (66, 96, 52)), (820, 1340, 320, 160, (76, 108, 56)), (540, 1410, 420, 120, (92, 126, 62))): c.el(x, y, rx, ry, c=col); rg = random.Random(x); [c.el(x + rx * .92 * cos(a), y + ry * .92 * sin(a), 14 + rg.random() * 12, c=mix(col, (150, 184, 90), rg.random() * .5)) for a in (pi + rg.random() * pi for _ in range(34))]
        g = ease((gt - W3[2] + .1) / .5)
        for x, y, s in ((430, 1250, 1), (520, 1290, .7), (660, 1260, .85)):   # champignons qui poussent
            q = s * g
            if q > .05: c.rr(x - 20 * q, y - 90 * q, x + 20 * q, y + 30, 12 * q, (232, 218, 192)); c.d.pieslice(sum(c.p([(x - 82 * q, y - 165 * q), (x + 82 * q, y - 15 * q)]), ()), 180, 360, fill=(176, 92, 60, 255)); [c.el(x + dx * q, y - dy * q, 9 * q, c=(246, 230, 206)) for dx, dy in ((-34, 112), (6, 138), (40, 108))]
        rg = random.Random(9)
        RN = [(100 + rg.random() * 900, 380 + (rg.random() * 1000 + gt * 900) % 1000) for _ in range(60)]; over(c, lambda o: [o.ln([(x, y), (x - 8, y + 44)], (200, 220, 210), 3, a=130) for x, y in RN])
    card(img, gt, t, 6, 'chyprés', (70, 92, 62), (28, 40, 30), dr, [('bergamote', W3[0], 340, 590), ('patchouli', W3[1], 730, 720), ('mousse', W3[2], 360, 860), ('sous-bois', ts, 660, 1010)])

def s_cuir(img, gt):
    t = T(15); a1, a2, a3 = (wt(15, w) - .15 for w in ('secs', 'fumés', 'rares')); u = clamp((gt - t + .2) / (TE(15) - t + .2))
    def dr(c, d):
        if 'lea6' not in E._S:
            rg = np.random.default_rng(4); n = rg.random((286, 220)); im = Image.fromarray((n * 255).astype(np.uint8)).resize((c.L.width, c.L.height), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)); E._S['lea6'] = im.point(lambda v: int(clamp((v - 128) / 60 + .4) * 90))
        sh = Image.new('RGBA', c.L.size, (30, 12, 8, 255)); sh.putalpha(E._S['lea6']); c.L.alpha_composite(sh); c.rr(190, 520, 890, 1310, 60, (156, 88, 54)); c.rr(190, 520, 890, 1310, 60, ol=(74, 36, 24), w=6); s2 = sh.copy(); s2.putalpha(E._S['lea6'].point(lambda v: v // 2)); c.L.alpha_composite(s2)
        P = []; x0, y0, x1, y1 = 224, 554, 856, 1276
        for (ax, ay), (bx, by) in zip(((x0, y0), (x1, y0), (x1, y1), (x0, y1)), ((x1, y0), (x1, y1), (x0, y1), (x0, y0))): n = int(math.hypot(bx - ax, by - ay) / 44); P += [(lerp(ax, bx, i / n), lerp(ay, by, i / n), (bx - ax) / math.hypot(bx - ax, by - ay), (by - ay) / math.hypot(bx - ax, by - ay)) for i in range(n)]
        m = int(len(P) * u)
        for x, y, dx, dy in P[:m]: c.ln([(x + dx * 5, y + dy * 5), (x + dx * 31, y + dy * 31)], (250, 220, 160), 9, cap=True)
        if m < len(P): x, y, dx, dy = P[m]; h = 40 * abs(sin(gt * 16)); c.ln([(x, y), (x + 130, y - 130 - h)], (226, 226, 230), 9, cap=True); c.ln(smooth([(x + 130, y - 130 - h), (x + 60, y - 210), (x - 40, y - 60), (x, y)]), (250, 220, 160), 4)
        f = clamp((gt - a2) / .4)
        if f > 0:
            for j in range(5): v = (gt * .35 + j * .2) % 1; L6 = C(CX0, CY0, CX1, CY1); L6.ln(smooth([(340 + j * 100 + 46 * sin(q * .9 + gt * 2 + j), 1230 - v * 200 - q * 75) for q in range(7)]), (236, 220, 206), 16, a=int(200 * f * (1 - v)), cap=True); m6 = L6.L.getchannel('A').resize((L6.L.width // 4, L6.L.height // 4), Image.BOX).filter(ImageFilter.GaussianBlur(4)).resize(L6.L.size, Image.BILINEAR); s6 = Image.new('RGBA', L6.L.size, (240, 226, 214, 0)); s6.putalpha(m6); c.L.alpha_composite(s6)
    card(img, gt, t, 7, 'cuirs', (112, 58, 38), (66, 32, 24), dr, [('secs', a1, 390, 690), ('fumés', a2, 660, 890), ('plutôt rares', a3, 520, 1100)])

def s_buzz(img, gt):
    t = T(16); tq = wt(16, 'trois') - .1; cap_(img, gt, t - .25, 'MAINTENANT', 315, 54); big(img, gt, tq, 'tes 3 questions', 440, 134); p = clamp((gt - tq) / .08) * (1 - ease((gt - tq - .12) / .3)); c = C(0, 520, W, 1420); u = gt - tq
    if u > 0:
        for j in range(3): r = 200 + 900 * (u - j * .12); (c.el(540, 1000, r, r * .8, ol=mix(RED, INK, r / 900), w=8) if 200 < r < 880 else None)
    c.el(540, 1240, 370, 120, c=(60, 48, 46), ol=GOLD_D, w=6); c.rr(200, 1130, 880, 1240, 40, (60, 48, 46)); c.el(540, 1130, 340, 108, c=(84, 68, 64), ol=GOLD, w=5); y = 1070 + 60 * p; c.rr(290, y - 60, 790, 1130, 30, (150, 40, 38)); c.el(540, 1130, 250, 80, c=(150, 40, 38)); c.d.pieslice(sum(c.p([(290, y - 250), (790, y + 130)]), ()), 180, 360, fill=(232, 74, 66, 255)); c.el(540, y - 60, 250, 78, c=(232, 74, 66)); c.el(440, y - 170, 60, 26, c=(255, 170, 160)); put(img, glow(420, RED, .8), 540, 960, .4 + .6 * p); c.to(img, ease((gt - t + .25) / .2)); put(img, txt('3', SANS_B, 170, WHITE), 540, y - 130)

ROWS = [(17, 'FRAÎCHEUR ?', (96, 190, 214), 560, ((0, 'Hespéridé'), (4, 'fougère'))), (18, 'DOUCEUR ?', (236, 130, 160), 850, ((1, 'Floral'), (3, 'ambré'))), (19, 'CARACTÈRE ?', (232, 150, 70), 1140, ((2, 'Boisé'), (5, 'chypré'), (6, 'cuir')))]
QK = {17: 'fraîcheur', 18: 'douceur', 19: 'caractère'}
def s_plan(img, gt):
    ts = T(20) - .15; t = T(17); put(img, txt('TU VEUX DE LA…' if gt < ts else 'ENREGISTRE', SANS_M, 50, IVORY if gt < ts else GOLD, 7), 540, 310, ease((gt - t + .25) / .2), punch(gt, ts, .2)); (big(img, gt, ts + .1, 'ton plan des familles', 405, 96) if gt > ts else None)
    c = C(40, 380, 1040, 1420)
    if gt > ts: c.rr(56, 470, 1024, 1406, 40, ol=mix(GOLD, WHITE, .5 + .5 * sin(gt * 9)), w=6)
    for r, (i, q, col, y, fs) in enumerate(ROWS):
        tq = wt(i, QK[i]) - .2; k = ease((gt - tq) / .3)
        if k <= 0:   # lignes à venir, en pointillé
            c.t('?', SANS_B, 58, 130, y - 40, (96, 82, 74)); [c.ln([(x, y + 110), (x + 34, y + 110)], (84, 70, 62), 10, cap=True) for x in range(110, 980, 72)]; continue
        act = gt > ts or r == 2 or gt < wt(ROWS[r + 1][0], QK[ROWS[r + 1][0]]) - .2; cc = col if act else mix(col, INK, .5)
        c.t(q, SANS_B, 58, 110 + font(SANS_B, 116).getlength(q) / 4, y - 40, cc if act else (150, 140, 130)); xs = [330, 760] if len(fs) == 2 else [220, 540, 860]; yl = y + 110; tt = [wt(i, w) - .1 for _, w in fs]; far = 110
        for x, z in zip(xs, tt): far = lerp(far, x, ease_io((gt - z + .2) / .28)) if gt > z - .2 else far
        far = max(far, 110); far = min(far + (150 if gt > tt[-1] + .25 else 0) * ease((gt - tt[-1] - .25) / .4), 985)
        c.ln([(110, y + 40), (110, yl), (far, yl)], cc, 16, cap=True)
        for (fi, w), x, z in zip(fs, xs, tt):
            s = k_(gt, z, .3)
            if s > .05: c.el(x, yl, 34 * s, c=WHITE, ol=FAM[fi][1], w=12); c.t(FAM[fi][0], SERIF_I, int(66 * min(1, s)), x, yl + 34, IVORY if act else (170, 160, 150))
        if act and gt < ts: c.rr(far - 46, yl - 26, far + 26, yl + 26, 18, GOLD, ol=INK, w=3); [c.rr(far - 36 + j * 20, yl - 14, far - 24 + j * 20, yl + 4, 3, INK) for j in range(3)]
    c.to(img)

def s_slot(img, gt):
    t, t2 = T(21), T(22) - .1; cap_(img, gt, t - .25, 'ET TOI,', 310, 54); big(img, gt, wt(21, 'quelle') - .15, "t'es quelle famille ?", 430, 112); c = C(80, 520, 1020, 1200); c.rr(120, 550, 900, 1130, 60, (120, 40, 40), ol=GOLD, w=10); [c.el(175 + i * 74.5, 598, 14, c=WHITE if int(gt * 8 + i) % 2 else GOLD) for i in range(10)]; c.rr(180, 650, 840, 1040, 30, (246, 238, 224))
    p = ease((gt - t) / .25) * (1 - ease((gt - t - .35) / .4)); c.rr(896, 840, 930, 900, 10, GOLD_D); yk = lerp(660, 990, p); c.ln([(925, 870), (965, yk)], (210, 204, 196), 14, cap=True); c.el(965, yk, 42, c=RED); done = gt > t2; v = 26 * (1 - (1 - clamp((gt - t) / (t2 - t))) ** 2.2); b = math.floor(v)
    for q in (-1, 0, 1):
        y = 845 + (q - (v - b)) * 210
        if done: break
        n, col = FAM[(b + q) % 7]; w = clamp(1.25 - abs(y - 845) / 200)
        if 690 < y < 1000: c.t(n, SERIF_I, 130, 510, y - 88, mix((226, 214, 196), col, w))
    if done: c.t('?', SERIF, 330, 510, 612, RED)
    c.rr(180, 650, 840, 1040, 30, ol=GOLD_D, w=8); c.po([(180, 818), (180, 872), (214, 845)], RED); c.po([(840, 818), (840, 872), (806, 845)], RED); c.to(img, ease((gt - t + .25) / .2)); put(img, txt('ÉCRIS TA FAMILLE', SANS_B, 88, GOLD, 3), 540, 1260, ease((gt - t2) / .2), punch(gt, t2, .12) * (1 + .015 * sin(gt * 9))); put(img, txt('juste un mot en commentaire', SERIF_I, 70, IVORY), 540, 1360, ease((gt - t2 - .15) / .2))

def s_outro(img, gt):
    t = T(23); tl = wt(23, 'layering') - .1; td = wt(23, 'deux') - .1; tm = wt(23, 'même') - .15; put(img, txt('ÉPISODE 7', SANS_M, 46, GOLD, 12), 540, 310, ease((gt - t + .3) / .2)); big(img, gt, tl, 'le layering', 425, 150); e = ease_io((gt - td) / .8); d = lerp(330, 165, e); A, B = (236, 120, 150), (240, 176, 80)
    for s, col in ((-1, A), (1, B)):
        for i in range(9): a = i * .7 + gt * .9 * s; put(img, glow(190, col, .5), 540 + s * d + cos(a) * 110, 900 + sin(a) * 110, .75)
    put(img, glow(250, WHITE, .9), 540, 900, .55 * e)
    for s, col in ((-1, A), (1, B)): L = Image.new('RGBA', (int(480 * .62), int(780 * .62)), (0, 0, 0, 0)); E.bottle(L, L.width / 2, L.height / 2 + 6, oil=.75, alc=0, s=.62, oil_col=col, t=gt); put(img, L.rotate(-s * 12 * e, resample=Image.BICUBIC, expand=True), 540 + s * lerp(330, 200, e), 900, ease((gt - t + .3) / .3))
    put(img, txt('+', SANS_B, 150, WHITE), 540, 885, ease((gt - td) / .2), punch(gt, td, .4)); big(img, gt, tm, 'en même temps ?!', 1330, 100, IVORY)

SC = {k[2:]: v for k, v in list(globals().items()) if k.startswith('s_')}
SECS = [('hook', 1), ('odeur', 2), ('promise', 3), ('seven', 4), ('hesp', 5), ('floral', 6), ('jasmin', 7), ('bois', 8), ('imag', 9), ('ambre', 10), ('amberk', 11), ('foug', 12), ('1882', 13), ('chypre', 14), ('cuir', 15), ('buzz', 16), ('plan', 17), ('slot', 21), ('outro', 23)]
