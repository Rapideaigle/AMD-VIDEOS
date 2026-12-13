# Vidéos du 14 déc. 2026 (sans voix, crédits ElevenLabs épuisés jusqu'au 13 déc. 16 h 42) :
#  - biblio : la bibliothèque, silence total, un seul pschitt d'Erba Pura (innovante, nouveau décor bibliothèque)
#  - nostal : tendance « Nostalgic POV / avant vs maintenant » adaptée (sans la chanson) : ton 1er parfum était celui de ta mère, Musc Floral
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v16')
import jour11 as J11
from jour11 import *
import render as R
from PIL import ImageOps

LIBR = (120, 70, 140)       # bibliothécaire (gilet violet, lunettes)
STUD = [(90, 140, 230), (90, 185, 90), (250, 170, 40)]

ERBA = lambda: flacon('ERBA PURA', (120, 200, 110), WHITE, (30, 110, 40))
MFLOR = lambda: flacon('MUSC FLORAL', (210, 170, 240), WHITE, (110, 50, 150))
MAMAN = lambda: flacon('PARFUM MAMAN', (255, 190, 210), WHITE, (160, 40, 90))

# ---------- décor bibliothèque ----------
def bg_biblio(d, S, Rr):
    Rr(0, 0, W, H, (205, 190, 165))
    rng = random.Random(4)
    cols = [(180, 50, 50), (50, 90, 160), (60, 140, 80), (220, 170, 50), (120, 70, 140), (230, 120, 60), (40, 40, 60)]
    for bx in (0, 380, 760):
        Rr(bx + 10, 150, bx + 330, 1300, (120, 75, 45), 7, 6)
        for sy in range(190, 1280, 180):
            Rr(bx + 30, sy + 140, bx + 310, sy + 160, (95, 58, 35))
            x = bx + 34
            while x < bx + 300:
                w = 16 + rng.random() * 22; h = 95 + rng.random() * 40
                c = cols[rng.randrange(len(cols))]
                Rr(x, sy + 140 - h, x + w, sy + 140, c, 3, 3)
                x += w + 2
    # panneau SILENCE
    Rr(330, 170, 750, 270, (250, 245, 230), 7, 14)
    f = font(LUCK, 70 * S); tw = d.textlength('SILENCE', font=f)
    d.text((540 * S - tw / 2, 188 * S), 'SILENCE', font=f, fill=(200, 40, 50))
    Rr(0, 1300, W, H, (150, 105, 70))
    for yy in range(1300, H, 80): d.line([0, yy * S, W * S, yy * S], fill=(130, 90, 60), width=4 * S)
J.BG['biblio'] = bg_biblio

def table_long():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 1080 * S, 70 * S], 14 * S, fill=(170, 115, 70), outline=BLACK, width=7 * S)
        d.rectangle([20 * S, 70 * S, 1060 * S, 420 * S], fill=(140, 92, 55), outline=BLACK, width=7 * S)
        for x in (200, 540, 880):
            d.line([x * S, 70 * S, x * S, 420 * S], fill=(115, 75, 45), width=5 * S)
        # lampes de bibliothèque vertes
        for x in (300, 780):
            d.rectangle([(x - 6) * S, -60 * S, (x + 6) * S, 0], fill=(200, 170, 60))
    return R.sprite('tablelong', 1080, 420, fn)

def lamp(img, x):
    def fn(d, S, im):
        d.chord([0, 0, 160 * S, 90 * S], 180, 360, fill=(40, 130, 70), outline=BLACK, width=6 * S)
        d.rectangle([74 * S, 44 * S, 86 * S, 140 * S], fill=(200, 170, 60), outline=BLACK, width=3 * S)
        d.rounded_rectangle([40 * S, 130 * S, 120 * S, 150 * S], 6 * S, fill=(200, 170, 60), outline=BLACK, width=3 * S)
    paste(img, R.sprite('lampb', 160, 150, fn), x, 1450, 1.0)

