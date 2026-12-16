# Vidéos du 17 déc. 2026 (sans voix, crédits ElevenLabs épuisés : 35 caractères restants le 16 déc.) :
#  - permis : POV 4e passage du permis, un pschitt de Topaz, l'inspecteur oublie de noter (innovante, décor voiture d'auto-école de jour)
#  - moon : tendance « My moon my man couple montage » (sans la chanson) : le montage photo de ta copine... avec ton Fragamour
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v19')
import jour14 as J14
from jour14 import *
import render as R

TOPAZ = lambda: flacon('TOPAZ', (240, 170, 50), WHITE, (150, 90, 10))
FRAG = lambda: flacon('FRAGAMOUR', (240, 120, 150), WHITE, (160, 30, 70))
INSP = (60, 70, 130)        # inspecteur (veste bleu marine, lunettes)
GF = (235, 90, 140)         # la copine

# ---------- décor voiture d'auto-école, de jour ----------
def bg_autoecole(d, S, Rr):
    for y in range(0, 1000, 20):
        k = y / 1000
        Rr(0, y, W, y + 20, (int(120 + 60 * k), int(190 + 40 * k), int(250 - 10 * k)))
    Rr(0, 1000, W, H, (60, 60, 70))
J.BG['autoecole'] = bg_autoecole

def street(img, lt, speed=1.0):
    dr = ImageDraw.Draw(img)
    # route qui file vers l'horizon
    dr.polygon([(470, 760), (610, 760), (1250, 1300), (-170, 1300)], fill=(85, 85, 95))
    for i in range(6):
        ph = (lt * 0.9 * speed + i / 6) % 1
        y0 = 760 + ph * ph * 540; hh = 10 + ph * 70; w = 4 + ph * 22
        dr.polygon([(540 - w, y0), (540 + w, y0), (540 + w * 1.3, y0 + hh), (540 - w * 1.3, y0 + hh)], fill=WHITE)
    dr.polygon([(0, 760), (470, 760), (-170, 1300), (0, 1300)], fill=(110, 190, 90))
    dr.polygon([(610, 760), (W, 760), (W, 1300), (1250, 1300)], fill=(110, 190, 90))
    # immeubles et arbres qui défilent sur les côtés
    for i in range(5):
        ph = (lt * 0.5 * speed + i / 5) % 1
        for sg in (-1, 1):
            x = 540 + sg * (90 + ph * ph * 900); hgt = 60 + ph * 420; w = 30 + ph * 220
            col = [(230, 200, 160), (200, 120, 100), (240, 230, 210), (170, 190, 220), (220, 170, 120)][(i + (sg > 0)) % 5]
            dr.rectangle([x - w / 2, 760 - hgt, x + w / 2, 762], fill=col, outline=BLACK, width=3)
            for wy in range(int(760 - hgt + 20), 740, max(20, int(40 * (0.3 + ph)))):
                dr.rectangle([x - w / 4, wy, x - w / 4 + w / 6, wy + w / 8], fill=(90, 140, 200))
                dr.rectangle([x + w / 8, wy, x + w / 8 + w / 6, wy + w / 8], fill=(90, 140, 200))

