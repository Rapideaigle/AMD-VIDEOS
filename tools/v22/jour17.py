# Vidéos du 19 déc. 2026 (AVEC VOIX Kev + Chicadi + Manon) :
#  - patin : POV t'emmènes ta crush à la patinoire et tu sais pas patiner, un pschitt de Parisian Musc (innovante, décor patinoire de Noël de nuit)
#  - brr : tendance « Brr Basket » (panier cadeau d'hiver rempli objet par objet) : ta copine te le fait... et le Rosa Vento au fond, c'est le sien
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v21')
import jour16 as J16
from jour16 import *
import render as R

PMUS = lambda: flacon('PARISIAN MUSC', (235, 235, 245), (40, 40, 60), WHITE)
ROSA = lambda: flacon('ROSA VENTO', (245, 150, 170), WHITE, (150, 40, 70))
GFC = (235, 90, 140)        # la copine (Brr Basket)
SKC = [(90, 185, 90), (120, 70, 140), (230, 80, 80), (200, 120, 230), (90, 140, 230)]   # patineurs
ICE = (215, 235, 250)
def lerp(a, b, u): return a + (b - a) * u

def put_hat(img, x, y, s, col=(40, 90, 200), rot=0):
    # bonnet plus haut que v21 (qui cachait les yeux)
    s2 = s * 1.28
    top = y - 70 - 470 * s2 / 2
    paste(img, bonnet(col), x + rot * 1.5, top + 45 * s2, s2 * 0.88, rot=rot)

# ---------- patineur : perso style2 + lames de patin ----------
def skater(color, mood='normal', arms='down', extra=None):
    key = ('skater', color, mood, arms, extra)
    if key in R._sc: return R._sc[key]
    base = character(color, mood, arms, extra).copy()
    d = ImageDraw.Draw(base)
    for lx in (120, 165):
        d.rounded_rectangle([lx - 12, 452, lx + 46, 468], 4, fill=(190, 195, 205), outline=BLACK, width=3)
    R._sc[key] = base
    return base

# ---------- décor : patinoire de Noël de nuit ----------
BULBS = [(255, 80, 80), (255, 210, 60), (90, 200, 120), (90, 160, 255), (255, 120, 200)]
def bg_patinoire(d, S, Rr):
    for y in range(0, 1000, 20):
        k = y / 1000
        Rr(0, y, W, y + 20, (int(15 + 35 * k), int(20 + 40 * k), int(55 + 70 * k)))
    rng = random.Random(4)
    for i in range(40):
        x, y = rng.random() * W, rng.random() * 600
        d.ellipse([(x - 3) * S, (y - 3) * S, (x + 3) * S, (y + 3) * S], fill=(255, 255, 230))
    # immeubles au loin
    for i, (x, h) in enumerate([(0, 300), (150, 420), (300, 260), (700, 380), (860, 300), (980, 450)]):
        Rr(x, 860 - h, x + 140, 870, (35, 40, 70))
        for wy in range(880 - h, 840, 50):
            for wx in range(x + 20, x + 130, 40):
                if (wx + wy + i) % 3: Rr(wx, wy, wx + 18, wy + 24, (255, 215, 120))
    # grand sapin au fond
    for k, (yy, w) in enumerate([(380, 120), (500, 170), (620, 220), (740, 270)]):
        d.polygon([(540 - w) * S, (yy + 140) * S, 540 * S, (yy - 60) * S, (540 + w) * S, (yy + 140) * S], fill=(30, 120 - k * 8, 65), outline=BLACK)
    Rr(515, 880, 565, 940, (110, 70, 40), 5)
    d.polygon([540 * S, 270 * S, 556 * S, 310 * S, 600 * S, 312 * S, 565 * S, 338 * S, 578 * S, 380 * S, 540 * S, 355 * S, 502 * S, 380 * S,
               515 * S, 338 * S, 480 * S, 312 * S, 524 * S, 310 * S], fill=(255, 220, 60), outline=BLACK)
    for i in range(22):
        x = 540 + (rng.random() - 0.5) * 2 * (60 + (i / 22) * 220); y = 370 + (i / 22) * 500
        d.ellipse([(x - 14) * S, (y - 14) * S, (x + 14) * S, (y + 14) * S], fill=BULBS[i % 5], outline=BLACK, width=3 * S)
    # bande de la patinoire (balustrade du fond)
    Rr(0, 900, W, 1010, (250, 250, 255), 6)
    Rr(0, 890, W, 915, (215, 45, 55), 5)
    for x in range(60, W, 240): Rr(x, 935, x + 160, 985, (90, 140, 230), 4, 8)
    # glace
    Rr(0, 1010, W, H, ICE)
    for i in range(26):
        x, y = rng.random() * W, 1040 + rng.random() * 880; w = 80 + rng.random() * 220
        d.arc([(x - w) * S, (y - 30) * S, (x + w) * S, (y + 30) * S], 190, 350, fill=(185, 210, 235), width=4 * S)
    for x in (180, 540, 900):
        d.rectangle([(x - 30) * S, 1020 * S, (x + 30) * S, 1700 * S], fill=(232, 244, 255))
