# Vidéos du 5 déc. 2026 : zombie (tendance), VTC, petit frère, belle-mère
import sys, json, math, random
for p in ['v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9']: sys.path.insert(0, '/home/claude/amd-videos/tools/' + p)
import serie as SE  # charge tout le moteur (scènes, style2, caméra)
import render as R
from render import *
import bise as B
from bise import dp, CRUSH, POTE, dog
import bise2 as B2
from bise2 import pcs, sq, mood_for
import style2 as ST
character = ST.character2
MOM = (150, 110, 220); KID = (230, 80, 80)
ZOMBS = [(95, 110, 80), (120, 90, 110), (80, 95, 120)]

def mkbg(key, draw):
    if key in R._bg: return R._bg[key]
    S = 2
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def Rr(x0, y0, x1, y1, fill, w=0, r=0):
        d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=BLACK if w else None, width=w * S)
    draw(d, S, Rr)
    im = im.resize((W, H), Image.LANCZOS); R._bg[key] = im
    return im

# ---------- décors ----------
def bg_ruines(d, S, Rr):
    for y in range(0, 1340, 20):
        k = y / 1340
        Rr(0, y, W, y + 20, (int(40 + 50 * k), int(60 + 60 * k), int(50 + 30 * k)))
    d.ellipse([720 * S, 180 * S, 920 * S, 380 * S], fill=(230, 240, 200))
    d.ellipse([770 * S, 230 * S, 810 * S, 270 * S], fill=(205, 215, 175))
    x = -30
    for i, h in enumerate((700, 520, 820, 600, 760)):
        Rr(x, 1340 - h, x + 230, 1350, (60, 65, 70), 6)
        # haut cassé
        d.polygon([x * S, (1340 - h) * S, (x + 80) * S, (1340 - h - 60) * S, (x + 150) * S, (1340 - h + 10) * S, (x + 230) * S, (1340 - h - 30) * S, (x + 230) * S, (1340 - h + 4) * S, x * S, (1340 - h + 4) * S], fill=(60, 65, 70))
        for wy in range(1340 - h + 60, 1280, 130):
            for j, wx in enumerate((x + 35, x + 130)):
                lit = (i + j + wy // 130) % 3 == 0
                Rr(wx, wy, wx + 60, wy + 80, (240, 200, 90) if lit else (30, 30, 35), 4)
        x += 220
    Rr(0, 1340, W, H, (70, 70, 75), 6)
    for xx in range(40, W, 240): Rr(xx, 1680, xx + 130, 1700, (200, 200, 120))
    # voiture renversée
    Rr(640, 1250, 1020, 1350, (170, 50, 40), 6, 20)
    for cx in (700, 960): d.ellipse([(cx - 40) * S, 1210 * S, (cx + 40) * S, 1290 * S], fill=(30, 30, 30), outline=BLACK, width=5 * S)

def bg_voiture(d, S, Rr):
    for y in range(0, 1000, 20):
        k = y / 1000
        Rr(0, y, W, y + 20, (int(20 + 40 * k), int(20 + 30 * k), int(60 + 50 * k)))
    Rr(0, 1000, W, H, (40, 40, 50))

def bg_carte(d, S, Rr):
    Rr(0, 0, W, H, (235, 230, 215))
    for i in range(0, W, 140): d.line([i * S, 0, i * S, H * S], fill=(215, 210, 195), width=6 * S)
    for j in range(0, H, 140): d.line([0, j * S, W * S, j * S], fill=(215, 210, 195), width=6 * S)
    d.ellipse([120 * S, 560 * S, 960 * S, 1400 * S], fill=(180, 220, 160))
    d.ellipse([160 * S, 600 * S, 920 * S, 1360 * S], outline=(250, 200, 60), width=34 * S)
    d.ellipse([160 * S, 600 * S, 920 * S, 1360 * S], outline=BLACK, width=6 * S)
    d.ellipse([400 * S, 840 * S, 680 * S, 1120 * S], fill=(130, 180, 230), outline=BLACK, width=5 * S)
    d.text((385 * S, 940 * S), 'PARIS', font=font(LUCK, 70 * S), fill=WHITE, stroke_width=6 * S, stroke_fill=BLACK)
    d.text((330 * S, 470 * S), 'PÉRIPH', font=font(LUCK, 90 * S), fill=(200, 140, 20), stroke_width=7 * S, stroke_fill=BLACK)

def bg_chambre(d, S, Rr):
    Rr(0, 0, W, H, (180, 210, 250))
    for xx in range(0, W, 110): Rr(xx, 0, xx + 55, 1330, (170, 200, 245))
    Rr(0, 1330, W, H, (190, 140, 95))
    for yy in range(1330, H, 70): d.line([0, yy * S, W * S, yy * S], fill=(160, 115, 75), width=4 * S)
    Rr(640, 260, 960, 640, (250, 245, 230), 8, 8)
    Rr(665, 285, 935, 615, (140, 200, 240))
    d.line([800 * S, 285 * S, 800 * S, 615 * S], fill=BLACK, width=6 * S)
    Rr(560, 1080, 1060, 1200, WHITE, 7, 25); Rr(540, 1180, 1080, 1340, (90, 120, 200), 7, 20)

def bg_salle(d, S, Rr):
    Rr(0, 0, W, H, (240, 200, 150))
    for xx in range(30, W, 120):
        for yy in range(40, 1300, 120): d.ellipse([xx * S, yy * S, (xx + 26) * S, (yy + 26) * S], fill=(225, 180, 130))
    Rr(0, 1300, W, H, (130, 85, 55))
    Rr(380, 240, 700, 520, (200, 160, 60), 8, 6); Rr(405, 265, 675, 495, (150, 200, 230))
    d.ellipse([480 * S, 330 * S, 600 * S, 450 * S], fill=(250, 220, 100), outline=BLACK, width=5 * S)
    d.line([540 * S, 0, 540 * S, 140 * S], fill=BLACK, width=5 * S)
    d.polygon([470 * S, 200 * S, 610 * S, 200 * S, 580 * S, 140 * S, 500 * S, 140 * S], fill=(255, 230, 130), outline=BLACK)

def bg_mariage(d, S, Rr):
    Rr(0, 0, W, H, (255, 225, 235))
    for i in range(14):
        a = math.pi * i / 13
        cx, cy = 540 - math.cos(a) * 420, 1050 - math.sin(a) * 560
        for k, col in enumerate(((255, 120, 160), (255, 255, 255), (255, 170, 200))):
            d.ellipse([(cx - 50 + k * 22) * S, (cy - 50 + k * 10) * S, (cx + k * 22) * S, (cy + k * 10) * S], fill=col, outline=BLACK, width=3 * S)
    Rr(0, 1330, W, H, (250, 250, 250))
    Rr(380, 1330, 700, H, (220, 60, 90))

BG = {'ruines': bg_ruines, 'voiture': bg_voiture, 'carte': bg_carte, 'chambre': bg_chambre, 'salle': bg_salle, 'mariage': bg_mariage}
def bg(k): return mkbg('j_' + k, BG[k])

# ---------- objets ----------
def flacon(name, body, label=CREAM, txt=BLACK, sub=None):
    def fn(d, S, im):
        d.rounded_rectangle([115 * S, 0, 185 * S, 70 * S], 12 * S, fill=(40, 35, 30), outline=BLACK, width=6 * S)
        d.rounded_rectangle([40 * S, 65 * S, 260 * S, 450 * S], 45 * S, fill=body, outline=BLACK, width=7 * S)
        d.rounded_rectangle([62 * S, 90 * S, 90 * S, 420 * S], 12 * S, fill=tuple(min(255, c + 60) for c in body))
        d.rounded_rectangle([65 * S, 190 * S, 235 * S, 330 * S], 12 * S, fill=label, outline=BLACK, width=4 * S)
        lines = name.split(' ') + ([sub] if sub else [])
        f = font(ANTON, 38 * S)
        for i, l in enumerate(lines):
            tw = d.textlength(l, font=f); d.text((150 * S - tw / 2, (200 + i * 44) * S), l, font=f, fill=txt)
    return R.sprite(('flacon', name), 300, 460, fn)

def mist(img, lt, x, y, dirx=-1, n=14, col=(255, 250, 235)):
    dr = ImageDraw.Draw(img)
    for i in range(n):
        ph = (lt * 1.8 + i / n) % 1
        xx = x + dirx * ph * 260; yy = y + math.sin(i * 7) * 70 * ph; r = 8 + ph * 22
        dr.ellipse([xx - r, yy - r, xx + r, yy + r], fill=col + (int(210 * (1 - ph)),))

def phone_scr(key, draw):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 300 * S, 520 * S], 44 * S, fill=(25, 25, 30), outline=BLACK, width=6 * S)
        d.rounded_rectangle([16 * S, 34 * S, 284 * S, 486 * S], 26 * S, fill=WHITE)
        draw(d, S)
    return R.sprite(('ph', key), 300, 520, fn)

