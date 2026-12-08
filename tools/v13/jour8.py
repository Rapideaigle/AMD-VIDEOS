# Vidéos du 9 déc. 2026 (sans voix, crédits ElevenLabs épuisés) :
#  - aeroport : la sécu de l'aéroport et la décante Imagination 50 ml (innovante)
#  - confetti : tendance « Boom Clap confetti pop » version ratée, Rosa Vento
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v12')
import jour7 as J7
from jour7 import *
import render as R

AGENT = (60, 90, 170)
CONF = [(255, 80, 120), (255, 214, 10), (60, 200, 255), (120, 230, 120), (200, 120, 255), (255, 150, 50)]

# ---------- décors ----------
def bg_securite(d, S, Rr):
    Rr(0, 0, W, H, (215, 222, 232))
    Rr(0, 0, W, 140, (190, 200, 215))
    for x in range(0, W, 270): Rr(x + 20, 160, x + 250, 520, (175, 215, 240), 5, 10)   # baies vitrées
    d.line([0, 330 * S, W * S, 300 * S], fill=(150, 160, 180), width=6 * S)
    Rr(520, 880, 1060, 950, (40, 120, 200), 5, 14)
    d.text((555 * S, 886 * S), 'CONTRÔLE SÛRETÉ', font=font(LUCK, 52 * S), fill=WHITE, stroke_width=3 * S, stroke_fill=BLACK)
    Rr(0, 1450, W, H, (175, 180, 195))
    for xx in range(0, W, 135): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(160, 165, 182), width=4 * S)
    # portique (gauche)
    Rr(40, 700, 90, 1560, (190, 195, 205), 6, 10); Rr(330, 700, 380, 1560, (190, 195, 205), 6, 10)
    Rr(30, 680, 390, 760, (200, 205, 215), 6, 14)
    # machine rayons X (droite)
    Rr(470, 1000, 1080, 1260, (90, 100, 120), 7, 20)
    Rr(560, 1030, 760, 1250, (30, 30, 40), 5, 10)
    for k in range(6): Rr(570 + k * 32, 1030, 594 + k * 32, 1250, (60, 60, 75))
    Rr(420, 1250, 1080, 1300, (55, 55, 65), 6, 8)                                    # tapis

def bg_departs(d, S, Rr):
    Rr(0, 0, W, H, (25, 30, 45))
    Rr(0, 1450, W, H, (60, 65, 80))
    Rr(60, 300, 1020, 1180, (15, 15, 20), 8, 18)
    d.text((300 * S, 330 * S), 'DÉPARTS', font=font(LUCK, 84 * S), fill=(255, 214, 10))
    rows = [('06:40', 'NICE', 'PARTI'), ('06:55', 'MARSEILLE', 'PARTI'), ('07:10', 'MADRID', 'RETARD'), ('07:20', 'ALGER', 'À L\'HEURE'), ('07:35', 'TOULOUSE', 'À L\'HEURE')]
    for i, (h, v, st) in enumerate(rows):
        y = 470 + i * 135
        Rr(90, y, 990, y + 110, (35, 35, 45), 0, 10)
        d.text((115 * S, (y + 22) * S), h, font=font(ANTON, 58 * S), fill=(255, 220, 120))
        d.text((330 * S, (y + 22) * S), v, font=font(ANTON, 58 * S), fill=WHITE)
        d.text((720 * S, (y + 22) * S), st, font=font(ANTON, 54 * S), fill=(255, 80, 80) if st == 'PARTI' else (120, 230, 120))

