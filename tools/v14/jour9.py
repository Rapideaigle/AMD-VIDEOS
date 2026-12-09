# Vidéos du 10 déc. 2026 (sans voix, crédits ElevenLabs épuisés jusqu'au 13 déc.) :
#  - noel : tendance « In this town everyone gets a sweater » adaptée (pull moche de Noël), Divin Jasmin
#  - dentiste : le dentiste sent ton parfum (innovante, nouveau décor cabinet dentaire), La Rose Bleue
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v13')
import jour8 as J8
from jour8 import *
import render as R

DENT = (245, 245, 245)       # blouse blanche
ASSIST = (200, 120, 230)
PAPA = (60, 90, 170)
GREEN = (40, 150, 80); RED = (210, 40, 50)

DIVJ = lambda: flacon('DIVIN JASMIN', (250, 238, 180), WHITE, (140, 105, 20))
ROSEB = lambda: flacon('LA ROSE BLEUE', (90, 130, 235), WHITE, (20, 40, 130))

# ---------- décors ----------
def bg_noel(d, S, Rr):
    Rr(0, 0, W, H, (120, 40, 50))
    for xx in range(0, W, 140): Rr(xx, 0, xx + 70, 1450, (110, 35, 45))
    # fenêtre avec neige
    Rr(80, 520, 420, 980, (240, 230, 210), 8, 10); Rr(105, 545, 395, 955, (40, 60, 110))
    rng = random.Random(3)
    for i in range(40):
        x, y = 110 + rng.random() * 280, 550 + rng.random() * 400
        d.ellipse([(x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 6) * S], fill=WHITE)
    Rr(105, 900, 395, 955, (235, 240, 250))
    d.line([250 * S, 545 * S, 250 * S, 955 * S], fill=(240, 230, 210), width=10 * S)
    # guirlande lumineuse
    d.line([0, 270 * S, 540 * S, 340 * S, W * S, 270 * S], fill=(30, 80, 40), width=8 * S)
    for i in range(14):
        x = 30 + i * 78; y = 270 + 70 * (1 - abs(x - 540) / 540) + 14
        d.ellipse([(x - 16) * S, (y - 4) * S, (x + 16) * S, (y + 30) * S], fill=CONF[i % 6], outline=BLACK, width=3 * S)
    # cheminée centre
    Rr(430, 900, 700, 1450, (170, 90, 70), 7, 6)
    for yy in range(930, 1440, 60): d.line([430 * S, yy * S, 700 * S, yy * S], fill=(140, 70, 55), width=4 * S)
    Rr(400, 870, 730, 930, (240, 230, 210), 6, 8)
    Rr(490, 1150, 640, 1450, (40, 25, 25), 5, 30)
    for i, c in enumerate([RED, GREEN, RED]):
        x = 470 + i * 95
        Rr(x, 930, x + 50, 1010, c, 4, 10); Rr(x, 930, x + 50, 950, WHITE, 3, 4)
    # sapin droite
    for k, (w2, y) in enumerate([(130, 640), (190, 800), (250, 980), (300, 1170)]):
        d.polygon([880 * S, (y - 200) * S, (880 - w2) * S, y * S, (880 + w2) * S, y * S], fill=(30, 120, 60), outline=BLACK)
    Rr(850, 1170, 910, 1260, (110, 70, 40), 5, 6)
    d.polygon([880 * S, 400 * S, 905 * S, 455 * S, 965 * S, 460 * S, 918 * S, 498 * S, 935 * S, 560 * S, 880 * S, 525 * S, 825 * S, 560 * S, 842 * S, 498 * S, 795 * S, 460 * S, 855 * S, 455 * S], fill=YELLOW, outline=BLACK)
    for i, (bx, by) in enumerate([(840, 640), (930, 720), (800, 860), (950, 900), (860, 1040), (760, 1100), (1000, 1100)]):
        d.ellipse([(bx - 20) * S, (by - 20) * S, (bx + 20) * S, (by + 20) * S], fill=CONF[i % 6], outline=BLACK, width=4 * S)
    Rr(0, 1450, W, H, (150, 100, 70))
    for xx in range(0, W, 150): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(135, 88, 60), width=4 * S)

