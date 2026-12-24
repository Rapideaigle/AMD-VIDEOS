# Scènes de l'épisode 3 « la pyramide olfactive » (toutes nouvelles) : texte qui se désagrège, étiquette qui se balance,
# orbe qui se divise en trois + relais, coupe du flacon en 3 couches, poire, rose qui éclôt, billes lourdes sur la peau,
# volute de fumée, mouillette vs peau, sablier, courbes tête/cœur/fond, fiche à enregistrer, bulle de commentaire, transvasement.
import sys, math, random
import numpy as np
sys.path.insert(0, '/home/claude/amd-videos/tools/v23')
import explain as E
from explain import *

PEAR, ROSE, AMBER = (206, 220, 138), (240, 132, 156), (232, 150, 66)
SKIN = (74, 53, 45)

def wt(i, key):  # instant où le mot « key » est dit dans la phrase i
    for w, a, b in words_of(i):
        if key in w: return a
    raise KeyError(key)
def punch(gt, t0, amp=0.15, dur=0.35):
    u = (gt - t0) / dur
    return 1.0 + amp * (1 - ease(u)) if u >= 0 else 1.0
def mix(a, b, u): return tuple(int(lerp(x, y, clamp(u))) for x, y in zip(a, b))
def lay(): 
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)
def fade(L, a): L.putalpha(L.getchannel('A').point(lambda v: int(v * clamp(a)))); return L

# ---------- objets ----------
def shape(fn, w, h, S=3):
    k = ('shape', fn.__name__, w, h)
    if k not in E._S:
        L = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); fn(L, ImageDraw.Draw(L), w * S, h * S)
        E._S[k] = L.resize((w, h), Image.LANCZOS)
    return E._S[k]