def bg_anniv(d, S, Rr):
    Rr(0, 0, W, H, (255, 232, 214))
    for xx in range(0, W, 120): Rr(xx, 0, xx + 60, 1450, (255, 222, 200))
    # guirlande fanions
    d.line([0, 250 * S, 540 * S, 330 * S, W * S, 250 * S], fill=BLACK, width=5 * S)
    for i in range(10):
        x = 40 + i * 108; y = 250 + 80 * (1 - abs(x - 540) / 540)
        d.polygon([(x - 38) * S, (y - 4) * S, (x + 38) * S, (y - 4) * S, x * S, (y + 70) * S], fill=CONF[i % 6], outline=BLACK)
    # banderole
    Rr(170, 660, 910, 760, (255, 90, 140), 6, 20)
    d.text((225 * S, 672 * S), 'JOYEUX ANNIV', font=font(LUCK, 70 * S), fill=WHITE, stroke_width=4 * S, stroke_fill=BLACK)
    # porte (droite)
    Rr(760, 650, 1040, 1450, (180, 120, 80), 7, 10); d.ellipse([790 * S, 1030 * S, 820 * S, 1060 * S], fill=(250, 210, 80), outline=BLACK, width=4 * S)
    # ballons
    for i, (bx, by) in enumerate([(110, 930), (230, 880), (640, 920)]):
        d.line([bx * S, (by + 100) * S, (bx + 10) * S, (by + 330) * S], fill=BLACK, width=3 * S)
        d.ellipse([(bx - 70) * S, (by - 90) * S, (bx + 70) * S, (by + 100) * S], fill=CONF[(i * 2) % 6], outline=BLACK, width=6 * S)
        d.ellipse([(bx - 40) * S, (by - 60) * S, (bx - 15) * S, (by - 20) * S], fill=WHITE)
    Rr(0, 1450, W, H, (200, 150, 110))
    for xx in range(0, W, 150): d.line([xx * S, 1450 * S, xx * S, H * S], fill=(185, 136, 98), width=4 * S)

for k, f in {'securite': bg_securite, 'departs': bg_departs, 'anniv': bg_anniv}.items(): J.BG[k] = f

# ---------- objets ----------
IMAG = lambda: flacon('IMAGINATION', (120, 225, 225), WHITE, (20, 100, 110), 'DÉCANTE')
ROSA = lambda: flacon('ROSA VENTO', (245, 150, 170), WHITE, (150, 40, 70))

def bag():
    def fn(d, S, im):
        d.rounded_rectangle([60 * S, 0, 200 * S, 60 * S], 20 * S, outline=BLACK, width=10 * S)
        d.rounded_rectangle([0, 40 * S, 260 * S, 200 * S], 26 * S, fill=(70, 70, 90), outline=BLACK, width=7 * S)
        d.rectangle([110 * S, 40 * S, 150 * S, 200 * S], fill=(230, 80, 80))
    return R.sprite('bag', 260, 200, fn)

def xray_screen(lt):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 600 * S, 420 * S], 24 * S, fill=(40, 40, 50), outline=BLACK, width=8 * S)
        d.rounded_rectangle([24 * S, 24 * S, 576 * S, 396 * S], 14 * S, fill=(20, 60, 120))
        d.rounded_rectangle([90 * S, 90 * S, 510 * S, 340 * S], 30 * S, outline=(120, 200, 255), width=6 * S)  # sac
        for i in range(5): d.line([(130 + i * 40) * S, 300 * S, (160 + i * 40) * S, 130 * S], fill=(80, 150, 220), width=5 * S)
        d.rounded_rectangle([370 * S, 140 * S, 450 * S, 300 * S], 18 * S, fill=(255, 140, 60), outline=WHITE, width=5 * S)  # flacon
        d.rounded_rectangle([392 * S, 112 * S, 428 * S, 145 * S], 6 * S, fill=(255, 140, 60), outline=WHITE, width=4 * S)
    return R.sprite('xscreen', 600, 420, fn)

def popper(sz=1.0, fired=False):
    def fn(d, S, im):
        d.polygon([0, 60 * S, 190 * S, 0, 190 * S, 120 * S], fill=(255, 214, 10), outline=BLACK)
        for k in range(3): d.line([(50 + k * 45) * S, (45 - k * 14) * S, (50 + k * 45) * S, (75 + k * 14) * S], fill=(230, 60, 110), width=10 * S)
        d.ellipse([170 * S, 0, 210 * S, 120 * S], fill=(40, 40, 40) if fired else (230, 60, 110), outline=BLACK, width=5 * S)
    return R.sprite(('popper', fired), 215, 125, fn)

