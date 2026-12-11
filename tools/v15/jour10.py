# Vidéos du 12 déc. 2026 (sans voix, crédits ElevenLabs épuisés jusqu'au 13 déc.) :
#  - styling : tendance « Wearing vs Styling » adaptée au parfum (layering Musc Blanc + Radical Rose)
#  - livreur : le livreur sent ton parfum et ne part plus (innovante, nouveau décor palier d'immeuble), Lettre de Pushkar
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v14')
import jour9 as J9
from jour9 import *
import render as R

LIVR = (40, 170, 90)      # veste de livreur
GREY = (170, 170, 180); GOLD = (255, 200, 60)

MBLANC = lambda: flacon('MUSC BLANC', (245, 245, 250), WHITE, (60, 60, 80))
RROSE = lambda: flacon('RADICAL ROSE', (220, 40, 110), WHITE, (130, 10, 60))
PUSH = lambda: flacon('LETTRE DE PUSHKAR', (200, 150, 80), (250, 240, 220), (90, 50, 20))

# ---------- décors ----------
def bg_dressing(d, S, Rr):
    Rr(0, 0, W, H, (235, 225, 245))
    for xx in range(0, W, 160): Rr(xx, 0, xx + 80, 1450, (228, 216, 240))
    # grand miroir (gauche)
    Rr(70, 420, 460, 1440, (200, 170, 120), 8, 30); Rr(100, 450, 430, 1410, (205, 225, 240), 0, 20)
    for k in range(3): d.line([(140 + k * 70) * S, 520 * S, (260 + k * 70) * S, 400 * S + 300 * S], fill=(235, 245, 255), width=14 * S)
    # portant de vêtements (droite)
    d.line([600 * S, 560 * S, 1040 * S, 560 * S], fill=(60, 60, 70), width=12 * S)
    for x in (610, 1030): d.line([x * S, 560 * S, x * S, 1450 * S], fill=(60, 60, 70), width=10 * S)
    for i, c in enumerate([(240, 90, 90), (90, 140, 230), (250, 210, 80), (60, 60, 70), (150, 220, 160)]):
        x = 650 + i * 78
        d.arc([(x - 20) * S, 545 * S, (x + 20) * S, 590 * S], 180, 360, fill=BLACK, width=5 * S)
        d.polygon([(x - 50) * S, 600 * S, (x + 50) * S, 600 * S, (x + 40) * S, 900 * S, (x - 40) * S, 900 * S], fill=c, outline=BLACK)
    # commode + étagère à parfums
    Rr(600, 1150, 1040, 1450, (190, 140, 100), 7, 12)
    for yy in (1240, 1340): d.line([600 * S, yy * S, 1040 * S, yy * S], fill=BLACK, width=5 * S)
    Rr(0, 1450, W, H, (200, 175, 150))
    for xx in range(0, W, 150): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(185, 160, 136), width=4 * S)

def bg_palier(d, S, Rr):
    Rr(0, 0, W, H, (230, 215, 180))
    Rr(0, 0, W, 200, (215, 200, 165))
    # néon
    Rr(380, 260, 700, 290, (255, 255, 230), 5, 14)
    # porte d'appartement (droite) : encadrement + intérieur éclairé
    Rr(560, 560, 1040, 1450, (90, 60, 40), 8, 6)
    Rr(590, 590, 1010, 1450, (255, 235, 190))
    Rr(590, 1380, 1010, 1450, (190, 120, 90))
    d.text((900 * S, 610 * S), '4B', font=font(LUCK, 80 * S), fill=(90, 60, 40))
    # boîtes aux lettres + paillasson côté palier
    Rr(60, 560, 420, 820, (150, 155, 165), 6, 10)
    for i in range(3):
        for j in range(2): Rr(80 + i * 112, 580 + j * 115, 180 + i * 112, 680 + j * 115, (190, 195, 205), 4, 6)
    # escalier (gauche)
    for k in range(6):
        y = 1050 + k * 70
        Rr(0, y, 120 + k * 50, y + 70, (190, 175, 150), 4, 0)
    d.line([0, 1000 * S, 400 * S, 1400 * S], fill=(110, 80, 50), width=12 * S)
    Rr(0, 1450, W, H, (170, 150, 130))
    for xx in range(0, W, 120): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(155, 136, 118), width=4 * S)
    Rr(640, 1430, 960, 1480, (140, 60, 50), 5, 8)