J.BG['patinoire'] = bg_patinoire

def garland(img, lt):
    dr = ImageDraw.Draw(img)
    pts = [(x, 160 + 60 * math.sin(x / W * math.pi)) for x in range(-20, W + 40, 20)]
    dr.line(pts, fill=(30, 30, 30), width=5)
    for i, x in enumerate(range(10, W, 70)):
        y = 165 + 60 * math.sin(x / W * math.pi)
        on = (i + int(lt * 4)) % 3 != 0
        c = BULBS[i % 5] if on else (90, 90, 90)
        dr.ellipse([x - 13, y, x + 13, y + 30], fill=c, outline=BLACK, width=3)

def bg_skaters(img, lt, n=4, speed=1.0):
    for i in range(n):
        x = ((lt * 220 * speed + i * 330) % (W + 400)) - 200
        pcs(img, skater(SKC[i % 5], 'happy', 'hip'), x, 1180, 0.45, rot=-8)

def patinoire(img, lt, others=True, scroll=0.0):
    if scroll:
        b = bg('patinoire'); off = int(scroll) % W
        img.alpha_composite(b.crop((off, 0, W, H)), (0, 0)); img.alpha_composite(b.crop((0, 0, off, H)), (W - off, 0))
    else:
        img.alpha_composite(bg('patinoire'))
    garland(img, lt)
    if others: bg_skaters(img, lt)

def rail(img):
    dr = ImageDraw.Draw(img)
    for x in (70, 330): dr.rounded_rectangle([x - 14, 1340, x + 14, 1660], 6, fill=(200, 205, 215), outline=BLACK, width=5)
    dr.rounded_rectangle([-20, 1330, 380, 1372], 16, fill=(215, 45, 55), outline=BLACK, width=6)

def hero_rail(img, lt, mood='gene', arms='hug', wob=1.0):
    rot = math.sin(lt * 9) * 7 * wob
    x = 210 + math.sin(lt * 13) * 10 * wob
    pcs(img, skater(TURQ, mood, arms), x, 1400, 1.0, rot=rot)
    put_hat(img, x, 1400, 1.0, (40, 90, 200), rot=rot)
    rail(img)

def crush_at(img, lt, x, mood, arms='hip', rot=0, y=1400):
    pcs(img, skater(CRUSHC, mood, arms, 'bow'), x, y, 1.0, rot=rot, sq=sq(lt, 2, 0.02, 0.3))
    put_hat(img, x, y, 1.0, (255, 120, 170), rot=rot)

def ice_spray(img, lt, x, y, t0=0.0, life=0.7, dirx=1):
    if not (t0 <= lt < t0 + life): return
    k = (lt - t0) / life; dr = ImageDraw.Draw(img); rng = random.Random(7)
    for i in range(26):
        a = math.radians(200 + rng.random() * 70) if dirx > 0 else math.radians(270 + rng.random() * 70)
        v = 200 + rng.random() * 260
        px = x + math.cos(a) * v * k * (1 if dirx > 0 else 1); py = y + math.sin(a) * v * k + 300 * k * k
        r = 6 + rng.random() * 8
        dr.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 255), outline=(170, 200, 230))