def giftbox(open_k=0.0):
    def fn(d, S, im):
        d.rounded_rectangle([20 * S, 130 * S, 300 * S, 340 * S], 10 * S, fill=(120, 80, 220), outline=BLACK, width=7 * S)
        d.rectangle([140 * S, 130 * S, 180 * S, 340 * S], fill=(255, 214, 10), outline=BLACK, width=4 * S)
        if open_k < 0.5:
            d.rounded_rectangle([0, 90 * S, 320 * S, 140 * S], 10 * S, fill=(140, 100, 240), outline=BLACK, width=7 * S)
            d.ellipse([110 * S, 40 * S, 160 * S, 95 * S], outline=BLACK, fill=(255, 214, 10), width=5 * S)
            d.ellipse([160 * S, 40 * S, 210 * S, 95 * S], outline=BLACK, fill=(255, 214, 10), width=5 * S)
    return R.sprite(('gift', open_k >= 0.5), 320, 340, fn)

def broom():
    def fn(d, S, im):
        d.line([20 * S, 0, 100 * S, 330 * S], fill=(150, 100, 50), width=14 * S)
        d.polygon([60 * S, 320 * S, 150 * S, 320 * S, 190 * S, 420 * S, 20 * S, 420 * S], fill=(230, 200, 90), outline=BLACK)
    return R.sprite('broom', 200, 420, fn)

def confetti(img, lt, cx, cy, t0, n=60, speed=900, dirx=0.0, diry=-1.0, spread=1.2, seed=1, life=2.5):
    if lt < t0: return
    dt = lt - t0
    if dt > life: return
    rng = random.Random(seed); dr = ImageDraw.Draw(img)
    base = math.atan2(diry, dirx)
    for i in range(n):
        a = base + (rng.random() - 0.5) * spread; v = speed * (0.4 + rng.random() * 0.8)
        drag = (1 - math.exp(-dt * 3)) / 3
        x = cx + math.cos(a) * v * drag + math.sin(dt * 5 + i) * 25 * dt
        y = cy + math.sin(a) * v * drag + 260 * dt * dt
        r = 9 + (i % 3) * 3; rot = dt * 8 + i
        dx, dy = math.cos(rot) * r, math.sin(rot) * r * 0.5
        dr.polygon([(x - dx, y - dy), (x + dy, y - dx), (x + dx, y + dy), (x - dy, y + dx)], fill=CONF[i % 6])

def stuck_confetti(img, cx, cy, w=170, h=420, n=40, seed=3):
    rng = random.Random(seed); dr = ImageDraw.Draw(img)
    for i in range(n):
        x = cx + (rng.random() - 0.5) * w * 2; y = cy + rng.random() * h
        dr.rectangle([x, y, x + 14, y + 8], fill=CONF[i % 6])

def flash_red(img, lt):
    if int(lt * 6) % 2 == 0:
        ov = Image.new('RGBA', (W, H), (255, 0, 0, 55)); img.alpha_composite(ov)

def story_rosa():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 440 * S, 780 * S], 50 * S, fill=(25, 25, 30), outline=BLACK, width=7 * S)
        d.rounded_rectangle([18 * S, 40 * S, 422 * S, 740 * S], 32 * S, fill=(255, 225, 232))
        for i in range(3): d.rounded_rectangle([(36 + i * 124) * S, 58 * S, (146 + i * 124) * S, 66 * S], 4 * S, fill=WHITE)
        d.ellipse([36 * S, 84 * S, 96 * S, 144 * S], fill=(255, 120, 170), outline=WHITE, width=4 * S)
        d.text((110 * S, 96 * S), 'sa_story', font=font(ANTON, 34 * S), fill=(60, 30, 40))
        d.text((60 * S, 600 * S), 'MON CADEAU', font=font(LUCK, 54 * S), fill=WHITE, stroke_width=5 * S, stroke_fill=BLACK)
        d.text((80 * S, 660 * S), 'PRÉFÉRÉ <3', font=font(LUCK, 54 * S), fill=(255, 90, 140), stroke_width=5 * S, stroke_fill=BLACK)
    return R.sprite('story_rosa', 440, 780, fn)

# ================= AÉROPORT =================
def secu(img, lt, hero='normal', agent='normal', agent_arms='down', lean=0.0, hero_arms='down', hx=230, ax=820):
    img.alpha_composite(bg('securite'))
    pcs(img, character(AGENT, agent, agent_arms, 'glasses'), ax - lean * 140, 1560, 0.95, rot=lean * 12, sq=sq(lt, 2, 0.03, 0.4))
    pcs(img, character(TURQ, hero, hero_arms), hx, 1560, 0.95, sq=sq(lt, 2, 0.02))