for k, f in {'dressing': bg_dressing, 'palier': bg_palier}.items(): J.BG[k] = f

# ---------- objets ----------
def isobag():
    def fn(d, S, im):
        d.rounded_rectangle([60 * S, 0, 180 * S, 50 * S], 18 * S, outline=BLACK, width=10 * S)
        d.rounded_rectangle([0, 30 * S, 240 * S, 240 * S], 18 * S, fill=LIVR, outline=BLACK, width=7 * S)
        d.rounded_rectangle([30 * S, 100 * S, 210 * S, 170 * S], 10 * S, fill=WHITE, outline=BLACK, width=4 * S)
        d.text((48 * S, 112 * S), 'MIAM', font=font(LUCK, 44 * S), fill=LIVR)
    return R.sprite('isobag', 240, 240, fn)

def burger():
    def fn(d, S, im):
        d.chord([0, 0, 200 * S, 120 * S], 180, 360, fill=(230, 160, 70), outline=BLACK, width=6 * S)
        d.rounded_rectangle([0, 58 * S, 200 * S, 80 * S], 8 * S, fill=(80, 190, 80), outline=BLACK, width=4 * S)
        d.rounded_rectangle([5 * S, 78 * S, 195 * S, 104 * S], 10 * S, fill=(110, 60, 30), outline=BLACK, width=4 * S)
        d.rounded_rectangle([0, 102 * S, 200 * S, 135 * S], 14 * S, fill=(230, 160, 70), outline=BLACK, width=5 * S)
    return R.sprite('burger', 200, 140, fn)

def notif(lines, col=(30, 30, 35)):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 760 * S, 240 * S], 36 * S, fill=(250, 250, 252), outline=BLACK, width=6 * S)
        d.rounded_rectangle([24 * S, 40 * S, 124 * S, 140 * S], 24 * S, fill=LIVR, outline=BLACK, width=4 * S)
        d.text((44 * S, 58 * S), 'M', font=font(LUCK, 60 * S), fill=WHITE)
        for i, l in enumerate(lines):
            d.text((150 * S, (26 + i * 66) * S), l, font=font(ANTON, 46 * S), fill=col if i else (110, 110, 120))
    return R.sprite(('notif', tuple(lines)), 760, 240, fn)

def door(open_k):
    """Battant de porte vu de face, qui pivote (open_k 0 fermé -> 1 ouvert)."""
    w = max(30, int(420 * (1 - 0.85 * open_k)))
    def fn(d, S, im):
        d.rectangle([0, 0, w * S, 860 * S], fill=(140, 95, 60), outline=BLACK, width=6 * S)
        if w > 120:
            d.rectangle([30 * S, 60 * S, (w - 30) * S, 380 * S], outline=(110, 72, 45), width=6 * S)
            d.rectangle([30 * S, 450 * S, (w - 30) * S, 800 * S], outline=(110, 72, 45), width=6 * S)
            d.ellipse([(w - 60) * S, 420 * S, (w - 30) * S, 450 * S], fill=YELLOW, outline=BLACK, width=4 * S)
    return R.sprite(('door', w), w, 860, fn)

def fog(img, k, col=(225, 225, 230)):
    if k <= 0: return
    ov = Image.new('RGBA', (W, H), col + (int(110 * min(1, k)),)); img.alpha_composite(ov)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay); rng = random.Random(7)
    for i in range(18):
        x, y = rng.random() * W, 500 + rng.random() * 1100
        r = 80 + rng.random() * 120
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(240, 240, 245, int(70 * min(1, k))))
    img.alpha_composite(lay)

def alarm(lt):
    def fn(d, S, im):
        d.ellipse([0, 0, 160 * S, 160 * S], fill=WHITE, outline=BLACK, width=7 * S)
        d.ellipse([55 * S, 55 * S, 105 * S, 105 * S], fill=(255, 40, 40) if int(lt * 6) % 2 == 0 else (120, 20, 20), outline=BLACK, width=4 * S)
    return R.sprite(('alarm', int(lt * 6) % 2), 160, 160, fn)

def tag(txt, col=GOLD):
    return panel([txt], col, 70)

