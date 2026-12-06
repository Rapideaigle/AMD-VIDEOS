# Vidéos du 7 déc. 2026 : escalator (tendance « escalator outfit change »), boulangerie, contrôle
import sys, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v11')
import jour6 as J6  # moteur + helpers du 6 déc.
from jour6 import *
import jour as J
import render as R

PROF = (70, 80, 110)
SHIRT = {1: (225, 50, 70), 2: (120, 225, 225), 3: (90, 185, 90)}

# ---------- décors ----------
def bg_mall(d, S, Rr):
    Rr(0, 0, W, H, (232, 226, 240))
    Rr(0, 0, W, 150, (210, 200, 225))
    for i, (nm, col) in enumerate([('MODE', (230, 90, 120)), ('SHOES', (80, 120, 210)), ('CAFÉ', (190, 130, 70))]):
        x = 40 + i * 345
        Rr(x, 190, x + 310, 560, (250, 250, 252), 6, 14)
        Rr(x, 190, x + 310, 270, col, 6, 14)
        d.text(((x + 60) * S, 200 * S), nm, font=font(LUCK, 52 * S), fill=WHITE, stroke_width=4 * S, stroke_fill=BLACK)
        Rr(x + 30, 300, x + 280, 540, (200, 230, 245), 4, 8)
    Rr(0, 600, W, 640, (180, 170, 200))          # étage
    Rr(0, 1500, W, H, (200, 195, 210))
    for xx in range(0, W, 120): d.line([xx * S, 1500 * S, (xx - 60) * S, H * S], fill=(185, 180, 198), width=4 * S)
    # escalator diagonal (bas gauche -> haut droite)
    pts = [(-40, 1640), (1120, 900), (1120, 1060), (-40, 1800)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=(120, 125, 140), outline=BLACK, width=6 * S)
    d.line([(-40) * S, 1600 * S, 1120 * S, 860 * S], fill=BLACK, width=26 * S)   # rampe
    d.line([(-40) * S, 1600 * S, 1120 * S, 860 * S], fill=(60, 60, 70), width=16 * S)

def bg_boulangerie(d, S, Rr):
    Rr(0, 0, W, H, (250, 232, 205))
    for xx in range(0, W, 100): Rr(xx, 0, xx + 50, 1250, (245, 222, 190))
    Rr(0, 150, W, 230, (150, 90, 50), 0)
    d.text((250 * S, 155 * S), 'BOULANGERIE', font=font(LUCK, 64 * S), fill=(255, 235, 200), stroke_width=4 * S, stroke_fill=BLACK)
    for row in range(3):                              # étagères à baguettes
        y = 330 + row * 150
        Rr(60, y + 90, 1020, y + 110, (120, 75, 40), 4, 4)
        for k in range(9):
            x = 90 + k * 102
            d.rounded_rectangle([x * S, (y - 10) * S, (x + 34) * S, (y + 92) * S], 16 * S, fill=(215, 150, 70), outline=BLACK, width=3 * S)
            for c in range(3): d.line([(x + 8) * S, (y + 12 + c * 26) * S, (x + 26) * S, (y + 4 + c * 26) * S], fill=(240, 200, 130), width=3 * S)
    Rr(0, 1500, W, H, (180, 120, 80))
    for xx in range(0, W, 90): d.line([xx * S, 1500 * S, xx * S, H * S], fill=(165, 108, 70), width=4 * S)