def stars(n):
    def dr(d, S):
        d.text((50 * S, 70 * S), 'NOTE', font=font(LUCK, 44 * S), fill=BLACK)
        for i in range(5):
            cx, cy = 60 + (i % 3) * 90, 220 + (i // 3) * 100
            pts = []
            for k in range(10):
                rr = 38 if k % 2 == 0 else 16; a = -math.pi / 2 + k * math.pi / 5
                pts += [(cx + math.cos(a) * rr) * S, (cy + math.sin(a) * rr) * S]
            d.polygon(pts, fill=YELLOW if i < n else (210, 210, 210), outline=BLACK)
    return phone_scr(('stars', n), dr)

def gps():
    def dr(d, S):
        d.rectangle([16 * S, 34 * S, 284 * S, 486 * S], fill=(220, 235, 220))
        d.line([60 * S, 420 * S, 150 * S, 250 * S, 240 * S, 120 * S], fill=(60, 130, 240), width=16 * S)
        d.ellipse([220 * S, 100 * S, 260 * S, 140 * S], fill=(230, 50, 50), outline=BLACK, width=4 * S)
        d.rounded_rectangle([40 * S, 50 * S, 200 * S, 110 * S], 14 * S, fill=(40, 160, 90))
        d.text((58 * S, 54 * S), '5 MIN', font=font(LUCK, 46 * S), fill=WHITE)
    return phone_scr('gps', dr)

def agenda():
    def dr(d, S):
        d.text((40 * S, 60 * S), 'AGENDA', font=font(LUCK, 46 * S), fill=(220, 60, 100))
        for i, t in enumerate(('LUNDI', 'MERCREDI', 'SAMEDI')):
            d.rounded_rectangle([34 * S, (140 + i * 105) * S, 266 * S, (225 + i * 105) * S], 16 * S, fill=(255, 210, 225), outline=BLACK, width=4 * S)
            d.text((50 * S, (160 + i * 105) * S), t + ' ♥' if False else t, font=font(LUCK, 38 * S), fill=BLACK)
    return phone_scr('agenda', dr)

def mini_phone():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 60 * S, 100 * S], 10 * S, fill=(30, 30, 35), outline=BLACK, width=4 * S)
        d.rounded_rectangle([7 * S, 10 * S, 53 * S, 88 * S], 6 * S, fill=(120, 200, 255))
    return R.sprite('miniph', 60, 100, fn)