def speed_lines(img, lt):
    dr = ImageDraw.Draw(img); rng = random.Random(11)
    for i in range(14):
        y = 950 + rng.random() * 700; x = (rng.random() * W * 2 - lt * 2200) % (W + 400) - 200
        dr.line([x, y, x + 180 + rng.random() * 160, y], fill=(255, 255, 255), width=6)

def stars_head(img, lt, x, y):
    for i in range(4):
        a = lt * 5 + i * math.pi / 2
        paste(img, text_sprite('*', 110, YELLOW, 10), x + math.cos(a) * 120, y + math.sin(a) * 35)

# ================= LA PATINOIRE (innovante, Parisian Musc) =================
def sc_p_hook(img, lt, d):
    J.img_ref[0] = img; patinoire(img, lt)
    cx = 720 + math.sin(lt * 2.2) * 220
    crush_at(img, lt, cx, mood_for('girl', lt, 'happy'), 'hip', rot=-math.cos(lt * 2.2) * 10)
    hero_rail(img, lt, 'shock' if lt < 1.4 else 'gene')
    hook_txt(['TA CRUSH', 'À LA PATINOIRE'], lt)
    if lt > 1.6: dp(img, panel(['TOI : TU SAIS', 'PAS PATINER.'], WHITE, 58), 540, 780, pop(lt, 1.6), rot=-3)

