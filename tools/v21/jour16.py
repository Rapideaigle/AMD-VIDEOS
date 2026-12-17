# Vidéos du 18 déc. 2026 (AVEC VOIX : crédits ElevenLabs rechargés le 17 déc.) :
#  - tele : POV la télécabine tombe en panne, coincé avec un inconnu, un pschitt de Vanilla Powder (innovante, décor montagne + intérieur de télécabine)
#  - yeux : tendance « Eye trend acting challenge » (faire passer des messages qu'avec les yeux) en plein cours, Red Hibiscus
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v20')
import jour15 as J15
from jour15 import *
import render as R

MONI = (230, 80, 80)        # l'inconnu de la télécabine (veste de ski rouge + bonnet)
CRUSHC = (255, 120, 170)    # la crush (cheveux longs + nœud)
CABIN = (215, 45, 55)

# ---------- bonnet posé sur la tête d'un perso pcs() ----------
def bonnet(col=(40, 90, 200)):
    def fn(d, S, im):
        d.chord([0, 20 * S, 220 * S, 200 * S], 180, 360, fill=col, outline=BLACK, width=6 * S)
        d.rounded_rectangle([-5 * S, 95 * S, 225 * S, 140 * S], 18 * S, fill=WHITE, outline=BLACK, width=6 * S)
        d.ellipse([85 * S, 0, 135 * S, 50 * S], fill=WHITE, outline=BLACK, width=5 * S)
    return R.sprite(('bonnet', col), 220, 145, fn)

def put_hat(img, x, y, s, col=(40, 90, 200), rot=0):
    s2 = s * 1.28
    top = y - 70 - 470 * s2 / 2
    paste(img, bonnet(col), x + rot * 2, top + 70 * s2, s2 * 0.95, rot=rot)

# ---------- décors ----------
def mountains(d, S, y0=1000, col=(235, 240, 250)):
    for i, (x, h, w) in enumerate([(120, 520, 420), (480, 700, 520), (860, 560, 460), (1100, 420, 380)]):
        d.polygon([(x - w) * S, y0 * S, x * S, (y0 - h) * S, (x + w) * S, y0 * S], fill=(120, 140, 175) if i % 2 else (140, 160, 195), outline=BLACK)
        d.polygon([(x - w * 0.32) * S, (y0 - h * 0.68) * S, x * S, (y0 - h) * S, (x + w * 0.32) * S, (y0 - h * 0.68) * S,
                   (x + w * 0.12) * S, (y0 - h * 0.6) * S, (x - w * 0.08) * S, (y0 - h * 0.7) * S], fill=col)

def bg_montagne(d, S, Rr):
    for y in range(0, H, 20):
        k = y / H
        Rr(0, y, W, y + 20, (int(110 + 90 * k), int(170 + 60 * k), int(240 - 10 * k)))
    d.ellipse([820 * S, 230 * S, 960 * S, 370 * S], fill=(255, 240, 170))
    mountains(d, S, 1150)
    # piste enneigée + sapins
    d.polygon([0, 1150 * S, W * S, 1050 * S, W * S, H * S, 0, H * S], fill=(245, 248, 255), outline=BLACK)
    rng = random.Random(3)
    for i in range(12):
        x = rng.random() * W; y = 1150 + rng.random() * 650; s = 0.6 + (y - 1150) / 650
        d.polygon([x * S, (y - 110 * s) * S, (x - 45 * s) * S, y * S, (x + 45 * s) * S, y * S], fill=(40, 120, 70), outline=BLACK)
J.BG['montagne'] = bg_montagne

def bg_cabine(d, S, Rr):
    Rr(0, 0, W, H, (190, 40, 50))
    # grande vitre avec la montagne derrière
    Rr(60, 260, 1020, 1060, (150, 200, 245), 8, 30)
    d.rounded_rectangle([60 * S, 260 * S, 1020 * S, 1060 * S], 30 * S, fill=(150, 200, 245))
    mountains(d, S, 1060)
    d.rounded_rectangle([60 * S, 260 * S, 1020 * S, 1060 * S], 30 * S, outline=BLACK, width=10 * S)
    d.line([540 * S, 260 * S, 540 * S, 1060 * S], fill=(60, 60, 70), width=14 * S)
    d.line([540 * S, 260 * S, 540 * S, 1060 * S], fill=BLACK, width=4 * S)
    # banquettes
    Rr(0, 1330, W, 1420, (60, 60, 75), 6, 20)
    Rr(0, 1420, W, H, (90, 90, 100))
    for xx in range(0, W, 120): d.line([xx * S, 1420 * S, xx * S, H * S], fill=(75, 75, 85), width=4 * S)