def sunglasses():
    def fn(d, S, im):
        for x in (0, 70): d.rounded_rectangle([x * S, 0, (x + 60) * S, 36 * S], 12 * S, fill=BLACK)
        d.line([55 * S, 10 * S, 75 * S, 10 * S], fill=BLACK, width=6 * S)
    return R.sprite('lunettes', 130, 40, fn)

def table(img, y=1300):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 1180 * S, 300 * S], 20 * S, fill=WHITE, outline=BLACK, width=7 * S)
        for x in range(0, 1180, 80): d.rectangle([x * S, 0, (x + 40) * S, 300 * S], fill=(250, 220, 220))
        d.rounded_rectangle([0, 0, 1180 * S, 300 * S], 20 * S, outline=BLACK, width=7 * S)
        for px in (180, 590, 1000):
            d.ellipse([(px - 90) * S, 20 * S, (px + 90) * S, 90 * S], fill=WHITE, outline=BLACK, width=5 * S)
        d.ellipse([480 * S, -40 * S, 700 * S, 60 * S], fill=(200, 120, 50), outline=BLACK, width=6 * S)
    paste(img, R.sprite('table', 1180, 300, fn), 540, y + 150)

def dash(img, lt):
    def fn(d, S, im):
        d.rounded_rectangle([-40 * S, 0, 1120 * S, 700 * S], 60 * S, fill=(55, 55, 65), outline=BLACK, width=8 * S)
        d.rounded_rectangle([60 * S, 60 * S, 1020 * S, 140 * S], 20 * S, fill=(70, 70, 82))
    paste(img, R.sprite('dash', 1080, 700, fn), 540, 1660)
    dr = ImageDraw.Draw(img)
    dr.ellipse([140, 1150, 500, 1510], outline=BLACK, width=40)
    dr.ellipse([150, 1160, 490, 1500], outline=(40, 40, 45), width=24)
    dr.line([320, 1330, 320, 1500], fill=(40, 40, 45), width=24)