def bg_dentiste(d, S, Rr):
    Rr(0, 0, W, H, (215, 238, 240))
    Rr(0, 0, W, 160, (195, 225, 230))
    for xx in range(0, W, 180): Rr(xx, 160, xx + 90, 1450, (205, 232, 236))
    # écran radio murale (gauche)
    Rr(70, 560, 430, 860, (40, 45, 55), 7, 14); Rr(90, 580, 410, 840, (25, 30, 40))
    for i in range(7):
        x = 115 + i * 42
        d.rounded_rectangle([x * S, 640 * S, (x + 34) * S, 700 * S], 10 * S, fill=(220, 225, 235))
        d.rounded_rectangle([x * S, 720 * S, (x + 34) * S, 780 * S], 10 * S, fill=(220, 225, 235))
    # affiche dent
    Rr(780, 520, 1010, 820, WHITE, 6, 14)
    d.rounded_rectangle([845 * S, 570 * S, 945 * S, 700 * S], 40 * S, fill=WHITE, outline=(60, 160, 200), width=8 * S)
    d.polygon([850 * S, 680 * S, 875 * S, 780 * S, 895 * S, 700 * S, 915 * S, 780 * S, 940 * S, 680 * S], fill=WHITE, outline=(60, 160, 200))
    d.text((808 * S, 740 * S), 'SOURIEZ !', font=font(LUCK, 44 * S), fill=(60, 160, 200))
    # lampe articulée
    d.line([1060 * S, 160 * S, 800 * S, 330 * S, 650 * S, 420 * S], fill=(150, 160, 170), width=16 * S)
    d.ellipse([560 * S, 380 * S, 720 * S, 470 * S], fill=(240, 240, 200), outline=BLACK, width=6 * S)
    Rr(0, 1450, W, H, (180, 200, 205))
    for xx in range(0, W, 135): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(165, 187, 192), width=4 * S)

for k, f in {'noel': bg_noel, 'dentiste': bg_dentiste}.items(): J.BG[k] = f

# ---------- objets ----------
def pulled(color, mood, arms='down', extra=None, motif=GREEN):
    key = ('pull', color, mood, arms, extra, motif)
    if key in R._sc: return R._sc[key]
    im = character(color, mood, arms, extra).copy(); d = ImageDraw.Draw(im)
    # bande zigzag + petit sapin + flocons sur le torse (coordonnées du sprite 300x470)
    pts = []
    for i in range(9): pts += [92 + i * 14.5, 292 if i % 2 == 0 else 306]
    d.line(pts, fill=WHITE, width=6)
    d.polygon([150, 318, 128, 360, 172, 360], fill=motif, outline=BLACK)
    d.ellipse([146, 312, 154, 320], fill=YELLOW)
    for x, y in ((106, 330), (194, 330), (110, 375), (190, 375)): d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=WHITE)
    R._sc[key] = im
    return im

def pull_item(col=RED):
    def fn(d, S, im):
        d.polygon([60 * S, 0, 0, 70 * S, 30 * S, 120 * S, 60 * S, 95 * S], fill=col, outline=BLACK)
        d.polygon([200 * S, 0, 260 * S, 70 * S, 230 * S, 120 * S, 200 * S, 95 * S], fill=col, outline=BLACK)
        d.rounded_rectangle([55 * S, 0, 205 * S, 220 * S], 22 * S, fill=col, outline=BLACK, width=6 * S)
        d.arc([100 * S, -25 * S, 160 * S, 30 * S], 0, 180, fill=BLACK, width=6 * S)
        pts = []
        for i in range(9): pts += [(62 + i * 17) * S, (70 if i % 2 == 0 else 88) * S]
        d.line(pts, fill=WHITE, width=7 * S)
        # renne
        d.ellipse([105 * S, 120 * S, 155 * S, 170 * S], fill=(150, 95, 50), outline=BLACK, width=4 * S)
        d.ellipse([123 * S, 150 * S, 137 * S, 164 * S], fill=(255, 40, 40))
        d.line([112 * S, 125 * S, 95 * S, 100 * S, 85 * S, 108 * S], fill=(110, 70, 30), width=5 * S)
        d.line([148 * S, 125 * S, 165 * S, 100 * S, 175 * S, 108 * S], fill=(110, 70, 30), width=5 * S)
    return R.sprite(('pullitem', col), 260, 220, fn)

