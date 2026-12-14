# Vidéos du 15 déc. 2026 (sans voix, crédits ElevenLabs épuisés : 35 caractères restants le 14 déc.) :
#  - ralenti : tendance « Avril Lavigne I'm With You slow motion » adaptée (sans la chanson) : ton entrée au ralenti à la soirée du boulot, Ultimate Seduction
#  - poste : la file d'attente au bureau de poste, ticket 159, un seul pschitt de Vanilla Exotica (innovante, nouveau décor bureau de poste)
import sys, math, random
sys.path.insert(0, '/home/claude/amd-videos/tools/v17')
import jour12 as J12
from jour12 import *
import render as R

BOSS = (60, 90, 170)        # chef (costume bleu, lunettes)
STAG = (90, 185, 90)        # stagiaire
GUICH = (245, 190, 40)      # guichetière (gilet moutarde, lunettes)
QUEUE = [(90, 140, 230), (230, 80, 80), (120, 70, 140), (90, 185, 90)]

USED = lambda: flacon('ULTIMATE SEDUCTION', (40, 30, 50), (230, 200, 120), (40, 30, 50))
VEXO = lambda: flacon('VANILLA EXOTICA', (245, 215, 150), WHITE, (140, 80, 20))

# ---------- décor soirée d'entreprise (open space décoré) ----------
def bg_soiree(d, S, Rr):
    Rr(0, 0, W, H, (60, 55, 95))
    for y in range(0, 1300, 26):
        k = y / 1300
        Rr(0, y, W, y + 26, (int(70 + 40 * k), int(60 + 30 * k), int(110 + 30 * k)))
    # fenêtres de bureau la nuit
    for x in (40, 380, 720):
        Rr(x, 440, x + 320, 900, (25, 35, 70), 7, 8)
        rng = random.Random(x)
        for i in range(14):
            bx, by = x + 20 + rng.random() * 270, 470 + rng.random() * 400
            Rr(bx, by, bx + 14, by + 20, (255, 220, 120))
        d.line([(x + 160) * S, 440 * S, (x + 160) * S, 900 * S], fill=BLACK, width=6 * S)
    # banderole
    Rr(170, 290, 910, 380, (200, 40, 60), 7, 10)
    f = font(LUCK, 50 * S); txt = "SOIRÉE DE FIN D'ANNÉE"; tw = d.textlength(txt, font=f)
    d.text((540 * S - tw / 2, 310 * S), txt, font=f, fill=(255, 230, 150))
    # guirlande
    for i in range(19):
        x = 20 + i * 57; y = 410 + 20 * math.sin(i * 0.9)
        d.ellipse([(x - 13) * S, (y - 13) * S, (x + 13) * S, (y + 13) * S], fill=[(255, 90, 90), (255, 220, 80), (100, 220, 255), (140, 255, 140)][i % 4], outline=BLACK, width=3 * S)
    # photocopieuse à droite, plante à gauche
    Rr(860, 980, 1060, 1300, (215, 215, 225), 6, 10)
    Rr(880, 950, 1040, 1000, (190, 190, 200), 5, 6)
    Rr(900, 1060, 1020, 1100, (80, 200, 120), 3, 4)
    Rr(20, 1150, 150, 1300, (170, 100, 60), 6, 8)
    for a in range(5):
        d.ellipse([(30 + a * 20) * S, (980 + (a % 2) * 50) * S, (110 + a * 20) * S, (1160 - (a % 2) * 30) * S], fill=(60, 160, 80), outline=BLACK, width=4 * S)
    Rr(0, 1300, W, H, (95, 90, 110))
    for xx in range(0, W, 120): d.line([xx * S, 1300 * S, (xx - 80) * S, H * S], fill=(85, 80, 100), width=4 * S)

