# Vidéos du 13 déc. 2026 (sans voix, crédits ElevenLabs épuisés jusqu'au 13 déc. 16 h 42) :
#  - marche : le marché de Noël, tout le monde sent ton parfum, même le Père Noël (innovante, nouveau décor marché de Noël de nuit), Cœur Blanc
#  - porte : tendance « Shoulder carry mirror selfie » adaptée (selfie miroir, porté sur l'épaule), Musc Fruité
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v15')
import jour10 as J10
from jour10 import *
import render as R

SANTA = (200, 30, 40)
VEND = (245, 245, 245)     # crêpier (tablier blanc)
KIDC = [(230, 80, 80), (90, 140, 230), (90, 185, 90), (250, 200, 60)]

CBLANC = lambda: flacon('CŒUR BLANC', (250, 250, 255), (255, 225, 235), (170, 40, 80))
MFRUIT = lambda: flacon('MUSC FRUITÉ', (255, 150, 90), WHITE, (190, 60, 30))

# ---------- décors ----------
def bg_marche(d, S, Rr):
    for y in range(0, 1450, 20):
        k = y / 1450
        Rr(0, y, W, y + 20, (int(15 + 30 * k), int(20 + 30 * k), int(55 + 45 * k)))
    rng = random.Random(11)
    for i in range(40):
        x, y = rng.random() * W, rng.random() * 700
        r = 2 + rng.random() * 3
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(255, 255, 230))
    d.ellipse([820 * S, 150 * S, 960 * S, 290 * S], fill=(250, 245, 215))
    # petits chalets au loin
    for i, x in enumerate((-60, 250, 560, 870)):
        Rr(x, 1000, x + 260, 1300, (130, 80, 50), 5, 4)
        d.polygon([(x - 30) * S, 1010 * S, (x + 130) * S, 860 * S, (x + 290) * S, 1010 * S], fill=(90, 50, 30), outline=BLACK)
        d.polygon([(x - 30) * S, 1010 * S, (x + 130) * S, 860 * S, (x + 290) * S, 1010 * S, (x + 270) * S, 1020 * S, (x + 130) * S, 890 * S, (x - 10) * S, 1020 * S], fill=WHITE)
        Rr(x + 40, 1060, x + 220, 1180, (255, 200, 110), 4, 6)
    # guirlande
    d.line([0, 760 * S, 540 * S, 840 * S, W * S, 760 * S], fill=(30, 30, 30), width=5 * S)
    for i in range(16):
        x = 20 + i * 70; y = 760 + 80 * (1 - abs(x - 540) / 540) + 10
        d.ellipse([(x - 13) * S, (y - 4) * S, (x + 13) * S, (y + 24) * S], fill=[(255, 220, 90), (255, 90, 90), (120, 220, 255)][i % 3])
    Rr(0, 1300, W, H, (235, 240, 250))
    for i in range(30):
        x, y = rng.random() * W, 1320 + rng.random() * 600
        d.ellipse([(x - 30) * S, (y - 8) * S, (x + 30) * S, (y + 8) * S], fill=(215, 222, 240))