def car_frame(img):
    def fn(d, S, im):
        # toit et montants du pare-brise
        d.polygon([0, 0, W * S, 0, W * S, 300 * S, 0, 300 * S], fill=(45, 45, 55))
        d.polygon([0, 300 * S, 170 * S, 300 * S, 0, 1100 * S], fill=(45, 45, 55))
        d.polygon([W * S, 300 * S, 910 * S, 300 * S, W * S, 1100 * S], fill=(45, 45, 55))
        d.line([170 * S, 300 * S, 910 * S, 300 * S], fill=BLACK, width=8 * S)
        d.line([170 * S, 300 * S, 0, 1100 * S], fill=BLACK, width=8 * S)
        d.line([910 * S, 300 * S, W * S, 1100 * S], fill=BLACK, width=8 * S)
        # rétroviseur + désodorisant sapin
        d.rounded_rectangle([430 * S, 300 * S, 650 * S, 370 * S], 18 * S, fill=(70, 70, 80), outline=BLACK, width=5 * S)
        d.line([600 * S, 370 * S, 600 * S, 440 * S], fill=BLACK, width=3 * S)
        d.polygon([600 * S, 430 * S, 560 * S, 540 * S, 640 * S, 540 * S], fill=(60, 170, 80), outline=BLACK)
        # bandeau « AUTO-ÉCOLE » collé en haut du pare-brise
        d.rounded_rectangle([200 * S, 305 * S, 400 * S, 350 * S], 8 * S, fill=(30, 90, 200), outline=BLACK, width=3 * S)
        f = font(ANTON, 30 * S); t = 'AUTO-ÉCOLE'; tw = d.textlength(t, font=f); d.text((300 * S - tw / 2, 308 * S), t, font=f, fill=WHITE)
    paste(img, R.sprite('carframe', W, 1100, fn), 540, 550)

def dash_day(img, lt, sh=0):
    def fn(d, S, im):
        d.rounded_rectangle([-40 * S, 0, 1120 * S, 700 * S], 60 * S, fill=(70, 70, 82), outline=BLACK, width=8 * S)
        d.rounded_rectangle([60 * S, 60 * S, 1020 * S, 140 * S], 20 * S, fill=(90, 90, 104))
        # compteur
        d.ellipse([400 * S, 20 * S, 520 * S, 140 * S], fill=(30, 30, 40), outline=BLACK, width=5 * S)
        d.line([460 * S, 80 * S, 430 * S, 60 * S], fill=(255, 80, 60), width=5 * S)
    paste(img, R.sprite('dashday', 1080, 700, fn), 540 + sh, 1660)
    dr = ImageDraw.Draw(img)
    dr.ellipse([140 + sh, 1150, 500 + sh, 1510], outline=BLACK, width=40)
    dr.ellipse([150 + sh, 1160, 490 + sh, 1500], outline=(40, 40, 45), width=24)
    dr.line([320 + sh, 1330, 320 + sh, 1500], fill=(40, 40, 45), width=24)

def clipboard(heart_k=0.0, tick=0):
    key = ('clip', round(heart_k, 1), tick)
    if key in R._sc: return R._sc[key]
    S = 2; im = Image.new('RGBA', (220 * S, 290 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 20 * S, 220 * S, 290 * S], 16 * S, fill=(170, 120, 70), outline=BLACK, width=5 * S)
    d.rectangle([20 * S, 45 * S, 200 * S, 270 * S], fill=WHITE, outline=BLACK, width=3 * S)
    d.rounded_rectangle([70 * S, 0, 150 * S, 45 * S], 8 * S, fill=(150, 150, 160), outline=BLACK, width=4 * S)
    for i in range(5):
        y = 75 + i * 38
        d.rectangle([32 * S, y * S, 52 * S, (y + 20) * S], outline=BLACK, width=3 * S)
        d.line([62 * S, (y + 10) * S, 185 * S, (y + 10) * S], fill=(180, 180, 190), width=4 * S)
        if i < tick: d.line([34 * S, (y + 4) * S, 50 * S, (y + 18) * S], fill=(220, 30, 40), width=4 * S)
    im = im.resize((220, 290), Image.LANCZOS)
    if heart_k > 0: paste(im, heart(int(120 * heart_k) + 1), 110, 170)
    R._sc[key] = im
    return im

def voiture(img, lt, hero='gene', insp='normal', insp_arms='down', speed=1.0, sh=0.0, insp_rot=0):
    img.alpha_composite(bg('autoecole')); street(img, lt, speed)
    car_frame(img)
    pcs(img, character(TURQ, hero, 'down'), 320 + sh, 1180, 1.1, sq=sq(lt, 2, 0.02))
    pcs(img, character(INSP, insp, insp_arms, 'glasses'), 770 + sh, 1180, 1.1, rot=insp_rot, sq=sq(lt, 2, 0.02, 0.3))
    dash_day(img, lt, sh)