def sc_p_mur(img, lt, d):
    J.img_ref[0] = img; patinoire(img, lt)
    cx = ((lt * 900) % (W + 600)) - 300
    crush_at(img, lt, cx, 'happy', 'hip', rot=-10)
    hero_rail(img, lt, 'gene', wob=1.6)
    sweat(img, 320, 1020, lt)
    mins = min(20, 2 + int(lt * 10))
    dp(img, panel(['COLLÉ AU MUR'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=3)
    dp(img, text_sprite('%d MIN' % mins, 120, YELLOW, 14), 540, 620, 1.0, rot=-4)
    if lt > 0.8: dp(img, text_sprite('ELLE : TOUR 14', 56, WHITE, 9), 760, 800, pop(lt, 0.8), rot=4)

def sc_p_spray(img, lt, d):
    J.img_ref[0] = img; s0 = C('s', 1.4); sp = lt > s0
    patinoire(img, lt)
    hero_rail(img, lt, 'proud' if sp else 'gene', 'spray' if sp else 'hug', wob=0.6)
    if sp:
        paste(img, PMUS(), 300, 1170, 0.3, rot=-15)
        if lt < s0 + 1.4: mist(img, lt, 300, 1120, 1, 16, (245, 245, 255))
    dp(img, panel(['PLAN B :'], WHITE, 64), 540, 420, pop(lt, 0.0), rot=-3)
    if sp: dp(img, panel(['UN PSCHITT DE', 'PARISIAN MUSC'], (235, 235, 245), 62), 540, 640, pop(lt, s0), rot=3)

def sc_p_ask(img, lt, d):
    J.img_ref[0] = img; patinoire(img, lt)
    k = ease_out(clamp(lt / 0.45))
    x = 1250 - (1250 - 640) * k
    crush_at(img, lt, x, mood_for('girl', lt, 'love'), 'nose' if k > 0.9 else 'hip', rot=-14 * (1 - k) + 6 * k)
    ice_spray(img, lt, x + 40, 1630, 0.3, 0.7)
    hero_rail(img, lt, 'happy', wob=0.4)
    if k > 0.9: SE.sniff(img, lt, 520, 1020); hearts(img, lt, 3, 640, 1000, 150)
    if lt < 0.9: dp(img, text_sprite('SKRRRT', 100, WHITE, 12), 800, 1250, pop(lt, 0.2), rot=-6)
    dp(img, bubble("Attends... c'est quoi, ce parfum ?", 54, 540, tail='right'), 600, 470, pop(lt, 0.1))

def sc_p_rep(img, lt, d):
    J.img_ref[0] = img; g0 = C('g', 1.2); e0 = C('e', 2.4)
    patinoire(img, lt)
    crush_at(img, lt, 640, 'love' if lt < e0 else 'shock', 'nose' if lt < e0 else 'up', rot=6)
    if lt < g0:
        hero_rail(img, lt, mood_for('x', lt, 'proud'), 'hug', wob=0.3)
    else:
        u = lt - g0
        x = 210 + 620 * ease_out(clamp(u / 1.3)) + max(0, u - 1.3) * 180
        rot = math.sin(u * 14) * 14 * min(1, u * 2) + (max(0, lt - e0) * 520)
        rail(img)
        pcs(img, skater(TURQ, 'shock' if lt > e0 else 'proud', 'wave' if lt < e0 else 'up'), x, 1400, 1.0, rot=rot)
        put_hat(img, x, 1400, 1.0, (40, 90, 200), rot=rot)
        ice_spray(img, lt, x - 60, 1630, g0, 0.8, -1)
    if lt > g0 + 0.3: dp(img, panel(['« PARISIAN MUSC. »'], (235, 235, 245), 62), 540, 460, pop(lt, g0 + 0.3), rot=-3)
    if lt > e0: dp(img, panel(['GROSSE ERREUR.'], (255, 90, 90), 70), 540, 680, pop(lt, e0), rot=4)

def sc_p_chen(img, lt, d):
    J.img_ref[0] = img; a0 = C('a', 1.45)
    patinoire(img, lt, others=False, scroll=lt * 900)
    speed_lines(img, lt)
    hx = 800 + math.sin(lt * 3) * 30
    for i in range(5, 0, -1):
        tx = hx - 210 * i
        x = min(tx, -300 + (lt - 0.15 * (i - 1)) * 1600) if lt > 0.15 * (i - 1) else -400
        if i == 1:
            crush_at(img, lt, x, mood_for('girl', lt, 'love'), 'hug', rot=12)
        else:
            pcs(img, skater(SKC[i % 5], 'love', 'hug'), x, 1400, 0.9, rot=12, sq=sq(lt, 3, 0.03, i))
    pcs(img, skater(TURQ, 'shock', 'up'), hx, 1400, 1.0, rot=-12 + math.sin(lt * 12) * 6)
    put_hat(img, hx, 1400, 1.0, (40, 90, 200), rot=-12)
    hearts(img, lt, 4, 400, 1000, 300)
    dp(img, panel(['TOUTE LA PATINOIRE', 'TE SUIT.'], WHITE, 58), 540, 440, pop(lt, 0.1), rot=-3)
    if lt > a0: dp(img, bubble('Attends-moi !', 58, 420, tail='left'), 380, 760, pop(lt, a0))

def sc_p_end(img, lt, d):
    J.img_ref[0] = img; f0 = C('f', 1.8)
    patinoire(img, lt, others=False)
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([960, 900, 1120, 1720], 10, fill=(250, 250, 255), outline=BLACK, width=7)
    dr.rectangle([960, 900, 990, 1720], fill=(215, 45, 55), outline=BLACK, width=5)
    shake = 14 * math.sin(lt * 60) * max(0, 1 - lt * 2)
    for i in range(4, 0, -1):
        t0 = 0.12 * i
        tx = 860 - 150 * i
        x = tx if lt > t0 + 0.25 else -300 + (tx + 300) * ease_out(clamp((lt - 0.0) / (t0 + 0.25)))
        if i == 1: crush_at(img, lt, x, 'love', 'hug', rot=-10)
        else: pcs(img, skater(SKC[i % 5], 'shock' if lt < 1 else 'love', 'hug'), x, 1400, 0.9, rot=-10 - i * 3)
    pcs(img, skater(TURQ, 'shock', 'up'), 880 + shake, 1400, 1.0, rot=-25, sq=-0.12)
    put_hat(img, 880 + shake, 1400, 1.0, (40, 90, 200), rot=-25)
    stars_head(img, lt, 840, 1060)
    if lt < 1.0: dp(img, text_sprite('BOUM !', 130, (255, 60, 60), 14), 700, 1180, pop(lt, 0.0), rot=-8)
    dp(img, panel(['TON PARFUM :', 'UN AIMANT.'], WHITE, 60), 540, 450, pop(lt, 0.4), rot=-3)
    if lt > f0: dp(img, panel(['TOI : TOUJOURS', 'PAS DE FREINS.'], YELLOW, 60), 540, 720, pop(lt, f0), rot=3)

# ================= LE BRR BASKET (tendance, Rosa Vento) =================
def bg_cocon(d, S, Rr):
    Rr(0, 0, W, H, (235, 205, 170))
    for x in range(0, W, 90): Rr(x, 0, x + 40, 1150, (228, 196, 160))
    # grande fenêtre de nuit
    Rr(110, 240, 600, 900, (30, 40, 85), 10, 16)
    for i, (x, h) in enumerate([(130, 250), (240, 360), (360, 200), (460, 300)]):
        Rr(x, 890 - h, x + 100, 890, (20, 25, 55))
        for wy in range(910 - h, 870, 45):
            if (wy + i) % 2: Rr(x + 20, wy, x + 45, wy + 22, (255, 210, 110))
    Rr(110, 860, 600, 900, (240, 245, 255))
    d.rounded_rectangle([110 * S, 240 * S, 600 * S, 900 * S], 16 * S, outline=BLACK, width=10 * S)
    d.line([355 * S, 240 * S, 355 * S, 900 * S], fill=(140, 90, 50), width=14 * S)
    d.line([110 * S, 560 * S, 600 * S, 560 * S], fill=(140, 90, 50), width=14 * S)
    Rr(80, 900, 630, 935, (160, 110, 60), 6)
    # lampadaire
    d.line([860 * S, 520 * S, 860 * S, 1150 * S], fill=(60, 50, 40), width=10 * S)
    d.polygon([780 * S, 520 * S, 940 * S, 520 * S, 900 * S, 400 * S, 820 * S, 400 * S], fill=(255, 225, 140), outline=BLACK)
    # cadre
    Rr(720, 620, 980, 820, (250, 245, 235), 6, 6)
    d.polygon([760 * S, 790 * S, 840 * S, 680 * S, 900 * S, 760 * S, 940 * S, 720 * S, 950 * S, 790 * S], fill=(120, 170, 220))
    # canapé
    Rr(-20, 1080, W + 20, 1330, (170, 50, 60), 7, 40)
    Rr(-20, 1250, W + 20, 1420, (150, 40, 50), 7, 30)
    Rr(620, 1060, 900, 1300, (60, 110, 80), 6, 20)   # plaid sur le canapé
    for x in range(640, 900, 50): d.line([x * S, 1060 * S, x * S, 1300 * S], fill=(200, 60, 60), width=6 * S)
    # parquet + tapis
    Rr(0, 1420, W, H, (165, 110, 70))
    for y in range(1450, H, 60): d.line([0, y * S, W * S, y * S], fill=(145, 95, 60), width=4 * S)
    d.ellipse([60 * S, 1560 * S, 1020 * S, 1880 * S], fill=(240, 230, 215), outline=BLACK, width=5 * S)
J.BG['cocon'] = bg_cocon

def win_snow(img, lt):
    dr = ImageDraw.Draw(img); rng = random.Random(8)
    for i in range(26):
        x = 125 + rng.random() * 460; sp = 60 + rng.random() * 70
        y = 255 + (rng.random() * 600 + lt * sp) % 600
        r = 4 + rng.random() * 4
        dr.ellipse([x - r, y - r, x + r, y + r], fill=WHITE)

def fairy(img, lt):
    dr = ImageDraw.Draw(img)
    pts = [(x, 130 + 40 * math.sin(x / 140)) for x in range(-20, W + 40, 20)]
    dr.line(pts, fill=(40, 30, 20), width=4)
    for i, x in enumerate(range(20, W, 80)):
        y = 135 + 40 * math.sin(x / 140)
        on = (i + int(lt * 3)) % 4 != 0
        dr.ellipse([x - 11, y, x + 11, y + 24], fill=(255, 220, 120) if on else (120, 100, 60), outline=BLACK, width=3)

def basket_body():
    def fn(d, S, im):
        d.arc([60 * S, 0, 340 * S, 230 * S], 180, 360, fill=BLACK, width=22 * S)
        d.arc([60 * S, 0, 340 * S, 230 * S], 180, 360, fill=(190, 140, 70), width=14 * S)
        d.polygon([20 * S, 110 * S, 380 * S, 110 * S, 330 * S, 300 * S, 70 * S, 300 * S], fill=(200, 150, 80), outline=BLACK)
        for y in range(130, 300, 28): d.line([(30 + (y - 110) * 0.25) * S, y * S, (370 - (y - 110) * 0.25) * S, y * S], fill=(160, 110, 50), width=6 * S)
        for x in range(70, 340, 40): d.line([x * S, 112 * S, (x + (200 - x) * 0.12) * S, 298 * S], fill=(175, 125, 60), width=5 * S)
        d.rounded_rectangle([10 * S, 100 * S, 390 * S, 132 * S], 12 * S, fill=(210, 160, 90), outline=BLACK, width=6 * S)
        # nœud rouge
        d.polygon([200 * S, 116 * S, 150 * S, 80 * S, 150 * S, 150 * S], fill=(220, 40, 50), outline=BLACK)
        d.polygon([200 * S, 116 * S, 250 * S, 80 * S, 250 * S, 150 * S], fill=(220, 40, 50), outline=BLACK)
        d.ellipse([185 * S, 100 * S, 215 * S, 132 * S], fill=(240, 60, 70), outline=BLACK, width=4 * S)
    return R.sprite('basket', 400, 310, fn)

def plaid():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 200 * S, 120 * S], 16 * S, fill=(200, 50, 55), outline=BLACK, width=6 * S)
        for x in range(30, 200, 45): d.line([x * S, 0, x * S, 120 * S], fill=(40, 90, 60), width=10 * S)
        for y in (35, 80): d.line([0, y * S, 200 * S, y * S], fill=(40, 90, 60), width=10 * S)
    return R.sprite('plaid', 200, 120, fn)