def bg_miroir(d, S, Rr):
    # entrée vue DANS le miroir
    Rr(0, 0, W, H, (245, 228, 205))
    for xx in range(0, W, 120): Rr(xx, 0, xx + 60, 1430, (240, 220, 195))
    # porte d'entrée (gauche)
    Rr(60, 520, 420, 1430, (150, 100, 65), 7, 8)
    Rr(95, 560, 385, 960, (165, 115, 78), 4, 6); Rr(95, 1000, 385, 1400, (165, 115, 78), 4, 6)
    d.ellipse([340 * S, 960 * S, 375 * S, 995 * S], fill=YELLOW, outline=BLACK, width=4 * S)
    # porte-manteau + plante (droite)
    d.line([930 * S, 500 * S, 930 * S, 1430 * S], fill=(90, 60, 40), width=16 * S)
    for a in (-1, 1): d.line([930 * S, 560 * S, (930 + a * 70) * S, 520 * S], fill=(90, 60, 40), width=12 * S)
    d.polygon([860 * S, 580 * S, 1000 * S, 580 * S, 1020 * S, 900 * S, 840 * S, 900 * S], fill=(200, 80, 60), outline=BLACK)
    Rr(780, 1260, 900, 1430, (200, 120, 80), 5, 10)
    for k in range(5):
        a = -1.2 + k * 0.6
        d.ellipse([(840 + math.sin(a) * 90 - 35) * S, (1160 - math.cos(a) * 60 - 70) * S, (840 + math.sin(a) * 90 + 35) * S, (1160 - math.cos(a) * 60 + 70) * S], fill=(70, 160, 80), outline=BLACK, width=4 * S)
    Rr(0, 1430, W, H, (180, 140, 110))
    for xx in range(0, W, 150): d.line([xx * S, 1430 * S, xx * S, H * S], fill=(165, 125, 98), width=4 * S)

for k, f in {'marche': bg_marche, 'miroir': bg_miroir}.items(): J.BG[k] = f

# ---------- objets ----------
def snow(img, lt, n=50):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay); rng = random.Random(5)
    for i in range(n):
        x0, sp, r = rng.random() * W, 80 + rng.random() * 120, 4 + rng.random() * 6
        y = (rng.random() * H + lt * sp) % H
        x = x0 + math.sin(lt * 1.5 + i) * 25
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))
    img.alpha_composite(lay)

def chalet_back(sign, col):
    def fn(d, S, im):
        d.rounded_rectangle([20 * S, 200 * S, 660 * S, 980 * S], 8 * S, fill=(150, 95, 55), outline=BLACK, width=7 * S)
        for y in range(240, 980, 50): d.line([20 * S, y * S, 660 * S, y * S], fill=(125, 78, 45), width=4 * S)
        d.rounded_rectangle([70 * S, 300 * S, 610 * S, 640 * S], 10 * S, fill=(255, 205, 120), outline=BLACK, width=6 * S)
        d.polygon([0, 220 * S, 340 * S, 0, 680 * S, 220 * S], fill=(95, 55, 30), outline=BLACK)
        d.polygon([0, 220 * S, 340 * S, 0, 680 * S, 220 * S, 660 * S, 240 * S, 340 * S, 40 * S, 20 * S, 240 * S], fill=WHITE, outline=BLACK)
        d.rounded_rectangle([170 * S, 120 * S, 510 * S, 220 * S], 14 * S, fill=col, outline=BLACK, width=6 * S)
        f = font(LUCK, 58 * S); tw = d.textlength(sign, font=f)
        d.text((340 * S - tw / 2, 136 * S), sign, font=f, fill=WHITE, stroke_width=3 * S, stroke_fill=BLACK)
        for i in range(9):
            x = 50 + i * 72
            d.ellipse([(x - 11) * S, 250 * S, (x + 11) * S, 280 * S], fill=[(255, 220, 90), (255, 90, 90), (120, 220, 255)][i % 3], outline=BLACK, width=2 * S)
    return R.sprite(('chb', sign), 680, 980, fn)

def chalet_front():
    def fn(d, S, im):
        d.rectangle([20 * S, 40 * S, 660 * S, 400 * S], fill=(150, 95, 55), outline=BLACK, width=7 * S)
        for y in range(80, 400, 50): d.line([20 * S, y * S, 660 * S, y * S], fill=(125, 78, 45), width=4 * S)
        d.rounded_rectangle([40 * S, 0, 640 * S, 50 * S], 8 * S, fill=(110, 65, 35), outline=BLACK, width=6 * S)
    return R.sprite('chf', 680, 400, fn)

CH_TOP = 560   # haut du chalet
def chalet(img, sign, col, vendor=None, cx=540):
    paste(img, chalet_back(sign, col), cx, CH_TOP + 490, 1.0)
    if vendor: vendor()
    paste(img, chalet_front(), cx, CH_TOP + 640 + 200, 1.0)