def bg_devanture(d, S, Rr):
    Rr(0, 0, W, H, (170, 210, 245))
    Rr(0, 160, W, 1420, (240, 225, 200), 6)
    Rr(0, 160, W, 300, (150, 90, 50), 6)
    d.text((230 * S, 175 * S), 'BOULANGERIE', font=font(LUCK, 70 * S), fill=(255, 235, 200), stroke_width=5 * S, stroke_fill=BLACK)
    for i in range(9): Rr(i * 120, 300, i * 120 + 60, 380, (220, 60, 70) if i % 2 else WHITE)
    Rr(60, 420, 1020, 1100, (200, 230, 245), 8, 16)   # grande vitrine
    for k in range(3):
        y = 560 + k * 190
        Rr(100, y + 70, 980, y + 90, (150, 100, 60), 4, 4)
        for j in range(6):
            x = 150 + j * 140
            d.chord([x * S, y * S, (x + 110) * S, (y + 110) * S], 180, 360, fill=(230, 160, 60), outline=BLACK, width=4 * S)
    d.line([200 * S, 470 * S, 380 * S, 1050 * S], fill=(230, 245, 252), width=24 * S)
    Rr(0, 1420, W, H, (150, 150, 160))
    for xx in range(0, W, 160): Rr(xx, 1420, xx + 6, H, (130, 130, 140))

def bg_exam(d, S, Rr):
    Rr(0, 0, W, H, (235, 225, 205))
    Rr(70, 170, 1010, 760, (40, 90, 70), 12, 12)
    Rr(70, 740, 1010, 770, (160, 110, 60), 6, 4)
    d.text((300 * S, 200 * S), 'CONTRÔLE', font=font(LUCK, 80 * S), fill=WHITE)
    d.text((140 * S, 620 * S), 'x² + 3x = 12', font=font(ANTON, 60 * S), fill=(200, 220, 210))
    d.text((780 * S, 620 * S), '1 H', font=font(LUCK, 70 * S), fill=(250, 220, 90))
    Rr(0, 1450, W, H, (170, 130, 90))
    for xx in range(0, W, 140): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(150, 112, 75), width=4 * S)

for k, f in {'mall': bg_mall, 'boulangerie': bg_boulangerie, 'devanture': bg_devanture, 'exam': bg_exam}.items(): J.BG[k] = f

# ---------- objets ----------
REDH = lambda: flacon('RED HIBISCUS', (215, 40, 70), WHITE, (140, 20, 40))
IMAG = lambda: flacon('IMAGINATION', (120, 225, 225), WHITE, (20, 100, 110), 'DÉCANTE')
ERBA = lambda: flacon('ERBA PURA', (110, 190, 100), WHITE, (30, 100, 30))
MSUC = lambda: flacon('MUSC SUCRÉ', (250, 200, 215), WHITE, (160, 60, 100))
PMUS = lambda: flacon('PARISIAN MUSC', (235, 235, 245), (40, 40, 60), WHITE)
FLA = {1: REDH, 2: IMAG, 3: ERBA}
NAME = {1: 'RED HIBISCUS', 2: 'IMAGINATION', 3: 'ERBA PURA'}

def steps(img, lt, speed=1.0):
    dr = ImageDraw.Draw(img)
    for i in range(14):
        ph = ((i / 14) + lt * 0.35 * speed) % 1
        x = -40 + ph * 1160; y = 1640 - ph * 740
        dr.line([x, y + 20, x + 40, y + 140], fill=(90, 95, 110), width=6)

def esc_pos(p):  # p 0..1 position sur l'escalator -> pieds
    return 220 + p * 640, 1560 - p * 410

def counter(img):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 1120 * S, 380 * S], 20 * S, fill=(150, 95, 55), outline=BLACK, width=7 * S)
        d.rounded_rectangle([30 * S, 20 * S, 1090 * S, 190 * S], 14 * S, fill=(210, 235, 245), outline=BLACK, width=5 * S)
        for j in range(7):
            x = 70 + j * 145
            d.chord([x * S, 60 * S, (x + 110) * S, (x * 0 + 170) * S], 180, 360, fill=(230, 160, 60), outline=BLACK, width=4 * S)
        d.text((380 * S, 230 * S), 'PAIN CHAUD', font=font(LUCK, 64 * S), fill=(255, 230, 190), stroke_width=4 * S, stroke_fill=BLACK)
    paste(img, R.sprite('counter', 1120, 380, fn), 540, 1420)

