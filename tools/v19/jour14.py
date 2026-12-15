# Vidéos du 16 déc. 2026 (sans voix, crédits ElevenLabs épuisés : 35 caractères restants le 15 déc.) :
#  - laverie : dimanche soir à la laverie, un pschitt d'Amber K, tout le monde croit que c'est ta lessive (innovante, nouveau décor laverie)
#  - lutin : tendance « Elf on the Shelf » : le lutin de Noël pris en flagrant délit avec ton Instant Crush (caméra vision nocturne)
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v18')
import jour13 as J13
from jour13 import *
import render as R
from PIL import ImageOps

LADY = MOM                  # la dame qui plie son linge (chignon)
ELFC = (40, 150, 80)        # lutin (vert)
ELFG = (230, 80, 120)       # lutine (rose)
LAUN = [(90, 140, 230), (230, 80, 80), (250, 170, 40)]

AMBK = lambda: flacon('AMBER K', (200, 120, 40), (255, 235, 200), (110, 55, 10))

# ---------- décor laverie ----------
MX = (150, 410, 670, 930)   # centres des machines
HY = 960                    # centre des hublots
def bg_laverie(d, S, Rr):
    Rr(0, 0, W, H, (200, 230, 240))
    for y in range(0, 700, 60):
        for x in range(0, W, 60):
            Rr(x, y, x + 58, y + 58, (215, 240, 248) if (x // 60 + y // 60) % 2 else (195, 225, 238))
    # tarif + horloge
    Rr(860, 330, 1050, 520, (255, 220, 80), 6, 8)
    f2 = font(LUCK, 40 * S)
    for j, l in enumerate(['LAVAGE', '4 EUROS', '8 KG']):
        tw = d.textlength(l, font=f2); d.text((955 * S - tw / 2, (345 + j * 56) * S), l, font=f2, fill=(40, 110, 190))
    d.ellipse([60 * S, 340 * S, 220 * S, 500 * S], fill=WHITE, outline=BLACK, width=7 * S)
    d.line([140 * S, 420 * S, 140 * S, 365 * S], fill=BLACK, width=7 * S); d.line([140 * S, 420 * S, 185 * S, 440 * S], fill=BLACK, width=7 * S)
    f3 = font(ANTON, 34 * S); t3 = 'LAVERIE  -  DIMANCHE 22 H'; tw = d.textlength(t3, font=f3); d.text((540 * S - tw / 2, 630 * S), t3, font=f3, fill=(40, 110, 190))
    # machines
    for i, cx in enumerate(MX):
        Rr(cx - 120, 690, cx + 120, 1200, (245, 245, 248), 7, 14)
        Rr(cx - 120, 690, cx + 120, 780, (225, 228, 235), 7, 14)
        d.ellipse([(cx - 70) * S, 712 * S, (cx - 20) * S, 762 * S], fill=(60, 200, 120), outline=BLACK, width=4 * S)
        f4 = font(LUCK, 48 * S); n = str(i + 1); tw = d.textlength(n, font=f4); d.text(((cx + 45) * S - tw / 2, 712 * S), n, font=f4, fill=(40, 110, 190))
        d.ellipse([(cx - 105) * S, (HY - 105) * S, (cx + 105) * S, (HY + 105) * S], fill=(170, 175, 185), outline=BLACK, width=7 * S)
    Rr(0, 1200, W, H, (230, 230, 235))
    for y in range(1200, H, 90):
        for x in range(0, W, 90):
            if (x // 90 + y // 90) % 2: Rr(x, y, x + 90, y + 90, (60, 60, 70))

def hublot(img, cx, lt, cols, spin=1.0, k=0.5, shake=0.0):
    lay = Image.new('RGBA', (220, 220), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    dr.ellipse([18, 18, 202, 202], fill=(120, 170, 210))
    n = max(1, int(3 + k * 12))
    for i in range(n):
        a = lt * 5 * spin + i * 2.4; r = 30 + (i * 23) % 60 * (0.4 + 0.6 * k)
        x, y = 110 + math.cos(a) * r, 120 + math.sin(a) * r * 0.8 + (1 - k) * 30
        c = cols[i % len(cols)]
        dr.ellipse([x - 30 - 20 * k, y - 22 - 14 * k, x + 30 + 20 * k, y + 22 + 14 * k], fill=c, outline=BLACK, width=3)
    dr.ellipse([40, 40, 110, 90], fill=(255, 255, 255, 90))
    m = Image.new('L', (220, 220), 0); ImageDraw.Draw(m).ellipse([18, 18, 202, 202], fill=255)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', (220, 220), 0), m))
    ImageDraw.Draw(lay).ellipse([14, 14, 206, 206], outline=BLACK, width=8)
    img.alpha_composite(lay, (int(cx - 110 + shake), HY - 110))

def tshirt(col):
    def fn(d, S, im):
        d.polygon([(40 * S, 0), (80 * S, 18 * S), (120 * S, 0), (160 * S, 30 * S), (135 * S, 60 * S), (125 * S, 50 * S), (125 * S, 150 * S),
                   (35 * S, 150 * S), (35 * S, 50 * S), (25 * S, 60 * S), (0, 30 * S)], fill=col, outline=BLACK)
    return R.sprite(('tshirt', col), 160, 150, fn)

def chaussette(col):
    def fn(d, S, im):
        d.rounded_rectangle([20 * S, 0, 70 * S, 110 * S], 14 * S, fill=col, outline=BLACK, width=5 * S)
        d.rounded_rectangle([20 * S, 80 * S, 120 * S, 130 * S], 24 * S, fill=col, outline=BLACK, width=5 * S)
        d.rectangle([24 * S, 4 * S, 66 * S, 22 * S], fill=WHITE)
    return R.sprite(('chaus', col), 120, 130, fn)

def panier(n=3):
    def fn(d, S, im):
        d.rounded_rectangle([0, 40 * S, 240 * S, 170 * S], 20 * S, fill=(90, 160, 230), outline=BLACK, width=6 * S)
        for x in range(30, 220, 40): d.line([x * S, 60 * S, x * S, 150 * S], fill=(60, 120, 190), width=8 * S)
        for i in range(n):
            d.ellipse([(20 + i * 65) * S, 10 * S, (100 + i * 65) * S, 70 * S], fill=[(230, 80, 80), WHITE, (250, 200, 40)][i % 3], outline=BLACK, width=4 * S)
    return R.sprite(('panier', n), 240, 170, fn)

def pile_linge():
    def fn(d, S, im):
        rng = random.Random(3)
        for i in range(16):
            x = 20 + rng.random() * 260; y = 260 - i * 15 - rng.random() * 10
            c = [(230, 80, 80), (90, 140, 230), (250, 200, 40), WHITE, (120, 70, 140), (90, 185, 90)][i % 6]
            d.rounded_rectangle([(x - 70) * S, (y - 22) * S, (x + 70) * S, (y + 22) * S], 16 * S, fill=c, outline=BLACK, width=4 * S)
    return R.sprite('pile', 360, 300, fn)

def bench():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 520 * S, 50 * S], 12 * S, fill=(170, 110, 60), outline=BLACK, width=6 * S)
        for x in (40, 460): d.rectangle([x * S, 50 * S, (x + 22) * S, 150 * S], fill=(90, 90, 100), outline=BLACK, width=4 * S)
    return R.sprite('bench', 520, 150, fn)

COLS_ME = [(230, 80, 80), WHITE, (250, 200, 40)]
COLS_ALL = [(230, 80, 80), (90, 140, 230), (250, 200, 40), WHITE, (120, 70, 140), (90, 185, 90), (255, 150, 190)]

def laverie(img, lt, k4=0.25, cols4=None, spin4=1.0, shake=0.0):
    img.alpha_composite(bg('laverie'))
    hublot(img, MX[0], lt, [(90, 185, 90), WHITE], 0.8, 0.5)
    hublot(img, MX[1], lt + 1, [(120, 70, 140), (250, 200, 40)], 1.1, 0.6)
    hublot(img, MX[2], lt + 2, [(90, 140, 230)], 0.9, 0.3)
    hublot(img, MX[3], lt, cols4 or COLS_ME, spin4, k4, shake)

def label4(img, lt, t0=0.0):
    dp(img, text_sprite('TA MACHINE', 44, YELLOW, 8), MX[3], 640, pop(lt, t0))

# ================= LAVERIE (innovante) =================
def sc_l_hook(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, 0.15)
    pcs(img, character(LAUN[0], mood_for('x', lt, 'normal', 1), 'down'), 150, 1450, 0.9)
    pcs(img, character(TURQ, 'gene', 'hug'), 760, 1450, 1.0, sq=sq(lt, 2, 0.015))
    paste(img, panier(3), 760, 1440, 0.8)
    hook_txt(['DIMANCHE SOIR,', 'À LA LAVERIE'], lt)
    if lt > 0.8: dp(img, panel(['3 T-SHIRTS.', 'MACHINE 4.'], WHITE, 56), 540, 820, pop(lt, 0.8), rot=-3)

def sc_l_spray(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, 0.15)
    sp = lt > C('s', 0.9)
    paste(img, bench(), 600, 1440, 1.0)
    pcs(img, character(TURQ, 'proud', 'spray' if sp else 'down'), 520, 1420, 1.0)
    if sp:
        paste(img, AMBK(), 690, 1080, 0.34, rot=-15)
        if lt < C('s', 0.9) + 1.3: mist(img, lt, 670, 1060, 1, 16, (255, 215, 150))
    dp(img, panel(['TU ATTENDS...', '58 MINUTES.'], WHITE, 58), 540, 480, pop(lt, 0.0), rot=3)
    if sp: dp(img, text_sprite('PSCHITT', 120, (255, 200, 120), 14), 540, 760, pop(lt, C('s', 0.9)), rot=-4)

def sc_l_voisine(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, 0.15)
    sn = lt > 0.5
    k = clamp((lt - 0.5) / 0.9)
    # le drap tombe
    paste(img, tshirt(WHITE), 300 - 40 * k, 1250 + 220 * k * k, 1.2, rot=60 * k)
    pcs(img, character(LADY, mood_for('lady', lt, 'love' if sn else 'normal'), 'nose' if sn else 'hug', 'bun'), 300, 1450, 1.0, rot=-6 if sn else 0)
    if sn: SE.sniff(img, lt, 470, 930); hearts(img, lt, 3, 330, 950, 100)
    pcs(img, character(TURQ, 'proud', 'hip'), 800, 1450, 1.0)
    dp(img, panel(['LA DAME QUI PLIE', 'SES DRAPS'], WHITE, 54), 540, 440, pop(lt, 0.0), rot=-3)
    if lt > C('q', 1.2): dp(img, bubble("C'est quoi, ta lessive ?!", 56, 560, tail='left'), 460, 760, pop(lt, C('q', 1.2)))

def sc_l_rep(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, 0.15)
    pcs(img, character(LADY, mood_for('lady', lt, 'shock' if lt < 1.6 else 'love'), 'up' if lt < 1.6 else 'nose', 'bun'), 280, 1450, 1.0)
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'spray'), 760, 1450, 1.05)
    paste(img, AMBK(), 930, 1080, 0.34 * pop(lt, 0.2, 0.5), rot=-12)
    for i in range(5):
        ph = (lt * 0.5 + i / 5) % 1
        paste(img, sparkle(60, (230, 160, 60)), 930 + math.cos(i * 1.7) * 160, 1060 - ph * 200, 0.6 + ph * 0.4, alpha=1 - ph)
    dp(img, bubble("C'est pas la lessive.", 54, 520, tail='right'), 600, 430, pop(lt, 0.0))
    if lt > 0.9: dp(img, panel(['C\'EST AMBER K.'], (230, 160, 60), 66), 540, 650, pop(lt, 0.9), rot=-3)
    if lt > 1.7: dp(img, bubble('...je veux la même.', 54, 480, tail='left'), 420, 880, pop(lt, 1.7))