def pear(L, d, w, h):
    pts = []
    for i in range(240):
        a = i / 240 * 2 * math.pi
        y = -math.cos(a); u = (y + 1) / 2                      # 0 en haut, 1 en bas
        r = math.sin(a) * (0.44 * (0.50 + 0.50 / (1 + math.exp(-(u - 0.42) * 11))))
        pts.append((w / 2 + r * w * 1.03, h * (0.16 + 0.80 * u)))
    m = Image.new('L', L.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    yy, xx = np.mgrid[0:h, 0:w]
    k = np.clip(1.25 - np.sqrt(((xx - w * .36) / (w * .62)) ** 2 + ((yy - h * .58) / (h * .55)) ** 2), 0.28, 1)
    arr = np.zeros((h, w, 4), np.uint8)
    for c, v in enumerate((238, 240, 172)): arr[..., c] = np.clip(v * k, 0, 255)
    arr[..., 3] = np.asarray(m); L.paste(Image.fromarray(arr, 'RGBA'))
    d.line([(w * .5, h * .175), (w * .515, h * .10), (w * .56, h * .03)], fill=(150, 110, 70, 255), width=int(w * .028), joint='curve')
    lf = []
    for i in range(41): u = i / 40; lf.append((w * (.53 + .32 * u), h * (.10 - .02 * u - .055 * math.sin(u * math.pi))))
    for i in range(41): u = 1 - i / 40; lf.append((w * (.53 + .32 * u), h * (.10 - .02 * u + .03 * math.sin(u * math.pi))))
    d.polygon(lf, fill=(140, 170, 92, 255))

def rose(img, cx, cy, R, op, gt):
    # rose vue de dessus : couronnes de pétales qui s'ouvrent une à une
    S = 2; n = int(R * 2.5); L = Image.new('RGBA', (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = n * S / 2
    rings = [(1.0, 7, 0), (.82, 7, 26), (.64, 6, 9), (.47, 5, 40), (.32, 4, 12), (.18, 3, 60)]
    for j, (rr, k, off) in enumerate(rings):
        o = ease_io((op * 1.9 - (len(rings) - 1 - j) * 0.16)); 
        if o <= 0.01: continue
        r = R * S * rr * (0.35 + 0.65 * o)
        shade = 0.55 + 0.45 * (1 - rr) + 0.05
        for p in range(k):
            a0 = math.radians(p * 360 / k + off + 14 * (1 - o) * j + math.sin(gt * .8 + j) * 2)
            half = math.pi / k * 1.32; pts = [(c, c)]
            for q in range(25):
                v = q / 24 * 2 - 1; rad = r * (1 - 0.20 * abs(v) ** 3.2) * (1 - .035 * math.cos(v * 3.0))
                pts.append((c + math.cos(a0 + v * half) * rad, c + math.sin(a0 + v * half) * rad))
            col = tuple(min(255, int(x * (shade + .045 * (p % 2)))) for x in ROSE)
            d.polygon(pts, fill=col + (255,)); d.line(pts[1:], fill=mix(ROSE, (255, 225, 228), .55) + (255,), width=int(2.4 * S))
    L = L.resize((n, n), Image.LANCZOS)
    put(img, glow(int(R * 1.0), ROSE, .45), cx, cy, ease(op * 2)); put(img, L, cx, cy, clamp(op * 6))

def flask(img, cx, cy, s, layers, gt, alpha=1.0, label=None, sub=None):
    # flacon en coupe : couches de couleur (couleur, fraction) du bas vers le haut
    S = 2; bw, bh = int(400 * s), int(560 * s); lw, lh = bw + 40, bh + int(190 * s) + 10
    L = Image.new('RGBA', (lw * S, lh * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0 = 20 * S, int(180 * s) * S; x1, y1 = x0 + bw * S, y0 + bh * S; r = int(58 * s) * S; inn = int(15 * s) * S
    liq = Image.new('RGBA', L.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(liq); tot = sum(f for _, f in layers); acc = tot
    for q, (col, f) in reversed(list(enumerate(layers))):
        yt = y1 - inn - (bh * S - 2 * inn) * acc; acc -= f
        pts = [(x0, y1)] + [(x0 + (x1 - x0) * i / 40, yt + math.sin(i / 40 * 8 + gt * 2.2 + q * 1.7) * 6 * S * s) for i in range(41)] + [(x1, y1)]
        dl.polygon(pts, fill=col + (225,))
    m = Image.new('L', L.size, 0); ImageDraw.Draw(m).rounded_rectangle([x0 + inn, y0 + inn, x1 - inn, y1 - inn], max(2, r - inn), fill=255)
    L.paste(liq, (0, 0), Image.composite(liq.getchannel('A'), Image.new('L', L.size, 0), m))
    hl = Image.new('RGBA', L.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle([x0 + 34 * S * s, y0 + 50 * S * s, x0 + 54 * S * s, y1 - 60 * S * s], int(10 * S * s), fill=(255, 255, 255, 80)); L.alpha_composite(hl)
    d = ImageDraw.Draw(L); d.rounded_rectangle([x0, y0, x1, y1], r, outline=IVORY + (190,), width=int(3.5 * S * s) + 1)
    c = lw * S / 2; d.rectangle([c - 46 * S * s, y0 - 28 * S * s, c + 46 * S * s, y0], fill=(120, 105, 90, 255))
    for i in range(int(130 * S * s)):
        u = i / (130 * S * s); kk = .72 + .4 * math.sin(u * 3.14); yy = y0 - 158 * S * s + i
        d.line([c - 88 * S * s, yy, c + 88 * S * s, yy], fill=tuple(min(255, int(v * kk)) for v in GOLD) + (255,))
    if label:
        f = font(SANS_M, int(38 * s * S)); f2 = font(SANS_L, int(20 * s * S)); tw = d.textlength(label, font=f); ly = y0 + bh * S * .40
        d.rectangle([c - 158 * S * s, ly, c + 158 * S * s, ly + 112 * S * s], fill=(246, 238, 224, 245))
        d.text((c - tw / 2, ly + (16 if sub else 28) * S * s), label, font=f, fill=(40, 30, 30))
        if sub: d.text((c - d.textlength(sub, font=f2) / 2, ly + 70 * S * s), sub, font=f2, fill=(110, 85, 60))
    put(img, glow(int(330 * s), layers[0][0] if layers else GOLD, .30), cx, cy, alpha)
    put(img, L.resize((lw, lh), Image.LANCZOS), cx, cy - 90 * s, alpha)

def mist(img, gt, t0, x, y, col, dirx=-1, n=60, seed=6, life=1.3, reach=560):
    rng = random.Random(seed)
    for i in range(n):
        st = t0 + rng.random() * .7; v = .4 + rng.random() * .6; ang = (rng.random() - .5) * .9; sz = int(9 + rng.random() * 16); u = (gt - st) / life
        if not 0 <= u < 1: continue
        e = ease(u); put(img, glow(sz, col, .95), x + dirx * math.cos(ang) * reach * v * e, y + math.sin(ang) * reach * v * e - 40 * u, (1 - u) * .85)

def header(img, gt, t0, a, b, col=GOLD, y=315, fb=88):
    reveal(img, txt(a, SANS_M, 42, col, 10), 540, y, gt, t0 - .2, .35)
    if b: reveal(img, txt(b, SERIF_I, fb, IVORY), 540, y + 100, gt, t0, .4)

# ---------- texte qui se désagrège ----------
def dissolve(img, spr, cx, cy, u, gt, seed=2):
    if u <= 0: return put(img, spr, cx, cy)
    x0, y0 = cx - spr.width / 2, cy - spr.height / 2
    A = np.asarray(spr.getchannel('A')).astype(float); w = spr.width; front = u * 1.45 * w
    ramp = np.clip((np.arange(w) - front + 60) / 60, 0, 1); s2 = spr.copy(); s2.putalpha(Image.fromarray((A * ramp).astype(np.uint8))); put(img, s2, cx, cy)
    rng = np.random.default_rng(seed); ys, xs = np.nonzero(A > 120); idx = rng.choice(len(xs), 2600)
    arr = np.zeros((H, W), np.float32); r1, r2 = rng.random(2600), rng.random(2600)
    for X, Y, a, b in zip(xs[idx], ys[idx], r1, r2):
        age = (front - X) / w
        if age <= 0 or age > .95: continue
        px = int(x0 + X + age * (90 + 330 * a) + math.sin(gt * 3 + b * 9) * 14 * age); py = int(y0 + Y - age * (60 + 420 * b))
        if 2 < px < W - 4 and 2 < py < H - 4: arr[py - 1:py + 3, px - 1:px + 3] = np.maximum(arr[py - 1:py + 3, px - 1:px + 3], (1 - age / .95))
    P = Image.new('RGBA', (W, H), (240, 205, 145, 0)); P.putalpha(Image.fromarray((arr * 255).astype(np.uint8))); img.alpha_composite(P)

# ================= SCÈNES =================
def s_hook(img, gt):
    t2 = T(2); u = clamp((gt - t2 - .15) / 1.9)
    put(img, glow(340, ROSE, .30 * (1 - u)), 540, 640)
    flask(img, 540, 1110, .62, [(mix(ROSE, (70, 60, 58), u), .78)], gt, 1.0)
    for k in range(3): mist(img, gt, -.35 + k * .95, 540, 830, mix(ROSE, IVORY, .4), dirx=(-1, 1, -1)[k], n=46, seed=6 + k, reach=520)
    a = 1 - ease((gt - t2) / .4)
    put(img, txt("L'ODEUR QUI T'A FAIT", SANS_M, 50, IVORY, 8), 540, 390, a, punch(gt, 0, .1))
    dissolve(img, txt('craquer', SERIF_I, 250, GOLD), 540, 560, u, gt)
    if gt > t2:
        put(img, txt('1 HEURE APRÈS, SOUVENT', SANS_M, 46, IVORY, 7), 540, 390, ease((gt - t2 - .1) / .3), punch(gt, t2 + .1, .2))
        td = wt(2, 'disparu') - .05
        put(img, txt('disparue.', SERIF_I, 190, IVORY), 540, 570, ease((gt - td) / .35), punch(gt, td, .25))

def s_promise(img, gt):
    t = T(3); sw = 9 * math.exp(-(gt - t + .3) * .55) * math.sin((gt - t + .3) * 3.6) + 1.5 * math.sin(gt * 1.5)
    reveal(img, txt("RESTE JUSQU'À LA FIN", SANS_M, 48, GOLD, 9), 540, 330, gt, t - .25, .3)
    # étiquette de magasin qui se balance
    L = Image.new('RGBA', (800, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line([400, 750, 400, 960], fill=GOLD, width=5)
    d.polygon([(230, 960), (570, 960), (680, 1070), (680, 1480), (120, 1480), (120, 1070)], fill=(246, 238, 224, 255))
    d.ellipse([374, 988, 426, 1040], fill=(30, 24, 22, 255), outline=GOLD_D, width=6)
    for s, p, sz, y, c in (('LE TEST', SANS_B, 88, 1075, (40, 30, 30)), ('à faire avant', SERIF_I, 64, 1210, (120, 85, 40)), ("d'acheter", SERIF_I, 96, 1290, (120, 85, 40))):
        f = font(p, sz); d.text((400 - d.textlength(s, font=f) / 2, y), s, font=f, fill=c)
    L = L.rotate(sw, resample=Image.BICUBIC, center=(400, 750)); drop = (1 - back((gt - t + .3) / .6)) * -700
    d = ImageDraw.Draw(img)
    put(img, glow(330, GOLD, .28), 540, 950); put(img, L, 540, 500 + drop + 20 + 0, 1)

def s_trio(img, gt):
    t4, t5 = T(4), T(5); sp = back((gt - t5 + .15) / .55) if gt > t5 - .15 else 0
    if sp <= 0:
        put(img, txt('1 parfum', SERIF_I, 130, IVORY), 540, 420, ease((gt - t4 + .25) / .3), punch(gt, t4 - .1, .12))
        to = wt(4, 'une') - .05
        if gt > to:
            put(img, txt('= 1 odeur', SERIF_I, 110, GOLD), 540, 560, ease((gt - to) / .25))
            u = ease((gt - to - .3) / .3); d = ImageDraw.Draw(img)
            if u > 0: d.line([270, 580, 270 + 540 * u, 545], fill=(235, 105, 95), width=10)
        r = 130 + 8 * math.sin(gt * 5); put(img, glow(250, GOLD, .7), 540, 960); d = ImageDraw.Draw(img); d.ellipse([540 - r, 960 - r, 540 + r, 960 + r], fill=GOLD)
        return
    put(img, txt('3 odeurs', SERIF_I, 170, GOLD), 540, 420, 1, punch(gt, t5 - .1, .3))
    reveal(img, txt('QUI SE RELAIENT', SANS_M, 46, IVORY, 10), 540, 570, gt, wt(5, 'relaient') - .3)
    d = ImageDraw.Draw(img); xs = [540 + (j - 1) * 320 * sp for j in range(3)]; y = 920
    d.line([xs[0], y, xs[2], y], fill=IVORY + (90,), width=3)
    p = clamp((gt - t5 - .35) / 1.5) * 2
    for j, c in enumerate((PEAR, ROSE, AMBER)):
        on = clamp(1 - abs(p - j) * 1.3) if gt < TE(5) else 1
        r = lerp(130, 88, clamp(sp)) * (1 + .22 * on); put(img, glow(int(r * 1.7), c, .35 + .55 * on), xs[j], y); d = ImageDraw.Draw(img)
        d.ellipse([xs[j] - r, y - r, xs[j] + r, y + r], fill=mix((60, 50, 46), c, .45 + .55 * on))
        put(img, txt(('TÊTE', 'CŒUR', 'FOND')[j], SANS_M, 38, IVORY, 8), xs[j], y + 175, clamp(sp))
    px = lerp(xs[0], xs[2], p / 2); put(img, glow(46, (255, 250, 230), 1), px, y - abs(math.sin(p * math.pi)) * 170)

def s_frag(img, gt):
    t = T(6); k = back((gt - t + .35) / .6)
    header(img, gt, t, 'EXEMPLE', 'Fragamour', fb=130, y=310)
    g = [ease((gt - t - .1 - j * .22) / .5) * .26 for j in range(3)]
    flask(img, 540, 1010 + (1 - k) * 500, .92, [(AMBER, g[0]), (ROSE, g[1]), (PEAR, g[2])], gt, 1, 'FRAGAMOUR', 'EXTRAIT DE PARFUM')

def ladder(img, gt, act):  # repère 1-2-3 sous le titre : où on en est dans la pyramide
    for j, c in enumerate((PEAR, ROSE, AMBER)):
        r = 17 if j == act else 10; x = 540 + (j - 1) * 64; y = 452
        if j == act: put(img, glow(36, c, .9), x, y)
        ImageDraw.Draw(img).ellipse([x - r, y - r, x + r, y + r], fill=c if j <= act else (70, 62, 58))

def s_tete(img, gt):
    t7, t8, t9 = T(7), T(8), T(9); tp = wt(7, 'poire') - .1
    if gt < t9 - .1:
        flask(img, 540 + 210, 1080, .62, [(AMBER, .26), (ROSE, .26), (PEAR, .26)], gt, 1 - ease((gt - tp) / .25), 'FRAGAMOUR', 'EXTRAIT DE PARFUM')
        mist(img, gt, t7 - .3, 690, 800, mix(PEAR, IVORY, .4), -1, 90, 11, 1.3, 620)
        if gt > tp:
            k = back((gt - tp) / .45); put(img, glow(300, PEAR, .55), 540, 860, clamp(k))
            put(img, shape(pear, 400, 560).rotate(5 * math.sin(gt * 2), resample=Image.BICUBIC), 540, 840, clamp(k * 2), .6 + .4 * k)
            put(img, txt('poire blanche', SERIF_I, 96, IVORY), 540, 1250, ease((gt - tp) / .3))
        if gt < t8 - .1: put(img, txt('PSCHITT !', SANS_B, 84, GOLD, 8), 540, 360, ease((gt - t7 + .2) / .2), punch(gt, t7, .3))
        else: put(img, txt('NOTE DE TÊTE', SANS_B, 84, PEAR, 6), 540, 360, 1, punch(gt, t8 - .1, .2))
    else:
        header(img, gt, t9, 'MOLÉCULES', 'légères', PEAR, fb=130)
        rng = random.Random(8); d = ImageDraw.Draw(img); d.rounded_rectangle([110, 1240, 970, 1310], 35, fill=SKIN); put(img, txt('TA PEAU', SANS_L, 26, IVORY, 8), 540, 1275, .8)
        d = ImageDraw.Draw(img); tl = wt(9, "s'envolent") - .15
        for i in range(34):
            x = 150 + rng.random() * 780; y = 1215 - rng.random() * 330; dl = rng.random() * .8; v = max(0, gt - tl - dl)
            yy = y - 900 * v ** 1.6 + math.sin(gt * 5 + i) * 10; r = 15 + rng.random() * 13; xx = x + math.sin(gt * 2 + i) * 14 + v * 60
            if yy > 620: put(img, glow(int(r * 1.9), PEAR, .5), xx, yy, .8); ImageDraw.Draw(img).ellipse([xx - r, yy - r, xx + r, yy + r], fill=PEAR)
        tm = wt(9, 'quelques') - .1
        if gt > tm: put(img, txt('quelques minutes', SERIF_I, 100, GOLD), 540, 960, ease((gt - tm) / .3), punch(gt, tm, .2))
    if gt < t9 - .1: ladder(img, gt, 0)

def s_coeur(img, gt):
    t10, t11 = T(10), T(11)
    put(img, txt('NOTE DE CŒUR', SANS_B, 84, ROSE, 6), 540, 360, ease((gt - t10 + .2) / .3), punch(gt, t10 - .1, .2))
    rose(img, 540, 830, 290, (gt - t10 + .25) / 1.9, gt)
    tr = wt(10, 'rose') - .1
    if gt < t11 - .1: put(img, txt('rose de Damas', SERIF_I, 100, IVORY), 540, 1260, ease((gt - tr) / .3), punch(gt, tr, .15))
    else:
        put(img, txt('quelques heures', SERIF_I, 104, GOLD), 540, 1260, ease((gt - t11 - .1) / .3), punch(gt, wt(11, 'quelques') - .1, .15))
        for j in range(3):  # pétales qui tombent lentement
            u = ((gt - t11) * .28 + j * .31) % 1; put(img, shape(petal, 70, 54).rotate(gt * 60 + j * 90, resample=Image.BICUBIC, expand=True), 200 + j * 340 + math.sin(gt * 1.6 + j) * 60, 640 + u * 620, math.sin(u * math.pi))
    ladder(img, gt, 1)
def petal(L, d, w, h): d.ellipse([0, h * .1, w, h * .9], fill=ROSE + (255,)); d.ellipse([w * .15, h * .2, w * .75, h * .55], fill=(250, 176, 190, 255))

def s_fond(img, gt):
    t12, t13, t14 = T(12), T(13), T(14)
    d = ImageDraw.Draw(img); ground = 1240; night = ease((gt - t14 + .2) / .9)
    if gt < t13 - .1:
        put(img, txt('NOTE DE FOND', SANS_B, 84, AMBER, 6), 540, 360, ease((gt - t12 + .2) / .3), punch(gt, t12 - .1, .2))
        ts = wt(12, 'vanille') - .1; q = ease_io((gt - t12) / .9)
        flask(img, 540, 930, .8, [(AMBER, .26 + .1 * q), (ROSE, .26 * (1 - q)), (PEAR, .1 * (1 - q))], gt, 1 - ease((gt - ts) / .25), 'FRAGAMOUR', 'EXTRAIT DE PARFUM')
        for key, lab, y, sd in (('vanille', 'vanille bourbon', 700, -1), ('fève', 'fève tonka', 980, 1)):
            tk = wt(12, key) - .1; k = ease((gt - tk) / .45)
            if k <= 0: continue
            put(img, glow(240, AMBER, .5), 540, y, k); put(img, txt(lab, SERIF_I, 112, IVORY), 540 + sd * (1 - k) * 500, y, k, punch(gt, tk, .1))
            for q in range(5):
                a = q * 1.256 + gt * .6; put(img, glow(16, GOLD, 1), 540 + math.cos(a) * 430, y + math.sin(a) * 95, k * .8)
    else:
        if night < .02 or gt < t14 - .2: header(img, gt, t13, 'MOLÉCULES', 'plus lourdes', AMBER, fb=130)
        else:
            header(img, gt, t14, 'ENCORE LÀ', 'le soir', GOLD, fb=150)
            my = 1000 - 260 * night  # la lune se lève
            put(img, glow(190, (225, 225, 245), .5), 540, my, night)
            M, dm = lay(); dm.ellipse([450, my - 90, 630, my + 90], fill=(240, 236, 220, 255)); dm.ellipse([492, my - 112, 672, my + 68], fill=(0, 0, 0, 0)); img.alpha_composite(fade(M, night))
            rng = random.Random(4)
            for i in range(26): put(img, glow(8, IVORY, 1), 80 + rng.random() * 920, 560 + rng.random() * 420, night * (.5 + .5 * math.sin(gt * 3 + i)))
        d = ImageDraw.Draw(img); d.rounded_rectangle([110, ground, 970, ground + 70], 35, fill=SKIN); put(img, txt('TA PEAU', SANS_L, 26, IVORY, 8), 540, ground + 35, .8)
        slots = [(190 + i * 117, 0) for i in range(7)] + [(248 + i * 117, 1) for i in range(6)]; rng = random.Random(3); order = list(range(13)); rng.shuffle(order)
        for n_, i in enumerate(order):
            x, row = slots[i]; dl = t13 - .15 + n_ * .1 + row * .35; v = gt - dl
            if v <= 0: continue
            r = 54; yf = ground - r - row * 96; y = min(yf, 480 + 2600 * v * v) if v < .8 else yf
            if y >= yf: y = yf - abs(math.sin((v - .5) * 9)) * 26 * math.exp(-(v - .5) * 6)
            put(img, glow(80, AMBER, .45), x, y); d = ImageDraw.Draw(img)
            d.ellipse([x - r, y - r, x + r, y + r], fill=mix(AMBER, (150, 80, 30), .25)); d.ellipse([x - r * .55, y - r * .65, x - r * .05, y - r * .2], fill=(255, 214, 150))
    ladder(img, gt, 2) if gt < t13 - .1 else None

def ribbon(img, gt, x, y0, y1, c0, c1, a=1.0, amp=95):
    L, d = lay()
    for j in range(5):
        pts = []
        for i in range(70):
            u = i / 69; pts.append((x + math.sin(u * 6 - gt * 1.7 + j * .22) * amp * (u * 1.1 + .06) + (j - 2) * 20 * u, lerp(y0, y1, u)))
        for i in range(69): d.line([pts[i], pts[i + 1]], fill=mix(c0, c1, i / 69) + (int(210 * (1 - (i / 69) ** 2)),), width=int(4 + 14 * i / 69))
    img.alpha_composite(fade(L.filter(ImageFilter.GaussianBlur(5)), a))

def s_amber(img, gt):
    t15, t16, t17 = T(15), T(16), T(17)
    if gt < t16 - .15:
        put(img, txt('parfois,', SERIF_I, 130, IVORY), 540, 430, ease((gt - t15 + .25) / .2), punch(gt, t15 - .2, .15)); put(img, txt('LE CHANGEMENT EST', SANS_M, 52, IVORY, 6), 540, 575, ease((gt - wt(15, 'le') + .1) / .25)); te = wt(15, 'énorme') - .05
        n = clamp((gt - te) / .3); put(img, txt('ÉNORME', SANS_B, 210, GOLD), 540, 760, n, 1.7 - .7 * back(n))
        for r in range(4):
            u = (gt - te - r * .1) / .8
            if 0 < u < 1: d = ImageDraw.Draw(img); h = 130 + u * 330; d.line([90, 760 - h, 990, 760 - h], fill=GOLD + (int(220 * (1 - u)),), width=4); d.line([90, 760 + h, 990, 760 + h], fill=GOLD + (int(220 * (1 - u)),), width=4)
        return
    u = ease_io((gt - t17 + .1) / 1.0); smoke = (176, 168, 160)
    header(img, gt, t16, 'AMBER K', None, y=310)
    ribbon(img, gt, 540, 880, 500, mix(smoke, AMBER, u), mix((110, 104, 100), GOLD, u))
    flask(img, 540, 1180, .52, [(mix((92, 66, 50), AMBER, u), .75)], gt, 1, 'AMBER K', 'EAU DE PARFUM')
    a1 = ease((gt - wt(16, 'cigare') + .3) / .3)
    put(img, txt('AU DÉBUT', SANS_M, 36, smoke, 8), 540, 400, a1 * (1 - u)); put(img, txt('cigare', SERIF_I, 150, IVORY), 540, 515, a1 * (1 - u), punch(gt, wt(16, 'cigare') - .2, .15))
    put(img, txt('À LA FIN', SANS_M, 36, GOLD, 8), 540, 400, u); put(img, txt('ambre + vanille', SERIF_I, 126, GOLD), 540, 515, u, punch(gt, wt(17, 'ambre') - .1, .15))

def step(img, gt, n, t, a, b):
    d = ImageDraw.Draw(img); k = back((gt - t + .2) / .35)
    d.ellipse([540 - 62, 330 - 62, 540 + 62, 330 + 62], fill=GOLD); put(img, txt(str(n), SANS_B, 84, INK), 540, 332, 1, .5 + .5 * k)
    put(img, txt(a, SANS_M, 50, IVORY, 6), 540, 455, ease((gt - t) / .3)); 
    if b: put(img, txt(b, SERIF_I, 80, GOLD), 540, 550, ease((gt - t - .15) / .3))

def s_test(img, gt):
    t18, t19, t20, t21, t22 = (T(i) for i in range(18, 23))
    if gt < t19 - .15:
        put(img, txt('LE TEST', SANS_B, 190, GOLD), 540, 760, ease((gt - t18 + .25) / .2), punch(gt, t18 - .1, .5)); reveal(img, txt('comme promis.', SERIF_I, 90, IVORY), 540, 920, gt, t18 + .35, .3)
        d = ImageDraw.Draw(img); u = ease((gt - t18) / .5); d.line([540 - 330 * u, 640, 540 + 330 * u, 640], fill=GOLD, width=4); d.line([540 - 330 * u, 1000, 540 + 330 * u, 1000], fill=GOLD, width=4)
    elif gt < t20 - .15:
        step(img, gt, 1, t19, 'VAPORISE SUR', 'ta peau'); tp = wt(19, 'pas') - .1; k = ease((gt - tp) / .3); d = ImageDraw.Draw(img)
        # poignet + goutte de lumière
        x = lerp(540, 320, k); d.rounded_rectangle([x - 190, 760, x + 190, 1140], 60, fill=SKIN, outline=GOLD, width=4)
        for q in range(4): d.line([(x - 150 + i * 10, 815 + q * 90 + math.sin(i * .35 + q) * 9) for i in range(31)], fill=(94, 69, 58), width=4)
        mist(img, gt, t19 + .1, x + 420, 900, IVORY, -1, 60, 5, 1.0, 330)
        g = ease((gt - t19 - .4) / .5); put(img, glow(150, GOLD, .9), x, 950, g); d = ImageDraw.Draw(img); d.ellipse([x - 26 * g, 950 - 26 * g, x + 26 * g, 950 + 26 * g], fill=(255, 240, 205))
        put(img, txt('PEAU', SANS_M, 40, GOLD, 8), x, 1325, k)
        if k > 0:
            P = Image.new('RGBA', (110, 560), (0, 0, 0, 0)); ImageDraw.Draw(P).polygon([(20, 560), (90, 560), (90, 60), (55, 0), (20, 60)], fill=(226, 218, 204, 255)); put(img, P, 780, 980, k * .75)
            put(img, txt('PAPIER SEUL', SANS_M, 40, IVORY, 4), 780, 1325, k); c = ease((gt - tp - .3) / .3); d = ImageDraw.Draw(img)
            if c > 0: d.line([660, 850, 660 + 240 * c, 850 + 240 * c], fill=(235, 105, 95), width=14)
            if c > .6: d.line([900, 850, 900 - 240 * (c - .6) / .4, 850 + 240 * (c - .6) / .4], fill=(235, 105, 95), width=14)
    elif gt < t21 - .12:
        step(img, gt, 2, t20, 'ATTENDS AU MOINS', None); th = wt(20, 'heure') - .25; put(img, txt('1 heure', SERIF_I, 130, GOLD), 540, 580, ease((gt - th) / .25), punch(gt, th, .2))
        u = clamp((gt - t20 + .1) / (t21 - t20)); L, d = lay(); cx, cy, hw, hh = 540, 980, 170, 260
        def half(y): return 14 + (hw - 14) * (abs(y - cy) / hh) ** .8
        ytop = lerp(cy - hh * .85, cy - 12, u); top = [y for y in range(int(ytop), cy)]
        for y in top: d.line([cx - half(y) + 10, y, cx + half(y) - 10, y], fill=AMBER)
        hb = 40 + 190 * u; 
        for y in range(int(cy + hh - hb), cy + hh): ww = min(half(y) - 10, (y - (cy + hh - hb)) * 1.5 + 6); d.line([cx - ww, y, cx + ww, y], fill=AMBER)
        if u < .97: d.line([cx, cy - 12, cx, cy + hh - hb], fill=GOLD, width=7)
        for s in (-1, 1): d.line([(cx + s * half(y), y) for y in range(cy - hh, cy + hh + 1, 6)], fill=IVORY + (220,), width=5)
        for y in (cy - hh - 16, cy + hh + 16): d.rounded_rectangle([cx - hw - 36, y - 16, cx + hw + 36, y + 16], 14, fill=GOLD)
        put(img, glow(300, AMBER, .3), cx, cy); img.alpha_composite(L)
    elif gt < t22 - .12:
        step(img, gt, 3, t21, 'SENS ENCORE', None); L, d = lay()
        d.rounded_rectangle([110, 1160, 970, 1290], 60, fill=SKIN, outline=GOLD, width=4); img.alpha_composite(L); put(img, txt('TA PEAU', SANS_M, 34, IVORY, 8), 540, 1225, .9)
        for j in range(3): ribbon(img, gt + j * 1.3, 290 + j * 250, 1140, 600, AMBER, GOLD, .8 * ease((gt - t21 + .1) / .4), 60)
        [put(img, glow(110, AMBER, .8), 290 + j * 250, 1150) for j in range(3)]
    else:
        # courbes : qui parle quand
        header(img, gt, t22, 'CE QUE TU SENS LÀ', None, y=310); L, d = lay(); x0, x1, yb = 110, 970, 1180; u = ease_io((gt - t22 + .2) / 1.0)
        d.line([x0, yb, x1, yb], fill=IVORY + (150,), width=4)
        fs = [(PEAR, lambda v: math.exp(-v * 9) * .95), (ROSE, lambda v: math.exp(-((v - .34) / .17) ** 2) * .80), (AMBER, lambda v: .82 / (1 + math.exp(-(v - .55) * 13)) * (1 - .22 * max(0, v - .75) * 4))]
        for c, f in fs:
            B, db = lay(); pts = [(x0 + (x1 - x0) * i / 120, yb - 430 * f(i / 120)) for i in range(int(120 * u) + 1)]
            if len(pts) > 1: db.polygon([(x0, yb)] + pts + [(pts[-1][0], yb)], fill=c + (70,)); db.line(pts, fill=c + (255,), width=8, joint='curve')
            L.alpha_composite(B)
        img.alpha_composite(L)
        for lab, c, x, y in (('TÊTE', PEAR, 240, 735), ('CŒUR', ROSE, 455, 790), ('FOND', AMBER, 850, 770)): put(img, txt(lab, SANS_M, 36, c, 6), x, y, ease((gt - t22 - .3) / .4))
        put(img, txt('PSCHITT', SANS_L, 28, IVORY, 4), 180, 1220, u); put(img, txt('LE SOIR', SANS_L, 28, IVORY, 4), 905, 1220, u)
        tv = wt(22, 'vraiment') - .3; k = ease((gt - tv) / .35)
        if k > 0:
            put(img, glow(230, AMBER, .5), 800, 1000, k * (.7 + .3 * math.sin(gt * 5)))
            put(img, txt('ton vrai parfum', SERIF_I, 112, GOLD), 540, 450, k, punch(gt, tv, .15)); put(img, txt('TU LE PORTES DES HEURES', SANS_M, 36, IVORY, 5), 540, 560, k)

def s_save(img, gt):
    t = T(23); k = back((gt - t + .3) / .5); L, d = lay(); y = 330
    d.rounded_rectangle([100, y, 980, y + 940], 44, fill=(246, 238, 224, 255)); d.rounded_rectangle([122, y + 22, 958, y + 918], 30, outline=GOLD_D, width=3)
    def ct(s, p, sz, yy, c, x=None): f = font(p, sz); d.text((540 - d.textlength(s, font=f) / 2 if x is None else x, yy), s, font=f, fill=c)
    ct('LE TEST DU PARFUM', SANS_B, 52, y + 75, (40, 30, 30)); d.line([400, y + 180, 680, y + 180], fill=GOLD_D, width=4)
    for j, (a, b) in enumerate((('Sur ta peau', 'pas juste sur le papier'), ('Attends 1 heure', 'au moins'), ('Sens encore', "c'est ton vrai parfum"))):
        yy = y + 240 + j * 215; o = gt > t + .05 + j * .3
        d.ellipse([170, yy, 290, yy + 120], fill=GOLD if o else (225, 214, 196)); f = font(SANS_B, 68); d.text((230 - d.textlength(str(j + 1), font=f) / 2, yy + 8), str(j + 1), font=f, fill=INK)
        ct(a, SERIF, 66, yy - 8, (40, 30, 30), 335); ct(b, SERIF_I, 42, yy + 72, (130, 95, 50), 338)
    put(img, glow(420, GOLD, .3), 540, 800)
    img.alpha_composite(fade(L, k * 2).crop((0, 0, W, H - int(max(0, (1 - k) * 300)))), (0, int(max(0, (1 - k) * 300))))
    # marque-page qui se remplit
    tb = wt(23, 'Enregistre') + .45; B, d = lay(); pts = [(838, 270), (938, 270), (938, 440), (888, 398), (838, 440)]; on = gt > tb
    d.polygon(pts, fill=(222, 150, 40, 255) if on else (60, 48, 42, 255)); d.line(pts + [pts[0]], fill=(40, 30, 30, 255), width=6, joint='curve'); 
    s = punch(gt, tb, .5) if on else 1; c = B.crop((788, 220, 988, 490)); put(img, c, 888, 355, clamp(k * 2), s)

def s_question(img, gt):
    t24, t25 = T(24), T(25)
    header(img, gt, t24, 'ET TOI ?', None, y=320); reveal(img, txt('ton parfum sent quoi', SERIF_I, 88, IVORY), 540, 430, gt, wt(24, 'ton') - .1, .3); reveal(img, txt("au bout d'une heure ?", SERIF_I, 88, GOLD), 540, 540, gt, wt(24, 'bout') - .2, .3)
    k = back((gt - t24 - .3) / .5); L, d = lay()
    d.rounded_rectangle([110, 740, 970, 1000], 60, fill=(246, 238, 224, 255)); d.polygon([(230, 990), (340, 990), (220, 1070)], fill=(246, 238, 224, 255))
    s = 'Au bout d\'une heure, le mien sent'; n = int(clamp((gt - t24 - .5) / 1.6) * len(s)); a, b = s[:21], s[21:]
    f = font(SANS_R, 58); d.text((175, 780), a[:n], font=f, fill=(50, 40, 38)); st = b[:max(0, n - 21)].strip(); d.text((175, 870), st, font=f, fill=(50, 40, 38))
    if int(gt * 2.6) % 2 == 0: xx = 185 + (d.textlength(st, font=f) if n > 21 else d.textlength(a[:n], font=f)); yy = 870 if n > 21 else 780; d.line([xx, yy + 10, xx, yy + 74], fill=(200, 130, 40), width=6)
    img.alpha_composite(fade(L, k * 2))
    if gt > t25 - .2:
        put(img, txt('DIS-LE EN COMMENTAIRE', SANS_B, 58, GOLD, 2), 540, 1180, ease((gt - t25 + .2) / .25), punch(gt, t25 - .1, .15)); d = ImageDraw.Draw(img); y = 1270 + 14 * math.sin(gt * 9)
        d.line([500, y, 540, y + 40, 580, y], fill=GOLD, width=9, joint='curve')

def s_outro(img, gt):
    t = T(26); header(img, gt, t, 'ÉPISODE 4', None, y=310); reveal(img, txt("c'est quoi,", SERIF_I, 84, IVORY), 540, 410, gt, t + .5, .3); td = wt(26, 'décante') - .2
    put(img, txt('une décante ?', SERIF_I, 136, GOLD), 540, 530, ease((gt - td) / .3), punch(gt, td, .2))
    u = ease_io((gt - t + .1) / 2.6); flask(img, 330, 1060, .62, [(AMBER, .82 - .3 * u)], gt)
    L, d = lay(); x0, x1, y0, y1 = 730, 850, 930, 1240  # petit vaporisateur
    h = (y1 - y0 - 16) * .9 * u; d.rounded_rectangle([x0 + 8, y1 - 8 - h, x1 - 8, y1 - 8], 16, fill=AMBER + (235,)); d.rounded_rectangle([x0, y0, x1, y1], 24, outline=IVORY + (220,), width=5)
    pts = [(330 + (790 - 330) * v, 835 - math.sin(v * math.pi) * 150 + v * 110) for v in [i / 60 for i in range(61)]]  # arc de gouttes
    img.alpha_composite(L)
    for i in range(12):
        v = (gt * .7 + i / 12) % 1
        if gt > t - .1 and u < .99: q = pts[int(v * 60)]; put(img, glow(24, AMBER, 1), *q); ImageDraw.Draw(img).ellipse([q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9], fill=(255, 205, 130))

SC = dict(hook=s_hook, promise=s_promise, trio=s_trio, frag=s_frag, tete=s_tete, coeur=s_coeur, fond=s_fond, amber=s_amber, test=s_test, save=s_save, question=s_question, outro=s_outro)
SECS = [('hook', 1), ('promise', 3), ('trio', 4), ('frag', 6), ('tete', 7), ('coeur', 10), ('fond', 12), ('amber', 15), ('test', 18), ('save', 23), ('question', 24), ('outro', 26)]