def croissant(sz=1.0):
    def fn(d, S, im):
        d.chord([0, 0, 200 * S, 160 * S], 180, 360, fill=(230, 160, 60), outline=BLACK, width=6 * S)
        for k in range(3): d.line([(50 + k * 50) * S, 20 * S, (40 + k * 50) * S, 78 * S], fill=(190, 115, 40), width=5 * S)
    return R.sprite('croissant', 200, 90, fn)

def desk(img, x, y, sc=1.0):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 420 * S, 70 * S], 10 * S, fill=(190, 140, 90), outline=BLACK, width=6 * S)
        for lx in (30, 360): d.rectangle([lx * S, 60 * S, (lx + 30) * S, 220 * S], fill=(120, 120, 130), outline=BLACK, width=4 * S)
        d.rounded_rectangle([120 * S, -30 * S, 300 * S, 10 * S], 4 * S, fill=WHITE, outline=BLACK, width=3 * S)
    paste(img, R.sprite('desk', 420, 230, fn), x, y, sc)

def copie(lt, stamp_on):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 620 * S, 820 * S], 10 * S, fill=WHITE, outline=BLACK, width=8 * S)
        for yy in range(170, 800, 50): d.line([30 * S, yy * S, 590 * S, yy * S], fill=(170, 200, 235), width=3 * S)
        d.line([90 * S, 0, 90 * S, 820 * S], fill=(240, 120, 120), width=4 * S)
        d.text((110 * S, 40 * S), 'NOM : TOI', font=font(ANTON, 54 * S), fill=(40, 40, 90))
    im = R.sprite('copie', 620, 820, fn)
    return im

# ================= ESCALATOR (tendance « escalator outfit change ») =================
def hero_esc(img, lt, p, shirt, mood='proud', arms='down', s=0.85):
    x, y = esc_pos(p)
    pcs(img, character(shirt, mood, arms), x, y - 140, s, rot=-4, sq=sq(lt, 2, 0.02))

def sc_e_hook(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('mall')); steps(img, lt)
    p = 0.05 + lt * 0.03
    hero_esc(img, lt, p, (245, 245, 245), 'proud', 'spray')
    x, y = esc_pos(p)
    paste(img, REDH(), x + 150, y - 420, 0.35, rot=-15)
    mist(img, lt, x + 120, y - 470, -1, 14, (255, 190, 200))
    hook_txt(['3 PARFUMS', '1 ESCALATOR'], lt)

def sc_e_ride(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('mall')); steps(img, lt)
    r2, r3 = C('r2', 0.9), C('r3', 1.9)
    n = 3 if lt > r3 else 2 if lt > r2 else 1
    t0 = {1: C('r1', 0.0), 2: r2, 3: r3}[n]
    p = 0.12 + clamp(lt / max(0.1, d)) * 0.62
    x, y = esc_pos(p)
    k = clamp((lt - t0) / 0.25)
    if k < 1:  # flash de changement de tenue
        ImageDraw.Draw(img).ellipse([x - 260 * (1 - k) - 60, y - 560, x + 260 * (1 - k) + 60, y + 40], fill=(255, 255, 255, int(220 * (1 - k))))
    hero_esc(img, lt, p, SHIRT[n], 'proud' if n != 2 else 'happy', 'hip' if n == 2 else 'up', 0.85 * (1 + 0.15 * (1 - k)))
    mist(img, lt, x + 40, y - 450, 1, 12, SHIRT[n])
    paste(img, FLA[n](), 830 if n != 3 else 240, 1300 if n != 3 else 820, 0.6 * pop(lt, t0, 0.3), rot=8 * math.sin(lt * 3))
    dp(img, panel([NAME[n]], SHIRT[n], 74), 540, 420, pop(lt, t0, 0.3), rot=-3 if n % 2 else 3)
    for i in range(3):
        col = SHIRT[i + 1] if i + 1 <= n else (210, 210, 210)
        dp(img, text_sprite('%d' % (i + 1), 70, col, 10), 400 + i * 140, 580, 1.15 if i + 1 == n else 0.8)