def book_open(img, x, y, s=0.6):
    def fn(d, S, im):
        d.polygon([0, 20 * S, 150 * S, 0, 150 * S, 110 * S, 0, 130 * S], fill=WHITE, outline=BLACK)
        d.polygon([300 * S, 20 * S, 150 * S, 0, 150 * S, 110 * S, 300 * S, 130 * S], fill=(245, 245, 240), outline=BLACK)
        for i in range(4):
            d.line([20 * S, (35 + i * 20) * S, 130 * S, (22 + i * 20) * S], fill=(150, 150, 160), width=3 * S)
            d.line([170 * S, (22 + i * 20) * S, 280 * S, (35 + i * 20) * S], fill=(150, 150, 160), width=3 * S)
    paste(img, R.sprite('bookopen', 300, 130, fn), x, y, s)

def note(txt, col=(255, 245, 160)):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 360 * S, 170 * S], 6 * S, fill=col, outline=BLACK, width=6 * S)
        f = font(LUCK, 50 * S); tw = d.textlength(txt, font=f)
        d.text((180 * S - tw / 2, 55 * S), txt, font=f, fill=(40, 40, 60))
    return R.sprite(('note', txt), 360, 170, fn)

def bigpaper(txt):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 520 * S, 260 * S], 8 * S, fill=WHITE, outline=BLACK, width=7 * S)
        for y in range(60, 260, 50): d.line([20 * S, y * S, 500 * S, y * S], fill=(170, 200, 240), width=3 * S)
        f = font(LUCK, 90 * S); tw = d.textlength(txt, font=f)
        d.text((260 * S - tw / 2, 80 * S), txt, font=f, fill=(30, 110, 40))
    return R.sprite(('bigpaper', txt), 520, 260, fn)

def biblio(img): img.alpha_composite(bg('biblio'))
SEATS = [(170, 0), (420, 1), (910, 2)]     # (x, couleur étudiant) ; le héros est à 680
def students(img, lt, mood='normal', look=None, lean=0):
    for i, (x, c) in enumerate(SEATS):
        m = mood if mood != 'normal' else mood_for('x', lt, 'normal', i)
        rot = 0
        if look is not None: rot = (6 if x > look else -6) + (lean * (8 if x > look else -8))
        pcs(img, character(STUD[c], m, 'down', 'bow' if i == 1 else None), x + (lean * (30 if x < look else -30) if look else 0), 1400, 0.9, rot=rot)

def hero_seat(img, lt, mood='proud', arms='down', x=680):
    pcs(img, character(TURQ, mood, arms), x, 1400, 0.95, sq=sq(lt, 2, 0.015))

def front(img):
    paste(img, table_long(), 540, 1730, 1.0)
    for x in (300, 780): lamp(img, x)
    for x in (170, 420, 910): book_open(img, x, 1540, 0.55)

def chut(img, lt, t0, x, y, rot=0, size=84):
    if lt > t0: dp(img, text_sprite('CHUUUT !', size, WHITE, 12), x, y, pop(lt, t0), rot=rot)