def sc_a_hook(img, lt, d):
    J.img_ref[0] = img
    secu(img, lt, 'proud', B2.mood_for('x', lt, 'normal', 1), hero_arms='spray')
    paste(img, IMAG(), 320, 1380, 0.36 * (1 + 0.06 * math.sin(lt * 6)), rot=-12)
    mist(img, lt, 300, 1330, 1, 16, (190, 245, 245))
    hook_txt(['LA SÉCU DE L\'AÉROPORT', 'VEUT TON PARFUM'], lt)

def sc_a_scan(img, lt, d):
    J.img_ref[0] = img
    secu(img, lt, 'gene', mood_for('agent', lt, 'shock'), 'point')
    k = clamp(lt / 0.9)
    paste(img, bag(), 1000 - k * 280, 1170, 0.9)
    if int(lt * 4) % 2 == 0: ImageDraw.Draw(img).ellipse([980, 960, 1030, 1010], fill=(255, 40, 40), outline=BLACK, width=4)
    dp(img, xray_screen(lt), 540, 900, 0.9 * pop(lt, 0.1))
    dp(img, bubble('Monsieur... c\'est quoi, ça ?', 60, 560, tail='right'), 600, 470, pop(lt, C('q', 0.5)))

def sc_a_reply(img, lt, d):
    J.img_ref[0] = img
    secu(img, lt, mood_for('hero', lt, 'proud'), 'shock', 'down', 0, 'up')
    paste(img, IMAG(), 420, 1230, 0.55 * pop(lt, 0.0, 0.3), rot=6 * math.sin(lt * 3))
    sparkle_k = (lt * 3) % 1
    paste(img, sparkle(70), 300 + sparkle_k * 40, 1050, 0.8 + sparkle_k * 0.5, alpha=1 - sparkle_k)
    dp(img, bubble('Décante 50 ml. Ça passe en cabine.', 58, 560), 470, 450, pop(lt, -0.05))
    dp(img, panel(['50 ML = OK EN CABINE'], (120, 225, 225), 60), 540, 760, pop(lt, C('ok', 1.2)), rot=-3)

def sc_a_sniff(img, lt, d):
    J.img_ref[0] = img
    k = ease_out(clamp(lt / 0.4))
    secu(img, lt, 'gene', mood_for('agent', lt, 'love'), 'nose', k * 1.2)
    paste(img, IMAG(), 640, 1180, 0.4, rot=20)
    mist(img, lt, 660, 1130, -1, 14, (190, 245, 245))
    SE.sniff(img, lt, 700, 830)
    hearts(img, lt, 4, 700, 900, 160)
    ImageDraw.Draw(img).text((600, 800), 'LA SÉCU', font=font(LUCK, 44), fill=WHITE, stroke_width=5, stroke_fill=BLACK)
    dp(img, bubble('Je dois... vérifier. Encore.', 60, 540, tail='right'), 580, 470, pop(lt, C('v', 0.4)))

def sc_a_queue(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('securite'))
    for i, (c, ex) in enumerate([((200, 120, 230), None), (POTE, None), ((245, 245, 245), 'glasses'), (CRUSH, 'bow')]):
        x = 140 + i * 160 + (1 - pop(lt, 0.1 + i * 0.15, 0.4)) * -400
        pcs(img, character(c, 'love' if lt > 0.6 + i * 0.15 else 'shock', 'nose', ex), x, 1560 - i * 8, 0.72, rot=-10, sq=sq(lt, 3, 0.04, i * 0.3))
    pcs(img, character(AGENT, 'love', 'nose', 'glasses'), 900, 1560, 0.9, rot=8)
    pcs(img, character(TURQ, 'gene', 'up'), 720, 1560, 0.85, sq=sq(lt, 4, 0.03))
    hearts(img, lt, 6, 540, 1000, 380)
    flash_red(img, lt)
    dp(img, text_sprite('BIP BIP BIP', 110, (255, 80, 60), 12), 540, 420, 1 + 0.06 * math.sin(lt * 20), rot=-4)
    dp(img, panel(['FILE BLOQUÉE'], YELLOW, 70), 540, 600, pop(lt, C('f', 0.8)), rot=3)