def santa(mood='normal', arms='down'):
    key = ('santa', mood, arms)
    if key in R._sc: return R._sc[key]
    im = character(SANTA, mood, arms).copy(); d = ImageDraw.Draw(im)
    d.rectangle([86, 330, 214, 360], fill=BLACK); d.rectangle([138, 330, 162, 360], outline=YELLOW, width=5)
    d.ellipse([62, 185, 238, 330], fill=WHITE, outline=(200, 200, 210), width=3)
    if mood in ('talk', 'shock', 'happy', 'love', 'proud'):
        d.ellipse([128, 188, 172, 222], fill=(120, 30, 40), outline=BLACK, width=3)
    d.ellipse([95, 165, 150, 198], fill=WHITE, outline=(200, 200, 210), width=3); d.ellipse([150, 165, 205, 198], fill=WHITE, outline=(200, 200, 210), width=3)
    d.polygon([60, 85, 240, 85, 285, 10], fill=SANTA, outline=BLACK)
    d.rounded_rectangle([48, 65, 252, 102], 16, fill=WHITE, outline=BLACK, width=4)
    d.ellipse([268, -2, 298, 28], fill=WHITE, outline=BLACK, width=3)
    R._sc[key] = im
    return im

def crepe():
    def fn(d, S, im):
        d.ellipse([0, 0, 220 * S, 120 * S], fill=(245, 200, 110), outline=BLACK, width=6 * S)
        for i in range(6):
            d.ellipse([(40 + i * 25) * S, (35 + (i % 2) * 30) * S, (60 + i * 25) * S, (50 + (i % 2) * 30) * S], fill=(200, 140, 60))
    return R.sprite('crepe', 220, 120, fn)

def mug(fill_k):
    def fn(d, S, im):
        d.rounded_rectangle([20 * S, 40 * S, 140 * S, 200 * S], 18 * S, fill=WHITE, outline=BLACK, width=6 * S)
        d.arc([120 * S, 80 * S, 190 * S, 160 * S], 270, 90, fill=BLACK, width=10 * S)
        d.rounded_rectangle([30 * S, 50 * S, 130 * S, 70 * S], 6 * S, fill=(140, 20, 40))
    return R.sprite('mug', 200, 210, fn)

def ladle():
    def fn(d, S, im):
        d.line([20 * S, 20 * S, 170 * S, 150 * S], fill=(90, 90, 100), width=14 * S)
        d.chord([140 * S, 120 * S, 240 * S, 200 * S], 0, 180, fill=(90, 90, 100), outline=BLACK, width=5 * S)
    return R.sprite('ladle', 240, 210, fn)

def liste():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 520 * S, 560 * S], 18 * S, fill=(255, 248, 225), outline=BLACK, width=7 * S)
        d.text((40 * S, 30 * S), 'MA LISTE AU', font=font(LUCK, 54 * S), fill=SANTA)
        d.text((40 * S, 95 * S), 'PÈRE NOËL', font=font(LUCK, 54 * S), fill=SANTA)
        for i, (t, done) in enumerate([('1. VÉLO', True), ('2. TRAÎNEAU', True), ('3. CŒUR BLANC', False)]):
            y = 210 + i * 100
            d.text((40 * S, y * S), t, font=font(ANTON, 56 * S), fill=(40, 40, 50) if done else (200, 30, 60))
            if done: d.line([35 * S, (y + 42) * S, 330 * S, (y + 42) * S], fill=(40, 40, 50), width=6 * S)
    return R.sprite('liste', 520, 560, fn)

def phone(flash=False):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 120 * S, 220 * S], 20 * S, fill=(40, 40, 50), outline=BLACK, width=6 * S)
        d.ellipse([20 * S, 20 * S, 55 * S, 55 * S], fill=(20, 20, 30), outline=(120, 120, 140), width=4 * S)
        d.ellipse([70 * S, 25 * S, 95 * S, 50 * S], fill=(255, 255, 210) if flash else (90, 90, 90))
    return R.sprite(('phone', flash), 120, 220, fn)