FLY = [(tshirt, (230, 80, 80)), (chaussette, (90, 140, 230)), (tshirt, (120, 70, 140)), (chaussette, (250, 200, 40)), (tshirt, (90, 185, 90)),
       (chaussette, WHITE), (tshirt, (255, 150, 190)), (chaussette, (230, 80, 80))]
def sc_l_rush(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, min(1, 0.15 + lt * 0.35), COLS_ALL, 1.4)
    label4(img, lt)
    for i, x in enumerate((120, 330, 560)):
        pcs(img, character(LAUN[i] if i < 2 else LADY, 'love', 'up', 'bun' if i == 2 else None), x, 1450, 0.92, rot=-8 + 4 * math.sin(lt * 6 + i))
    pcs(img, character(TURQ, 'shock', 'up'), 900, 1460, 0.95)
    for i, (f, c) in enumerate(FLY):
        ph = (lt * 1.1 + i / len(FLY)) % 1
        x0 = (120, 330, 560)[i % 3]
        x = x0 + (MX[3] - x0) * ph; y = 1150 - math.sin(ph * math.pi) * 450
        paste(img, f(c), x, y, 0.7, rot=ph * 360 + i * 40)
    dp(img, panel(['TOUT LE MONDE MET', 'SON LINGE DANS', 'TA MACHINE'], WHITE, 54), 540, 470, pop(lt, 0.0), rot=3)