def sc_a_board(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('departs'))
    dr = ImageDraw.Draw(img)
    if int(lt * 4) % 2 == 0: dr.rounded_rectangle([90, 470, 990, 580], 10, outline=(255, 60, 60), width=10)
    pcs(img, character(TURQ, 'shock', 'up'), 540, 1640, 0.95, sq=sq(lt, 4, 0.04))
    dp(img, panel(['VOL RATÉ'], (255, 90, 90), 90), 540, 1215, pop(lt, C('r', 0.6)), rot=-4)

def sc_a_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('securite'))
    pcs(img, character(AGENT, 'love', 'up', 'glasses'), 540, 1560, 1.0, sq=sq(lt, 3, 0.04))
    for i in range(3):
        paste(img, IMAG(), 300 + i * 240, 1150, 0.42 * pop(lt, 0.25 + i * 0.2, 0.3), rot=(i - 1) * 12)
    hearts(img, lt, 5, 540, 1000, 300)
    dp(img, panel(['MAIS LA SÉCU', 'A COMMANDÉ', '3 DÉCANTES'], YELLOW, 72), 540, 560, pop(lt, 0.0), rot=-3)

# ================= CONFETTI (tendance « Boom Clap confetti pop ») =================
def room(img):
    img.alpha_composite(bg('anniv'))

def sc_c_hook(img, lt, d):
    J.img_ref[0] = img; room(img)
    pcs(img, character(TURQ, 'proud', 'spray'), 360, 1560, 1.0, sq=sq(lt, 2, 0.03))
    paste(img, popper(), 470, 1400, 0.8, rot=-25 + 4 * math.sin(lt * 5))
    paste(img, giftbox(), 640, 1650, 0.55)
    hook_txt(['TU PRÉPARES LA SURPRISE', 'POUR SON ANNIV'], lt)

def sc_c_count(img, lt, d):
    J.img_ref[0] = img; room(img)
    pcs(img, character(TURQ, 'gene', 'spray'), 360, 1560, 1.0, sq=sq(lt, 5, 0.03))
    sweat(img, 300, 1150, lt)
    paste(img, popper(), 470, 1400, 0.8, rot=-25)
    paste(img, giftbox(), 640, 1650, 0.55)
    n = 3 if lt < C('n2', 0.9) else 2 if lt < C('n1', 1.8) else 1
    t0 = {3: 0.0, 2: C('n2', 0.9), 1: C('n1', 1.8)}[n]
    dp(img, text_sprite(str(n), 360, YELLOW, 18), 540, 760, pop(lt, t0, 0.25) * (1.15 - 0.15 * clamp((lt - t0) / 0.8)))

def sc_c_fail(img, lt, d):
    J.img_ref[0] = img; room(img)
    shake = math.sin(lt * 60) * 14 * clamp(1 - lt / 0.5)
    pcs(img, character(CRUSH, mood_for('fille', lt, 'shock'), 'hip', 'bow'), 880, 1560, 0.95)
    pcs(img, character(TURQ, 'shock', 'up'), 360 + shake, 1560, 1.0)
    paste(img, popper(fired=True), 470, 1400, 0.8, rot=155)
    if lt > 0.15: stuck_confetti(img, 360, 1190, 120, 520, int(min(60, lt * 140)))
    confetti(img, lt, 430, 1350, 0.0, 70, 1100, -0.6, -1, 1.0, seed=2)
    dp(img, panel(['RATÉ'], (255, 90, 90), 110), 380, 760, pop(lt, C('r', 0.35)), rot=-8)
    dp(img, bubble('...T\'as fait quoi, là ?', 58, 460, tail='right'), 720, 470, pop(lt, C('q', 1.0)))

def sc_c_gift(img, lt, d):
    J.img_ref[0] = img; room(img)
    pcs(img, character(CRUSH, 'shock' if lt < 0.9 else 'happy', 'hug', 'bow'), 800, 1560, 0.95)
    pcs(img, character(TURQ, 'gene', 'hug'), 320, 1560, 1.0); stuck_confetti(img, 320, 1190, 120, 520, 60)
    ok = clamp((lt - 0.4) / 0.3)
    paste(img, giftbox(ok), 560, 1520, 0.7)
    rise = ease_out(clamp((lt - 0.55) / 0.5))
    if rise > 0:
        paste(img, ROSA(), 560, 1420 - rise * 330, 0.55 * rise, rot=4 * math.sin(lt * 3))
        for i in range(5):
            ph = (lt * 1.5 + i / 5) % 1
            paste(img, sparkle(60), 560 + math.cos(i * 1.3) * 200, 1080 - ph * 120, 0.6 + ph * 0.4, alpha=1 - ph)
    dp(img, panel(['PLAN B : ROSA VENTO'], (245, 150, 170), 66), 540, 560, pop(lt, C('p', 0.7)), rot=-3)