# ---------- décor bureau de poste ----------
def bg_poste(d, S, Rr):
    Rr(0, 0, W, H, (235, 232, 220))
    Rr(0, 0, W, 140, (40, 70, 140))
    # écran « numéro appelé » (le chiffre est dessiné par-dessus, animé)
    Rr(300, 170, 780, 420, (20, 20, 25), 8, 14)
    Rr(320, 190, 760, 240, (40, 40, 50), 0, 6)
    f = font(ANTON, 40 * S); t = 'NUMÉRO APPELÉ'; tw = d.textlength(t, font=f)
    d.text((540 * S - tw / 2, 190 * S), t, font=f, fill=(200, 200, 210))
    # guichets
    for i, x in enumerate((20, 380, 740)):
        Rr(x, 470, x + 320, 1060, (215, 225, 235), 7, 6)
        Rr(x + 30, 520, x + 290, 860, (190, 220, 240), 5, 6)
        d.line([(x + 60) * S, 540 * S, (x + 120) * S, 840 * S], fill=(225, 240, 250), width=14 * S)
        Rr(x + 100, 480, x + 220, 515, (40, 70, 140), 4, 6)
        f2 = font(LUCK, 30 * S); g = f'GUICHET {i + 1}'; tw = d.textlength(g, font=f2)
        d.text(((x + 160) * S - tw / 2, 482 * S), g, font=f2, fill=WHITE)
        Rr(x - 10, 1000, x + 330, 1060, (150, 110, 70), 6, 6)
    # affiche COLIS
    Rr(830, 175, 1050, 420, (255, 220, 80), 6, 8)
    f3 = font(LUCK, 44 * S)
    for j, l in enumerate(['COLIS', '&', 'COURRIER']):
        tw = d.textlength(l, font=f3); d.text((940 * S - tw / 2, (200 + j * 64) * S), l, font=f3, fill=(40, 70, 140))
    # distributeur de tickets
    Rr(60, 200, 240, 420, (220, 60, 60), 6, 10)
    Rr(90, 240, 210, 300, (20, 20, 25), 4, 4)
    Rr(110, 340, 190, 360, WHITE, 3, 3)
    Rr(0, 1060, W, H, (180, 175, 165))
    for xx in range(0, W, 110): d.line([xx * S, 1060 * S, xx * S, H * S], fill=(165, 160, 150), width=4 * S)

J.BG['soiree'] = bg_soiree; J.BG['poste'] = bg_poste

# brume sur calque séparé (sinon les pixels transparents deviennent noirs)
_mist0 = mist
def mist(img, lt, x, y, dirx=-1, n=14, col=(255, 250, 235)):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _mist0(lay, lt, x, y, dirx, n, col); img.alpha_composite(lay)

# ---------- objets ----------
def buche():
    def fn(d, S, im):
        d.rounded_rectangle([0, 30 * S, 260 * S, 120 * S], 40 * S, fill=(110, 65, 35), outline=BLACK, width=6 * S)
        for x in (60, 120, 180): d.arc([(x - 30) * S, 40 * S, (x + 30) * S, 110 * S], 270, 90, fill=(80, 45, 25), width=4 * S)
        d.ellipse([200 * S, 30 * S, 290 * S, 120 * S], fill=(150, 95, 55), outline=BLACK, width=6 * S)
        d.ellipse([90 * S, 0, 130 * S, 40 * S], fill=(220, 40, 40), outline=BLACK, width=4 * S)
        d.polygon([(130 * S, 15 * S), (175 * S, 0), (160 * S, 30 * S)], fill=(60, 160, 70), outline=BLACK)
    return R.sprite('buche', 290, 120, fn)

def plateau():
    def fn(d, S, im):
        d.ellipse([0, 0, 340 * S, 60 * S], fill=(220, 220, 230), outline=BLACK, width=6 * S)
    return R.sprite('plateau', 340, 60, fn)

def glass(fill_k):
    def fn(d, S, im):
        d.polygon([(0, 0), (90 * S, 0), (60 * S, 120 * S), (30 * S, 120 * S)], fill=(230, 240, 250), outline=BLACK)
        y = 120 - 110 * fill_k
        d.polygon([(int((15 * (120 - y) / 120 + 15)) * S, y * S), (int(75 - 15 * (120 - y) / 120) * S, y * S), (60 * S, 120 * S), (30 * S, 120 * S)], fill=(250, 220, 120))
        d.rectangle([40 * S, 120 * S, 50 * S, 190 * S], fill=(230, 240, 250), outline=BLACK)
        d.rectangle([15 * S, 185 * S, 75 * S, 198 * S], fill=(230, 240, 250), outline=BLACK)
    return R.sprite(('glass', round(fill_k, 1)), 90, 200, fn)