# ================= STYLING (tendance « Wearing vs Styling ») =================
def dressing(img): img.alpha_composite(bg('dressing'))

def sc_s_hook(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    pcs(img, character(TURQ, 'proud', 'spray'), 540, 1560, 1.0, sq=sq(lt, 2, 0.03))
    for i, f in enumerate((MBLANC, RROSE)):
        paste(img, f(), 760 + i * 130, 1080 + 20 * math.sin(lt * 4 + i), 0.36, rot=(i * 2 - 1) * 8)
    hook_txt(['WEARING VS STYLING', 'UN PARFUM'], lt)

def sc_s_wear(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    walk = ease_out(clamp((lt - 0.8) / 1.2))
    pcs(img, character(TURQ, 'normal' if lt < 1.6 else 'gene', 'spray' if lt < 0.8 else 'down'), 300 + walk * 260, 1560, 0.95, sq=sq(lt, 3, 0.03))
    if lt < 1.4:
        paste(img, MBLANC(), 420, 1470, 0.3, rot=-20)
        mist(img, lt, 470, 1420, 1, 12, (235, 235, 245))
    dp(img, tag('WEARING', GREY), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, panel(['1 PSCHITT DANS LE VIDE'], WHITE, 56), 540, 600, pop(lt, 0.4), rot=2)
    if lt > 1.6: dp(img, text_sprite('...BOF', 90, WHITE, 12), 700, 820, pop(lt, 1.6))

def sc_s_style1(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    pcs(img, character(TURQ, 'proud', 'spray' if lt < 1.4 else 'nose'), 540, 1560, 1.0, sq=sq(lt, 2, 0.03))
    paste(img, MBLANC(), 700, 1460, 0.3, rot=-25)
    mist(img, lt, 670, 1420, -1, 12, (240, 240, 250))
    for i, (txt, x, y, t0) in enumerate((('POIGNETS', 280, 1000, 0.3), ('COU', 820, 900, 1.0))):
        if lt > t0:
            dp(img, panel([txt], WHITE, 50), x, y, pop(lt, t0), rot=(i * 2 - 1) * 5)
            paste(img, sparkle(60), x, y + 90, 0.8 + 0.2 * math.sin(lt * 8))
    dp(img, tag('STYLING'), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, panel(['MUSC BLANC'], (245, 245, 250), 60), 540, 600, pop(lt, 0.15), rot=2)

def sc_s_style2(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    pcs(img, character(TURQ, 'proud', 'spray'), 540, 1560, 1.0, sq=sq(lt, 2, 0.03))
    paste(img, RROSE(), 700, 1460, 0.32 * pop(lt, 0.0, 0.3), rot=-25)
    if lt > 0.3: mist(img, lt, 670, 1420, -1, 14, (255, 170, 210))
    for i in range(6):
        ph = (lt * 1.4 + i / 6) % 1
        paste(img, sparkle(60, (255, 120, 180)), 540 + math.cos(i * 1.1) * 260, 1200 - ph * 260, 0.6 + ph * 0.5, alpha=1 - ph)
    dp(img, tag('LAYERING'), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, panel(['MUSC BLANC', '+ RADICAL ROSE'], (255, 190, 220), 62), 540, 640, pop(lt, C('l', 0.6)), rot=2)

def sc_s_crush(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(background('street'))
    turn = lt > C('t', 0.7)
    pcs(img, character(TURQ, 'proud', 'down'), 300, 1560, 0.95, sq=sq(lt, 2, 0.02))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love' if turn else 'normal'), 'nose' if turn else 'down', 'bow'), 800 - (0 if turn else 120 * (1 - lt / 0.7)), 1560, 0.95, sq=sq(lt, 3, 0.03))
    if turn:
        SE.sniff(img, lt, 760, 870); hearts(img, lt, 4, 800, 980, 180)
        dp(img, text_sprite('DEMI-TOUR', 84, WHITE, 12), 780, 760, pop(lt, C('t', 0.7)), rot=4)
    dp(img, bubble('Attends... tu portes quoi ?', 58, 520, tail='right'), 600, 470, pop(lt, C('q', 1.1)))

def sc_s_pote(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    n = min(40, int(lt * 18))
    pcs(img, character(POTE, 'happy' if lt < 1.5 else 'shock', 'spray'), 520, 1560, 1.0, sq=sq(lt, 6, 0.04))
    paste(img, RROSE(), 650, 1250, 0.3, rot=-25 + 15 * math.sin(lt * 30))
    paste(img, MBLANC(), 380, 1250, 0.3, rot=25 + 15 * math.sin(lt * 30 + 1))
    mist(img, lt, 640, 1190, -1, 20, (255, 180, 215)); mist(img, lt, 390, 1190, 1, 20, (235, 235, 245))
    fog(img, clamp((lt - 0.8) / 2.2) * 0.75, (240, 215, 230))
    dp(img, panel(['TON POTE VEUT', 'FAIRE PAREIL'], WHITE, 60), 540, 450, pop(lt, 0.0), rot=-3)
    dp(img, text_sprite(f'PSCHITT x{max(1, n)}', 100, (255, 90, 140), 12), 540, 700, 1 + 0.05 * math.sin(lt * 20), rot=3)

def sc_s_end(img, lt, d):
    J.img_ref[0] = img; dressing(img)
    fog(img, 0.7, (240, 215, 230))
    pcs(img, character(POTE, 'gene', 'up'), 540, 1560, 1.0, sq=sq(lt, 5, 0.03))
    dp(img, alarm(lt), 900, 330, 1.0)
    flash_red(img, lt)
    dp(img, panel(['TOI : STYLING.', 'LUI : ALARME INCENDIE.'], YELLOW, 64), 540, 620, pop(lt, 0.0), rot=-3)

# ================= LIVREUR (innovante) =================
def palier(img, lt, hero='normal', liv='normal', liv_arms='hug', hero_arms='down', open_k=1.0, lean=0.0, bag_given=False):
    img.alpha_composite(bg('palier'))
    pcs(img, character(TURQ, hero, hero_arms), 800, 1540, 0.92, sq=sq(lt, 2, 0.02))
    paste(img, door(open_k), 590 + door(open_k).width / 2, 1020, 1.0)
    pcs(img, character(LIVR, liv, liv_arms, 'glasses'), 330 + lean * 120, 1560, 0.95, rot=-lean * 12, sq=sq(lt, 2, 0.02, 0.4))
    if not bag_given: paste(img, isobag(), 380 + lean * 120, 1460, 0.6)

def sc_l_hook(img, lt, d):
    J.img_ref[0] = img
    palier(img, lt, 'happy', mood_for('x', lt, 'normal'), 'hug', 'down', 1.0)
    hook_txt(['LE LIVREUR', 'SENT TON PARFUM'], lt)

def sc_l_door(img, lt, d):
    J.img_ref[0] = img
    ok = ease_out(clamp((lt - 0.5) / 0.5))
    palier(img, lt, 'happy', mood_for('liv', lt, 'happy'), 'hug', 'down', ok)
    if lt < 0.6: dp(img, text_sprite('DING DONG', 100, YELLOW, 12), 540, 760, pop(lt, 0.0), rot=-4)
    dp(img, bubble('Bonsoir ! Votre commande...', 58, 520, tail='left'), 480, 470, pop(lt, C('b', 0.9)))

def sc_l_sniff(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.5))
    palier(img, lt, 'normal', mood_for('liv', lt, 'love'), 'nose', 'hug', 1.0, k * 1.1)
    SE.sniff(img, lt, 560, 850); hearts(img, lt, 4, 520, 950, 170)
    dp(img, bubble("Attendez... c'est quoi, ce parfum ?", 56, 560, tail='left'), 480, 470, pop(lt, C('q', 0.5)))
    dp(img, panel(['IL GARDE LE SAC'], WHITE, 56), 540, 760, pop(lt, C('g', 2.0)), rot=3)

def sc_l_rep(img, lt, d):
    J.img_ref[0] = img
    palier(img, lt, mood_for('hero', lt, 'proud'), 'love', 'nose', 'up', 1.0, 1.1)
    paste(img, PUSH(), 820, 1080, 0.42 * pop(lt, 0.0, 0.3), rot=6 * math.sin(lt * 3))
    for i in range(5):
        ph = (lt * 1.5 + i / 5) % 1
        paste(img, sparkle(60), 820 + math.cos(i * 1.3) * 160, 1000 - ph * 120, 0.6 + ph * 0.4, alpha=1 - ph)
    dp(img, bubble('Lettre de Pushkar.', 60, 460, tail='right'), 640, 470, pop(lt, 0.0))
    dp(img, panel(['LETTRE DE PUSHKAR'], (200, 150, 80), 62), 540, 700, pop(lt, C('p', 0.9)), rot=-3)

def sc_l_wait(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('palier'))
    pcs(img, character(TURQ, 'gene', 'hip'), 800, 1540, 0.92)
    paste(img, door(1.0), 590 + door(1.0).width / 2, 1020, 1.0)
    pcs(img, character(LIVR, B2.mood_for('x', lt, 'love'), 'hug', 'glasses'), 330, 1640, 0.8, sq=sq(lt, 1.5, 0.02))  # assis
    paste(img, isobag(), 330, 1600, 0.55)
    hearts(img, lt, 3, 330, 1150, 120)
    dp(img, text_sprite('20 MIN PLUS TARD', 84, WHITE, 12), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, notif(['MIAM - maintenant', 'Votre livreur est devant', 'chez vous. Depuis 20 min.']), 540, 700, pop(lt, C('n', 0.8)))

def sc_l_renfort(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('palier'))
    pcs(img, character(TURQ, 'shock', 'up'), 840, 1540, 0.9, sq=sq(lt, 4, 0.03))
    for i in range(4):
        kk = ease_out(clamp((lt - 0.2 - i * 0.3) / 0.45))
        if kk <= 0: continue
        x = -150 + kk * (230 + i * 140)
        pcs(img, character(LIVR, 'love', 'nose', 'glasses' if i % 2 == 0 else None), x, 1560 + (i % 2) * 20, 0.78, rot=-8)
        paste(img, isobag(), x + 40, 1480, 0.45)
    hearts(img, lt, 6, 460, 1050, 320)
    dp(img, bubble('Les gars ! Venez sentir !', 58, 500, tail='left'), 500, 470, pop(lt, 0.1))
    dp(img, panel(['+ 4 LIVREURS'], YELLOW, 72), 540, 720, pop(lt, C('r', 1.3)), rot=3)

def sc_l_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('palier'))
    for i in range(5):
        pcs(img, character(LIVR, 'love', 'nose', 'glasses' if i % 2 else None), 90 + i * 120, 1560 + (i % 2) * 25, 0.7, rot=-6, sq=sq(lt, 2, 0.03, i * 0.2))
    pcs(img, character(TURQ, 'gene', 'hug'), 860, 1540, 0.9)
    paste(img, burger(), 860, 1520, 0.7)
    for i in range(3):
        ph = (lt * 0.8 + i / 3) % 1
        paste(img, text_sprite('*', 50, (160, 210, 255), 6), 830 + i * 30, 1330 - ph * 80, 1.0, alpha=1 - ph)
    dp(img, panel(['TON BURGER : FROID.', 'TON PALIER : 5 LIVREURS.'], YELLOW, 62), 540, 620, pop(lt, 0.0), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_s_', 'sc_l_'): R.SCENES[n[3:]] = f
R.TITLES.update({'s_hook': 'WEARING VS STYLING', 's_wear': 'WEARING', 's_style1': 'STYLING', 's_style2': 'LAYERING', 's_crush': 'LE TEST',
                 's_pote': 'TON POTE', 's_end': 'LE RÉSULTAT',
                 'l_hook': 'LE LIVREUR', 'l_door': 'LA PORTE', 'l_sniff': 'LA PAUSE', 'l_rep': 'LA RÉPONSE', 'l_wait': "L'ATTENTE",
                 'l_renfort': 'RENFORTS', 'l_end': 'LE BILAN'})
R.KEY |= {'WEARING', 'WEARING :', 'STYLING', 'STYLING :', 'MUSC', 'BLANC.', 'RADICAL', 'ROSE.', 'POIGNETS,', 'COU.', 'PSCHITT',
          'LIVREUR', 'BURGER.', 'BURGER', 'PUSHKAR.', 'LETTRE', 'COLLÈGUES.', 'FAN-CLUB.', 'MINUTES', 'POTE', 'DEUX', 'FOIS.'}