def mirror_frame(img):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    for k in range(3):
        dr.line([(120 + k * 90, 260), (-60 + k * 90, 560)], fill=(255, 255, 255, 60), width=26)
    dr.rectangle([0, 0, W, H], outline=(205, 165, 80), width=34)
    dr.rectangle([30, 30, W - 30, H - 30], outline=(140, 100, 40), width=6)
    img.alpha_composite(lay)

def flash(img, lt, t0, dur=0.25):
    k = 1 - clamp((lt - t0) / dur)
    if 0 < k < 1 and lt >= t0: img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(230 * k))))

# ================= MARCHÉ DE NOËL (innovante) =================
def marche(img, lt): img.alpha_composite(bg('marche'))

def sc_m_hook(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    x = 380 + lt * 60
    pcs(img, character(TURQ, 'proud', 'spray' if lt < 1.0 else 'down'), x, 1560, 1.0, sq=sq(lt, 2.5, 0.03))
    paste(img, CBLANC(), x + 190, 1330 + 10 * math.sin(lt * 4), 0.36, rot=-15)
    if lt < 1.4: mist(img, lt, x + 160, 1300, -1, 14, (255, 225, 235))
    snow(img, lt)
    hook_txt(['TU TRAVERSES LE', 'MARCHÉ DE NOËL'], lt)
    dp(img, panel(['CŒUR BLANC'], (255, 225, 235), 64), 540, 720, pop(lt, 0.5), rot=-3)

def sc_m_crepe(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    up = lt > C('c', 0.9)
    def v():
        pcs(img, character(VEND, mood_for('x', lt, 'love' if up else 'normal'), 'nose' if up else 'spray'), 400, 1175, 0.95)
        if up:
            k = clamp((lt - C('c', 0.9)) / 1.1)
            y = 1000 - math.sin(k * math.pi) * 520 + (k > 0.98) * 0
            paste(img, crepe(), 400 + k * 10, y if k < 1 else 790, 0.8, rot=k * 720)
        else:
            paste(img, crepe(), 470, 1090, 0.8)
    chalet(img, 'CRÊPES', (230, 140, 40), v, cx=420)
    pcs(img, character(TURQ, 'proud', 'down'), 880, 1580, 0.9, sq=sq(lt, 2, 0.02))
    if up: SE.sniff(img, lt, 470, 900); hearts(img, lt, 3, 400, 900, 120)
    snow(img, lt, 30)
    dp(img, panel(['LE CRÊPIER SENT', 'TON PARFUM'], WHITE, 56), 540, 430, pop(lt, 0.0), rot=-3)
    if lt > 1.9: dp(img, text_sprite('LA CRÊPE...', 84, YELLOW, 12), 600, 650, pop(lt, 1.9), rot=4)

def sc_m_vin(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    k = clamp(lt / 2.4)
    def v():
        pcs(img, character(MOM, mood_for('x', lt, 'love'), 'nose', 'bun'), 460, 1175, 0.95, rot=-6)
        paste(img, ladle(), 600, 1030, 0.8, rot=10 * math.sin(lt * 6))
    chalet(img, 'VIN CHAUD', (150, 20, 50), v, cx=460)
    # flaque de vin chaud qui grossit
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    for i in range(5):
        yy = 1210 + ((lt * 600 + i * 60) % 300)
        if yy < 1210 + 300 * k + 40: dr.ellipse([640 - 10, yy, 640 + 10, yy + 28], fill=(140, 20, 40, 230))
    dr.ellipse([640 - 60 - 260 * k, 1490, 640 + 60 + 260 * k, 1530 + 40 * k], fill=(140, 20, 40, 230))
    img.alpha_composite(lay)
    paste(img, mug(1), 640, 1160, 0.6)
    pcs(img, character(TURQ, 'shock' if lt > 1.5 else 'proud', 'down'), 900, 1580, 0.9, sq=sq(lt, 2, 0.02))
    snow(img, lt, 30)
    dp(img, panel(['LA DAME DU VIN CHAUD', 'OUBLIE DE S\'ARRÊTER'], WHITE, 52), 540, 430, pop(lt, 0.0), rot=3)
    if lt > C('f', 1.4): dp(img, text_sprite('ÇA DÉBORDE', 96, (255, 90, 110), 12), 540, 610, pop(lt, C('f', 1.4)), rot=-4)

def sc_m_santa(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    stop = lt > C('s', 1.0)
    def v():
        pcs(img, santa(mood_for('santa', lt, 'love' if stop else 'happy'), 'nose' if stop else 'wave'), 540, 1175, 0.95)
    chalet(img, 'PÈRE NOËL', SANTA, v)
    for i, c in enumerate(KIDC[:3]):
        pcs(img, character(c, 'happy' if not stop else 'shock', 'up' if not stop else 'down'), 170 + i * 120, 1490, 0.5, sq=sq(lt, 3, 0.04, i * 0.3))
    pcs(img, character(TURQ, 'proud', 'down'), 900, 1580, 0.9)
    if stop: SE.sniff(img, lt, 610, 880); hearts(img, lt, 4, 560, 900, 140)
    snow(img, lt, 30)
    dp(img, bubble('Ho ho ho... attends.', 60, 480, tail='left'), 480, 470, pop(lt, C('b', 0.4)))

def sc_m_ask(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    k = ease_out(clamp(lt / 0.8))
    paste(img, chalet_back('PÈRE NOËL', SANTA), 300, CH_TOP + 490, 1.0); paste(img, chalet_front(), 300, CH_TOP + 840, 1.0)
    pcs(img, santa(mood_for('santa', lt, 'love'), 'hug'), 300 + k * 260, 1580, 1.0, rot=-8 * k, sq=sq(lt, 2, 0.02))
    pcs(img, character(TURQ, 'shock', 'down'), 880, 1580, 0.92)
    hearts(img, lt, 4, 560, 1150, 160)
    snow(img, lt, 30)
    dp(img, bubble("C'est quoi, ce parfum ?!", 60, 500, tail='left'), 500, 470, pop(lt, C('q', 0.3)))
    if lt > 1.6: dp(img, panel(['IL QUITTE SON CHALET'], WHITE, 54), 540, 720, pop(lt, 1.6), rot=-3)

def sc_m_liste(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    pcs(img, santa('love', 'up'), 330, 1580, 1.0, sq=sq(lt, 2, 0.02))
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'spray'), 860, 1580, 0.92)
    paste(img, CBLANC(), 960, 1310, 0.32, rot=-10)
    if lt < 0.9: dp(img, bubble('Cœur Blanc.', 62, 400, tail='right'), 720, 470, pop(lt, 0.0))
    else: dp(img, liste(), 540, 700, pop(lt, 0.9), rot=-3)
    snow(img, lt, 30)

def sc_m_end(img, lt, d):
    J.img_ref[0] = img; marche(img, lt)
    paste(img, chalet_back('PÈRE NOËL', SANTA), 420, CH_TOP + 490, 1.0); paste(img, chalet_front(), 420, CH_TOP + 840, 1.0)
    paste(img, text_sprite('FERMÉ', 80, (255, 80, 80), 10), 420, CH_TOP + 470, 1.0, rot=-8)
    for i, c in enumerate(KIDC):
        pcs(img, character(c, 'shock', 'down'), 110 + i * 130, 1500, 0.5, sq=sq(lt, 3, 0.04, i * 0.2))
    x = 860 + lt * 25
    pcs(img, santa('love', 'hug'), x - 110, 1330, 0.5, rot=-8)
    pcs(img, character(TURQ, 'gene', 'down'), x, 1320, 0.5)
    hearts(img, lt, 3, x - 60, 1050, 80)
    snow(img, lt, 40)
    dp(img, panel(['LES ENFANTS : 45 MIN DE QUEUE.', 'LE PÈRE NOËL : PARTI AVEC TOI.'], YELLOW, 52), 540, 620, pop(lt, 0.0), rot=-3)

# ================= PORTÉ SUR L'ÉPAULE (tendance « Shoulder carry mirror selfie ») =================
def miroir(img): img.alpha_composite(bg('miroir'))
def carried(img, ch, x, y, s=0.75, rot=-80):
    paste(img, ch, x, y, s * 1.28, rot=rot)

def sc_p_hook(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    pcs(img, character(TURQ, 'gene', 'down'), 330, 1580, 1.0, sq=sq(lt, 2, 0.02))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'happy'), 'spray', 'bow'), 740, 1580, 1.0, sq=sq(lt, 3, 0.03))
    paste(img, phone(), 800, 1260, 1.0)
    mirror_frame(img)
    hook_txt(['TA COPINE VEUT', 'FAIRE LA TENDANCE'], lt)
    dp(img, panel(['LE PORTÉ SUR L\'ÉPAULE'], WHITE, 60), 540, 720, pop(lt, 0.5), rot=-3)

def sc_p_fail(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    k = clamp(lt / 0.6); drop = lt > C('d', 2.0)
    shake = 0 if drop else math.sin(lt * 60) * 10 * k
    if not drop:
        carried(img, character(CRUSH, 'happy', 'spray', 'bow'), 560 + shake, 1450 - 110 * k, 0.72, rot=-80 + shake)
    pcs(img, character(TURQ, 'shock' if not drop else 'gene', 'up' if not drop else 'down'), 520 + shake, 1580 + (40 if drop else 0), 1.0)
    if not drop: paste(img, phone(), 720 + shake, 1300 - 60 * k, 1.0)
    else: pcs(img, character(CRUSH, 'gene', 'hip', 'bow'), 820, 1580, 1.0)
    mirror_frame(img)
    dp(img, panel(['IL ESSAIE'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=-3)
    if 0.6 < lt and not drop: dp(img, text_sprite('ENCORE 1 SECONDE...', 72, YELLOW, 12), 540, 650, pop(lt, 0.6), rot=3)
    if drop: dp(img, text_sprite('...NON.', 110, (255, 90, 110), 12), 540, 650, pop(lt, C('d', 2.0)), rot=-4)

def sc_p_sniff(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    k = ease_out(clamp(lt / 0.5))
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'hip'), 380, 1580, 1.0)
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'nose', 'bow'), 760 - 200 * k, 1580, 1.0, rot=-10 * k)
    SE.sniff(img, lt, 560, 900); hearts(img, lt, 4, 560, 1000, 160)
    mirror_frame(img)
    dp(img, bubble("Attends... c'est quoi, ce parfum ?", 56, 540, tail='right'), 580, 470, pop(lt, C('q', 0.3)))

def sc_p_rep(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'spray'), 420, 1580, 1.0, sq=sq(lt, 2, 0.02))
    paste(img, MFRUIT(), 300, 1300, 0.4 * pop(lt, 0.0, 0.3), rot=10 * math.sin(lt * 3))
    for i in range(5):
        ph = (lt * 1.5 + i / 5) % 1
        paste(img, sparkle(60, (255, 160, 90)), 300 + math.cos(i * 1.3) * 160, 1200 - ph * 140, 0.6 + ph * 0.4, alpha=1 - ph)
    pcs(img, character(CRUSH, 'love', 'nose', 'bow'), 800, 1580, 1.0)
    mirror_frame(img)
    dp(img, bubble('Musc Fruité.', 62, 400, tail='left'), 420, 470, pop(lt, 0.0))
    dp(img, panel(['MUSC FRUITÉ'], (255, 170, 110), 66), 540, 700, pop(lt, C('p', 0.8)), rot=-3)

def sc_p_swap(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    k = ease_out(clamp(lt / 0.5))
    carried(img, character(TURQ, 'shock', 'down'), 600, 1450 - 120 * k, 0.72, rot=80)
    pcs(img, character(CRUSH, 'proud', 'up', 'bow'), 560, 1580, 1.0, sq=sq(lt, 3, 0.02))
    paste(img, phone(lt > C('f', 1.6)), 790, 1180, 1.0)
    hearts(img, lt, 4, 560, 1000, 200)
    mirror_frame(img)
    flash(img, lt, C('f', 1.6))
    dp(img, panel(['CHANGEMENT DE PLAN'], WHITE, 58), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, text_sprite("C'EST ELLE QUI LE PORTE", 64, YELLOW, 12), 540, 640, pop(lt, 0.6), rot=3)

def mom_two(img, lt, k, mood_h='shock', mood_f='shock'):
    carried(img, character(TURQ, mood_h, 'down'), 350, 1450 - 110 * k, 0.68, rot=80)
    carried(img, character(CRUSH, mood_f, 'down', 'bow'), 730, 1450 - 110 * k, 0.68, rot=-80)
    pcs(img, character(MOM, 'proud', 'up', 'bun'), 540, 1580, 1.05, sq=sq(lt, 3, 0.02))

def sc_p_mom(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    lift = lt > C('l', 1.3)
    if not lift:
        carried(img, character(TURQ, 'gene', 'down'), 660, 1330, 0.72, rot=80)
        pcs(img, character(CRUSH, 'proud', 'up', 'bow'), 640, 1580, 1.0)
        k = ease_out(clamp(lt / 0.6))
        pcs(img, character(MOM, mood_for('x', lt, 'love' if lt > 0.7 else 'shock'), 'nose' if lt > 0.7 else 'down', 'bun'), -100 + k * 340, 1580, 1.0)
        if lt > 0.7: SE.sniff(img, lt, 300, 900)
    else:
        mom_two(img, lt, ease_out(clamp((lt - C('l', 1.3)) / 0.5)))
    mirror_frame(img)
    dp(img, panel(['TA MÈRE ARRIVE'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=-3)
    if lift: dp(img, text_sprite('ELLE PORTE LES DEUX', 72, YELLOW, 12), 540, 640, pop(lt, C('l', 1.3)), rot=3)

def sc_p_end(img, lt, d):
    J.img_ref[0] = img; miroir(img)
    mom_two(img, lt, 1.0, 'gene', 'gene')
    paste(img, phone(True), 880, 1150, 1.0)
    mirror_frame(img)
    flash(img, lt, 0.05)
    dp(img, panel(['TENDANCE : RÉUSSIE.', 'TA DIGNITÉ : PORTÉE DISPARUE.'], YELLOW, 56), 540, 620, pop(lt, 0.2), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_m_', 'sc_p_'): R.SCENES[n[3:]] = f
R.TITLES.update({'m_hook': 'MARCHÉ DE NOËL', 'm_crepe': 'LES CRÊPES', 'm_vin': 'LE VIN CHAUD', 'm_santa': 'LE PÈRE NOËL', 'm_ask': 'LA QUESTION',
                 'm_liste': 'SA LISTE', 'm_end': 'LE BILAN',
                 'p_hook': 'LA TENDANCE', 'p_fail': 'ESSAI 1', 'p_sniff': 'LE DÉTAIL', 'p_rep': 'LA RÉPONSE', 'p_swap': 'ESSAI 2',
                 'p_mom': 'ESSAI 3', 'p_end': 'LA PHOTO'})
R.KEY |= {'CŒUR', 'BLANC.', 'BLANC', 'NOËL', 'NOËL.', 'CRÊPIER', 'VIN', 'CHAUD', 'LISTE.', 'ENFANTS.', 'MUSC', 'FRUITÉ.', 'MÈRE', 'TENDANCE.', 'DEUX.', 'PORTE.'}