def side_car(col=(240, 240, 245), sign=False):
    key = ('sidecar', col, sign)
    if key in R._sc: return R._sc[key]
    S = 2; im = Image.new('RGBA', (520 * S, 260 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 90 * S, 520 * S, 210 * S], 40 * S, fill=col, outline=BLACK, width=6 * S)
    d.polygon([110 * S, 95 * S, 170 * S, 25 * S, 370 * S, 25 * S, 430 * S, 95 * S], fill=col, outline=BLACK)
    d.polygon([135 * S, 92 * S, 180 * S, 40 * S, 260 * S, 40 * S, 260 * S, 92 * S], fill=(150, 200, 240), outline=BLACK)
    d.polygon([280 * S, 92 * S, 280 * S, 40 * S, 360 * S, 40 * S, 405 * S, 92 * S], fill=(150, 200, 240), outline=BLACK)
    for cx in (110, 410):
        d.ellipse([(cx - 50) * S, 160 * S, (cx + 50) * S, 260 * S], fill=(30, 30, 30), outline=BLACK, width=5 * S)
        d.ellipse([(cx - 22) * S, 188 * S, (cx + 22) * S, 232 * S], fill=(170, 170, 180))
    if sign:
        d.rounded_rectangle([190 * S, 0, 350 * S, 30 * S], 6 * S, fill=(30, 90, 200), outline=BLACK, width=4 * S)
        f = font(ANTON, 22 * S); t = 'AUTO-ÉCOLE'; tw = d.textlength(t, font=f); d.text((270 * S - tw / 2, 0), t, font=f, fill=WHITE)
    im = im.resize((520, 260), Image.LANCZOS); R._sc[key] = im
    return im

def bg_rue_creneau(d, S, Rr):
    Rr(0, 0, W, H, (150, 210, 250))
    for i, (x, w, h, c) in enumerate([(0, 260, 700, (230, 200, 160)), (260, 300, 820, (200, 120, 100)), (560, 260, 640, (240, 230, 210)), (820, 260, 760, (170, 190, 220))]):
        Rr(x, 1100 - h, x + w, 1100, c, 5)
        for wy in range(1100 - h + 50, 1060, 110):
            for wx in (x + 40, x + w - 100): Rr(wx, wy, wx + 60, wy + 70, (90, 140, 200), 4)
    Rr(0, 1100, W, 1180, (200, 200, 205), 5)   # trottoir
    Rr(0, 1180, W, H, (85, 85, 95))
    for x in range(0, W, 200): Rr(x + 40, 1520, x + 140, 1540, WHITE)
J.BG['creneau'] = bg_rue_creneau

# ================= LE PERMIS (innovante) =================
def sc_p_hook(img, lt, d):
    J.img_ref[0] = img; voiture(img, lt, mood_for('x', lt, 'gene', 1), 'normal', speed=0.0)
    paste(img, clipboard(0, 0), 930, 1250, 0.7, rot=8)
    hook_txt(['TU PASSES LE PERMIS', 'POUR LA 4E FOIS'], lt)
    if lt > 1.0: dp(img, panel(["L'INSPECTEUR :", 'ZÉRO SOURIRE.'], WHITE, 54), 540, 760, pop(lt, 1.0), rot=-3)