def dog_pull():
    key = 'dogpull'
    if key in R._sc: return R._sc[key]
    im = hdog().copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([95, 92, 235, 168], 30, fill=GREEN, outline=BLACK, width=5)
    pts = []
    for i in range(8): pts += [102 + i * 18, 118 if i % 2 == 0 else 132]
    d.line(pts, fill=WHITE, width=5)
    R._sc[key] = im
    return im

def dent_chair(img):
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([250, 1640, 560, 1700], 14, fill=(120, 130, 140), outline=BLACK, width=6)
    dr.rectangle([380, 1500, 430, 1650], fill=(150, 160, 170), outline=BLACK, width=5)
    dr.polygon([(120, 1150), (230, 1110), (340, 1440), (720, 1440), (740, 1530), (300, 1540)], fill=(60, 170, 190), outline=BLACK)

def mirror_tool():
    def fn(d, S, im):
        d.line([10 * S, 150 * S, 110 * S, 30 * S], fill=(170, 175, 185), width=12 * S)
        d.ellipse([95 * S, 0, 150 * S, 55 * S], fill=(210, 230, 240), outline=BLACK, width=5 * S)
    return R.sprite('mirror', 150, 160, fn)

def xray_teeth():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 640 * S, 420 * S], 24 * S, fill=(40, 40, 50), outline=BLACK, width=8 * S)
        d.rounded_rectangle([24 * S, 24 * S, 616 * S, 396 * S], 14 * S, fill=(15, 20, 35))
        for i in range(8):
            x = 70 + i * 64
            d.rounded_rectangle([x * S, 90 * S, (x + 50) * S, 190 * S], 18 * S, fill=(230, 235, 245))
            d.rounded_rectangle([x * S, 230 * S, (x + 50) * S, 330 * S], 18 * S, fill=(230, 235, 245))
        # coeur au milieu
        cx, cy = 320, 210
        d.ellipse([(cx - 46) * S, (cy - 40) * S, cx * S, cy * S], fill=(255, 70, 110))
        d.ellipse([cx * S, (cy - 40) * S, (cx + 46) * S, cy * S], fill=(255, 70, 110))
        d.polygon([(cx - 44) * S, (cy - 14) * S, (cx + 44) * S, (cy - 14) * S, cx * S, (cy + 46) * S], fill=(255, 70, 110))
    return R.sprite('xteeth', 640, 420, fn)

def agenda_rdv(n):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 620 * S, 760 * S], 30 * S, fill=WHITE, outline=BLACK, width=8 * S)
        d.rounded_rectangle([0, 0, 620 * S, 120 * S], 30 * S, fill=(60, 160, 200), outline=BLACK, width=8 * S)
        d.text((150 * S, 25 * S), 'RENDEZ-VOUS', font=font(LUCK, 62 * S), fill=WHITE, stroke_width=4 * S, stroke_fill=BLACK)
        days = ['LUNDI', 'MARDI', 'MERCREDI', 'JEUDI', 'VENDREDI', 'SAMEDI']
        for i in range(min(n, 6)):
            y = 150 + i * 98
            d.rounded_rectangle([30 * S, y * S, 590 * S, (y + 80) * S], 14 * S, fill=(220, 240, 245), outline=BLACK, width=4 * S)
            d.text((55 * S, (y + 12) * S), days[i], font=font(ANTON, 50 * S), fill=(20, 40, 60))
            d.text((400 * S, (y + 12) * S), 'DENTISTE', font=font(ANTON, 44 * S), fill=(220, 40, 70))
    return R.sprite(('agenda', n), 620, 760, fn)

# ================= NOËL (tendance « everyone gets a sweater ») =================
def salon_noel(img): img.alpha_composite(bg('noel'))