def sc_l_machine(img, lt, d):
    sh = 10 * math.sin(lt * 50) if lt > 0.6 else 0
    J.img_ref[0] = img; laverie(img, lt, 1.0, COLS_ALL, 0.15, sh)
    label4(img, lt)
    paste(img, chaussette((250, 200, 40)), MX[3] + 80 + sh, 1150, 0.6, rot=-30)
    pcs(img, character(TURQ, mood_for('hero', lt, 'gene'), 'down'), 420, 1450, 1.0, sq=sq(lt, 3, 0.02))
    pcs(img, character(LADY, 'happy', 'hip', 'bun'), 180, 1450, 0.92)
    dp(img, panel(['MACHINE 4 :', '14 KG.'], YELLOW, 70), 540, 480, pop(lt, 0.0), rot=-3)
    if lt > 1.1: dp(img, text_sprite('ELLE TOURNE PLUS.', 76, WHITE, 12), 540, 780, pop(lt, 1.1) * (1 + 0.03 * math.sin(lt * 25)), rot=3)

def sc_l_end(img, lt, d):
    J.img_ref[0] = img; laverie(img, lt, 0.2, COLS_ALL, 0.0)
    pcs(img, character(LADY, mood_for('lady', lt, 'happy'), 'point', 'bun'), 200, 1450, 0.95)
    pcs(img, character(TURQ, 'gene', 'hug'), 700, 1460, 1.0, sq=sq(lt, 2, 0.02))
    paste(img, pile_linge(), 700, 990, 0.95 * pop(lt, 0.1))
    paste(img, tshirt((230, 80, 80)), 720, 820, 0.6 * pop(lt, 0.4), rot=8)
    dp(img, bubble('Le séchage, c\'est vous aussi ?', 50, 520, tail='left'), 420, 420, pop(lt, 0.2))
    if lt > 1.2: dp(img, panel(['TES 3 T-SHIRTS :', 'TOUJOURS SALES.'], YELLOW, 60), 540, 700, pop(lt, 1.2), rot=3)