def mug():
    def fn(d, S, im):
        d.rounded_rectangle([10 * S, 40 * S, 130 * S, 170 * S], 18 * S, fill=WHITE, outline=BLACK, width=6 * S)
        d.arc([110 * S, 70 * S, 170 * S, 140 * S], 270, 90, fill=BLACK, width=10 * S)
        d.ellipse([18 * S, 40 * S, 122 * S, 66 * S], fill=(110, 60, 35), outline=BLACK, width=4 * S)
        for x in (45, 85): d.arc([x * S, 0, (x + 26) * S, 40 * S], 90, 270, fill=(180, 180, 190), width=6 * S)
    return R.sprite('mug', 175, 175, fn)

def baume():
    def fn(d, S, im):
        d.rounded_rectangle([20 * S, 40 * S, 70 * S, 160 * S], 10 * S, fill=(255, 140, 180), outline=BLACK, width=5 * S)
        d.rounded_rectangle([24 * S, 0, 66 * S, 48 * S], 8 * S, fill=WHITE, outline=BLACK, width=5 * S)
    return R.sprite('baume', 90, 160, fn)

BX, BY = 540, 1300
ITEMS = [(lambda: chaussette((220, 40, 50)), 455, 1185, -15, 0.9), (plaid, 590, 1190, 8, 0.8), (mug, 650, 1170, 5, 0.75), (baume, 500, 1165, -10, 0.8)]