def city_lights(img, lt):
    dr = ImageDraw.Draw(img)
    for i in range(12):
        x = (i * 173 - lt * 500) % 1300 - 100
        h = 200 + (i * 97) % 300
        dr.rectangle([x, 1000 - h, x + 110, 1000], fill=(30, 30, 60), outline=BLACK, width=4)
        for wy in range(1000 - h + 30, 980, 60):
            dr.rectangle([x + 20, wy, x + 45, wy + 30], fill=(250, 210, 90))
            dr.rectangle([x + 65, wy, x + 90, wy + 30], fill=(250, 210, 90) if (i + wy) % 3 else (60, 60, 90))

def hdog(glasses=False):
    def fn(d, S, im):
        for lx in (60, 100, 170, 210):
            d.rounded_rectangle([lx*S, 150*S, (lx + 22)*S, 215*S], 8*S, fill=(150, 100, 60), outline=BLACK, width=4*S)
        d.rounded_rectangle([40*S, 90*S, 240*S, 170*S], 40*S, fill=(200, 145, 85), outline=BLACK, width=6*S)
        d.line([240*S, 110*S, 280*S, 60*S], fill=BLACK, width=10*S)
        d.ellipse([-10*S, 20*S, 110*S, 130*S], fill=(200, 145, 85), outline=BLACK, width=6*S)
        d.ellipse([-20*S, 25*S, 15*S, 95*S], fill=(130, 80, 40), outline=BLACK, width=4*S)
        d.ellipse([85*S, 25*S, 120*S, 95*S], fill=(130, 80, 40), outline=BLACK, width=4*S)
        if glasses:
            for ex in (25, 70): d.rounded_rectangle([(ex - 22)*S, 52*S, (ex + 22)*S, 78*S], 8*S, fill=BLACK)
            d.line([45*S, 60*S, 50*S, 60*S], fill=BLACK, width=5*S)
        else:
            for ex in (25, 70): d.arc([(ex - 12)*S, 55*S, (ex + 12)*S, 75*S], 200, 340, fill=BLACK, width=6*S)
        d.ellipse([40*S, 82*S, 60*S, 98*S], fill=BLACK)
        d.arc([25*S, 88*S, 75*S, 118*S], 20, 160, fill=BLACK, width=5*S)
        d.rounded_rectangle([42*S, 105*S, 62*S, 135*S], 10*S, fill=(240, 100, 120), outline=BLACK, width=3*S)
    return R.sprite(('hdog', glasses), 290, 220, fn)

def zombie(i, mood='normal', arms='zomb'):
    return character(ZOMBS[i % 3], mood, arms)

def sweat(img, x, y, lt):
    dr = ImageDraw.Draw(img)
    yy = y + (lt * 120) % 60
    dr.ellipse([x, yy, x + 26, yy + 38], fill=(120, 200, 255), outline=BLACK, width=3)

def hearts(img, lt, n, cx, cy, spread=300):
    for i in range(n):
        ph = (lt * 0.9 + i / n) % 1
        paste(img, heart(70), cx + math.sin(i * 2.7 + lt * 2) * spread, cy - ph * 450, 0.5 + ph * 0.5, alpha=clamp(1.3 - ph))

def hook_txt(lines, lt, col=YELLOW):
    dp(img_ref[0], text_sprite('POV :', 90, WHITE, 12), 540, 330)
    for i, l in enumerate(lines):
        dp(img_ref[0], text_sprite(l, 84 if len(l) < 20 else 72, col, 12), 540, 450 + i * 110)
img_ref = [None]
def C(k, d=0.6): return B.CFG.get(k, d)

# ================= ZOMBIE (tendance) =================
def sc_z_hook(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('ruines'))
    for i, (x, y, s) in enumerate(((140, 1200, 0.85), (930, 1210, 0.85), (800, 1170, 0.95))):
        pcs(img, zombie(i, B2.mood_for('x', lt, 'normal', i)), x + math.sin(lt * 3 + i) * 15 - (1 if x > 540 else -1) * lt * 25, y, s, rot=math.sin(lt * 4 + i) * 5)
        SE.sniff(img, lt, x + (-110 if x > 540 else 110), y - 330)
    pcs(img, character(TURQ, 'shock', 'down'), 470, 1180, 1.1, sq=sq(lt, 4, 0.04))
    sweat(img, 560, 760, lt)
    hook_txt(['APOCALYPSE ZOMBIE'], lt)
    dp(img, panel(['JOUR 1'], (255, 80, 60), 62), 540, 610, pop(lt, 0.9))