def sc_c_spray(img, lt, d):
    J.img_ref[0] = img; room(img)
    pt = C('pop', 1.5)
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'spray' if lt < pt else 'up', 'bow'), 600, 1560, 1.05, sq=sq(lt, 3, 0.04))
    if lt < pt:
        paste(img, ROSA(), 720, 1330, 0.32, rot=-20); mist(img, lt, 700, 1290, -1, 14, (255, 200, 215))
    else:
        paste(img, popper(fired=True), 760, 1150, 0.7, rot=-60)
        confetti(img, lt, 770, 1100, pt, 110, 1300, 0, -1, 2.2, seed=5)
        confetti(img, lt, 770, 1100, pt + 0.1, 60, 1000, -0.4, -1, 2.0, seed=8)
    hearts(img, lt, 5, 600, 1000, 280)
    pcs(img, character(TURQ, 'shock', 'down'), 170, 1600, 0.75); stuck_confetti(img, 170, 1290, 90, 400, 45)
    dp(img, bubble('Ça, ça mérite des confettis !', 58, 520, tail='left'), 560, 470, pop(lt, C('b', 0.7)))

def sc_c_story(img, lt, d):
    J.img_ref[0] = img; room(img)
    ImageDraw.Draw(img).rectangle([0, 0, W, H], fill=(0, 0, 0, 120))
    st = story_rosa()
    k = pop(lt, 0.0, 0.35)
    paste(img, st, 540, 1000, 1.25 * k, rot=-2)
    if k > 0.5: paste(img, ROSA(), 540, 920, 0.62 * k, rot=3 * math.sin(lt * 2))
    if lt > 0.3: confetti(img, lt, 540, 450, 0.3, 50, 600, 0, 1, 2.6, seed=11)
    dp(img, panel(['SA STORY CE SOIR'], WHITE, 64), 540, 330, pop(lt, 0.15), rot=3)

def sc_c_end(img, lt, d):
    J.img_ref[0] = img; room(img)
    dr = ImageDraw.Draw(img); rng = random.Random(4)
    for i in range(140):
        x, y = rng.random() * W, 1460 + rng.random() * 460
        dr.rectangle([x, y, x + 14, y + 8], fill=CONF[i % 6])
    sw = math.sin(lt * 7)
    pcs(img, character(TURQ, 'gene', 'hug'), 520, 1560, 1.0, rot=sw * 3); stuck_confetti(img, 520, 1190, 120, 520, 60)
    paste(img, broom(), 690 + sw * 30, 1560, 0.85, rot=-15 + sw * 12)
    dp(img, panel(['TOI : MÊME PAS', 'DANS LA PHOTO'], YELLOW, 76), 540, 600, pop(lt, 0.0), rot=-3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_a_', 'sc_c_'): R.SCENES[n[3:]] = f
R.TITLES.update({'a_hook': "L'AÉROPORT", 'a_scan': 'LE SCANNER', 'a_reply': 'LA RÉPONSE', 'a_sniff': 'LA VÉRIF', 'a_queue': "L'ALERTE",
                 'a_board': 'LES DÉPARTS', 'a_end': 'LA FIN',
                 'c_hook': "L'ANNIV", 'c_count': 'LE DÉCOMPTE', 'c_fail': 'LE CANON', 'c_gift': 'LE CADEAU', 'c_spray': 'ROSA VENTO',
                 'c_story': 'SA STORY', 'c_end': 'TOI'})
R.KEY |= {'SÉCU', 'AVION', 'PARTI.', 'IMAGINATION', 'DÉCANTE', 'DÉCANTES.', 'TROIS', 'FILE', 'SCANNER', 'CABINE',
          'CANON', 'ENVERS.', 'CADEAU.', 'CRAQUE.', 'STORY', 'PHOTO.', 'TROIS...', 'DEUX...', 'UN...', 'ROSA', 'VENTO', 'ANNIV'}