def table(img):
    dr = ImageDraw.Draw(img)
    dr.rectangle([520, 1460, 560, 1650], fill=(110, 70, 40), outline=BLACK, width=5)
    dr.ellipse([300, 1420, 780, 1500], fill=(150, 100, 60), outline=BLACK, width=7)

def basket(img, n_items, fly=None):
    table(img)
    for i in range(n_items):
        f, x, y, rot, s = ITEMS[i]; paste(img, f(), x, y, s, rot=rot)
    if fly: fly(img)
    paste(img, basket_body(), BX, BY, 1.0)

def throw(img, lt, i, t0=0.1, dur=0.55):
    f, x, y, rot, s = ITEMS[i]
    u = clamp((lt - t0) / dur)
    if u >= 1: paste(img, f(), x, y, s, rot=rot); return True
    if lt < t0: return False
    px = lerp(900, x, u); py = lerp(1150, y, u) - math.sin(u * math.pi) * 330
    paste(img, f(), px, py, s * 1.1, rot=rot + u * 360)
    return False

def salon(img, lt, hero='happy', gf='happy', hero_arms='down', gf_arms='hug', gfx=860):
    img.alpha_composite(bg('cocon')); win_snow(img, lt); fairy(img, lt)
    pcs(img, character(TURQ, hero, hero_arms), 220, 1400, 1.0, sq=sq(lt, 2, 0.02))
    pcs(img, character(GFC, gf, gf_arms, 'bow'), gfx, 1400, 1.0, sq=sq(lt, 2, 0.02, 0.4))