J.BG['cabine'] = bg_cabine

def cabin_spr(lights=False):
    key = ('cabin', lights)
    if key in R._sc: return R._sc[key]
    S = 2; im = Image.new('RGBA', (360 * S, 520 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([170 * S, 0, 190 * S, 170 * S], fill=(70, 70, 80), outline=BLACK, width=4 * S)
    d.rounded_rectangle([110 * S, 0, 250 * S, 40 * S], 10 * S, fill=(90, 90, 100), outline=BLACK, width=4 * S)
    d.rounded_rectangle([20 * S, 160 * S, 340 * S, 500 * S], 50 * S, fill=CABIN, outline=BLACK, width=7 * S)
    d.rounded_rectangle([45 * S, 200 * S, 315 * S, 360 * S], 26 * S, fill=(160, 210, 250), outline=BLACK, width=5 * S)
    d.line([180 * S, 200 * S, 180 * S, 360 * S], fill=BLACK, width=5 * S)
    # deux petites têtes dans la vitre
    for cx, col in ((120, (196, 140, 100)), (245, (170, 115, 80))):
        d.ellipse([(cx - 32) * S, 250 * S, (cx + 32) * S, 314 * S], fill=col, outline=BLACK, width=4 * S)
    d.chord([213 * S, 236 * S, 277 * S, 290 * S], 180, 360, fill=(40, 90, 200), outline=BLACK, width=3 * S)
    d.rectangle([20 * S, 400 * S, 340 * S, 420 * S], fill=(255, 255, 255))
    im = im.resize((360, 520), Image.LANCZOS); R._sc[key] = im
    return im

def cable(img, y0=380, y1=560):
    dr = ImageDraw.Draw(img)
    dr.line([-20, y0, W + 20, y1], fill=(40, 40, 45), width=8)

def pylone(img, x, ytop, ybot):
    dr = ImageDraw.Draw(img)
    dr.polygon([(x - 18, ytop), (x + 18, ytop), (x + 60, ybot), (x - 60, ybot)], fill=(120, 125, 135), outline=BLACK)
    dr.rectangle([x - 110, ytop - 20, x + 110, ytop + 10], fill=(90, 95, 105), outline=BLACK, width=4)

def exterior(img, lt, swing=1.0, cx=540, k_cab=0.0):
    img.alpha_composite(bg('montagne'))
    pylone(img, 120, 330, 1250)
    cable(img)
    yc = 380 + (cx + 20) / (W + 40) * 180
    rot = math.sin(lt * 3.2) * 9 * swing
    spr = cabin_spr()
    # pivot à l'accroche : on décale le centre selon l'angle
    a = math.radians(rot)
    px, py = cx + math.sin(a) * 260 * 1.1, yc + math.cos(a) * 260 * 1.1
    paste(img, spr, px, py, 1.1, rot=rot)
    snow(img, lt, 40)

def red_button(img, x, y, pressed=False):
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([x - 90, y - 90, x + 90, y + 90], 20, fill=(240, 220, 60), outline=BLACK, width=6)
    r = 52 if not pressed else 46
    dr.ellipse([x - r, y - r + (8 if pressed else 0), x + r, y + r + (8 if pressed else 0)], fill=(220, 30, 40), outline=BLACK, width=6)
    f = font(LUCK, 34); tw = dr.textlength('STOP', font=f)
    dr.text((x - tw / 2, y + 96), 'STOP', font=f, fill=WHITE, stroke_width=5, stroke_fill=BLACK)

def fog(img, k):
    if k <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([60, 260, 1020, 1060], 30, fill=(255, 245, 230, int(200 * clamp(k))))
    img.alpha_composite(lay)

def cabine(img, lt, hero='normal', moni='normal', hero_arms='down', moni_arms='down', lean=0.0, k_fog=0.0, shake=0.0, swing=1.0):
    rot = math.sin(lt * 3.2) * 2.2 * swing
    tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    tmp.alpha_composite(bg('cabine'))
    fog(tmp, k_fog)
    sh = shake * math.sin(lt * 50)
    pcs(tmp, character(TURQ, hero, hero_arms), 300 + sh, 1380, 1.0, sq=sq(lt, 2, 0.02))
    mx = 790 - lean * 160
    pcs(tmp, character(MONI, moni, moni_arms), mx + sh, 1380, 1.0, rot=lean * 10, sq=sq(lt, 2, 0.02, 0.4))
    put_hat(tmp, mx + sh, 1380, 1.0, rot=lean * 10)
    if rot: tmp = tmp.rotate(rot, resample=Image.BICUBIC, center=(540, 200), fillcolor=(150, 30, 40, 255))
    img.alpha_composite(tmp)

# ================= LA TÉLÉCABINE (innovante, Vanilla Powder) =================
def sc_tc_hook(img, lt, d):
    J.img_ref[0] = img; exterior(img, lt, 1.0)
    hook_txt(['LA TÉLÉCABINE', 'TOMBE EN PANNE'], lt)
    if lt > 1.0: dp(img, panel(['ET T\'ES COINCÉ', 'AVEC UN INCONNU.'], WHITE, 56), 540, 1250, pop(lt, 1.0), rot=-3)
    if (lt % 0.6) < 0.35: dp(img, text_sprite('PANNE', 70, (255, 60, 60), 10), 820, 820)

def sc_tc_gene(img, lt, d):
    J.img_ref[0] = img
    cabine(img, lt, 'gene', mood_for('moni', lt, 'normal', 1))
    sweat(img, 380, 1000, lt)
    mins = min(12, 1 + int(lt * 5))
    dp(img, panel(['SILENCE GÊNANT'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=3)
    dp(img, text_sprite('%d MIN' % mins, 120, YELLOW, 14), 540, 620, 1.0, rot=-4)

def sc_tc_spray(img, lt, d):
    J.img_ref[0] = img; s0 = C('s', 0.7); sp = lt > s0
    cabine(img, lt, 'proud' if sp else 'gene', 'normal', 'spray' if sp else 'down', k_fog=clamp((lt - s0) / 1.6))
    if sp:
        paste(img, VPOW(), 400, 1010, 0.3, rot=-15)
        if lt < s0 + 1.5: mist(img, lt, 400, 960, 1, 16, (255, 240, 210))
    dp(img, panel(['DISCRÈTEMENT...'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=-3)
    if sp: dp(img, panel(['UN PSCHITT DE', 'VANILLA POWDER'], (255, 225, 160), 60), 540, 640, pop(lt, s0), rot=3)

def sc_tc_ask(img, lt, d):
    J.img_ref[0] = img; r0 = C('r', 1.5)
    k = ease_out(clamp(lt / 0.5))
    cabine(img, lt, mood_for('hero', lt, 'proud'), mood_for('moni', lt, 'love'), 'down', 'nose', lean=k, k_fog=1.0)
    SE.sniff(img, lt, 560, 860); hearts(img, lt, 3, 640, 900, 150)
    dp(img, bubble("C'est quoi, ce parfum ?", 56, 520, tail='right'), 600, 430, pop(lt, 0.1))
    if lt > r0: dp(img, panel(['VANILLA POWDER.'], (255, 225, 160), 74), 540, 700, pop(lt, r0), rot=-4)

def sc_tc_restart(img, lt, d):
    J.img_ref[0] = img; p0 = C('p', 0.9)
    pressed = lt > p0
    cabine(img, lt, 'shock' if pressed else 'happy', mood_for('moni', lt, 'love'), 'up' if not pressed else 'down', 'point' if pressed else 'down',
           k_fog=1.0, shake=6 if lt < p0 else 0, swing=0.4 if pressed else 2.0)
    red_button(img, 960, 930, pressed and (lt - p0) < 0.4)
    dp(img, panel(['ÇA REDÉMARRE !'], (140, 230, 140), 62), 540, 420, pop(lt, 0.0), rot=3)
    if pressed:
        dp(img, text_sprite('CLAC !', 110, (255, 60, 60), 14), 860, 700, pop(lt, p0), rot=-8)

def sc_tc_end(img, lt, d):
    J.img_ref[0] = img; exterior(img, lt, 0.5)
    # file d'attente en bas
    rng = random.Random(9)
    for i in range(46):
        x = 60 + (i % 23) * 42 + rng.random() * 10; y = 1420 + (i // 23) * 60
        col = [(230, 80, 80), (90, 140, 230), (250, 200, 40), (120, 70, 140), (90, 185, 90)][i % 5]
        dr = ImageDraw.Draw(img)
        dr.ellipse([x - 14, y - 60, x + 14, y - 32], fill=(220, 170, 130), outline=BLACK, width=3)
        dr.rounded_rectangle([x - 16, y - 34, x + 16, y + 10], 8, fill=col, outline=BLACK, width=3)
        if (i + int(lt * 6)) % 7 == 0: dr.text((x - 8, y - 110), '!', font=font(LUCK, 40), fill=(255, 60, 60), stroke_width=3, stroke_fill=BLACK)
    dp(img, panel(['EN BAS : 200 SKIEURS', 'BLOQUÉS.'], WHITE, 54), 540, 1150, pop(lt, 0.0), rot=-3)
    if lt > C('v', 1.4): dp(img, panel(['LUI : EN VACANCES.'], YELLOW, 62), 540, 1320, pop(lt, C('v', 1.4)), rot=3)

# ================= LE DÉFI DES YEUX (tendance « Eye trend acting challenge », Red Hibiscus) =================
try: HAIR
except NameError: HAIR = (35, 25, 20)

def classe2(img, lt, hero='normal', prof='normal', prof_arms='down', lean=0.0, hero_arms='down', girl=None, girl_arms='down', gy=0.0, gsh=0.0):
    img.alpha_composite(bg('cours'))
    pcs(img, character(PROF, prof, prof_arms, 'glasses'), 560 - lean * 120, 1200, 0.95, rot=lean * 10, sq=sq(lt, 2, 0.03, 0.4))
    pcs(img, character(TURQ, hero, hero_arms), 260, 1440, 1.0, sq=sq(lt, 2, 0.02)); desk(img, 260, 1450)
    if girl: pcs(img, character(CRUSHC, girl, girl_arms, 'bow'), 820 + gsh, 1440 - gy, 1.0, sq=sq(lt, 2, 0.02, 0.5))
    desk(img, 820, 1450)

def bg_cours(d, S, Rr):
    Rr(0, 0, W, H, (235, 225, 205))
    Rr(70, 170, 1010, 760, (40, 90, 70), 12, 12)
    Rr(70, 740, 1010, 770, (160, 110, 60), 6, 4)
    d.text((140 * S, 640 * S), 'x² + 3x = 12', font=font(ANTON, 54 * S), fill=(200, 220, 210))
    d.text((800 * S, 640 * S), '8 H', font=font(LUCK, 60 * S), fill=(250, 220, 90))
    Rr(0, 1450, W, H, (170, 130, 90))
    for xx in range(0, W, 140): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(150, 112, 75), width=4 * S)
J.BG['cours'] = bg_cours

SKINS = {'crush': (240, 196, 165), 'toi': (196, 140, 100), 'prof': (225, 175, 140)}

def big_eyes(img, lt, who='crush', mood='normal', look=0.0, brow=0.0, wink=False):
    # gros plan sur les yeux : bandeau de visage plein écran entre deux bandes noires (format « cinéma »)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, H], fill=(15, 12, 20))
    skin = SKINS[who]
    y0, y1 = 560, 1240
    dr.rectangle([0, y0, W, y1], fill=skin)
    # cheveux en haut du bandeau
    hair = {'crush': (70, 40, 25), 'toi': HAIR, 'prof': (110, 110, 120)}[who]
    dr.rectangle([0, y0, W, y0 + 70], fill=hair)
    for cx in (270, 810):
        # sourcils
        by = 760 - brow * 40 + (8 if mood == 'sus' else 0)
        tilt = (18 if mood == 'sus' else -6) * (1 if cx < 540 else -1)
        dr.line([cx - 130, by + tilt, cx + 130, by - tilt], fill=hair if who != 'prof' else (80, 80, 90), width=30)
        ey = 950
        if (wink and cx > 540) or mood == 'blink':
            dr.arc([cx - 150, ey - 60, cx + 150, ey + 60], 20, 160, fill=BLACK, width=16)
            continue
        h = 120 if mood != 'sus' else 55
        dr.ellipse([cx - 160, ey - h, cx + 160, ey + h], fill=WHITE, outline=BLACK, width=10)
        px = cx + look * 80
        if mood == 'love':
            sz = 120 + 12 * math.sin(lt * 10)
            paste(img, heart(int(sz)), px, ey)
        else:
            pr = 70 if mood != 'sus' else 45
            dr.ellipse([px - pr, ey - pr, px + pr, ey + pr], fill=(70, 45, 30) if who != 'toi' else (40, 30, 25))
            dr.ellipse([px - pr * 0.5, ey - pr * 0.5, px + pr * 0.5, ey + pr * 0.5], fill=BLACK)
            dr.ellipse([px - pr * 0.55 + 18, ey - pr * 0.55, px - pr * 0.55 + 46, ey - pr * 0.55 + 28], fill=WHITE)
        if who == 'crush':
            for j in range(5):
                a = math.radians(200 + j * 35)
                dr.line([cx + math.cos(a) * 160, ey + math.sin(a) * h, cx + math.cos(a) * 195, ey + math.sin(a) * (h + 40)], fill=BLACK, width=8)
        if who == 'prof':
            dr.ellipse([cx - 200, ey - 170, cx + 200, ey + 170], outline=BLACK, width=16)
    if who == 'prof': dr.line([470, 950, 610, 950], fill=BLACK, width=16)
    # nez (haut)
    nose = tuple(int(c * 0.82) for c in skin)
    dr.line([560, 1100, 585, 1190], fill=nose, width=10)
    dr.arc([500, 1160, 590, 1220], 0, 150, fill=nose, width=10)

def msg_badge(img, lt, n):
    dp(img, text_sprite('MESSAGE %d' % n, 80, YELLOW, 12), 540, 400, pop(lt, 0.0), rot=-4)

def sc_y_hook(img, lt, d):
    J.img_ref[0] = img
    classe2(img, lt, mood_for('x', lt, 'proud'), 'normal', girl=mood_for('girl', lt, 'love', 2))
    paste(img, REDH(), 400, 1330, 0.22, rot=-8)
    hook_txt(['LE DÉFI DES YEUX', 'EN PLEIN COURS'], lt)
    if lt > 1.1: dp(img, panel(['INTERDIT DE PARLER.', '3 MESSAGES. QUE LES YEUX.'], WHITE, 50), 540, 760, pop(lt, 1.1), rot=-3)

def sc_y_m1(img, lt, d):
    J.img_ref[0] = img
    big_eyes(img, lt, 'crush', 'love' if lt > 0.5 else 'normal', look=0.0, brow=0.6 * abs(math.sin(lt * 7)))
    msg_badge(img, lt, 1)
    if lt > 0.9: dp(img, panel(['« TU SENS TROP BON. »'], WHITE, 56), 540, 1360, pop(lt, 0.9), rot=3)

def sc_y_m2(img, lt, d):
    J.img_ref[0] = img
    look = -1.0 if (lt % 1.2) < 0.6 else 0.6
    big_eyes(img, lt, 'crush', 'sus', look=look)
    msg_badge(img, lt, 2)
    if lt > 0.9: dp(img, panel(['« C\'EST QUOI,', 'CE PARFUM ? »'], WHITE, 56), 540, 1380, pop(lt, 0.9), rot=-3)

def sc_y_m3(img, lt, d):
    J.img_ref[0] = img
    w = lt > 1.0 and (lt % 0.8) < 0.3
    big_eyes(img, lt, 'toi', 'normal', look=math.sin(lt * 5) * 0.9, brow=0.8 * abs(math.sin(lt * 6)), wink=w)
    dp(img, text_sprite('TOI :', 80, WHITE, 12), 540, 400, pop(lt, 0.0), rot=3)
    if lt > 0.8: dp(img, panel(['« RED... HIBISCUS. »'], (255, 140, 160), 60), 540, 1360, pop(lt, 0.8), rot=-3)
    if lt > 1.9: dp(img, text_sprite('?!', 120, YELLOW, 14), 900, 450, pop(lt, 1.9), rot=10)

def sc_y_cri(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.3))
    sh = 10 * math.sin(lt * 50) if lt < 0.8 else 0
    classe2(img, lt, 'shock', 'shock', 'up', girl=mood_for('girl', lt, 'shock'), girl_arms='up', gy=60 * k, gsh=sh)
    dp(img, bubble('QUOI ?! RED HIBISCUS ?!', 60, 520, tail='right'), 620, 520, pop(lt, 0.05), rot=-3)
    if lt > 1.3: dp(img, panel(['TOUTE LA CLASSE', 'SE RETOURNE.'], WHITE, 54), 540, 860, pop(lt, 1.3), rot=3)

def sc_y_prof(img, lt, d):
    J.img_ref[0] = img; e0 = C('e', 1.6)
    if lt < e0:
        k = ease_out(clamp((lt - 0.8) / 0.4))
        classe2(img, lt, 'gene', mood_for('mehdi', lt, 'shock' if lt < 0.8 else 'love'), 'point' if lt < 0.8 else 'nose', lean=-k * 1.6, girl='gene')
        if lt > 0.8: SE.sniff(img, lt, 820, 800)
        dp(img, bubble('Mademoiselle ! ... Attendez.', 54, 520, tail='right'), 560, 430, pop(lt, 0.05))
    else:
        big_eyes(img, lt, 'prof', 'love')
        dp(img, text_sprite('LE PROF, AVEC LES YEUX :', 62, WHITE, 12), 540, 400, pop(lt, e0), rot=-3)
        dp(img, panel(['« MOI AUSSI. »'], (255, 140, 160), 60), 540, 1360, pop(lt, e0 + 0.3), rot=3)

def sc_y_end(img, lt, d):
    J.img_ref[0] = img; f0 = C('f', 2.0)
    classe2(img, lt, 'happy', mood_for('mehdi', lt, 'love'), 'point', lean=0.8, girl='shock')
    paste(img, REDH(), 400, 1330, 0.22, rot=-8)
    hearts(img, lt, 3, 460, 900, 120)
    dp(img, bubble("Toi, tu restes. Et tu me dis où l'acheter.", 50, 540, tail='right'), 560, 430, pop(lt, 0.05))
    if lt > f0: dp(img, panel(['LE DÉFI : PERDU.', 'LE PROF : CLIENT.'], YELLOW, 58), 540, 720, pop(lt, f0), rot=-3)

for n, f in list(globals().items()):
    if n[:6] == 'sc_tc_' or n[:5] == 'sc_y_': R.SCENES[n[3:]] = f
R.TITLES.update({'tc_hook': 'LA TÉLÉCABINE', 'tc_gene': 'LA TÉLÉCABINE', 'tc_spray': 'LE PLAN', 'tc_ask': "L'INCONNU", 'tc_restart': 'LA RÉPARATION',
                 'tc_end': 'LA STATION',
                 'y_hook': 'LE DÉFI DES YEUX', 'y_m1': 'LE DÉFI DES YEUX', 'y_m2': 'LE DÉFI DES YEUX', 'y_m3': 'LE DÉFI DES YEUX',
                 'y_cri': 'LE DÉFI DES YEUX', 'y_prof': 'LE PROF', 'y_end': 'LA CHUTE'})
R.KEY |= {'VANILLA', 'POWDER', 'POWDER.', 'RED', 'HIBISCUS', 'HIBISCUS.', 'TÉLÉCABINE', 'YEUX', 'DÉFI', 'PANNE.', 'CLIENT.', 'VACANCES.'}