def sc_e_top(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('mall')); steps(img, lt, 0.5)
    pcs(img, character(CRUSH, mood_for('fille', lt, 'shock'), 'point', 'bow'), 860, 1000, 0.9, sq=sq(lt, 3, 0.04))
    x, y = esc_pos(0.8)
    hero_esc(img, lt, 0.8, SHIRT[3], 'gene', 'down')
    dp(img, bubble('Attends... redescends, remets le deuxième !', 58, 560, tail='right'), 520, 470, pop(lt, -0.1))
    dp(img, text_sprite('?!', 100, (255, 80, 60), 10), 250, 900, pop(lt, 0.3)) if lt > 0.3 else None

def sc_e_down(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('mall')); steps(img, lt, -2.5)
    p = 0.8 - clamp(lt / 0.9) * 0.75
    x, y = esc_pos(p)
    hero_esc(img, lt, p, SHIRT[2] if lt > 0.45 else SHIRT[3], 'happy', 'up', 0.85)
    dr = ImageDraw.Draw(img)
    for i in range(5): dr.line([x + 120 + i * 30, y - 400 + i * 60, x + 260 + i * 30, y - 480 + i * 60], fill=(255, 255, 255), width=8)
    paste(img, IMAG(), 840, 1250, 0.75 * pop(lt, 0.4, 0.3), rot=-6)
    dp(img, panel(['RETOUR AU N°2'], SHIRT[2], 74), 540, 420, pop(lt, 0.0), rot=-3)

# ================= BOULANGERIE =================
def shop(img, lt, hero='normal', bou='normal', lean=0.0, hero_arms='down', bou_arms='down'):
    img.alpha_composite(bg('boulangerie'))
    pcs(img, character(MOM, bou, bou_arms, 'bun'), 730 - lean * 120, 1180, 1.0, rot=lean * 14, sq=sq(lt, 2, 0.03, 0.4))
    counter(img)
    pcs(img, character(TURQ, hero, hero_arms), 250, 1560, 1.0, sq=sq(lt, 2, 0.02))

def sc_b_hook(img, lt, d):
    J.img_ref[0] = img
    shop(img, lt, 'proud', B2.mood_for('x', lt, 'normal', 1), hero_arms='spray')
    paste(img, MSUC(), 440, 1150, 0.38, rot=-12)
    mist(img, lt, 420, 1110, 1, 16, (255, 210, 225))
    hook_txt(['MUSC SUCRÉ', 'À LA BOULANGERIE'], lt)

def sc_b_sniff(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.4))
    shop(img, lt, 'gene', mood_for('mom', lt, 'love'), k, 'down', 'up')
    SE.sniff(img, lt, 560, 860)
    hearts(img, lt, 4, 650, 900, 160)
    for i in range(3):  # croissants qui tombent
        ph = (lt * 0.8 + i / 3) % 1
        paste(img, croissant(), 160 + i * 380, 700 + ph * 700, 0.6, rot=ph * 200 + i * 40, alpha=clamp(1.4 - ph))
    dp(img, bubble('Monsieur... vous sentez meilleur que mes croissants.', 56, 560, tail='right'), 560, 470, pop(lt, -0.1))

def sc_b_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('devanture'))
    pcs(img, character(TURQ, 'proud', 'hip'), 540, 1500, 1.05, sq=sq(lt, 2, 0.03))
    mist(img, lt, 540, 1050, 1, 10, (255, 210, 225)); mist(img, lt, 540, 1050, -1, 10, (255, 210, 225))
    # passants attirés
    for i, (c, ex) in enumerate([((200, 120, 230), None), (CRUSH, 'bow'), ((245, 245, 245), 'glasses')]):
        side = -1 if i % 2 == 0 else 1
        x = 540 + side * (300 + i * 40) + side * (1 - pop(lt, 0.2 + i * 0.25, 0.4)) * 500
        pcs(img, character(c, 'love', 'up', ex), x, 1560, 0.75, sq=sq(lt, 3, 0.04, i * 0.3))
    hearts(img, lt, 5, 540, 1000, 380)
    dp(img, panel(['EMBAUCHÉ'], YELLOW, 84), 540, 470, pop(lt, 0.0), rot=-3)
    if lt > C('vit', 0.9): dp(img, panel(['PUB VIVANTE'], (255, 210, 225), 64), 540, 620, pop(lt, C('vit', 0.9)), rot=3)