def item_tag(img, lt, n, lines, col=WHITE, t0=0.6):
    dp(img, text_sprite('OBJET %d' % n, 64, YELLOW, 10), 540, 400, pop(lt, 0.0), rot=-4)
    if lt > t0: dp(img, panel(lines, col, 58), 540, 600, pop(lt, t0), rot=3)

def sc_b_hook(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, mood_for('x', lt, 'happy'), mood_for('gf', lt, 'proud'), 'down', 'hug')
    basket(img, 0)
    hook_txt(['TA COPINE TE FAIT', 'LE BRR BASKET'], lt)
    if lt > 1.3: dp(img, panel(['LE PANIER D\'HIVER', 'DE TIKTOK'], WHITE, 56), 540, 790, pop(lt, 1.3), rot=-3)

def sc_b_1(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'happy', mood_for('gf', lt, 'happy'), 'down', 'spray' if lt < 0.4 else 'hip')
    basket(img, 0, lambda im: throw(im, lt, 0))
    item_tag(img, lt, 1, ['CHAUSSETTES', 'TOUTES DOUCES'])

def sc_b_2(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'happy', mood_for('gf', lt, 'happy'), 'down', 'spray' if (lt % 0.9) < 0.3 else 'hip')
    basket(img, 1, lambda im: (throw(im, lt, 1, 0.05, 0.5), throw(im, lt, 2, 0.75, 0.5)))
    item_tag(img, lt, 2, ['PLAID +', 'CHOCOLAT CHAUD'], t0=0.5)

def sc_b_3(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'love' if lt > 0.9 else 'happy', mood_for('gf', lt, 'proud'), 'down', 'hip')
    basket(img, 3, lambda im: throw(im, lt, 3, 0.05, 0.5))
    if lt > 0.9: hearts(img, lt, 3, 230, 1000, 120)
    item_tag(img, lt, 3, ['BAUME À LÈVRES'], (255, 170, 200), t0=0.5)
    if lt > 1.3: dp(img, text_sprite('« POUR PLUS TARD »', 60, WHITE, 10), 540, 790, pop(lt, 1.3), rot=-4)