def sc_z_spray(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('ruines'))
    pcs(img, character(TURQ, 'proud', 'spray'), 380, 1180, 1.15, sq=sq(lt))
    paste(img, bottle(), 640, 860, 0.55, rot=-20)
    mist(img, lt, 610, 800, 1, 18, (200, 255, 250))
    for i, (x, y) in enumerate(((820, 600), (230, 700), (900, 980))):
        paste(img, sparkle(70), x, y, 0.6 + 0.4 * math.sin(lt * 7 + i))
    pcs(img, zombie(1, 'shock'), 900, 1210, 0.85)
    dp(img, panel(['IMAGINATION'], (120, 225, 225), 76), 540, 470, pop(lt, 0.25), rot=-3)

def sc_z_run(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('ruines'))
    dr = ImageDraw.Draw(img)
    for i in range(9):
        y = 700 + i * 90; x = (i * 211 + lt * 1500) % 1300 - 150
        dr.line([x, y, x + 180, y], fill=(255, 255, 255, 170), width=8)
    pcs(img, character(TURQ, 'shock', 'up'), 230, 1170 - abs(math.sin(lt * 12)) * 30, 1.05, rot=8)
    for i in range(3):
        x = 560 + i * 190 - lt * 40
        pcs(img, zombie(i, 'love'), x, 1190 - abs(math.sin(lt * 12 + i)) * 25, 0.9, rot=-6)
    hearts(img, lt, 5, 760, 900, 260)
    if lt > C('nopas', 0.9): dp(img, panel(['PAS POUR', 'TE MANGER'], YELLOW, 70), 540, 500, pop(lt, C('nopas', 0.9)), rot=3)

def sc_z_ask(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('ruines'))
    pcs(img, character(TURQ, 'shock', 'down'), 250, 1200, 0.95)
    pcs(img, zombie(0, mood_for('zomb', lt, 'normal'), 'point'), 720, 1180, 1.35, sq=sq(lt, 3, 0.04))
    dp(img, bubble("Frère... c'est quoi ton parfum ?", 60, 560, tail='right'), 560, 560, pop(lt, -0.1))

def sc_z_horde(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('ruines'))
    pcs(img, character(TURQ, 'shock', 'up'), 830, 1000, 1.0, sq=sq(lt, 3, 0.05))
    pts = [(120, 1330), (300, 1360), (480, 1330), (650, 1380), (900, 1400), (210, 1500), (420, 1520), (640, 1530), (860, 1560)]
    for i, (x, y) in enumerate(pts):
        jit = math.sin(lt * 9 + i) * 10
        pcs(img, zombie(i, 'love', 'up'), x + jit, y - 120, 0.62)
        paste(img, mini_phone(), x + 70 + jit, y - 520 + math.sin(lt * 7 + i) * 15, 0.9, rot=math.sin(i) * 15)
    if lt > C('lien', 1.0): dp(img, panel(['ILS VEULENT', 'TOUS LE LIEN'], YELLOW, 72), 540, 480, pop(lt, C('lien', 1.0)), rot=-3)
    else: dp(img, text_sprite('LA HORDE', 120, (255, 80, 60), 14), 540, 480, pop(lt, 0.0))

# ================= VTC =================
def car_scene(img, lt, hero_mood, cli_mood, cli_arms='down', enter=1.0):
    img.alpha_composite(bg('voiture')); city_lights(img, lt)
    pcs(img, character(TURQ, hero_mood, 'down'), 320, 1180, 1.1, sq=sq(lt, 2, 0.02))
    cx = 760 + (1 - enter) * 500
    pcs(img, character(MOM, cli_mood, cli_arms, 'bun'), cx, 1180, 1.1, sq=sq(lt, 2, 0.03, 0.3))
    dash(img, lt)