def sc_b_hook(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    sp = lt > C('s', 1.0)
    students(img, lt)
    hero_seat(img, lt, 'proud', 'spray' if sp else 'down')
    if sp:
        paste(img, ERBA(), 830, 1100, 0.34, rot=-15)
        if lt < C('s', 1.0) + 1.0: mist(img, lt, 800, 1070, 1, 14, (200, 255, 200))
    front(img)
    hook_txt(['BIBLIOTHÈQUE,', 'SILENCE TOTAL'], lt)
    if sp: dp(img, text_sprite('PSCHITT', 130, (150, 255, 150), 14), 540, 760, pop(lt, C('s', 1.0)) * (1 + 0.04 * math.sin(lt * 30)), rot=-4)

def sc_b_chut(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    students(img, lt, 'shock', look=680)
    hero_seat(img, lt, 'gene')
    paste(img, ERBA(), 830, 1420, 0.3, rot=-8)
    front(img)
    dp(img, panel(['TOUT LE MONDE', 'SE RETOURNE'], WHITE, 58), 540, 430, pop(lt, 0.0), rot=-3)
    chut(img, lt, 0.7, 300, 680, -6); chut(img, lt, 1.2, 760, 800, 5); chut(img, lt, 1.7, 420, 930, -3, 96)

def librarian(img, lt, x, mood, arms, rot=0, s=1.0):
    pcs(img, character(LIBR, mood, arms, 'glasses'), x, 1640, s, rot=rot, sq=sq(lt, 2.5, 0.02))

def sc_b_lib(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    k = ease_out(clamp(lt / 0.8)); sn = lt > C('n', 1.3)
    students(img, lt, 'gene')
    hero_seat(img, lt, 'gene')
    front(img)
    librarian(img, lt, 1250 - 420 * k, mood_for('lib', lt, 'love' if sn else 'gene'), 'nose', rot=-6 if sn else 0, s=1.05)
    if sn: SE.sniff(img, lt, 760, 980); hearts(img, lt, 3, 800, 1000, 120)
    dp(img, panel(['LA BIBLIOTHÉCAIRE', 'ARRIVE'], WHITE, 58), 540, 430, pop(lt, 0.0), rot=3)
    if lt > 0.6: dp(img, bubble('Chut ! ...attends.', 60, 460, tail='right'), 560, 690, pop(lt, 0.6))

def sc_b_ask(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    students(img, lt, 'love', look=680, lean=1)
    hero_seat(img, lt, mood_for('hero', lt, 'proud'))
    front(img)
    librarian(img, lt, 830, mood_for('lib', lt, 'love'), 'hug', rot=-8, s=1.05)
    hearts(img, lt, 4, 600, 1000, 260)
    dp(img, text_sprite('ELLE CHUCHOTE :', 70, YELLOW, 12), 540, 430, pop(lt, 0.0))
    dp(img, bubble("c'est quoi, ce parfum ?", 50, 480, tail='right'), 560, 620, pop(lt, C('q', 0.3)))
    if lt > 1.7: dp(img, panel(['ET TOUTE LA TABLE', 'SE PENCHE'], WHITE, 52), 540, 850, pop(lt, 1.7), rot=-3)

NOTES = [("C'EST QUOI ?!", 170, 0.2, -12), ('DIS-NOUS', 420, 0.7, 8), ('STP STP STP', 910, 1.2, -6)]
def sc_b_notes(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    students(img, lt, 'happy', look=680)
    hero_seat(img, lt, 'shock')
    front(img)
    librarian(img, lt, 880, 'love', 'hug', rot=-6, s=1.05)
    for i, (t, x0, t0, r) in enumerate(NOTES):
        if lt > t0:
            k = ease_out(clamp((lt - t0) / 0.6))
            x = x0 + (680 - x0) * k; y = 1250 - math.sin(k * math.pi) * 300 - k * 120 - i * 70
            paste(img, note(t), x, y, 1.0, rot=r + (1 - k) * 200)
    dp(img, panel(['LES PETITS MOTS', 'ARRIVENT'], WHITE, 58), 540, 430, pop(lt, 0.0), rot=3)
    if lt > 1.9: dp(img, text_sprite('x 12', 110, YELLOW, 12), 540, 700, pop(lt, 1.9), rot=-4)

def sc_b_rep(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    students(img, lt, 'love', look=680, lean=1)
    hero_seat(img, lt, 'proud', 'up')
    paste(img, ERBA(), 840, 1120, 0.34, rot=-10)
    front(img)
    librarian(img, lt, 880, 'love', 'hug', rot=-6, s=1.05)
    hearts(img, lt, 5, 540, 1000, 380)
    dp(img, text_sprite('TU RÉPONDS PAR ÉCRIT', 66, YELLOW, 12), 540, 430, pop(lt, 0.0))
    dp(img, bigpaper('ERBA PURA'), 540, 700, pop(lt, C('p', 0.5)), rot=-3)

def sc_b_end(img, lt, d):
    J.img_ref[0] = img; biblio(img)
    yell = lt > 0.1
    students(img, lt, 'shock', look=1000)
    hero_seat(img, lt, 'gene')
    front(img)
    librarian(img, lt, 860, mood_for('lib', lt, 'talk'), 'up', rot=4 * math.sin(lt * 20), s=1.1)
    dp(img, text_sprite('ERBA PURA ?! OÙ ÇA ?!', 76, (255, 90, 110), 12), 540, 440, pop(lt, 0.05) * (1 + 0.03 * math.sin(lt * 35)), rot=-3)
    chut(img, lt, 0.9, 300, 610, -6, 90)
    if lt > 1.5: dp(img, panel(['LA SEULE QUI A CRIÉ :', 'LA BIBLIOTHÉCAIRE.'], YELLOW, 58), 540, 820, pop(lt, 1.5), rot=-3)

# ---------- NOSTALGIE (tendance « avant vs maintenant ») ----------
def sepia(img):
    g = img.convert('L')
    col = ImageOps.colorize(g, (45, 28, 12), (255, 236, 200)).convert('RGBA')
    img.paste(col)
    # grain + bord vieilli
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    rng = random.Random(int(img.getpixel((5, 5))[0]) + random.randint(0, 9))
    for i in range(60):
        x, y = rng.random() * W, rng.random() * H
        dr.ellipse([x, y, x + 3, y + 3], fill=(60, 40, 20, 90))
    img.alpha_composite(lay)

TEEN = 0.78
def year(img, lt, txt, col=(255, 236, 200)):
    dp(img, panel([txt], col, 70), 540, 760, pop(lt, 0.4), rot=-4)

def sc_n_hook(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('bathroom'))
    sp = int(lt * 4) % 2 == 0
    pcs(img, character(TURQ, 'proud', 'spray' if sp else 'down'), 470, 1500, TEEN, sq=sq(lt, 3, 0.03))
    paste(img, MAMAN(), 620, 1220 + 8 * math.sin(lt * 8), 0.32, rot=-15)
    mist(img, lt, 600, 1180, 1, 22, (255, 230, 240))
    sepia(img)
    hook_txt(['TON 1ER PARFUM :', 'CELUI DE TA MÈRE'], lt)
    year(img, lt, 'AVANT (13 ANS)')

def sc_n_crush(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('classroom'))
    k = ease_out(clamp(lt / 0.5))
    pcs(img, character(TURQ, 'proud' if lt < 1.0 else 'gene', 'hip'), 360, 1500, TEEN)
    pcs(img, character(CRUSH, mood_for('fille', lt, 'normal'), 'nose', 'bow'), 860 - 180 * k, 1500, TEEN, rot=-6 * k)
    SE.sniff(img, lt, 520, 900)
    sepia(img)
    dp(img, panel(['LA CRUSH DU COLLÈGE'], (255, 236, 200), 58), 540, 430, pop(lt, 0.0), rot=-3)
    if lt > C('c', 0.6): dp(img, bubble('Tu sens... comme ma tante.', 56, 520, tail='right'), 560, 680, pop(lt, C('c', 0.6)))

def sc_n_mom(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('salon'))
    pcs(img, character(MOM, mood_for('mom', lt, 'shock'), 'up', 'bun'), 380, 1480, 1.0, sq=sq(lt, 3, 0.03))
    paste(img, MAMAN(), 250, 1060 + 10 * math.sin(lt * 9), 0.32, rot=20 * math.sin(lt * 6))
    peek = 1 - abs(math.sin(lt * 2.5)) * 0.4
    pcs(img, character(TURQ, 'gene', 'down'), 880, 1500 + 120 * (1 - peek), TEEN)
    sepia(img)
    dp(img, bubble('QUI a vidé mon parfum ?!', 58, 520, tail='left'), 500, 450, pop(lt, C('m', 0.2)))
    if lt > 1.8: dp(img, panel(['FLACON : VIDE.', 'TOI : PUNI.'], (255, 236, 200), 58), 540, 720, pop(lt, 1.8), rot=3)

def sc_n_now(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('street'))
    sp = lt > C('s', 1.0)
    pcs(img, character(TURQ, 'proud', 'spray' if sp else 'down'), 460, 1450, 1.0, sq=sq(lt, 2, 0.02))
    paste(img, MFLOR(), 640, 1060, 0.4, rot=-15)
    if sp and lt < C('s', 1.0) + 1.0: mist(img, lt, 620, 1030, 1, 14, (235, 210, 255))
    for i in range(4):
        ph = (lt * 1.4 + i / 4) % 1
        paste(img, sparkle(60, (210, 170, 240)), 640 + math.cos(i * 1.7) * 170, 1000 - ph * 160, 0.6 + ph * 0.4, alpha=1 - ph)
    flash(img, lt, 0.0, 0.35)
    dp(img, text_sprite('MAINTENANT', 120, YELLOW, 14), 540, 420, pop(lt, 0.05))
    dp(img, panel(['TON PARFUM À TOI'], (225, 200, 250), 62), 540, 620, pop(lt, 0.5), rot=-3)
    if sp: dp(img, text_sprite('MUSC FLORAL', 84, WHITE, 12), 540, 790, pop(lt, C('s', 1.0)), rot=3)

def sc_n_meet(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('street'))
    turn = lt > 0.8
    k = ease_out(clamp((lt - 0.8) / 0.5)) if turn else 0
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'hip'), 380, 1450, 1.0)
    x = 1000 - lt * 260 if not turn else 790 - 120 * k
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love' if turn else 'normal'), 'nose' if turn else 'down', 'bow'), x, 1450, 1.0, rot=-8 * k)
    if turn: SE.sniff(img, lt, 560, 800); hearts(img, lt, 3, 600, 900, 140)
    dp(img, panel(['LA CRUSH DU COLLÈGE.', '13 ANS PLUS TARD.'], WHITE, 54), 540, 430, pop(lt, 0.0), rot=-3)
    if turn: dp(img, bubble("Attends... c'est quoi, ce parfum ?", 54, 540, tail='right'), 580, 700, pop(lt, C('q', 1.0)))

def sc_n_rep(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('street'))
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'spray'), 400, 1450, 1.0, sq=sq(lt, 2, 0.02))
    paste(img, MFLOR(), 300, 1150, 0.4 * pop(lt, 0.0, 0.3), rot=10 * math.sin(lt * 3))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'nose', 'bow'), 780, 1450, 1.0, rot=-6)
    hearts(img, lt, 5, 600, 1000, 220)
    if lt < C('r', 1.2): dp(img, bubble('Musc Floral.', 62, 400, tail='left'), 420, 470, pop(lt, 0.0))
    else: dp(img, bubble('Rien à voir avec ma tante.', 56, 520, tail='right'), 580, 470, pop(lt, C('r', 1.2)))
    dp(img, panel(['MUSC FLORAL'], (225, 200, 250), 66), 540, 720, pop(lt, 0.6), rot=-3)