def rays(img, lt, x, y, k=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    for i in range(12):
        a = lt * 0.8 + i * math.pi / 6; b = a + 0.16
        dr.polygon([(x, y), (x + math.cos(a) * 700, y + math.sin(a) * 700), (x + math.cos(b) * 700, y + math.sin(b) * 700)], fill=(255, 230, 120, int(150 * k)))
    img.alpha_composite(lay)

def sc_b_4(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp((lt - 0.4) / 0.6))
    salon(img, lt, 'shock' if lt < 1.4 else 'love', 'proud', 'up', 'hip')
    if k > 0: rays(img, lt, 540, 1200 - 300 * k, k)
    basket(img, 4, lambda im: paste(im, ROSA(), 540, 1200 - 300 * k, 0.25 + 0.55 * k) if k > 0 else None)
    dp(img, text_sprite('ET AU FOND...', 70, WHITE, 10), 540, 400, pop(lt, 0.0), rot=-3)
    if lt > 1.1: dp(img, panel(['ROSA VENTO ?!'], (255, 170, 190), 72), 540, 560, pop(lt, 1.1), rot=3)
    if lt > 1.4: hearts(img, lt, 3, 230, 1000, 120)

def sc_b_twist(img, lt, d):
    J.img_ref[0] = img; g0 = C('g', 0.25); s0 = C('s', 1.6)
    u = ease_out(clamp((lt - g0) / 0.45))
    gfx = 860 - 220 * math.sin(u * math.pi) if u < 1 else 860
    salon(img, lt, 'shock' if lt < s0 else 'gene', mood_for('gf', lt, 'proud'), 'up' if lt < s0 else 'down', 'spray' if lt > s0 else 'hip', gfx=gfx)
    basket(img, 4)
    fx, fy = lerp(540, 930, u), lerp(900, 1100, u)
    paste(img, ROSA(), fx, fy, lerp(0.8, 0.3, u), rot=-15 * u)
    if lt > s0 and lt < s0 + 1.4: mist(img, lt, 900, 1050, -1, 16, (255, 220, 230))
    if lt > g0 + 0.2: dp(img, text_sprite('ZOUP !', 100, (255, 90, 140), 12), 760, 820, pop(lt, g0 + 0.2), rot=8)
    if lt > 0.9: dp(img, panel(['« ÇA C\'EST LE MIEN. »'], WHITE, 58), 540, 450, pop(lt, 0.9), rot=-3)
    if lt > s0 + 0.2: dp(img, panel(['POUR QUE LE PANIER', 'SENTE BON.'], (255, 200, 215), 54), 540, 660, pop(lt, s0 + 0.2), rot=3)

def sc_b_end(img, lt, d):
    J.img_ref[0] = img; f0 = C('f', 1.85)
    salon(img, lt, 'gene', 'happy', 'up', 'hip')
    basket(img, 4)
    paste(img, ROSA(), 930, 1100, 0.3, rot=-15)
    hearts(img, lt, 3, 880, 950, 120)
    paste(img, chaussette((220, 40, 50)), 330, 1180, 0.9, rot=20 + math.sin(lt * 6) * 8)
    sweat(img, 300, 1040, lt)
    dp(img, panel(['LE PANIER :', '5 ÉTOILES.'], WHITE, 60), 540, 450, pop(lt, 0.3), rot=-3)
    if lt > f0: dp(img, panel(['TOI : T\'AS EU', 'DES CHAUSSETTES.'], YELLOW, 60), 540, 720, pop(lt, f0), rot=3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_p_', 'sc_b_') and callable(f) and f.__module__ == __name__: R.SCENES[n[3:]] = f
R.TITLES.update({'p_hook': 'LA PATINOIRE', 'p_mur': 'LA PATINOIRE', 'p_spray': 'LE PLAN B', 'p_ask': 'TA CRUSH', 'p_rep': 'LA RÉPONSE',
                 'p_chen': 'LA CHENILLE', 'p_end': 'LA CHUTE',
                 'b_hook': 'LE BRR BASKET', 'b_1': 'LE BRR BASKET', 'b_2': 'LE BRR BASKET', 'b_3': 'LE BRR BASKET', 'b_4': 'LE BRR BASKET',
                 'b_twist': 'LE RETOURNEMENT', 'b_end': 'LA CHUTE'})
R.KEY |= {'PARISIAN', 'MUSC', 'MUSC.', 'ROSA', 'VENTO', 'VENTO', 'PATINOIRE.', 'PATINER.', 'BRR', 'BASKET', 'CHAUSSETTES.', 'FREINS.', 'AIMANT.',
          'ERREUR.', 'MIEN.', 'ÉTOILES.'}