# ================= LUTIN DE NOËL (tendance « Elf on the Shelf ») =================
def bg_etagere(d, S, Rr):
    Rr(0, 0, W, H, (250, 235, 215))
    for x in range(0, W, 90): Rr(x, 0, x + 45, 1300, (245, 225, 200))
    # calendrier de l'avent
    Rr(60, 320, 420, 700, (200, 40, 60), 6, 10)
    f = font(ANTON, 30 * S)
    for i in range(20):
        cx, cy = 85 + (i % 5) * 66, 350 + (i // 5) * 82
        op = i < 15
        Rr(cx, cy, cx + 56, cy + 70, (255, 230, 150) if op else (230, 70, 80), 3, 4)
        t = str(i + 1); tw = d.textlength(t, font=f); d.text(((cx + 28) * S - tw / 2, (cy + 16) * S), t, font=f, fill=BLACK)
    # fenêtre
    Rr(620, 290, 1000, 680, (40, 50, 100), 7, 8)
    d.line([810 * S, 290 * S, 810 * S, 680 * S], fill=BLACK, width=7 * S); d.line([620 * S, 485 * S, 1000 * S, 485 * S], fill=BLACK, width=7 * S)
    for i in range(14):
        rng = random.Random(i); x, y = 640 + rng.random() * 340, 310 + rng.random() * 350
        d.ellipse([(x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 6) * S], fill=WHITE)
    # guirlande
    for i in range(18):
        x = 30 + i * 60; y = 250 + 18 * math.sin(i * 0.8)
        d.ellipse([(x - 12) * S, (y - 12) * S, (x + 12) * S, (y + 12) * S], fill=[(255, 90, 90), (255, 220, 80), (100, 220, 255), (140, 255, 140)][i % 4], outline=BLACK, width=3 * S)
    # étagère
    Rr(120, 1000, 960, 1040, (140, 85, 45), 6, 6)
    for x in (180, 900): d.polygon([x * S, 1040 * S, (x + 40) * S, 1040 * S, x * S, 1100 * S], fill=(110, 65, 35), outline=BLACK)
    for i, (x, h, c) in enumerate([(160, 150, (50, 90, 160)), (195, 130, (220, 170, 50)), (225, 160, (60, 140, 80))]):
        Rr(x, 1000 - h, x + 32, 1000, c, 4, 4)
    # sapin miniature
    d.polygon([300 * S, 1000 * S, 360 * S, 860 * S, 420 * S, 1000 * S], fill=(40, 130, 70), outline=BLACK)
    Rr(0, 1300, W, H, (170, 120, 85))
    for xx in range(0, W, 140): d.line([xx * S, 1300 * S, xx * S, H * S], fill=(150, 104, 72), width=4 * S)
J.BG['laverie'] = bg_laverie; J.BG['etagere'] = bg_etagere

def elf_spr(mood='normal', arms='down', girl=False):
    # sprite avec marge en haut pour le bonnet (le bonnet dépasse de la tête)
    key = ('elfp', mood, arms, girl)
    if key in R._sc: return R._sc[key]
    base = Image.new('RGBA', (300, 470), (0, 0, 0, 0))
    e = Image.new('RGBA', (300, 590), (0, 0, 0, 0))
    ch = character(ELFG if girl else ELFC, mood, arms, 'bow' if girl else None)
    e.alpha_composite(ch, (0, 120)); d = ImageDraw.Draw(e)
    hat = (220, 40, 50) if not girl else (255, 150, 190)
    for sg in (-1, 1):
        ex = 150 + sg * 92
        d.polygon([(ex, 235), (ex + sg * 50, 205), (ex, 285)], fill=(205, 150, 110), outline=BLACK)
    d.polygon([(55, 200), (245, 200), (230, 90), (150, 30)], fill=hat, outline=BLACK)
    d.rounded_rectangle([45, 182, 255, 218], 16, fill=WHITE, outline=BLACK, width=4)
    d.ellipse([130, 12, 170, 52], fill=WHITE, outline=BLACK, width=3)
    for i in range(5): d.polygon([(95 + i * 25, 350), (120 + i * 25, 350), (107 + i * 25, 382)], fill=(220, 40, 50), outline=BLACK)
    R._sc[key] = e
    return e

SHELF = 1000
def put_elf(img, x, mood='normal', arms='down', girl=False, s=0.68, rot=0, y=None):
    e = elf_spr(mood, arms, girl)
    w, h = int(300 * s), int(590 * s)
    c = e.resize((w, h), Image.BILINEAR)
    if rot: c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
    yy = SHELF if y is None else y
    img.alpha_composite(c, (int(x - c.width / 2), int(yy - c.height + 4 * s)))

def crush_lvl(k):
    # flacon Instant Crush avec niveau de liquide k (0 à 1)
    key = ('crushlvl', round(k, 2))
    if key in R._sc: return R._sc[key]
    im = CRUSHF().copy(); d = ImageDraw.Draw(im)
    top = 75 + (1 - k) * 360
    if k < 0.99:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        S = im.width // 300
        ld.rectangle([48 * S, 73 * S, 252 * S, top * S], fill=(225, 235, 245, 255))
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([47 * S, 72 * S, 253 * S, 443 * S], 40 * S, fill=255)
        lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', im.size, 0), m))
        im.alpha_composite(lay)
        d.rounded_rectangle([40 * S, 65 * S, 260 * S, 450 * S], 45 * S, outline=BLACK, width=7 * S)
        d.rounded_rectangle([65 * S, 190 * S, 235 * S, 330 * S], 12 * S, fill=(255, 230, 235), outline=BLACK, width=4 * S)
        f = font(ANTON, 38 * S)
        for i, l in enumerate(['INSTANT', 'CRUSH']):
            tw = d.textlength(l, font=f); d.text((150 * S - tw / 2, (200 + i * 44) * S), l, font=f, fill=(150, 20, 50))
        d.line([48 * S, top * S, 252 * S, top * S], fill=(150, 20, 50), width=4 * S)
    R._sc[key] = im
    return im

def etagere(img): img.alpha_composite(bg('etagere'))
def bottle_on_shelf(img, k, x=860, s=0.68):
    b = crush_lvl(k); paste(img, b, x, SHELF - b.height * s / 2, s)

_scan = {}
def nightvis(img, lt):
    g = ImageOps.grayscale(img.convert('RGB'))
    g = ImageOps.colorize(g, (0, 25, 0), (190, 255, 170)).convert('RGBA')
    img.paste(g, (0, 0))
    if 's' not in _scan:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
        for y in range(0, H, 6): dr.line([0, y, W, y], fill=(0, 0, 0, 55), width=2)
        _scan['s'] = lay
    img.alpha_composite(_scan['s'])
    dr = ImageDraw.Draw(img)
    rng = random.Random(int(lt * 30))
    for i in range(160):
        x, y = rng.random() * W, rng.random() * H
        dr.point((x, y), fill=(220, 255, 200))
    # cadre caméra
    for (x, y, sx, sy) in ((60, 330, 1, 1), (1020, 330, -1, 1), (60, 1480, 1, -1), (1020, 1480, -1, -1)):
        dr.line([x, y, x + 90 * sx, y], fill=WHITE, width=8); dr.line([x, y, x, y + 90 * sy], fill=WHITE, width=8)

def cam_hud(img, lt, clock):
    if int(lt * 2) % 2 == 0:
        dr = ImageDraw.Draw(img); dr.ellipse([90, 360, 130, 400], fill=(255, 40, 40))
    dp(img, text_sprite('REC', 54, WHITE, 6, path=ANTON), 200, 382)
    dp(img, text_sprite(clock, 54, WHITE, 6, path=ANTON), 850, 382)
    dp(img, text_sprite('CAMÉRA : ÉTAGÈRE', 40, WHITE, 6, path=ANTON), 540, 1440)

def day(img, lt, n):
    dp(img, panel([f'JOUR {n}'], (220, 40, 50), 64), 250, 760, pop(lt, 0.0), rot=-3)

def sc_e_hook(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    bottle_on_shelf(img, 1.0)
    put_elf(img, 520, mood_for('x', lt, 'normal', 2), 'down', s=0.68)
    pcs(img, character(TURQ, 'happy', 'point'), 830, 1450, 1.0)
    hook_txt(['LE LUTIN DE NOËL', 'EST ARRIVÉ CHEZ TOI'], lt)
    day(img, lt, 1)

def sc_e_j2(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    bottle_on_shelf(img, 1.0)
    put_elf(img, 700, 'proud', 'hug', s=0.68, rot=-6)
    pcs(img, character(TURQ, 'gene', 'down'), 300, 1450, 1.0, sq=sq(lt, 2, 0.015))
    day(img, lt, 2)
    dp(img, panel(['IL A BOUGÉ...', 'À CÔTÉ DE TON PARFUM'], WHITE, 54), 540, 440, pop(lt, 0.2), rot=3)

def sc_e_j3(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    bottle_on_shelf(img, 0.5 if lt > 0.5 else 1.0)
    put_elf(img, 600, 'blink' if int(lt * 1.5) % 2 else 'proud', 'hip', s=0.68)
    pcs(img, character(TURQ, 'shock', 'up'), 300, 1450, 1.0, sq=sq(lt, 4, 0.03))
    day(img, lt, 3)
    dp(img, panel(['TON FLACON :', 'À MOITIÉ VIDE'], YELLOW, 60), 540, 440, pop(lt, 0.5), rot=-3)
    if lt > 1.5: dp(img, text_sprite('?!', 130, WHITE, 14), 300, 760, pop(lt, 1.5), rot=8)

def sc_e_cam(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    sp = lt > C('s', 0.6)
    bottle_on_shelf(img, 0.5, 880, 0.42)
    put_elf(img, 560, 'proud', 'spray' if sp else 'hug', s=0.75, y=SHELF)
    if sp:
        paste(img, crush_lvl(0.5), 680, 700, 0.28, rot=-20)
        mist(img, lt, 660, 680, -1, 18, (255, 255, 255))
    nightvis(img, lt); cam_hud(img, lt, '03:12')
    dp(img, panel(['TU INSTALLES', 'UNE CAMÉRA'], WHITE, 54), 540, 450, pop(lt, 0.0), rot=3)
    if sp: dp(img, text_sprite('PSCHITT x10', 100, WHITE, 14), 540, 1080, pop(lt, C('s', 0.6)) * (1 + 0.04 * math.sin(lt * 30)), rot=-4)

def sc_e_date(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    k = ease_out(clamp(lt / 0.8))
    bottle_on_shelf(img, 0.3, 900, 0.42)
    put_elf(img, 520, mood_for('elf', lt, 'proud'), 'hip', s=0.75)
    put_elf(img, 1150 - 380 * k, mood_for('elfg', lt, 'love' if lt > 0.8 else 'normal'), 'nose' if lt > 0.8 else 'down', True, s=0.72, rot=-6 if lt > 0.8 else 0)
    if lt > 0.8: hearts(img, lt, 4, 640, 700, 120)
    nightvis(img, lt); cam_hud(img, lt, '03:14')
    dp(img, panel(['VISITE SURPRISE'], (255, 150, 190), 58), 540, 450, pop(lt, 0.0), rot=-3)
    if lt > C('q', 0.9): dp(img, bubble("C'est quoi, ce parfum ?", 52, 520, tail='right'), 640, 1090, pop(lt, C('q', 0.9)))
    if lt > C('r', 2.0): dp(img, bubble('Instant Crush.', 56, 420, tail='left'), 380, 1250, pop(lt, C('r', 2.0)))

def sc_e_matin(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    bottle_on_shelf(img, 0.0, 880, 0.48)
    put_elf(img, 440, 'love', 'hug', s=0.68, rot=6)
    put_elf(img, 640, 'love', 'hug', True, s=0.66, rot=-6)
    hearts(img, lt, 5, 540, 760, 160)
    pcs(img, character(TURQ, mood_for('hero', lt, 'shock'), 'up'), 300, 1460, 1.0, sq=sq(lt, 3, 0.03))
    dp(img, panel(['LE LENDEMAIN :', 'ILS SONT EN COUPLE'], WHITE, 56), 540, 430, pop(lt, 0.0), rot=3)
    if lt > 1.3: dp(img, panel(['TON INSTANT CRUSH :', 'VIDE.'], (235, 60, 90), 58), 540, 1130, pop(lt, 1.3), rot=-3)

def sc_e_end(img, lt, d):
    J.img_ref[0] = img; etagere(img)
    bottle_on_shelf(img, 0.0, 880, 0.48)
    put_elf(img, 440, 'happy', 'wave', s=0.68)
    put_elf(img, 640, 'love', 'hug', True, s=0.66, rot=-6)
    pcs(img, character(TURQ, 'gene', 'down'), 540, 1460, 1.0, sq=sq(lt, 2, 0.02))
    dp(img, panel(['LE LUTIN : EN COUPLE.'], WHITE, 58), 540, 430, pop(lt, 0.1), rot=-3)
    if lt > 1.0: dp(img, panel(['TOI : CÉLIBATAIRE.', 'ET SANS PARFUM.'], YELLOW, 60), 540, 1120, pop(lt, 1.0), rot=3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_l_', 'sc_e_'): R.SCENES[n[3:]] = f
R.TITLES.update({'l_hook': 'LA LAVERIE', 'l_spray': 'LA LAVERIE', 'l_voisine': 'LA VOISINE', 'l_rep': 'LA RÉPONSE', 'l_rush': 'LA RUÉE',
                 'l_machine': 'LA MACHINE 4', 'l_end': 'LE BILAN',
                 'e_hook': 'LE LUTIN', 'e_j2': 'LE LUTIN', 'e_j3': 'LE LUTIN', 'e_cam': 'LA CAMÉRA', 'e_date': 'LA CAMÉRA',
                 'e_matin': 'LE MATIN', 'e_end': 'LE BILAN'})
R.KEY |= {'AMBER', 'K.', 'LESSIVE', 'LESSIVE.', 'MACHINE', 'INSTANT', 'CRUSH.', 'CRUSH', 'LUTIN', 'CAMÉRA', 'CAMÉRA.', 'PSCHITT'}