def bottle_ch():
    def fn(d, S, im):
        d.rounded_rectangle([40 * S, 0, 80 * S, 90 * S], 8 * S, fill=(30, 90, 50), outline=BLACK, width=5 * S)
        d.rounded_rectangle([0, 80 * S, 120 * S, 330 * S], 30 * S, fill=(30, 90, 50), outline=BLACK, width=6 * S)
        d.rectangle([15 * S, 150 * S, 105 * S, 230 * S], fill=(240, 220, 150), outline=BLACK, width=4 * S)
    return R.sprite('champ', 120, 330, fn)

def puddle(img, x, y, k, col=(250, 220, 120)):
    if k <= 0: return
    dr = ImageDraw.Draw(img); w = 60 + 300 * k; h = 18 + 50 * k
    dr.ellipse([x - w, y - h, x + w, y + h], fill=col + (220,), outline=BLACK, width=4)

def paper():
    def fn(d, S, im):
        d.rectangle([0, 0, 110 * S, 150 * S], fill=WHITE, outline=BLACK, width=4 * S)
        for yy in range(25, 140, 22): d.line([12 * S, yy * S, 98 * S, yy * S], fill=(170, 170, 180), width=3 * S)
    return R.sprite('paper', 110, 150, fn)

def papers(img, lt, n, cx, cy, speed=0.25, seed=5, spread=1000):
    rng = random.Random(seed)
    for i in range(n):
        ph = (lt * speed + rng.random()) % 1
        x = cx + (rng.random() - 0.5) * spread + math.sin(lt * 1.3 + i) * 60
        y = cy - 500 + ph * 900
        paste(img, paper(), x, y, 0.7, rot=(lt * 40 + i * 37) % 360)

def slowmo(img, lt, txt='RALENTI x0.25'):
    # badge ralenti + barres cinéma fines
    dr = ImageDraw.Draw(img)
    dp(img, text_sprite(txt, 46, (255, 120, 120), 9), 250, 960, 1.0, 0, 1.0 if int(lt * 2) % 2 == 0 else 0.55)

def ghost(img, ch, x, y, s, dx=-60, n=3, rot=0):
    # traînée de mouvement (copies semi-transparentes)
    for i in range(n, 0, -1):
        c = ch.copy(); a = c.getchannel('A').point(lambda v: int(v * 0.18 * (n - i + 1) / n)); c.putalpha(a)
        pcs(img, c, x + dx * i, y, s)

def ticket(num):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 260 * S, 150 * S], 10 * S, fill=WHITE, outline=BLACK, width=6 * S)
        f = font(ANTON, 34 * S); d.text((25 * S, 10 * S), 'VOTRE NUMÉRO', font=f, fill=(110, 110, 120))
        f2 = font(LUCK, 72 * S); tw = d.textlength(num, font=f2); d.text((130 * S - tw / 2, 58 * S), num, font=f2, fill=(220, 50, 50))
    return R.sprite(('ticket', num), 260, 150, fn)

def screen_num(img, num, blink=False):
    col = (255, 80, 80) if not blink else (255, 230, 80)
    paste(img, text_sprite(num, 150, col, 6, path=ANTON), 540, 335)

def closed():
    return panel(['FERMÉ'], (220, 50, 50), 46)

# ================= RALENTI (tendance « slow motion ») =================
def soiree(img): img.alpha_composite(bg('soiree'))
def hero_walk(img, lt, x, mood='proud', arms='hip', trail=True):
    ch = character(TURQ, mood, arms)
    if trail: ghost(img, ch, x, 1450, 1.0)
    pcs(img, ch, x, 1450 + 6 * math.sin(lt * 3), 1.0)