# ================= CONTRÔLE =================
def classe(img, lt, hero='normal', prof='normal', prof_arms='down', lean=0.0, front=False, hero_arms='down'):
    img.alpha_composite(bg('exam'))
    pcs(img, character(PROF, prof, prof_arms, 'glasses'), 820 - lean * 150, 1240, 1.0, rot=lean * 10, sq=sq(lt, 2, 0.03, 0.4))
    if front:
        pcs(img, character(TURQ, hero, hero_arms), 420, 1420, 1.0, sq=sq(lt, 2, 0.02)); desk(img, 420, 1430)
    else:
        for i, x in enumerate((180, 900)):
            pcs(img, character([(200, 120, 230), (250, 170, 40)][i], 'normal' if not lean else 'shock', 'down'), x, 1560, 0.8)
            desk(img, x, 1580, 0.9)
        pcs(img, character(TURQ, hero, hero_arms), 540, 1560, 0.85, sq=sq(lt, 2, 0.02)); desk(img, 540, 1580, 0.9)

def sc_p_hook(img, lt, d):
    J.img_ref[0] = img
    classe(img, lt, 'proud', B2.mood_for('x', lt, 'normal', 2), hero_arms='spray')
    paste(img, PMUS(), 700, 1300, 0.33, rot=-10)
    mist(img, lt, 690, 1260, -1, 14, (240, 240, 255))
    hook_txt(['PARISIAN MUSC', 'LE JOUR DU CONTRÔLE'], lt)

def sc_p_prof(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.4))
    classe(img, lt, 'gene', mood_for('mehdi', lt, 'love'), 'point', k * 1.4)
    SE.sniff(img, lt, 760, 820)
    hearts(img, lt, 3, 640, 860, 140)
    ImageDraw.Draw(img).text((560, 830), 'LE PROF', font=font(LUCK, 44), fill=WHITE, stroke_width=5, stroke_fill=BLACK)
    dp(img, bubble('Toi... tu t\'assois au premier rang.', 60, 540, tail='right'), 560, 500, pop(lt, -0.1))

def sc_p_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('exam'))
    classe(img, lt, 'happy', 'love', 'up', 0.3, True)
    paste(img, copie(lt, False), 690, 930, 0.62 * pop(lt, -0.05, 0.3), rot=-6)
    dp(img, panel(['COPIE BLANCHE'], WHITE, 70), 540, 400, pop(lt, 0.0), rot=-3)
    if lt > C('note', 0.8):
        dp(img, text_sprite('17/20', 170, (230, 30, 40), 14), 700, 940, pop(lt, C('note', 0.8), 0.3) * 1.0, rot=-12)
        hearts(img, lt, 4, 860, 1000, 150)

for n, f in list(globals().items()):
    if n[:5] in ('sc_e_', 'sc_b_', 'sc_p_'): R.SCENES[n[3:]] = f
R.TITLES.update({'e_hook': "L'ESCALATOR", 'e_ride': 'LA MONTÉE', 'e_top': 'EN HAUT', 'e_down': 'LA DESCENTE',
                 'b_hook': 'LA BOULANGERIE', 'b_sniff': 'LA BOULANGÈRE', 'b_end': 'LA VITRINE',
                 'p_hook': 'LE CONTRÔLE', 'p_prof': 'LE PROF', 'p_end': 'LA NOTE'})
R.KEY |= {'PARFUMS,', 'ESCALATOR.', 'RED', 'HIBISCUS...', 'IMAGINATION...', 'ERBA', 'PURA.', 'DEUXIÈME', 'MUSC', 'SUCRÉ', 'BOULANGERIE.',
          'CROISSANTS.', 'EMBAUCHÉ...', 'VITRINE.', 'PARISIAN', 'CONTRÔLE.', 'PREMIER', 'RANG.', 'BLANCHE.', 'DIX-SEPT', 'VINGT.'}
