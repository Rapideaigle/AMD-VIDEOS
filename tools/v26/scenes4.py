# Scènes de l'épisode 4 « c'est quoi une décante ? » (toutes nouvelles) : flacon qui s'ouvre en deux et parfum qui change d'habit,
# mot DÉCANTE qui se remplit, cartes « ? », seringue de transvasement, portant à cintres, projecteur + notes, grille de pschitts,
# empreintes digitales, étagère de boutique, ticket de caisse, cloche de musée, itinéraire, calculatrice, page de site,
# viseur photo, vote 1 / 2, batterie qui se vide.
import sys, math, random
import numpy as np
sys.path.insert(0, '/home/claude/amd-videos/tools/v23'); sys.path.insert(0, '/home/claude/amd-videos/tools/v25')
import explain as E
from explain import *
from scenes3 import wt, punch, mix, lay, fade, header
AMB, RED, PAPER, DARK = (232, 164, 78), (235, 105, 95), (246, 238, 224), (40, 30, 30)

# ---------- objets ----------
def ctext(d, s, p, sz, x, y, c):
    f = font(p, sz); d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c)

def body(img, cx, cy, s, pts, top, fill, gt, alpha, extra, box, col=AMB, half=None):
    # verre (polygone) + liquide ondulant ; extra(d, S, X, Y) dessine col / bouchon / étiquette
    S = 2; w, h = int(box[0] * s) + 20, int(box[1] * s) + 20
    L = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); X = lambda v: (w / 2 + v * s) * S; Y = lambda v: (h / 2 + v * s) * S
    P = [(X(a), Y(b)) for a, b in pts]; m = Image.new('L', L.size, 0); ImageDraw.Draw(m).polygon(P, fill=255)
    bot = max(b for _, b in pts)
    if fill > 0:
        q = Image.new('RGBA', L.size, (0, 0, 0, 0)); dq = ImageDraw.Draw(q); yt = bot - (bot - top) * fill
        wv = [(i / 40 * w * S, Y(yt) + math.sin(i / 40 * 9 + gt * 2.4) * 5 * S * s) for i in range(41)]
        dq.polygon([(0, h * S)] + wv + [(w * S, h * S)], fill=col + (225,)); dq.line(wv, fill=(255, 224, 160, 255), width=int(4 * s * S) + 1)
        L.paste(q, (0, 0), Image.composite(q.getchannel('A'), Image.new('L', L.size, 0), m))
    d = ImageDraw.Draw(L); d.line(P + [P[0], P[1]], fill=IVORY + (225,), width=max(2, int(6 * s * S)), joint='curve')
    extra(d, S * s, X, Y)
    L = L.resize((w, h), Image.LANCZOS)
    if half: L = L.crop((0, 0, w // 2, h)) if half < 0 else L.crop((w // 2, 0, w, h)); cx += half * w / 4
    put(img, L, cx, cy, alpha)

def gold(d, x0, y0, x1, y1):
    for i in range(int(x1 - x0)):
        u = i / max(1, x1 - x0); k = .62 + .5 * math.sin(u * 3.14) + (.16 if .25 < u < .34 else 0)
        d.line([x0 + i, y0, x0 + i, y1], fill=tuple(min(255, int(c * k)) for c in GOLD) + (255,))

OPT = [(-120, -170), (120, -170), (200, -90), (200, 170), (140, 230), (-140, 230), (-200, 170), (-200, -90)]
def orig(img, cx, cy, s, fill, gt, alpha=1.0, half=None, tag=None, cap=True):   # flacon d'origine : grand octogone, bouchon taillé
    def ex(d, k, X, Y):
        gold(d, X(-52), Y(-212), X(52), Y(-170))
        st = [(X(a), Y(b)) for a, b in ((-62, -224), (-98, -290), (-52, -360), (52, -360), (98, -290), (62, -224))]
        if cap: d.polygon(st, fill=(112, 92, 62, 255)); d.line(st + [st[0]], fill=GOLD + (255,), width=max(2, int(5 * k)))
        for a in (-52, 0, 52) if cap else (): d.line([X(a), Y(-360), X(a * .5), Y(-224)], fill=(250, 224, 170, 150), width=max(1, int(2.5 * k)))
        for a, b, c, e in ((-120, -170, -140, 230), (120, -170, 140, 230)): d.line([X(a), Y(b), X(c), Y(e)], fill=IVORY + (70,), width=max(1, int(3 * k)))
        if tag: d.rectangle([X(-108), Y(-8), X(108), Y(84)], fill=PAPER + (250,)); ctext(d, tag, SANS_M, int(36 * k), X(0), Y(12), DARK)
    body(img, cx, cy, s, OPT, -160, fill, gt, alpha, ex, (440, 760), half=half)

VPT = [(-96, -190), (96, -190), (106, -176), (106, 290), (90, 306), (-90, 306), (-106, 290), (-106, -176)]
def vapo(img, cx, cy, s, fill, gt, alpha=1.0, label=None, sub=None, cap=True):   # vaporisateur simple
    def ex(d, k, X, Y):
        gold(d, X(-74), Y(-226), X(74), Y(-190))
        if cap: d.rectangle([X(-66), Y(-352), X(66), Y(-226)], fill=(38, 32, 32, 255), outline=GOLD + (255,), width=max(2, int(4 * k)))
        else: gold(d, X(-30), Y(-272), X(30), Y(-226)); gold(d, X(-46), Y(-316), X(46), Y(-272)); d.ellipse([X(-8), Y(-302), X(8), Y(-286)], fill=INK)
        if fill > 0: d.line([X(0), Y(-190), X(4), Y(280)], fill=(255, 255, 255, 70), width=max(1, int(6 * k)))
        if label:
            d.rectangle([X(-104), Y(-20), X(104), Y(150)], fill=PAPER + (255,)); ctext(d, label, SANS_B, int(26 * k), X(0), Y(18), DARK)
            if sub: ctext(d, sub, SANS_M, int(21 * k), X(0), Y(80), (140, 95, 40))
    body(img, cx, cy, s, VPT, -180, fill, gt, alpha, ex, (240, 760))

def drop(img, x, y, r, a=1.0, col=AMB):
    if a <= .01: return
    k = ('drop4', int(r), col)
    if k not in E._S:
        n = int(r * 2.6) * 3; L = Image.new('RGBA', (n, int(n * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); R = r * 3; c = n / 2; cy = n * .78; pts = []
        for i in range(121):
            t = i / 120 * 2 * math.pi; pts.append((c + R * math.sin(t) * (math.sin(t / 2) ** 1.4), cy - R * 1.25 * math.cos(t)))
        d.polygon(pts, fill=col + (255,)); d.ellipse([c - R * .5, cy + R * .05, c - R * .2, cy + R * .6], fill=(255, 226, 170, 255))
        E._S[k] = L.resize((n // 3, L.height // 3), Image.LANCZOS)
    put(img, glow(int(r * 1.8), col, .6), x, y, a); put(img, E._S[k], x, y, a)

def qcard(img, cx, cy, rot, flip, txt_, a=1.0, s=1.0):   # carte qui se retourne : flip 0 = « ? », 1 = numéro
    w, h = 270, 390; L = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L); front = flip > .5
    d.rounded_rectangle([4, 4, w * 2 - 4, h * 2 - 4], 52, fill=(PAPER if front else (34, 27, 26)) + (255,), outline=GOLD + (255,), width=8)
    d.rounded_rectangle([34, 34, w * 2 - 34, h * 2 - 34], 34, outline=GOLD_D + (255,), width=3)
    ctext(d, txt_ if front else '?', SERIF, 330, w, 170, (150, 100, 40) if front else GOLD)
    k = max(.03, abs(math.cos(flip * math.pi))); L = L.resize((max(2, int(w * k * s)), int(h * s)), Image.LANCZOS)
    put(img, L.rotate(rot, resample=Image.BICUBIC, expand=True), cx, cy, a)

def check(d, x, y, s, col, w=12): d.line([x - s, y, x - s * .25, y + s * .7, x + s, y - s * .75], fill=col, width=w, joint='curve')
def big(img, gt, t0, s, y, sz, col=GOLD, p=SERIF_I, amp=.2):
    sz = min(sz, int(sz * 940 / font(p, sz).getlength(s))); amp = min(amp, 1030 / font(p, sz).getlength(s) - 1)   # jamais coupé, même pendant le zoom
    put(img, txt(s, p, sz, col), 540, y, ease((gt - t0) / .22), punch(gt, t0, amp))

# ================= SCÈNES =================
def s_hook(img, gt):
    t2 = T(2) - .08; u = clamp((gt - t2) / .55); e = ease(u); put(img, glow(420, GOLD, .32), 540, 960)
    if gt < t2:
        put(img, txt('CE PARFUM EST', SANS_M, 58, IVORY, 9), 540, 345); put(img, txt('authentique', SERIF_I, 172, GOLD), 540, 465, 1, punch(gt, 0, .04))
        orig(img, 540, 1010, 1.08, .72, gt)
        ts = wt(1, 'authentique') + .1; k = clamp((gt - ts) / .16)
        if k > 0:   # tampon
            S = Image.new('RGBA', (560, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rounded_rectangle([8, 8, 552, 182], 22, fill=(20, 15, 14, 215), outline=GOLD + (255,), width=9); ctext(d, 'VRAI PARFUM', SANS_B, 68, 280, 42, GOLD)
            put(img, S.rotate(11, resample=Image.BICUBIC, expand=True), 540, 1095, k, 1.9 - .9 * k)
        return
    tp = wt(2, 'pas') - .08
    put(img, txt('MAIS CE FLACON,', SANS_M, 58, IVORY, 7), 540, 345, 1, punch(gt, t2, .15)); big(img, gt, tp, "c'est pas le sien ?!", 480, 118, amp=.06)
    # le flacon s'ouvre en deux, le parfum reste, un vaporisateur tombe autour
    for h in (-1, 1): orig(img, 540 + h * 640 * e, 1010 - 60 * e, 1.08, 0, gt, 1 - e * .6, half=h) if u < 1 else None
    k = back((gt - t2 - .22) / .5) if gt > t2 + .22 else 0
    if k > .97: vapo(img, 540, 1000, 1.06, .8, gt)
    else:
        L, d = lay(); hw = lerp(212, 112, e); hh = lerp(180, 218, e); d.rounded_rectangle([540 - hw, 1110 - hh, 540 + hw, 1110 + hh], 40, fill=AMB + (235,)); img.alpha_composite(L)
        vapo(img, 540, 1000 - (1 - k) * 900, 1.06, 0, gt)

def s_nom(img, gt):
    t = T(3); td = wt(3, 'décante') - .15; u = ease_io((gt - t + .1) / 1.2); f = font(SANS_B, 206); w = int(f.getlength('DÉCANTE')) + 20
    put(img, txt("ÇA S'APPELLE UNE", SANS_M, 54, IVORY, 8), 540, 520, ease((gt - t + .25) / .2)); M = Image.new('L', (w, 330), 0); ImageDraw.Draw(M).text((10, 20), 'DÉCANTE', font=f, fill=255)
    O = Image.new('RGBA', (w, 330), (0, 0, 0, 0)); ImageDraw.Draw(O).text((10, 20), 'DÉCANTE', font=f, fill=(52, 42, 38, 255), stroke_width=3, stroke_fill=GOLD)
    Q = Image.new('RGBA', (w, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(Q); y = 285 - 300 * u
    d.polygon([(0, 330)] + [(i * w / 50, y + math.sin(i * .5 + gt * 7) * 11 * (1.15 - u)) for i in range(51)] + [(w, 330)], fill=GOLD + (255,))
    O.paste(Q, (0, 0), Image.composite(Q.getchannel('A'), Image.new('L', O.size, 0), M)); put(img, glow(420, GOLD, .4 * u), 540, 720); put(img, O, 540, 730, 1, punch(gt, td, .1) * min(1, 1000 / w))
    for j in range(3): v = clamp((gt - t + .3 - j * .2) / .45); drop(img, 330 + j * 210, 240 + 410 * v * v, 24, 1 if 0 < v < 1 else 0)
    put(img, txt('le parfum original,', SERIF_I, 74, IVORY), 540, 930, ease((gt - td - .15) / .3)); put(img, txt('dans un autre vaporisateur', SERIF_I, 74, IVORY), 540, 1025, ease((gt - td - .3) / .3))

def s_promise(img, gt):
    t = T(4); put(img, txt("RESTE JUSQU'À LA FIN", SANS_M, 54, IVORY, 7), 540, 345, ease((gt - t + .3) / .2)); tq = wt(4, 'trois') - .1
    big(img, gt, tq, '3 questions', 475, 150)
    for j in range(3):
        k = back((gt - t + .1 - j * .16) / .5); r = (8, 0, -8)[j]
        put(img, glow(170, GOLD, .4), 540 + (j - 1) * 310, 890, clamp(k) * (.6 + .4 * math.sin(gt * 4 - j * 1.4))); qcard(img, 540 + (j - 1) * 310, 890 + abs(j - 1) * 24 + (1 - k) * 700 - 16 * max(0, math.sin(gt * 4 - j * 1.4)), r, 0, '')
    ta = wt(4, 'avant') - .1; put(img, txt("à poser avant d'acheter", SERIF_I, 82, IVORY), 540, 1235, ease((gt - ta) / .3))

def s_transv(img, gt):
    t, e = T(5) - .15, TE(5); u = clamp((gt - t) / (e - t)); a = ease_io(u / .42); m = ease_io((u - .44) / .14); p = ease_io((u - .6) / .36)
    put(img, txt("DU FLACON D'ORIGINE", SANS_M, 50, IVORY if u < .5 else (120, 108, 98), 5), 540, 325, ease((gt - t) / .25)); put(img, txt('au vaporisateur', SERIF_I, 108, GOLD), 540, 435, ease((gt - wt(5, 'transvase')) / .3), punch(gt, wt(5, 'transvase'), .15))
    orig(img, 290, 1130, .8, .78 - .22 * a, gt, cap=False); vapo(img, 800, 1110, .8, .02 + .72 * p, gt, cap=False)
    x = lerp(290, 800, m); y = lerp(810, 760, m) - math.sin(m * math.pi) * 60; vol = a * (1 - p)   # seringue
    L = Image.new('RGBA', (200, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L); yb, yt = 420, 130
    d.line([100, 436, 100, 690], fill=(215, 215, 215, 255), width=6); h = (yb - yt - 20) * vol; d.rectangle([48, yb - h, 152, yb], fill=AMB + (240,)); py = yb - h
    d.rectangle([48, py - 16, 152, py], fill=GOLD_D + (255,)); d.line([100, py - 16, 100, py - 60 - 60], fill=GOLD, width=14); d.rounded_rectangle([56, py - 136, 144, py - 118], 8, fill=GOLD)
    d.rounded_rectangle([42, yt, 158, yb], 16, outline=IVORY + (235,), width=6); d.polygon([(70, yb), (130, yb), (108, yb + 26), (92, yb + 26)], fill=GOLD)
    for q in range(6): d.line([128, yt + 40 + q * 42, 152, yt + 40 + q * 42], fill=IVORY + (190,), width=4)
    put(img, L, x, y + 20, 1, .8)

def s_habit(img, gt):
    t = T(6); u = ease_io((gt - t - .1) / .65); put(img, txt('MÊME PARFUM', SANS_B, 88, IVORY), 540, 345, ease((gt - t + .25) / .2)); ta = wt(6, 'autre') - .1; big(img, gt, ta, 'juste un autre habit', 475, 116)
    d = ImageDraw.Draw(img); d.rounded_rectangle([60, 640, 1020, 656], 8, fill=GOLD)
    for j in range(4):
        x = 540 + (j - 1 - u) * 430; sw = math.sin(gt * 4 + j) * 1.6 + 7 * math.sin(clamp((gt - t - .1) / 1.4) * 9) * (1 - clamp((gt - t - .1) / 1.4))
        L = Image.new('RGBA', (440, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.arc([194, 2, 246, 58], 150, 440, fill=IVORY, width=7); d.line([220, 56, 220, 84], fill=IVORY, width=7); d.line([(60, 170), (220, 84), (380, 170), (60, 170)], fill=IVORY, width=9, joint='curve')
        f = .74 if abs(x - 540) < 215 else 0; (orig if j % 2 else vapo)(L, 220, 535 if j % 2 else 520, .9, f, gt)
        L = L.rotate(sw, resample=Image.BICUBIC, center=(220, 20)); put(img, L, x, 640 + 430, 1 if abs(x - 540) < 215 else .5)

def citrus(L, d, w, h):
    d.ellipse([4, 4, w - 4, h - 4], fill=(196, 206, 92, 255)); d.ellipse([w * .07, h * .07, w * .93, h * .93], fill=(244, 244, 206, 255))
    for i in range(9):
        a = i * 40; d.pieslice([w * .11, h * .11, w * .89, h * .89], a + 3, a + 37, fill=(222, 222, 112, 255))
    d.ellipse([w * .45, h * .45, w * .55, h * .55], fill=(244, 244, 206, 255))
def ginger(L, d, w, h):
    c, o = (214, 172, 112, 255), (160, 115, 66, 255)
    for x0, y0, x1, y1 in ((.05, .38, .95, .74), (.12, .1, .42, .58), (.55, .05, .82, .56), (.32, .55, .62, .95)): d.ellipse([w * x0, h * y0, w * x1, h * y1], fill=c)
    for x in (.2, .34, .5, .66, .8): d.arc([w * (x - .05), h * .42, w * (x + .05), h * .71], 270, 90, fill=o, width=int(w * .012))
    d.ellipse([w * .17, h * .13, w * .33, h * .25], fill=(240, 214, 150, 255)); d.ellipse([w * .6, h * .08, w * .76, h * .2], fill=(240, 214, 150, 255))
def tea(L, d, w, h):
    for rot, sc, c in ((-34, .82, (72, 58, 44)), (30, .82, (88, 68, 48)), (0, 1.0, (112, 84, 54))):
        q = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dq = ImageDraw.Draw(q); pts = []
        for s_ in (1, -1):
            for i in range(41): v = (i if s_ > 0 else 40 - i) / 40; pts.append((w / 2 + s_ * w * .17 * sc * math.sin(v * math.pi) ** .8, h * .95 - h * .88 * sc * v))
        dq.polygon(pts, fill=c + (255,)); dq.line([w / 2, h * .95, w / 2, h * (.95 - .84 * sc)], fill=(190, 150, 100, 255), width=int(w * .012))
        for i in range(1, 6): y = h * (.95 - .14 * i * sc); [dq.line([w / 2, y, w / 2 + s_ * w * .1 * sc, y - h * .07], fill=(170, 130, 84, 200), width=int(w * .008)) for s_ in (1, -1)]
        L.alpha_composite(q.rotate(rot, resample=Image.BICUBIC, center=(w / 2, h * .95)))
def spr(fn, w, h, S=3):
    k = ('shape4', fn.__name__, w, h)
    if k not in E._S: L = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); fn(L, ImageDraw.Draw(L), w * S, h * S); E._S[k] = L.resize((w, h), Image.LANCZOS)
    return E._S[k]

def s_imag(img, gt):
    t, t8 = T(7), T(8); k = back((gt - t + .3) / .55); L, d = lay(); d.polygon([(470, 210), (610, 210), (960, 1330), (120, 1330)], fill=(255, 226, 160, 46)); d.ellipse([120, 1280, 960, 1380], fill=(255, 226, 160, 60))
    img.alpha_composite(fade(L.filter(ImageFilter.GaussianBlur(26)), ease((gt - t + .2) / .3)))
    put(img, txt('Imagination', SERIF_I, 160, GOLD), 540, 370, ease((gt - t + .1) / .25), punch(gt, wt(7, 'Imagination') - .1, .15))
    td = wt(7, 'décante') - .1; put(img, txt('DÉCANTE 50 ML', SANS_M, 54, IVORY, 8), 540, 500, ease((gt - td) / .25), punch(gt, td, .12))
    m = ease_io((gt - t8 + .3) / .4); vapo(img, 540, 960 + (1 - k) * 700, 1.0, .82, gt, 1, 'IMAGINATION', 'DÉCANTE 50 ML')
    for key, fn, lab, x, y, w, h in (('Bergamote', citrus, 'bergamote', 225, 760, 220, 220), ('gingembre', ginger, 'gingembre', 855, 850, 250, 190), ('thé', tea, 'thé noir', 225, 1100, 220, 220)):
        q = back((gt - wt(8, key) + .35) / .4) if gt > wt(8, key) - .35 else 0
        if q > 0: put(img, glow(150, GOLD, .4), x, y, clamp(q)); put(img, spr(fn, w, h).rotate(6 * math.sin(gt * 2 + x), resample=Image.BICUBIC), x, y, clamp(q * 2), .4 + .6 * q); put(img, txt(lab, SERIF_I, 58, IVORY), x, y + 150, clamp(q))

def s_psch(img, gt):
    t = T(9); tc = wt(9, 'centaines') - .15; big(img, gt, tc, 'des centaines', 365, 148); put(img, txt('DE PSCHITTS', SANS_B, 78, IVORY, 6), 540, 500, ease((gt - tc - .2) / .25))
    n, nx = 0, 22; tot = nx * 17; seen = tot * ease_io((gt - t + .25) / (TE(9) - t)); L, d = lay()
    for r in range(17):
        for c in range(nx):
            if n < seen:
                age = clamp((seen - n) / 40); x, y = 78 + c * 44, 610 + r * 44; R = 11 + 14 * (1 - age); d.ellipse([x - R, y - R, x + R, y + R], fill=mix((255, 246, 220), AMB, age) + (int(255 - 40 * (1 - age)),))
            n += 1
    put(img, glow(430, AMB, .35), 540, 960); img.alpha_composite(L); put(img, txt('DANS 50 ML, SELON LE VAPORISATEUR', SANS_M, 32, IVORY, 3), 540, 1385, ease((gt - tc) / .3) * .85)

def print_(seed, col):
    k = ('fp', seed, col)
    if k not in E._S:
        S = 2; w, h = 380 * S, 500 * S; L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L); rg = random.Random(seed); ph = [rg.random() * 6.28 for _ in range(4)]; fr = [2, 3, 5] if seed == 1 else [3, 4, 7]
        for j in range(1, 13):
            pts = []
            for i in range(181):
                a = i / 180 * 2 * math.pi; q = j / 12; r = q * (1 + (.10 if seed == 1 else .16) * math.sin(fr[0] * a + ph[0]) * (1 - q) + .05 * math.sin(fr[1] * a + ph[1] + j * .3) * (1 - q * .7)); pts.append((w / 2 + math.cos(a) * r * w * .47, h * (.52 if seed == 1 else .46 + .05 * q) + math.sin(a) * r * h * .46))
            g = [(rg.randrange(180), rg.randrange(6, 16)) for _ in range(3)]
            for i in range(180):
                if not any(0 <= (i - a) % 180 < b for a, b in g): d.line([pts[i], pts[i + 1]], fill=col + (255,), width=8 * S)
        E._S[k] = L.resize((380, 500), Image.LANCZOS)
    return E._S[k]

def s_dupe(img, gt):
    t10, t11, t12 = T(10), T(11), T(12) - .1; ok = gt >= t12
    if not ok: put(img, txt('ATTENTION', SANS_M, 50, IVORY, 9), 540, 325, ease((gt - t10 + .25) / .2)); big(img, gt, wt(10, 'pas') - .1, 'pas un dupe !', 445, 138, RED)
    else: put(img, txt('UNE DÉCANTE =', SANS_M, 50, IVORY, 8), 540, 325, 1, punch(gt, t12, .1)); big(img, gt, wt(12, 'parfum') - .1, 'le parfum original', 445, 122)
    y = 850; put(img, glow(250, GOLD, .35), 290, y); put(img, print_(1, GOLD), 290, y); put(img, txt('ORIGINAL', SANS_M, 42, GOLD, 6), 290, 1165)
    if ok: k = ease((gt - t12) / .3); put(img, glow(250, GOLD, .45), 790, y, k); put(img, print_(1, GOLD), 790 + 260 * (1 - k), y, k); put(img, txt('DÉCANTE', SANS_M, 42, GOLD, 6), 790, 1165, k)
    else: k = ease((gt - t10 + .2) / .35); put(img, print_(2, (176, 160, 150)), 790, y, k); put(img, txt('DUPE', SANS_M, 42, RED, 6), 790, 1165, k)
    if gt > t11 - .1 and not ok: put(img, txt("il imite l'odeur", SERIF_I, 80, IVORY), 540, 1290, ease((gt - wt(11, 'imite') + .1) / .25))
    if ok: put(img, txt('même empreinte', SERIF_I, 80, IVORY), 540, 1290, ease((gt - t12 - .5) / .25))
    v = (gt * .8) % 1; yy = y - 260 + 520 * (v if int(gt * .8) % 2 == 0 else 1 - v); L, d = lay(); d.line([90, yy, 990, yy], fill=(255, 240, 200, 230), width=5); d.rectangle([90, yy - 34, 990, yy + 34], fill=(255, 220, 150, 26)); img.alpha_composite(L)
    ts = (t12 + .3) if ok else t10 + .55; put(img, glow(75, INK, 1), 540, y); put(img, txt('=' if ok else '≠', SANS_B, 150, GOLD if ok else RED) if ok else neq(), 540, y, ease((gt - ts) / .15), punch(gt, ts, .6))
def neq():
    k = ('neq',)
    if k not in E._S: L = Image.new('RGBA', (130, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.line([18, 46, 112, 46], fill=RED, width=18); d.line([18, 86, 112, 86], fill=RED, width=18); d.line([40, 122, 90, 8], fill=RED, width=16); E._S[k] = L
    return E._S[k]

def s_test(img, gt):
    t13, t14 = T(13), T(14); tb = wt(14, 'flacon') - .1
    if gt < t14 - .1: put(img, txt('ET NON PLUS', SANS_M, 50, IVORY, 9), 540, 325, ease((gt - t13 + .25) / .2)); big(img, gt, wt(13, 'testeur') - .1, 'un testeur', 445, 150)
    else: put(img, txt('LE TESTEUR =', SANS_M, 50, GOLD, 9), 540, 325); big(img, gt, tb, 'le flacon de la marque', 440, 100, IVORY)
    L, d = lay()
    for q in range(2):
        yy = 900 + q * 400; d.rectangle([70, yy, 1010, yy + 20], fill=(120, 90, 56, 255)); d.rectangle([70, yy + 20, 1010, yy + 26], fill=(255, 226, 160, 255))
    d.rectangle([56, 560, 72, 1326], fill=(120, 90, 56, 255)); d.rectangle([1008, 560, 1024, 1326], fill=(120, 90, 56, 255)); img.alpha_composite(L)
    z = ease_io((gt - t13 - .3) / .5)
    for q in range(2):
        for j in range(3):
            c = q == 1 and j == 1; k = ease((gt - t13 + .25 - (j + q * 3) * .06) / .3); x = 230 + j * 310; f = (.7, .55, .8)[(j + q) % 3]
            if c: put(img, glow(210, GOLD, .7), x, 1150, z)
            (orig if (j + q) % 2 == 0 or c else vapo)(img, x, (900 if q == 0 else 1300) - (108 if (j + q) % 2 == 0 or c else 140) + 0, .46, f, gt, k * (1 if c else 1 - .55 * z))
    k = back((gt - t13 - .35) / .5) if gt > t13 + .35 else 0
    if k > 0:
        S = Image.new('RGBA', (330, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.line([165, 0, 165, 120], fill=GOLD, width=5); d.rounded_rectangle([20, 115, 310, 215], 18, fill=PAPER, outline=GOLD_D, width=5); ctext(d, 'TESTEUR', SANS_B, 52, 165, 128, DARK)
        put(img, S.rotate(7 * math.sin(gt * 3.2), resample=Image.BICUBIC, center=(165, 0)), 540, 1240, clamp(k), .6 + .4 * k)
    te = wt(14, 'boutique') - .5; put(img, txt("POUR L'ESSAI EN BOUTIQUE", SANS_M, 44, GOLD, 4), 540, 1388, ease((gt - te) / .3))

def s_plus(img, gt):
    t15, t16 = T(15), T(16); put(img, txt('+', SANS_B, 230, GOLD), 215, 385, 1, punch(gt, t15 - .1, .5)); put(img, txt('le vrai plus', SERIF_I, 122, IVORY), 610, 395, ease((gt - t15 + .2) / .25))
    u = ease_io((gt - t15 + .1) / 1.0); h = int(760 * u) + 30; R = Image.new('RGBA', (720, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(R)
    d.polygon([(0, 0), (720, 0), (720, 770)] + [(720 - i * 30, 790 if i % 2 else 770) for i in range(1, 24)] + [(0, 770)], fill=PAPER + (255,)); ctext(d, 'TICKET', SANS_B, 60, 360, 50, DARK); d.line([60, 150, 660, 150], fill=(170, 150, 120), width=4)
    def row(y, a, b, c, on):
        d.text((60, y), a, font=font(SERIF, 62), fill=DARK)
        if on > 0: d.text((60, y + 84), b, font=font(SANS_M, 40), fill=c)
    p = ease((gt - wt(16, 'profites')) / .2); q = ease((gt - wt(16, 'sans') - .1) / .3); row(200, 'Le parfum', 'dans ton panier', (150, 100, 40), p); row(430, 'Le grand flacon', 'pas à payer', (190, 70, 60), q)
    if p > 0: d.ellipse([560, 205, 660, 305], fill=GOLD); check(d, 610, 255, 26, DARK)
    if q > 0: d.line([50, 474, 50 + 500 * q, 474], fill=(200, 70, 60), width=9)
    d.line([60, 620, 660, 620], fill=(170, 150, 120), width=4); rg = random.Random(5); x = 110
    while x < 600: w = rg.choice((4, 7, 11)); d.rectangle([x, 650, x + w, 740], fill=DARK); x += w + rg.choice((5, 8))
    R = R.crop((0, 800 - h, 720, 800)); d = ImageDraw.Draw(img); put(img, glow(420, GOLD, .25), 540, 950); img.alpha_composite(R, (180, 585)); d = ImageDraw.Draw(img); d.rounded_rectangle([130, 545, 950, 600], 26, fill=(62, 50, 44), outline=GOLD, width=4)

def s_moins(img, gt):
    t = T(17); put(img, glow(110, INK, 1), 215, 390); d = ImageDraw.Draw(img); d.rounded_rectangle([150, 380, 280, 408], 10, fill=RED); put(img, txt('le moins', SERIF_I, 130, IVORY), 590, 390, ease((gt - t + .2) / .25), punch(gt, t - .1, .12))
    L, d = lay(); d.polygon([(250, 1160), (830, 1160), (890, 1330), (190, 1330)], fill=(58, 46, 41, 255), outline=GOLD); d.rectangle([220, 1140, 860, 1166], fill=GOLD)
    d.line([(300, 1140), (300, 790)] + [(540 - 240 * math.cos(a / 40 * math.pi), 790 - 230 * math.sin(a / 40 * math.pi)) for a in range(41)] + [(780, 790), (780, 1140)], fill=IVORY + (220,), width=7, joint='curve'); d.ellipse([518, 516, 562, 560], fill=GOLD); d.line([345, 800, 345, 1080], fill=(255, 255, 255, 70), width=14)
    P = [(540 + a * .95, 960 + b * .7) for a, b in OPT + [OPT[0]]]   # silhouette en pointillés : l'objet qu'on n'a pas
    for a, b in zip(P, P[1:]):
        n = max(1, int(math.dist(a, b) / 26))
        for i in range(n):
            if (i + int(gt * 5)) % 2 == 0: d.line([lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n), lerp(a[0], b[0], (i + 1) / n), lerp(a[1], b[1], (i + 1) / n)], fill=GOLD, width=7)
    img.alpha_composite(fade(L, (gt - t + .3) / .25)); tb = wt(17, 'bel') - .1; put(img, txt('pas le', SERIF_I, 74, IVORY), 540, 930, ease((gt - tb) / .25)); put(img, txt('bel objet', SERIF_I, 92, GOLD), 540, 1020, ease((gt - tb) / .25), punch(gt, tb, .2))
    put(img, txt('PAS LE FLACON DE LA MARQUE', SANS_M, 42, IVORY, 2), 540, 1385, ease((gt - tb - .3) / .3))

def s_q0(img, gt):
    t = T(18); big(img, gt, t - .2, 'Les 3 questions', 400, 136); put(img, txt('COMME PROMIS', SANS_M, 50, IVORY, 9), 540, 525, ease((gt - wt(18, 'promises') + .1) / .25))
    for j in range(3): fl = ease_io((gt - t - .1 - j * .25) / .4); put(img, glow(190, GOLD, .5), 540 + (j - 1) * 315, 910, fl); qcard(img, 540 + (j - 1) * 315, 910, 0, fl, str(j + 1), 1, 1.08)

def qhead(img, gt, n, t, a, b, tb, fb=112):
    k = back((gt - t + .25) / .35); qcard(img, 160, 400, 7, 1, str(n), 1, .52 * (.5 + .5 * k)); put(img, txt(a, SANS_M, 48, IVORY, 5), 620, 335, ease((gt - t) / .2)); put(img, txt(b, SERIF_I, fb, GOLD), 620, 440, ease((gt - tb) / .22), punch(gt, tb, .15))

def s_q1(img, gt):
    t, t2 = T(19), T(20); qhead(img, gt, 1, t, "D'OÙ VIENT", 'le parfum ?', wt(19, 'parfum') - .1); u = ease_io((gt - t2 + .5) / 1.3)
    pt = lambda v: (lerp(270, 760, v) + 170 * math.sin(v * 2 * math.pi), lerp(1110, 800, v)); L, d = lay()
    for i in range(46):
        v = i / 45
        if .12 < v < .8: x, y = pt(v); on = v < u; r = 9 if on else 6; d.ellipse([x - r, y - r, x + r, y + r], fill=(GOLD if on else (90, 78, 70)) + (255,))
    img.alpha_composite(L); vapo(img, 235, 1050, .56, .8, gt, 1); k = ease((u - .7) / .3); put(img, glow(260, GOLD, .7), 790, 820, k); orig(img, 790, 830, .78, .72, gt, .3 + .7 * k)
    if .1 < u < .8: drop(img, *pt(clamp(u, .12, .8)), 26)
    if k > 0: d = ImageDraw.Draw(img); r = 56 * back(k); d.ellipse([930 - r, 980 - r, 930 + r, 980 + r], fill=GOLD); check(d, 930, 980, 27 * k, DARK, 13)
    put(img, txt("du flacon d'origine", SERIF_I, 104, IVORY), 540, 1320, ease((gt - wt(20, 'flacon') + .1) / .25), punch(gt, wt(20, 'flacon') - .1, .12))

def s_q2(img, gt):
    t, t2 = T(21), T(22); qhead(img, gt, 2, t, 'COMBIEN', 'au millilitre ?', wt(21, 'millilitre') - .1); k = back((gt - t + .2) / .5); L, d = lay()
    d.rounded_rectangle([200, 580, 880, 1370], 54, fill=(50, 41, 38, 255), outline=GOLD, width=5); d.rounded_rectangle([240, 620, 840, 850], 26, fill=(222, 226, 196, 255))
    f = font(SANS_M, 54); a, b, c = wt(22, 'prix') - .15, wt(22, 'contenance') - .25, wt(22, 'compare') - .2; s = '100 €' * (gt > a) + ' ÷ 50 ml' * (gt > b); d.text((270, 640), s, font=f, fill=(44, 50, 36))
    if gt > c: r = '= 2 € / ml'; f2 = font(SANS_B, 92); d.text((815 - d.textlength(r, font=f2), 715), r, font=f2, fill=(44, 50, 36))
    ks = '789÷456x123-0,=+'; hot = (0 if gt < a else 13 if gt < a + .18 else 3 if b < gt < b + .18 else 14 if c < gt < c + .2 else 0)
    for i, ch in enumerate(ks):
        x, y = 240 + i % 4 * 153, 890 + i // 4 * 114; on = (ch == '÷' and b < gt < b + .25) or (ch == '=' and gt > c) or (ch in '10' and a < gt < a + .25); d.rounded_rectangle([x, y, x + 140, y + 100], 24, fill=GOLD if on else ((104, 82, 56) if i % 4 == 3 or ch == '=' else (76, 64, 58))); ctext(d, ch, SANS_M, 54, x + 70, y + 10, INK if on else IVORY)
    img.alpha_composite(fade(L, k * 2), (0, 0)); put(img, txt('EXEMPLE : IMAGINATION, DÉCANTE 50 ML', SANS_M, 30, IVORY, 2), 540, 1402, ease((gt - a) / .2) * .9)

def s_q3(img, gt):
    t, t2 = T(23), T(24); qhead(img, gt, 3, t, 'QUI TE', 'la vend ?', wt(23, 'vend') - .1); k = back((gt - t + .2) / .5); L, d = lay()
    d.rounded_rectangle([110, 600, 970, 1330], 36, fill=PAPER + (255,)); d.rounded_rectangle([110, 600, 970, 710], 36, fill=(66, 53, 47, 255)); d.rectangle([110, 670, 970, 710], fill=(66, 53, 47, 255))
    for j, c in enumerate((RED, GOLD, (150, 190, 120))): d.ellipse([145 + j * 46, 640, 175 + j * 46, 670], fill=c)
    d.rounded_rectangle([310, 626, 930, 684], 29, fill=PAPER); d.rounded_rectangle([336, 650, 364, 672], 5, fill=(110, 140, 80)); d.arc([341, 634, 359, 664], 180, 360, fill=(110, 140, 80), width=5); d.text((384, 634), 'une vraie boutique', font=font(SANS_R, 34), fill=DARK)
    for j, s in enumerate(('Mentions légales', 'Contact qui répond', 'Conditions de retour')):
        y = 780 + j * 180; on = gt > t2 - .15 + j * .42; d.rounded_rectangle([150, y, 930, y + 150], 26, fill=(236, 222, 196, 255) if on else (230, 224, 214, 255)); d.text((325, y + 36), s, font=font(SERIF, 56), fill=DARK if on else (170, 160, 150)); d.ellipse([185, y + 25, 285, y + 125], fill=GOLD if on else (206, 198, 186))
        if on: check(d, 235, y + 75, 26, DARK)
    img.alpha_composite(fade(L, k * 2), (0, 0))

def s_save(img, gt):
    t = T(25); ts = wt(25, 'Enregistre') + .3; L, d = lay(); z = 14 * math.sin(gt * 3)
    for x, y, sx, sy in ((90, 300, 1, 1), (990, 300, -1, 1), (90, 1240, 1, -1), (990, 1240, -1, -1)): x -= sx * z; y -= sy * z; d.line([(x + sx * 110, y), (x, y), (x, y + sy * 110)], fill=GOLD, width=12, joint='curve')
    img.alpha_composite(L); put(img, txt('AVANT TA DÉCANTE', SANS_B, 74, IVORY, 3), 540, 420)
    for j, (a, b) in enumerate((("D'où vient", 'le parfum ?'), ('Combien', 'au millilitre ?'), ('Qui', 'te la vend ?'))):
        y = 610 + j * 205; k = ease((gt - t + .25 - j * .12) / .25); qcard(img, 215, y, 5 - 5 * j, 1, str(j + 1), k, .42); x = 325; s1, s2 = txt(a, SERIF_I, 84, IVORY), txt(b, SERIF_I, 84, GOLD)
        w = s1.width + s2.width + 8; q = .76; put(img, s1, x + s1.width * q / 2, y, k, q); put(img, s2, x + (s1.width + 8 + s2.width / 2) * q, y, k, q)
    on = gt > ts; p = punch(gt, ts, .25); B = Image.new('RGBA', (620, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(B); d.rounded_rectangle([4, 4, 616, 126], 61, fill=GOLD + (255,) if on else (50, 40, 37, 255), outline=GOLD, width=5); d.polygon([(92, 34), (132, 34), (132, 98), (112, 80), (92, 98)], fill=INK if on else GOLD); d.text((165, 24), 'ENREGISTRE' if not on else 'ENREGISTRÉ', font=font(SANS_B, 58), fill=INK if on else GOLD); put(img, B, 540, 1330, 1, p)
    fl = 1 - clamp((gt - ts) / .3)
    if on and fl > 0: img.alpha_composite(Image.new('RGBA', (W, H), (255, 246, 226, int(150 * fl))))

def s_vote(img, gt):
    t, t2 = T(26), T(27); a, b = wt(26, 'décante') - .15, wt(26, 'flacon') - .15; put(img, txt('ET TOI ?', SANS_B, 100, IVORY, 6), 540, 345, ease((gt - t + .25) / .2), punch(gt, t - .1, .15))
    for j, (tk, x, n, lab) in enumerate(((a, 290, '1', 'décante'), (b, 790, '2', 'flacon entier'))):
        k = ease((gt - tk) / .3) if gt > tk else 0; hot = .5 + .5 * math.sin(gt * 5 + j * math.pi); L, d = lay(); d.rounded_rectangle([x - 225, 470, x + 225, 1210], 48, fill=mix((34, 27, 26), (96, 70, 40), k * (.5 + .4 * hot)) + (255,), outline=mix((100, 84, 68), GOLD, k), width=6); img.alpha_composite(L)
        (vapo if j == 0 else orig)(img, x, 850, .72, .78, gt, .35 + .65 * k); put(img, txt(lab, SERIF_I, 68, GOLD), x, 1130, .3 + .7 * k); put(img, txt(n, SANS_B, 110, IVORY), x - 150, 550, k, punch(gt, tk, .4))
    tc = t2 - .15; put(img, txt('ÉCRIS 1 OU 2 EN COMMENTAIRE', SANS_B, 56, GOLD), 540, 1310, ease((gt - tc) / .2) if gt > b + .3 else 0, punch(gt, tc, .15))

def s_outro(img, gt):
    t = T(28); put(img, txt('ÉPISODE 5', SANS_M, 46, GOLD, 12), 540, 325, ease((gt - t + .3) / .2)); put(img, txt('pourquoi ton parfum', SERIF_I, 92, IVORY), 540, 425, ease((gt - wt(28, 'pourquoi') + .1) / .25)); tn = wt(28, 'ne') - .1; big(img, gt, tn, 'ne tient pas', 550, 160)
    u = ease_io((gt - t) / (TE(28) - t + .2)); n = 1 - .9 * u; c = mix(RED, GOLD, (n - .1) / .5); L, d = lay()   # batterie de parfum
    d.rounded_rectangle([455, 700, 625, 740], 14, fill=IVORY); d.rounded_rectangle([370, 740, 710, 1300], 50, outline=IVORY, width=10)
    for q in range(5):
        if n > q / 5: h = clamp((n - q / 5) * 5); y1 = 1272 - q * 104; d.rounded_rectangle([398, y1 - 92 * max(.12, h), 682, y1], 18, fill=c + (255,) if n > .25 or int(gt * 6) % 2 else c + (110,))
    put(img, glow(330, c, .4), 540, 1020); img.alpha_composite(L); put(img, txt(f'{int(n * 100)} %', SANS_B, 76, IVORY), 850, 1020); rg = random.Random(2)
    for i in range(16): v = (gt * .6 + rg.random()) % 1; put(img, glow(16, GOLD, 1), 400 + rg.random() * 280 + math.sin(v * 5 + i) * 40, 720 - v * 90, (1 - v) * .7)

SC = {k[2:]: v for k, v in list(globals().items()) if k.startswith('s_')}
SECS = [('hook', 1), ('nom', 3), ('promise', 4), ('transv', 5), ('habit', 6), ('imag', 7), ('psch', 9), ('dupe', 10), ('test', 13), ('plus', 15), ('moins', 17), ('q0', 18), ('q1', 19), ('q2', 21), ('q3', 23), ('save', 25), ('vote', 26), ('outro', 28)]