def sc_n_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(R.background('street'))
    k = clamp(lt / 2.6)
    pcs(img, character(TURQ, 'shock', 'up'), 420, 1450, 1.0, sq=sq(lt, 3, 0.03))
    pcs(img, character(CRUSH, 'shock', 'down', 'bow'), 820, 1450, 0.95)
    mx = -150 + k * 700 if k < 0.5 else 200 + (k - 0.5) * 2 * 1100
    pcs(img, character(MOM, 'proud', 'up', 'bun'), mx, 1470, 0.98, rot=-10)
    by = 900 if k > 0.45 else 1130
    bx = mx + 60 if k > 0.45 else 560
    paste(img, MFLOR(), bx, by, 0.36, rot=-20 if k > 0.45 else -10)
    if k > 0.45: dp(img, text_sprite('ZOUP', 110, YELLOW, 12), 560, 980, pop(lt, 1.2), rot=6)
    dp(img, panel(['AVANT : TU VOLAIS LE SIEN.', 'MAINTENANT : ELLE VOLE LE TIEN.'], YELLOW, 50), 540, 470, pop(lt, 1.6), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_b_', 'sc_n_'): R.SCENES[n[3:]] = f
R.TITLES.update({'b_hook': 'LA BIBLI', 'b_chut': 'LE SILENCE', 'b_lib': 'LA BIBLIOTHÉCAIRE', 'b_ask': 'LA QUESTION', 'b_notes': 'LES MOTS',
                 'b_rep': 'LA RÉPONSE', 'b_end': 'LA RÈGLE',
                 'n_hook': 'AVANT', 'n_crush': 'AVANT', 'n_mom': 'AVANT', 'n_now': 'MAINTENANT', 'n_meet': 'MAINTENANT', 'n_rep': 'MAINTENANT',
                 'n_end': 'LE CERCLE DE LA VIE'})
R.KEY |= {'ERBA', 'PURA.', 'PURA', 'BIBLIOTHÉCAIRE.', 'SILENCE', 'MÈRE.', 'MUSC', 'FLORAL.', 'FLORAL', 'TANTE.', 'CRUSH', 'VOLE', 'TIEN.', 'PSCHITT'}