def sc_n_hook(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    pcs(img, character(MOM, mood_for('tata', lt, 'happy'), 'hug', 'bun'), 300, 1560, 0.95, sq=sq(lt, 2, 0.03))
    for i in range(4): paste(img, pull_item([RED, GREEN, RED, GREEN][i]), 300, 1600 - i * 40, 0.55, rot=(i - 1.5) * 6)
    pcs(img, character(TURQ, 'gene', 'down'), 800, 1560, 0.95, sq=sq(lt, 2, 0.02, 0.4))
    hook_txt(['DANS TA FAMILLE,', 'TOUT LE MONDE', 'REÇOIT UN PULL MOCHE'], lt)

def sc_n_distrib(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    t1, t2, t3 = 0.1, C('n2', 1.0), C('n3', 1.9)
    pcs(img, pulled(PAPA, 'gene' if lt > t1 + 0.3 else 'normal', 'down', 'glasses', RED) if lt > t1 else character(PAPA, 'normal', 'down', 'glasses'),
        200, 1560, 0.9, sq=sq(lt, 2, 0.03) if lt > t1 else 0)
    if lt > t2: pcs(img, pulled(KID, 'shock', 'up'), 520, 1640, 0.65, sq=sq(lt, 3, 0.04))
    if lt > t3: paste(img, dog_pull(), 830, 1620, 1.0 * pop(lt, t3, 0.3))
    for t0, x, y, txt in ((t1, 200, 800, 'PAPA : PULL'), (t2, 540, 1000, 'FRÉRO : PULL'), (t3, 830, 1200, 'LE CHIEN : PULL')):
        if lt > t0: dp(img, panel([txt], YELLOW if txt[0] != 'L' else (255, 120, 120), 54), x if x < 800 else 760, y - 260, pop(lt, t0), rot=-4)

def sc_n_toi(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    pcs(img, character(MOM, mood_for('tata', lt, 'happy'), 'hug', 'bun'), 820, 1560, 0.95)
    op = clamp((lt - 0.9) / 0.3)
    hero_mood = 'normal' if lt < 1.1 else 'gene'
    pcs(img, character(TURQ, hero_mood, 'hug'), 280, 1560, 0.95, sq=sq(lt, 5, 0.03) if lt < 1.0 else 0)
    if op < 1: paste(img, giftbox(op), 290, 1600, 0.55, rot=4 * math.sin(lt * 20) * (1 - op))
    else:
        paste(img, pull_item(RED), 290, 1580 - 60 * ease_out(clamp((lt - 1.1) / 0.3)), 0.8)
    if lt < 1.0: dp(img, text_sprite('SUSPENSE...', 90, WHITE, 12), 540, 560, pop(lt, 0.0))
    dp(img, bubble('Il te va trop bien !', 58, 460, tail='right'), 700, 470, pop(lt, C('b', 1.4)))

def sc_n_gift(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    pcs(img, pulled(TURQ, 'proud', 'hug', None, RED), 280, 1560, 0.95, sq=sq(lt, 2, 0.03))
    pcs(img, character(MOM, 'shock' if lt > 0.8 else 'normal', 'hug', 'bun'), 820, 1560, 0.95)
    k = ease_out(clamp(lt / 0.6))
    paste(img, DIVJ(), 420 + k * 220, 1330 - k * 60, 0.5, rot=6 * math.sin(lt * 3))
    for i in range(5):
        ph = (lt * 1.5 + i / 5) % 1
        paste(img, sparkle(60), 640 + math.cos(i * 1.3) * 160, 1150 - ph * 120, 0.6 + ph * 0.4, alpha=1 - ph)
    dp(img, panel(['TOI, T\'OFFRES :', 'DIVIN JASMIN'], (250, 238, 180), 62), 540, 620, pop(lt, C('p', 0.5)), rot=-3)

def sc_n_sniff(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    pcs(img, pulled(TURQ, 'proud', 'down', None, RED), 230, 1560, 0.9)
    k = ease_out(clamp(lt / 0.4))
    pcs(img, character(MOM, mood_for('tata', lt, 'love'), 'nose', 'bun'), 720, 1560, 1.0, rot=k * 8)
    paste(img, DIVJ(), 560, 1450, 0.38, rot=20)
    mist(img, lt, 560, 1400, -1, 14, (255, 245, 200))
    SE.sniff(img, lt, 760, 840)
    hearts(img, lt, 5, 720, 950, 200)
    dp(img, bubble('Attends... c\'est quoi, ça ?!', 58, 520, tail='right'), 600, 470, pop(lt, C('v', 0.5)))

def sc_n_revolte(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    people = [(PAPA, 'glasses', 160, 1560, 0.85), (MOM, 'bun', 420, 1560, 0.9), (KID, None, 660, 1640, 0.62)]
    for i, (c, ex, x, y, s) in enumerate(people):
        off = lt > 0.3 + i * 0.2
        ch = character(c, 'shock' if not off else 'love', 'up', ex) if off else pulled(c, 'shock', 'down', ex, RED)
        pcs(img, ch, x, y, s, sq=sq(lt, 4, 0.04, i * 0.3))
        if off:
            fl = lt - (0.3 + i * 0.2)
            paste(img, pull_item([RED, GREEN, RED][i]), x + fl * 260 * (1 if i % 2 else -1), y - 480 - fl * 700 + fl * fl * 500, 0.5, rot=fl * 300)
    paste(img, dog_pull(), 900, 1620, 1.0)
    flash_red(img, lt)
    dp(img, text_sprite('ET NOUS ?!', 120, YELLOW, 14), 540, 430, 1 + 0.05 * math.sin(lt * 18), rot=-4)
    dp(img, panel(['TOUT LE MONDE', 'ENLÈVE SON PULL'], WHITE, 64), 540, 640, pop(lt, C('f', 0.9)), rot=3)

def sc_n_end(img, lt, d):
    J.img_ref[0] = img; salon_noel(img)
    for i in range(6):
        paste(img, giftbox(), 140 + (i % 3) * 120, 1660 - (i // 3) * 150, 0.45)
    pcs(img, pulled(TURQ, 'gene', 'down', None, RED), 620, 1560, 0.95, sq=sq(lt, 3, 0.03))
    sweat(img, 560, 1160, lt)
    paste(img, dog_pull(), 920, 1640, 0.9)
    dp(img, panel(['NOËL PROCHAIN :', 'TU OFFRES DU PARFUM', 'À 14 PERSONNES'], YELLOW, 66), 540, 600, pop(lt, 0.0), rot=-3)

# ================= DENTISTE (innovante) =================
def cabinet(img, lt, hero='shock', dent='normal', dent_arms='point', lean=0.0, dx=760):
    img.alpha_composite(bg('dentiste'))
    dent_chair(img)
    pcs(img, character(TURQ, hero, 'down'), 330, 1440, 0.9, rot=55)
    pcs(img, character(DENT, dent, dent_arms, 'glasses'), dx - lean * 130, 1560, 0.95, rot=lean * 14, sq=sq(lt, 2, 0.02, 0.4))

def sc_d_hook(img, lt, d):
    J.img_ref[0] = img
    cabinet(img, lt, 'shock', mood_for('dent', lt, 'normal'))
    paste(img, mirror_tool(), 600, 1170, 0.8, rot=10 * math.sin(lt * 4))
    hook_txt(['TON DENTISTE', 'SENT TON PARFUM'], lt)

def sc_d_ouvrez(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.8))
    cabinet(img, lt, 'shock', mood_for('dent', lt, 'normal'), 'point', k * 0.8)
    paste(img, mirror_tool(), 640 - k * 120, 1180 - k * 60, 0.8, rot=-20)
    dp(img, bubble('Ouvrez grand...', 60, 460, tail='right'), 640, 470, pop(lt, 0.1))
    dp(img, text_sprite('AAAAH', 100, WHITE, 12), 330, 900, pop(lt, C('a', 1.2)), rot=-6)

def sc_d_stop(img, lt, d):
    J.img_ref[0] = img
    cabinet(img, lt, 'shock', mood_for('dent', lt, 'love'), 'nose', 0.9)
    fall = clamp((lt - 0.3) / 0.5)
    paste(img, mirror_tool(), 560, 1200 + fall * 380, 0.8, rot=fall * 200)
    paste(img, ROSEB(), 600, 1060, 0.3, rot=-15)
    SE.sniff(img, lt, 650, 840)
    hearts(img, lt, 4, 640, 930, 160)
    dp(img, bubble('Attendez... c\'est quoi, ce parfum ?', 56, 560, tail='right'), 560, 470, pop(lt, C('q', 0.6)))

def sc_d_rep(img, lt, d):
    J.img_ref[0] = img
    cabinet(img, lt, mood_for('hero', lt, 'shock'), 'love', 'nose', 0.9)
    paste(img, ROSEB(), 600, 1040, 0.42 * (1 + 0.05 * math.sin(lt * 6)), rot=-10)
    dp(img, bubble('Ahh... ha Rohe Bheue.', 60, 500, tail='left'), 460, 470, pop(lt, 0.0))
    dp(img, panel(['(LA ROSE BLEUE)'], (90, 130, 235), 62), 540, 700, pop(lt, C('p', 1.1)), rot=-3)

def sc_d_assist(img, lt, d):
    J.img_ref[0] = img
    cabinet(img, lt, 'shock', mood_for('dent', lt, 'love'), 'up', 0.0, 640)
    k = ease_out(clamp((lt - 0.6) / 0.5))
    pcs(img, character(ASSIST, 'love' if lt > 1.2 else 'shock', 'nose', 'bow'), 1200 - k * 260, 1560, 0.9, rot=-6)
    for i, (c, ex) in enumerate([(POTE, None), (MOM, 'bun'), ((150, 110, 220), 'glasses')]):
        kk = ease_out(clamp((lt - 1.5 - i * 0.25) / 0.4))
        if kk > 0:
            pcs(img, character(c, 'love', 'nose', ex), 1250 - kk * 240 + i * 90, 1570 + i * 6, 0.7, rot=-10)
    hearts(img, lt, 5, 760, 950, 260)
    dp(img, bubble('Sandrine ! Viens sentir !', 58, 520, tail='left'), 520, 470, pop(lt, 0.05))
    dp(img, panel(['+ LA SALLE D\'ATTENTE'], YELLOW, 60), 540, 700, pop(lt, C('w', 1.5)), rot=3)

def sc_d_radio(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('dentiste'))
    pcs(img, character(DENT, mood_for('dent', lt, 'love'), 'point', 'glasses'), 820, 1560, 0.95)
    dp(img, xray_teeth(), 470, 960, 0.95 * pop(lt, 0.0))
    dp(img, panel(['ZÉRO CARIE'], (120, 230, 120), 72), 470, 700, pop(lt, C('z', 0.4)), rot=-3)
    dp(img, bubble('Mais revenez mardi. Et jeudi.', 56, 540, tail='right'), 560, 470, pop(lt, C('m', 1.2)))

def sc_d_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('dentiste'))
    n = 1 + int(clamp(lt / 1.3) * 5)
    dp(img, agenda_rdv(n), 540, 1060, 0.95 * pop(lt, 0.0), rot=-2)
    dp(img, panel(['6 RENDEZ-VOUS.', 'POUR UN DÉTARTRAGE.'], YELLOW, 64), 540, 520, pop(lt, C('e', 0.2)), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_n_', 'sc_d_'): R.SCENES[n[3:]] = f
R.TITLES.update({'n_hook': 'NOËL', 'n_distrib': 'LES CADEAUX', 'n_toi': 'TON TOUR', 'n_gift': 'TON CADEAU', 'n_sniff': 'TATA',
                 'n_revolte': 'LA RÉVOLTE', 'n_end': "L'AN PROCHAIN",
                 'd_hook': 'LE DENTISTE', 'd_ouvrez': 'OUVREZ', 'd_stop': 'LA PAUSE', 'd_rep': 'LA RÉPONSE', 'd_assist': 'RENFORTS',
                 'd_radio': 'LA RADIO', 'd_end': 'TON AGENDA'})
R.KEY |= {'PULL.', 'PULL', 'PULL :', 'NOËL', 'NOËL.', 'DIVIN', 'JASMIN.', 'JASMIN', 'TATA.', 'PULLS.', 'PARFUM.', 'SILENCE',
          'DENTISTE.', 'DENTS.', 'ROSE', 'BLEUE.', 'CARIE.', 'DÉTARTRAGE.', 'ASSISTANTE.', "D'ATTENTE.", 'RENDEZ-VOUS.'}