def sc_u_hook(img, lt, d):
    img_ref[0] = img
    car_scene(img, lt, B2.mood_for('x', lt, 'proud'), 'normal', enter=ease_out(clamp(lt / 0.5)))
    paste(img, gps(), 760, 1440, 0.55, rot=4)
    hook_txt(["T'ES CHAUFFEUR VTC"], lt)
    if lt > C('amber', 1.8): dp(img, panel(['AMBER K'], (240, 160, 60), 76), 540, 610, pop(lt, C('amber', 1.8)), rot=-3)

def sc_u_sniff(img, lt, d):
    img_ref[0] = img
    car_scene(img, lt, 'proud', mood_for('cli', lt, 'love'))
    SE.sniff(img, lt, 640, 780)
    hearts(img, lt, 4, 760, 850, 120)
    dp(img, bubble('Oh, ça sent trop bon ici !', 60, 520, tail='right'), 600, 560, pop(lt, -0.1))

def sc_u_tour(img, lt, d):
    img_ref[0] = img
    car_scene(img, lt, 'shock', mood_for('cli', lt, 'happy'))
    paste(img, gps(), 760, 1420, 0.6 * pop(lt, 0.2, 0.3), rot=4)
    dp(img, bubble('Vous pouvez faire encore un tour ?', 58, 560, tail='right'), 600, 560, pop(lt, -0.1))