def sc_p_spray(img, lt, d):
    J.img_ref[0] = img; sp = lt > C('s', 0.8)
    voiture(img, lt, 'proud', mood_for('insp', lt, 'normal'), speed=0.0)
    if sp:
        paste(img, TOPAZ(), 470, 1000, 0.32, rot=-15)
        if lt < C('s', 0.8) + 1.4: mist(img, lt, 470, 960, 1, 16, (255, 225, 150))
    paste(img, clipboard(0, 0), 930, 1250, 0.7, rot=8)
    dp(img, panel(['PLAN SECRET :'], WHITE, 60), 540, 420, pop(lt, 0.0), rot=3)
    if sp: dp(img, text_sprite('UN PSCHITT DE TOPAZ', 74, (255, 200, 90), 12), 540, 600, pop(lt, C('s', 0.8)), rot=-3)

def sc_p_cale(img, lt, d):
    J.img_ref[0] = img
    n = min(3, 1 + int(lt / 0.7))
    sh = 14 * math.sin(lt * 45) if (lt % 0.7) < 0.25 else 0
    sn = lt > 0.6
    voiture(img, lt, 'shock', 'love' if sn else 'normal', 'nose' if sn else 'down', speed=0.0, sh=sh, insp_rot=-7 if sn else 0)
    if sn: SE.sniff(img, lt, 700, 830); hearts(img, lt, 3, 780, 860, 110)
    paste(img, clipboard(0, 0), 930, 1250, 0.7, rot=8)
    dp(img, panel(['TU CALES.'], YELLOW, 66), 540, 420, pop(lt, 0.0), rot=-3)
    dp(img, text_sprite('x%d' % n, 130, WHITE, 14), 540, 600, pop(lt % 0.7, 0.0) if lt < 2.1 else 1.0, rot=6)
    if lt > 1.6: dp(img, panel(['IL NOTE RIEN.', 'IL RENIFLE.'], WHITE, 52), 540, 1150, pop(lt, 1.6), rot=3)

def sc_p_ask(img, lt, d):
    J.img_ref[0] = img
    voiture(img, lt, mood_for('hero', lt, 'proud'), mood_for('insp', lt, 'love'), 'hug', speed=0.6, insp_rot=-8)
    hearts(img, lt, 4, 780, 860, 120)
    paste(img, clipboard(min(1, lt / 1.5), 0), 930, 1250, 0.7, rot=8)
    dp(img, bubble("C'est quoi, ce parfum ?", 56, 520, tail='right'), 600, 430, pop(lt, C('q', 0.1)))
    if lt > C('r', 1.4): dp(img, panel(['TOPAZ.'], (255, 200, 90), 84), 360, 700, pop(lt, C('r', 1.4)), rot=-4)

def sc_p_creneau(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('creneau'))
    paste(img, side_car((230, 80, 80)), 150, 1270, 1.0)
    paste(img, side_car((90, 185, 90)), 1000, 1270, 1.0)
    k = ease_out(clamp(lt / 1.6))
    # la voiture de l'auto-école arrive... et finit à moitié sur le trottoir
    x = 1300 - 780 * k + 30 * math.sin(lt * 9) * (1 - k)
    paste(img, side_car(WHITE, True), x, 1240 - 90 * k, 1.0, rot=-14 * k)
    dp(img, panel(['LE CRÉNEAU.'], YELLOW, 66), 540, 420, pop(lt, 0.0), rot=3)
    if lt > 1.0: dp(img, text_sprite('45 MINUTES', 100, WHITE, 14), 540, 620, pop(lt, 1.0), rot=-3)
    if lt > 1.9: dp(img, panel(['SUR LE TROTTOIR.'], WHITE, 56), 540, 820, pop(lt, 1.9), rot=2)

def sc_p_verdict(img, lt, d):
    J.img_ref[0] = img
    voiture(img, lt, mood_for('hero', lt, 'proud'), 'gene', 'hug', speed=0.0)
    paste(img, clipboard(1.0, 0), 930, 1250, 0.7, rot=8)
    dp(img, panel(['LE VERDICT :'], WHITE, 64), 540, 420, pop(lt, 0.0), rot=-3)
    if lt > 0.9: dp(img, SE.stamp('AJOURNÉ'), 540, 660, pop(lt, 0.9) * 0.9, rot=-8)
    if lt > 1.9: dp(img, bubble('Mais...', 60, 400, tail='right'), 700, 900, pop(lt, 1.9))