def sc_r_hook(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    sp = lt > C('s', 1.0)
    x = 200 + lt * 70
    pcs(img, character(BOSS, 'normal', 'down', 'glasses'), 880, 1400, 0.85)
    pcs(img, character(CRUSH, mood_for('x', lt, 'normal', 2), 'down', 'bow'), 660, 1400, 0.82)
    hero_walk(img, lt, x, 'proud', 'spray' if sp else 'hip')
    if sp:
        paste(img, USED(), x + 160, 1080, 0.32, rot=-15)
        if lt < C('s', 1.0) + 1.4: mist(img, lt * 0.35, x + 150, 1050, 1, 16, (255, 220, 150))
    hook_txt(['TU ARRIVES À LA', 'SOIRÉE DU BOULOT'], lt)
    if lt > 0.5: dp(img, panel(['EN RALENTI'], (255, 120, 120), 62), 540, 700, pop(lt, 0.5), rot=-3)
    slowmo(img, lt)

def sc_r_cake(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    k = clamp((lt - 0.6) / 2.2)
    pcs(img, character(BOSS, mood_for('boss', lt, 'love' if lt > 0.4 else 'normal'), 'hug', 'glasses'), 700, 1450, 1.0, rot=-5)
    if lt > 0.4: SE.sniff(img, lt, 560, 920)
    hero_walk(img, lt, 230 + lt * 40, 'proud', 'hip')
    paste(img, plateau(), 700, 1400, 0.7)
    paste(img, buche(), 720 + 160 * k, 1360 + 160 * k * k - 120 * math.sin(k * math.pi), 0.8, rot=-160 * k)
    dp(img, panel(['TON CHEF'], WHITE, 60), 540, 430, pop(lt, 0.0), rot=-3)
    if lt > 1.2: dp(img, panel(['SA BÛCHE :', 'EN CHUTE LIBRE'], YELLOW, 56), 540, 680, pop(lt, 1.2), rot=3)
    slowmo(img, lt)

def sc_r_verre(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    k = clamp(lt / 2.6)
    puddle(img, 650, 1560, max(0, k - 0.3) * 1.4)
    pcs(img, character(CRUSH, mood_for('coll', lt, 'love'), 'hug', 'bow'), 520, 1450, 1.0, rot=8)
    paste(img, bottle_ch(), 700, 1060, 0.8, rot=-110)
    paste(img, glass(min(1, k * 2.5)), 740, 1260, 0.9)
    dr = ImageDraw.Draw(img)
    dr.line([752, 1100, 742, 1180], fill=(250, 220, 120), width=12)
    if k > 0.4: dr.line([790, 1180, 800, 1550], fill=(250, 220, 120), width=10)
    hearts(img, lt * 0.4, 3, 450, 950, 120)
    dp(img, panel(['TA COLLÈGUE SERT', 'LE CHAMPAGNE'], WHITE, 54), 540, 430, pop(lt, 0.0), rot=3)
    if lt > 1.3: dp(img, text_sprite('ELLE ARRÊTE PLUS', 76, YELLOW, 12), 540, 680, pop(lt, 1.3), rot=-3)
    slowmo(img, lt)

def sc_r_copies(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    pcs(img, character(STAG, mood_for('stag', lt, 'love'), 'nose'), 760, 1450, 0.95, rot=-6)
    SE.sniff(img, lt, 620, 940)
    papers(img, lt, 12, 600, 1050, 0.22, 5, 900)
    dp(img, panel(['LE STAGIAIRE', 'AUX PHOTOCOPIES'], WHITE, 54), 540, 430, pop(lt, 0.0), rot=-3)
    if lt > 1.0: dp(img, text_sprite('500 COPIES', 100, YELLOW, 12), 540, 680, pop(lt, 1.0) * (1 + 0.03 * math.sin(lt * 20)), rot=4)
    slowmo(img, lt)

def sc_r_ask(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    k = ease_out(clamp(lt / 2.5))
    pcs(img, character(STAG, 'love', 'nose'), 180 + 40 * k, 1420, 0.85, rot=5)
    pcs(img, character(CRUSH, 'love', 'nose', 'bow'), 900 - 40 * k, 1420, 0.85, rot=-5)
    pcs(img, character(TURQ, 'proud', 'hip'), 540, 1460, 1.05)
    pcs(img, character(BOSS, mood_for('boss', lt, 'love'), 'nose', 'glasses'), 820 - 60 * k, 1480, 1.0, rot=-6)
    hearts(img, lt * 0.5, 5, 540, 1000, 380)
    dp(img, panel(['TOUT LE MONDE', 'SE RETOURNE'], WHITE, 56), 540, 430, pop(lt, 0.0), rot=3)
    if lt > C('q', 0.9): dp(img, bubble("C'est quoi... ce... parfum... ?", 54, 560, tail='right'), 560, 700, pop(lt, C('q', 0.9), 0.6))
    slowmo(img, lt)

def sc_r_rep(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'spray'), 420, 1450, 1.05, sq=sq(lt, 1, 0.015))
    paste(img, USED(), 600, 1060, 0.36 * pop(lt, 0.0, 0.5), rot=-12 + 4 * math.sin(lt * 2))
    for i in range(5):
        ph = (lt * 0.4 + i / 5) % 1
        paste(img, sparkle(60, (230, 200, 120)), 600 + math.cos(i * 1.7) * 200, 1050 - ph * 200, 0.6 + ph * 0.4, alpha=1 - ph)
    pcs(img, character(BOSS, 'love', 'hug', 'glasses'), 850, 1470, 0.95, rot=-8)
    dp(img, bubble('Ultimate Seduction.', 60, 520, tail='left'), 440, 450, pop(lt, 0.0, 0.6))
    if lt > 1.0: dp(img, panel(['ULTIMATE SEDUCTION'], (230, 200, 120), 60), 540, 700, pop(lt, 1.0), rot=-3)
    slowmo(img, lt)

def sc_r_end(img, lt, d):
    J.img_ref[0] = img; soiree(img)
    fast = lt > 0.7
    puddle(img, 520, 1560, 1.0)
    if not fast:
        pcs(img, character(TURQ, 'proud', 'hip'), 420, 1450, 1.05)
        slowmo(img, lt)
    else:
        k = ease_out(clamp((lt - 0.7) / 0.35))
        pcs(img, character(TURQ, 'shock', 'up'), 420 + 160 * k, 1450 + 40 * k, 1.05, rot=-75 * k)
        papers(img, lt * 3, 6, 540, 1000, 0.3, 9, 800)
        if lt < 1.3: dp(img, text_sprite('SPLAAATCH', 110, WHITE, 14), 540, 1150, pop(lt, 0.7) * (1 + 0.05 * math.sin(lt * 40)), rot=-6)
    pcs(img, character(BOSS, 'shock' if fast else 'love', 'up' if fast else 'hug', 'glasses'), 880, 1470, 0.95)
    dp(img, panel(['FIN DU RALENTI.'], (255, 120, 120), 58), 540, 430, pop(lt, 0.6), rot=3)
    if lt > 1.4: dp(img, panel(['RALENTI : UNE LÉGENDE.', 'EN VRAI : TU GLISSES', 'SUR LE CHAMPAGNE.'], YELLOW, 52), 540, 720, pop(lt, 1.4), rot=-3)

# ================= BUREAU DE POSTE (innovante) =================
def poste(img, num, blink=False):
    img.alpha_composite(bg('poste'))
    if num: screen_num(img, num, blink)

def guich(img, lt, x, mood, arms='down', rot=0, s=0.95, y=1060):
    pcs(img, character(GUICH, mood, arms, 'glasses'), x, y, s, rot=rot)

def counter_front(img):
    def fn(d, S, im):
        d.rectangle([0, 0, 1080 * S, 60 * S], fill=(150, 110, 70), outline=BLACK, width=6 * S)
    paste(img, R.sprite('pcounter', 1080, 60, fn), 540, 1035)

def queue_people(img, lt, mood='gene', look=None, n=4, x0=120, gap=200, arms='down'):
    for i in range(n):
        x = x0 + i * gap
        m = mood if mood != 'normal' else mood_for('x', lt, 'normal', i)
        rot = 0 if look is None else (6 if x > look else -6)
        pcs(img, character(QUEUE[i % 4], m, arms, 'bow' if i == 1 else None), x, 1480, 0.85, rot=rot)

def sc_p_hook(img, lt, d):
    J.img_ref[0] = img; poste(img, None)
    guich(img, lt, 540, mood_for('g', lt, 'normal'))
    counter_front(img)
    queue_people(img, lt, 'normal', n=3, x0=110, gap=190)
    pcs(img, character(TURQ, 'gene', 'down'), 850, 1500, 1.0, sq=sq(lt, 2, 0.015))
    paste(img, ticket('159'), 850, 1180, 0.8 * pop(lt, 0.3), rot=-6)
    hook_txt(['BUREAU DE POSTE,', '47 PERSONNES', 'DEVANT TOI'], lt)

def sc_p_spray(img, lt, d):
    J.img_ref[0] = img; poste(img, '112')
    sp = lt > C('s', 0.9)
    guich(img, lt, 540, mood_for('g', lt, 'normal'))
    counter_front(img)
    queue_people(img, lt, 'normal', n=3, x0=110, gap=190)
    pcs(img, character(TURQ, 'proud', 'spray' if sp else 'down'), 820, 1500, 1.0)
    if sp:
        paste(img, VEXO(), 990, 1150, 0.34, rot=-15)
        if lt < C('s', 0.9) + 1.2: mist(img, lt, 960, 1120, -1, 16, (255, 235, 190))
    dp(img, panel(['TU PATIENTES...'], WHITE, 62), 540, 560, pop(lt, 0.0), rot=-3)
    if sp: dp(img, text_sprite('PSCHITT', 120, (255, 225, 150), 14), 540, 760, pop(lt, C('s', 0.9)), rot=4)

def sc_p_guichet(img, lt, d):
    sn = lt > 0.4; call = lt > C('c', 1.2)
    J.img_ref[0] = img; poste(img, '159' if call else '112', call)
    guich(img, lt, 540 + (60 if sn else 0), mood_for('g', lt, 'love' if sn else 'normal'), 'nose' if sn else 'down', rot=-8 if sn else 0, s=1.0, y=1040)
    if sn: SE.sniff(img, lt, 700, 640); hearts(img, lt, 3, 640, 700, 120)
    counter_front(img)
    pcs(img, character(TURQ, 'shock' if call else 'proud', 'down'), 820, 1500, 1.0)
    if call:
        dp(img, bubble('Le numéro... le monsieur qui sent bon ?!', 50, 580, tail='left'), 520, 1210, pop(lt, C('c', 1.2)))
        dp(img, text_sprite('159 !', 100, YELLOW, 12), 540, 520, pop(lt, C('c', 1.2)), rot=-4)
    else:
        dp(img, panel(['LA GUICHETIÈRE', 'LÈVE LA TÊTE'], WHITE, 56), 540, 560, pop(lt, 0.0), rot=3)

def sc_p_queue(img, lt, d):
    J.img_ref[0] = img; poste(img, '159', True)
    calm = lt > C('k', 1.5)
    queue_people(img, lt, 'love' if calm else 'shock', look=900, arms='nose' if calm else 'up', n=4, x0=120, gap=190)
    pcs(img, character(TURQ, 'gene', 'down'), 940, 1500, 0.95)
    if not calm:
        for i, (t, x, y, r) in enumerate([('ET NOUS ?!', 260, 620, -5), ("ON EST LÀ DEPUIS 9 H !", 560, 800, 4), ('SCANDALE', 330, 980, -3)]):
            if lt > 0.1 + i * 0.35: dp(img, text_sprite(t, 66, WHITE, 12), x, y, pop(lt, 0.1 + i * 0.35), rot=r)
    else:
        SE.sniff(img, lt, 400, 1000); hearts(img, lt, 5, 450, 1000, 300)
        dp(img, panel(['...PUIS ILS SENTENT.'], YELLOW, 60), 540, 600, pop(lt, C('k', 1.5)), rot=-3)
        dp(img, bubble('Ah. Oui. Passez.', 56, 440, tail='left'), 420, 830, pop(lt, C('k', 1.5) + 0.4))
    if not calm: dp(img, panel(['LA FILE :', 'PAS CONTENTE'], WHITE, 54), 540, 420, pop(lt, 0.0), rot=3)

def sc_p_ask(img, lt, d):
    J.img_ref[0] = img; poste(img, '159')
    guich(img, lt, 540, mood_for('g', lt, 'love'), 'hug', s=1.0, y=1040)
    # les 2 autres guichets ferment, les collègues viennent sentir
    k = ease_out(clamp((lt - 1.2) / 0.6))
    for gx, sgn in ((200, 1), (880, -1)):
        pcs(img, character(GUICH, 'love', 'nose', 'glasses'), gx + sgn * 120 * k, 1060, 0.85, rot=-sgn * 6 * k)
    counter_front(img)
    for gx in (180, 900):
        if lt > 1.0: dp(img, closed(), gx, 880, pop(lt, 1.0), rot=-6)
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud'), 'hip'), 540, 1500, 1.0)
    dp(img, bubble("C'est quoi, ce parfum ?", 56, 520, tail='left'), 540, 560, pop(lt, C('q', 0.1)))
    if lt > 1.9: dp(img, panel(['VANILLA EXOTICA'], (245, 215, 150), 62), 540, 1230, pop(lt, 1.9), rot=-3)

def sc_p_colis(img, lt, d):
    J.img_ref[0] = img; poste(img, '159')
    guich(img, lt, 540, mood_for('g', lt, 'happy'), 'point', s=1.0, y=1040)
    counter_front(img)
    rep = lt > C('r', 1.5)
    pcs(img, character(TURQ, mood_for('hero', lt, 'shock' if rep else 'proud'), 'down'), 540, 1500, 1.0, sq=sq(lt, 3, 0.03 if rep else 0))
    dp(img, bubble('Vous avez votre avis de passage ?', 52, 560, tail='left'), 540, 520, pop(lt, 0.1))
    if rep:
        dp(img, bubble('...mon quoi ?', 62, 400, tail='right'), 540, 1180, pop(lt, C('r', 1.5)))
        dp(img, text_sprite('...', 120, WHITE, 12), 540, 760, pop(lt, C('r', 1.5) + 0.3))

def sc_p_end(img, lt, d):
    J.img_ref[0] = img; poste(img, '160')
    guich(img, lt, 540, 'normal', 'down')
    counter_front(img)
    queue_people(img, lt, 'happy', n=3, x0=110, gap=190)
    pcs(img, character(TURQ, 'gene', 'down'), 880, 1500, 0.95, sq=sq(lt, 2, 0.02))
    paste(img, ticket('208'), 880, 1180, 0.8 * pop(lt, 0.2), rot=6)
    dp(img, text_sprite('RETOUR EN FILE.', 80, WHITE, 12), 540, 560, pop(lt, 0.1), rot=-3)
    if lt > 1.1: dp(img, panel(['45 MIN POUR SENTIR BON.', 'LE COLIS : TOUJOURS PAS.'], YELLOW, 54), 540, 800, pop(lt, 1.1), rot=3)

for n, f in list(globals().items()):
    if n[:5] in ('sc_r_', 'sc_p_'): R.SCENES[n[3:]] = f
R.TITLES.update({'r_hook': 'LA SOIRÉE', 'r_cake': 'LE CHEF', 'r_verre': 'LA COLLÈGUE', 'r_copies': 'LE STAGIAIRE', 'r_ask': 'LA QUESTION',
                 'r_rep': 'LA RÉPONSE', 'r_end': 'FIN DU RALENTI',
                 'p_hook': 'LA FILE', 'p_spray': 'LA FILE', 'p_guichet': 'LE GUICHET', 'p_queue': 'LA RÉVOLTE', 'p_ask': 'LA QUESTION',
                 'p_colis': 'LE COLIS', 'p_end': 'LE RETOUR'})
R.KEY |= {'ULTIMATE', 'SEDUCTION.', 'SEDUCTION', 'VANILLA', 'EXOTICA.', 'EXOTICA', 'RALENTI', 'RALENTI.', 'CHAMPAGNE.', 'COLIS', 'PSCHITT', '159'}