def sc_u_map(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('carte'))
    a = lt * 5.0
    x, y = 540 + math.cos(a) * 380, 980 + math.sin(a) * 380
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([x - 50, y - 30, x + 50, y + 30], 14, fill=BLACK)
    dr.rounded_rectangle([x - 44, y - 24, x + 44, y + 24], 12, fill=(250, 250, 250))
    dr.ellipse([890, 920, 950, 980], fill=(230, 50, 50), outline=BLACK, width=5)
    tours = int(a / (2 * math.pi)) + 1
    dp(img, panel(['TOUR N° ' + str(min(tours, 99))], WHITE, 60), 300, 300, 1.0)
    mins = int(5 + (115 * clamp(lt / max(0.1, d - 0.2))))
    dp(img, panel(['%dH%02d' % (mins // 60, mins % 60)], (255, 80, 60) if mins > 60 else YELLOW, 72), 800, 300, pop(lt, 0.0))
    dp(img, text_sprite('DESTINATION : 5 MIN', 56, WHITE, 9), 540, 1440)

def sc_u_end(img, lt, d):
    img_ref[0] = img
    car_scene(img, lt, 'shock', mood_for('cli', lt, 'proud'), 'hug')
    paste(img, stars(5), 760, 1430, 0.6 * pop(lt, 0.1, 0.3), rot=-4)
    sweat(img, 380, 780, lt)
    if lt > C('desc', 1.0): dp(img, panel(['MAIS JE', 'DESCENDS PAS'], YELLOW, 70), 540, 500, pop(lt, C('desc', 1.0)), rot=3)
    else: dp(img, panel(['5 ÉTOILES'], YELLOW, 76), 540, 500, pop(lt, 0.0))

# ================= PETIT FRÈRE =================
VANILLA = lambda: flacon('VANILLA EXOTICA', (245, 220, 160), WHITE, (120, 80, 30))

def sc_f_hook(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('chambre'))
    pcs(img, character(TURQ, 'shock' if lt > 0.6 else 'normal', 'down'), 250, 1180, 1.1, sq=sq(lt))
    pcs(img, character(KID, B2.mood_for('x', lt, 'happy'), 'up'), 720, 1250, 0.8, sq=sq(lt, 3, 0.05))
    paste(img, VANILLA(), 860, 830 + bob(lt, 3, 10), 0.45, rot=15 + math.sin(lt * 6) * 8)
    hook_txt(['TON PETIT FRÈRE', 'A TROUVÉ TON PARFUM'], lt)

def sc_f_spray(img, lt, d):
    img_ref[0] = img; img.alpha_composite(background('salon'))
    paste(img, hdog(), 820, 1310, 1.1)
    pcs(img, character(KID, 'happy', 'spray'), 400, 1250, 0.85, sq=sq(lt, 4, 0.05))
    paste(img, VANILLA(), 560, 930, 0.35, rot=-25)
    mist(img, lt, 560, 900, 1, 22, (255, 245, 215))
    n = min(14, 1 + int(lt * 12))
    dp(img, panel(['PSCHITT x' + str(n)], (255, 120, 170), 72), 540, 380, 1.0 + (0.08 if (lt * 12) % 1 < 0.3 and n < 14 else 0), rot=math.sin(lt * 20) * 3)
    for k, lab, y in ((C('lui', 1.0), 'SUR LUI', 540), (C('cana', 1.6), 'SUR LE CANAPÉ', 650), (C('chien', 2.3), 'SUR LE CHIEN', 760)):
        if lt > k: dp(img, text_sprite(lab, 76, YELLOW, 11), 540, y, pop(lt, k, 0.25))

def sc_f_mere(img, lt, d):
    img_ref[0] = img; img.alpha_composite(background('salon'))
    shake = math.sin(lt * 45) * 7
    pcs(img, character(MOM, mood_for('mom', lt, 'shock'), 'up', 'bun'), 360 + shake, 1170, 1.2, sq=sq(lt, 4, 0.04))
    paste(img, hdog(), 800, 1310, 1.1)
    mist(img, lt, 800, 1180, 1, 8, (255, 245, 215))
    dp(img, bubble('Pourquoi le chien sent la vanille ?!', 60, 520, tail='left'), 520, 560, pop(lt, -0.1), rot=math.sin(lt * 9) * 2)

def sc_f_bottle(img, lt, d):
    img_ref[0] = img; img.alpha_composite(background('burst'))
    paste(img, VANILLA(), 540, 1050 + bob(lt, 2, 10), 1.4 * pop(lt, -0.1, 0.3), rot=math.sin(lt * 3) * 4)
    for i, (x, y) in enumerate([(200, 760), (880, 700), (230, 1300), (860, 1320)]):
        paste(img, sparkle(80), x, y, 0.6 + 0.4 * math.sin(lt * 6 + i))
    dp(img, text_sprite('VANILLA EXOTICA', 100, WHITE, 14), 540, 430, pop(lt, -0.1))

def sc_f_dog(img, lt, d):
    img_ref[0] = img
    zero = lt > C('zero', 1.6)
    img.alpha_composite(background('park'))
    paste(img, hdog(True), 300, 1300, 1.3)
    paste(img, agenda(), 330, 860, 0.7 * pop(lt, 0.0, 0.3), rot=-6)
    hearts(img, lt, 4, 300, 1000, 150)
    pcs(img, character(TURQ, 'gene' if zero else 'shock', 'down'), 800, 1180, 1.05)
    dp(img, panel(['LE CHIEN : 3 RDV'], (255, 120, 170), 62), 540, 380, pop(lt, 0.0))
    if zero:
        dr = ImageDraw.Draw(img)
        for cx in (720, 800, 880): dr.ellipse([cx - 70, 600, cx + 70, 720], fill=(130, 130, 145), outline=BLACK, width=5)
        for i in range(10):
            ph = (lt * 2 + i / 10) % 1
            x = 680 + (i * 37) % 240; y = 720 + ph * 300
            dr.line([x, y, x - 8, y + 40], fill=(90, 160, 255), width=6)
        dp(img, panel(['TOI : 0'], (255, 80, 60), 80), 800, 520, pop(lt, C('zero', 1.6)), rot=4)

# ================= BELLE-MÈRE =================
CRUSHF = lambda: flacon('INSTANT CRUSH', (235, 60, 90), (255, 230, 235), (150, 20, 50))

def dinner(img, lt, hero='normal', fille='normal', mom='normal', mom_arms='down', lean=0.0, momx=830):
    img.alpha_composite(bg('salle'))
    pcs(img, character(MOM, mom, mom_arms, 'bun'), momx - lean * 200, 1150, 1.05, rot=lean * 14, sq=sq(lt, 2, 0.03, 0.6))
    pcs(img, character(CRUSH, fille, 'down', 'bow'), 540, 1150, 1.0, sq=sq(lt, 2, 0.03, 0.3))
    pcs(img, character(TURQ, hero, 'down'), 230, 1150, 1.05, sq=sq(lt, 2, 0.03))
    table(img, 1290)

def sc_b_hook(img, lt, d):
    img_ref[0] = img
    dinner(img, lt, 'shock' if lt < 1.2 else 'normal', B2.mood_for('x', lt, 'happy', 1), B2.mood_for('x', lt, 'normal', 2))
    sweat(img, 320, 760, lt)
    hook_txt(['PREMIER REPAS', 'CHEZ SES PARENTS'], lt)

def sc_b_sniff(img, lt, d):
    img_ref[0] = img
    lean = ease_out(clamp(lt / 0.4))
    dinner(img, lt, 'shock', 'normal', mood_for('mom', lt, 'love'), 'down', lean, 760)
    SE.sniff(img, lt, 420, 780)
    hearts(img, lt, 4, 560, 820, 140)
    dp(img, bubble("Il sent trop bon, lui ! C'est quoi ?", 58, 540, tail='right'), 600, 520, pop(lt, -0.1))

def sc_b_bottle(img, lt, d):
    img_ref[0] = img; img.alpha_composite(background('purple'))
    paste(img, CRUSHF(), 540, 1050 + bob(lt, 2, 10), 1.4 * pop(lt, -0.1, 0.3), rot=math.sin(lt * 3) * 4)
    for i in range(5): paste(img, heart(80), 160 + i * 190, 1450 + math.sin(lt * 5 + i) * 20, 0.8)
    dp(img, text_sprite('INSTANT CRUSH', 110, WHITE, 14), 540, 430, pop(lt, -0.1))

def sc_b_epouse(img, lt, d):
    img_ref[0] = img
    dinner(img, lt, 'shock', 'shock', mood_for('mom', lt, 'proud'), 'point')
    dp(img, bubble('Ma fille... épouse-le.', 66, 520, tail='right'), 620, 540, pop(lt, -0.1))
    dp(img, text_sprite('!!!', 120, (255, 80, 60), 12), 540, 820, pop(lt, 0.7))

def sc_b_copine(img, lt, d):
    img_ref[0] = img
    shake = math.sin(lt * 40) * 6
    dinner(img, lt, 'gene', mood_for('fille', lt, 'shock'), 'proud')
    dp(img, bubble('Maman ! Ça fait deux semaines !', 60, 540, tail='left'), 560 + shake, 540, pop(lt, -0.1))

def sc_b_mariage(img, lt, d):
    img_ref[0] = img; img.alpha_composite(bg('mariage'))
    pcs(img, character(TURQ, 'shock', 'down'), 400, 1180, 1.1, sq=sq(lt))
    pcs(img, character(CRUSH, 'love', 'hug', 'bow'), 680, 1180, 1.1, sq=sq(lt, ph=0.3))
    pcs(img, character(MOM, 'happy', 'up', 'bun'), 930, 1260, 0.8, sq=sq(lt, 3, 0.05))
    hearts(img, lt, 6, 540, 950, 380)
    dp(img, panel(['JUIN'], YELLOW, 120), 540, 470, pop(lt, 0.15), rot=-5)

for n, f in list(globals().items()):
    if n[:5] in ('sc_z_', 'sc_u_', 'sc_f_', 'sc_b_'): R.SCENES[n[3:]] = f
R.TITLES.update({'z_hook': 'APOCALYPSE', 'z_spray': 'LE PLAN', 'z_run': 'LA FUITE', 'z_ask': 'LE ZOMBIE', 'z_horde': 'PARTIE 1',
                 'u_hook': 'MODE VTC', 'u_sniff': 'LA CLIENTE', 'u_tour': 'LA CLIENTE', 'u_map': 'LE TRAJET', 'u_end': 'LE VERDICT',
                 'f_hook': 'ALERTE', 'f_spray': 'LE CARNAGE', 'f_mere': 'MAMAN', 'f_bottle': 'LE PARFUM', 'f_dog': 'LE VERDICT',
                 'b_hook': 'LE REPAS', 'b_sniff': 'BELLE-MAMAN', 'b_bottle': 'LE PARFUM', 'b_epouse': 'BELLE-MAMAN', 'b_copine': 'TA COPINE', 'b_mariage': 'LE VERDICT'})
R.KEY |= {'ZOMBIE', 'ZOMBIES', 'IMAGINATION.', 'MANGER.', 'HORDE.', 'LIEN.', 'VTC', 'AMBER', 'K.', 'BON', 'TOUR', 'MINUTES.', 'HEURES', 'ÉTOILES...', 'DESCENDS',
          'FRÈRE', 'PARFUM.', 'QUATORZE', 'PSCHITTS.', 'CHIEN.', 'CHIEN', 'VANILLE', 'VANILLA', 'EXOTICA.', 'TROIS', 'RENDEZ-VOUS', 'ZÉRO.',
          'PARENTS', 'INSTANT', 'CRUSH.', 'ÉPOUSE-LE.', 'MAMAN', 'SEMAINES', 'MARIAGE', 'JUIN.', 'PARFUM'}