def sc_p_end(img, lt, d):
    J.img_ref[0] = img
    voiture(img, lt, 'shock', mood_for('insp', lt, 'happy'), 'point', speed=0.0)
    paste(img, clipboard(1.0, 0), 930, 1250, 0.7, rot=8)
    dp(img, bubble('Revenez la semaine prochaine. Avec le parfum.', 50, 560, tail='right'), 560, 440, pop(lt, 0.1))
    if lt > 1.3: dp(img, panel(['LE PERMIS : RATÉ.', "L'INSPECTEUR : FIDÈLE."], YELLOW, 56), 540, 800, pop(lt, 1.3), rot=3)

# ================= MY MOON MY MAN (tendance) =================
def bg_montage(d, S, Rr):
    for y in range(0, H, 20):
        k = y / H
        Rr(0, y, W, y + 20, (int(255 - 40 * k), int(200 - 80 * k), int(220 - 40 * k)))
    # lune + étoiles
    d.ellipse([760 * S, 300 * S, 960 * S, 500 * S], fill=(255, 245, 200))
    d.ellipse([810 * S, 290 * S, 1000 * S, 470 * S], fill=(255, 210, 225))
    rng = random.Random(4)
    for i in range(40):
        x, y = rng.random() * W, rng.random() * H
        d.ellipse([(x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S], fill=WHITE)
    # guirlande de photos au mur (pinces en bois)
    d.arc([-200 * S, 150 * S, 1280 * S, 520 * S], 15, 165, fill=(120, 80, 50), width=5 * S)
J.BG['montage'] = bg_montage

def photo_bg(kind, d, w, h):
    if kind == 'cafe':
        d.rectangle([0, 0, w, h], fill=(240, 215, 180))
        d.rectangle([0, h * 0.7, w, h], fill=(170, 110, 70))
        for x in range(30, w, 140): d.rectangle([x, 40, x + 90, 160], fill=(180, 220, 250), outline=BLACK, width=4)
    elif kind == 'plage':
        d.rectangle([0, 0, w, h], fill=(140, 210, 250))
        d.ellipse([w - 170, 30, w - 60, 140], fill=(255, 220, 80))
        d.rectangle([0, h * 0.5, w, h * 0.68], fill=(40, 140, 210))
        d.rectangle([0, h * 0.68, w, h], fill=(245, 215, 150))
    elif kind == 'noel':
        d.rectangle([0, 0, w, h], fill=(120, 40, 50))
        d.polygon([(w - 140, 60), (w - 240, h * 0.8), (w - 40, h * 0.8)], fill=(40, 130, 70), outline=BLACK)
        for i in range(8): d.ellipse([w - 220 + (i * 37) % 160, 140 + i * 40, w - 200 + (i * 37) % 160, 160 + i * 40], fill=(255, 220, 80))
        d.rectangle([0, h * 0.8, w, h], fill=(170, 110, 70))
    elif kind == 'anniv':
        d.rectangle([0, 0, w, h], fill=(200, 230, 255))
        for i in range(6): d.ellipse([30 + i * 95, 30 + (i % 2) * 30, 100 + i * 95, 120 + (i % 2) * 30], fill=[(255, 90, 120), (255, 210, 60), (100, 200, 255)][i % 3], outline=BLACK, width=3)
        d.rectangle([0, h * 0.8, w, h], fill=(230, 200, 160))
    elif kind == 'resto':
        d.rectangle([0, 0, w, h], fill=(60, 40, 70))
        for i in range(5): d.ellipse([60 + i * 120, 50, 90 + i * 120, 80], fill=(255, 220, 120))
        d.rectangle([0, h * 0.78, w, h], fill=WHITE)

PW, PH = 600, 560
def polaroid(kind, cast, caption):
    # cast : liste de (sprite, x, y, échelle, rot) dans la photo (coordonnées photo)
    key = ('pola', kind, caption, tuple((id(c[0]), c[1], c[2], c[3], c[4]) for c in cast))
    if key in R._sc: return R._sc[key]
    ph = Image.new('RGBA', (PW, PH), (0, 0, 0, 255)); d = ImageDraw.Draw(ph)
    photo_bg(kind, d, PW, PH)
    for spr, x, y, s, rot in cast: paste(ph, spr, x, y, s, rot=rot)
    im = Image.new('RGBA', (PW + 60, PH + 190), (0, 0, 0, 0)); d2 = ImageDraw.Draw(im)
    d2.rectangle([14, 14, PW + 60, PH + 190], fill=(0, 0, 0, 90))
    d2.rectangle([0, 0, PW + 46, PH + 176], fill=WHITE, outline=BLACK, width=5)
    im.alpha_composite(ph, (23, 23)); d2.rectangle([23, 23, PW + 23, PH + 23], outline=BLACK, width=4)
    f = font(LUCK, 54); tw = d2.textlength(caption, font=f)
    d2.text(((PW + 46) / 2 - tw / 2, PH + 60), caption, font=f, fill=(60, 50, 60))
    R._sc[key] = im
    return im

def him(mood='normal', arms='down'): return character(TURQ, mood, arms)
def her(mood='love', arms='down'): return character(GF, mood, arms, 'bow')

def pola_in(img, lt, spr, rot=-4, t0=0.0, y=850):
    k = ease_out(clamp((lt - t0) / 0.45))
    paste(img, spr, 540 + (1 - k) * 900, y, 0.9, rot=rot + (1 - k) * 25)
    # pince en bois
    ImageDraw.Draw(img).rounded_rectangle([520 + (1 - k) * 900, y - 365, 560 + (1 - k) * 900, y - 305], 6, fill=(200, 150, 90), outline=BLACK, width=4)

def num(img, lt, n): dp(img, text_sprite('PHOTO %d' % n, 60, WHITE, 9), 260, 380, pop(lt, 0.1), rot=-5)

def sc_m_hook(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    pcs(img, her(mood_for('girl', lt, 'happy'), 'up'), 330, 1450, 1.0, sq=sq(lt, 2, 0.02))
    pcs(img, him('gene', 'hug'), 760, 1450, 1.0)
    paste(img, FRAG(), 1000, 1350, 0.28, rot=10)
    hook_txt(['TA COPINE FAIT LA TENDANCE', '« MY MOON, MY MAN »'], lt, col=(255, 230, 240))
    if lt > 1.1: dp(img, panel(['LE MONTAGE PHOTO', 'DE VOTRE COUPLE'], WHITE, 54), 540, 760, pop(lt, 1.1), rot=-3)

def sc_m_p1(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    cast = [(her('love', 'nose'), 230, 330, 0.62, -12), (him('proud', 'hip'), 400, 330, 0.62, 0)]
    pola_in(img, lt, polaroid('cafe', cast, 'NOTRE 1ER DATE'), -4)
    num(img, lt, 1)
    if lt > 1.0: dp(img, panel(['ELLE TE RENIFLE', 'LE COU.'], YELLOW, 54), 540, 1320, pop(lt, 1.0), rot=3)

def sc_m_p2(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    cast = [(him('happy', 'wave'), 470, 360, 0.5, 0), (her('love', 'hug'), 230, 330, 0.66, 0), (FRAG(), 290, 330, 0.24, -10)]
    pola_in(img, lt, polaroid('plage', cast, 'NOS VACANCES'), 5)
    num(img, lt, 2)
    if lt > 1.0: dp(img, panel(['ELLE CÂLINE...', 'TON FRAGAMOUR.'], YELLOW, 54), 540, 1320, pop(lt, 1.0), rot=-3)

def sc_m_p3(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    cast = [(her('love', 'hug'), 250, 330, 0.66, 0), (FRAG(), 310, 330, 0.26, -8), (him('gene', 'down'), 600, 360, 0.62, 0)]
    pola_in(img, lt, polaroid('noel', cast, 'NOËL'), -6)
    num(img, lt, 3)
    if lt > 1.0: dp(img, panel(['TOI : COUPÉ', 'À MOITIÉ.'], YELLOW, 54), 540, 1320, pop(lt, 1.0), rot=3)

def sc_m_p4(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    cast = [(her('love', 'hug'), 260, 340, 0.7, 0), (FRAG(), 330, 320, 0.28, -6), (heart(90), 430, 160, 1.0, 0), (heart(60), 480, 240, 1.0, 0)]
    pola_in(img, lt, polaroid('resto', cast, 'NOTRE ANNIV'), 4)
    num(img, lt, 4)
    if lt > 0.9: dp(img, panel(['TOI : ABSENT.'], YELLOW, 60), 540, 1320, pop(lt, 0.9), rot=-3)
    if lt > 1.7: dp(img, text_sprite('?!', 130, WHITE, 14), 860, 560, pop(lt, 1.7), rot=8)

def sc_m_ask(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    pcs(img, him(mood_for('hero', lt, 'shock'), 'up'), 330, 1450, 1.0, sq=sq(lt, 3, 0.03))
    pcs(img, her(mood_for('girl', lt, 'love'), 'hug'), 760, 1450, 1.0)
    paste(img, FRAG(), 830, 1300, 0.24, rot=-8)
    hearts(img, lt, 4, 760, 1000, 130)
    dp(img, bubble('Attends... je suis où, moi ?', 52, 500, tail='left'), 420, 430, pop(lt, 0.1))
    if lt > C('r', 1.4): dp(img, bubble('My moon... my Fragamour.', 52, 520, tail='right'), 640, 760, pop(lt, C('r', 1.4)))

def sc_m_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('montage'))
    cast = [(her('love', 'hug'), 300, 330, 0.72, 0), (FRAG(), 360, 320, 0.3, -6), (heart(110), 470, 150, 1.0, 0)]
    paste(img, polaroid('anniv', cast, 'MY MOON, MY MAN'), 540, 860, 0.85, rot=-3)
    pcs(img, him('gene', 'spray'), 880, 1460, 0.9)
    paste(img, mini_phone(), 950, 1180, 1.3, rot=-10)
    dp(img, panel(['LA PHOTO FINALE.'], WHITE, 54), 540, 360, pop(lt, 0.0), rot=3)
    if lt > 1.0: dp(img, panel(['ET LE PHOTOGRAPHE :', 'C\'EST TOI.'], YELLOW, 58), 450, 1290, pop(lt, 1.0), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_p_', 'sc_m_'): R.SCENES[n[3:]] = f
R.TITLES.update({'p_hook': 'LE PERMIS', 'p_spray': 'LE PERMIS', 'p_cale': 'LE DÉMARRAGE', 'p_ask': "L'INSPECTEUR", 'p_creneau': 'LE CRÉNEAU',
                 'p_verdict': 'LE VERDICT', 'p_end': 'LE VERDICT',
                 'm_hook': 'MY MOON MY MAN', 'm_p1': 'LE MONTAGE', 'm_p2': 'LE MONTAGE', 'm_p3': 'LE MONTAGE', 'm_p4': 'LE MONTAGE',
                 'm_ask': 'LA RÉVÉLATION', 'm_end': 'LE BILAN'})
R.KEY |= {'TOPAZ', 'TOPAZ.', 'PERMIS', 'INSPECTEUR', 'FRAGAMOUR', 'FRAGAMOUR.', 'MOON', 'MAN', 'MONTAGE', 'CALES.', 'CRÉNEAU.'}
