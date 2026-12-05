# Vidéos du 6 déc. 2026 : soft launch (tendance « Who's that? »), salle de sport, coiffeur, TGV
import sys, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v10')
import jour as J  # moteur + helpers du 5 déc.
from jour import *
import render as R

BLUE = (60, 90, 170)

# ---------- décors ----------
def bg_gym(d, S, Rr):
    Rr(0, 0, W, H, (205, 210, 220))
    for xx in range(0, W, 180): Rr(xx, 0, xx + 6, 1330, (185, 190, 200))
    Rr(60, 200, 1020, 760, (170, 215, 235), 8, 10)          # grand miroir
    for i in range(4): d.line([(120 + i * 240) * S, 230 * S, (60 + i * 240) * S, 730 * S], fill=(215, 240, 250), width=14 * S)
    Rr(0, 1330, W, H, (45, 45, 55))
    for yy in range(1360, H, 90): d.line([0, yy * S, W * S, yy * S], fill=(60, 60, 72), width=4 * S)
    for i, x in enumerate(range(80, 1000, 180)):            # rack d'haltères
        Rr(x, 1180, x + 120, 1240, (90, 90, 100), 5, 12)
        d.ellipse([(x - 10) * S, 1165 * S, (x + 40) * S, 1255 * S], fill=(30, 30, 35), outline=BLACK, width=4 * S)
        d.ellipse([(x + 80) * S, 1165 * S, (x + 130) * S, 1255 * S], fill=(30, 30, 35), outline=BLACK, width=4 * S)
    d.text((330 * S, 790 * S), 'NO PAIN NO GAIN', font=font(LUCK, 50 * S), fill=(220, 60, 60), stroke_width=5 * S, stroke_fill=BLACK)

def bg_coiffeur(d, S, Rr):
    Rr(0, 0, W, H, (245, 235, 220))
    for xx in range(0, W, 90): Rr(xx, 0, xx + 45, 1330, (238, 225, 205))
    Rr(140, 180, 940, 860, (215, 190, 120), 10, 30)          # miroir doré
    Rr(175, 215, 905, 825, (190, 225, 240))
    d.line([260 * S, 260 * S, 420 * S, 780 * S], fill=(225, 245, 250), width=26 * S)
    # enseigne barbier
    Rr(980, 300, 1050, 700, WHITE, 6, 30)
    for k in range(6):
        y = 320 + k * 65
        d.polygon([982 * S, y * S, 1048 * S, (y - 30) * S, 1048 * S, (y - 5) * S, 982 * S, (y + 25) * S], fill=(220, 50, 60) if k % 2 else (50, 90, 200))
    Rr(0, 1330, W, H, (60, 60, 65))
    for xx in range(0, W, 120):
        for yy in range(1330, H, 120):
            if (xx // 120 + yy // 120) % 2: Rr(xx, yy, xx + 120, yy + 120, (235, 235, 235))

def bg_tgv(d, S, Rr):
    Rr(0, 0, W, H, (235, 230, 240))
    Rr(0, 0, W, 120, (60, 60, 90))
    Rr(0, 1330, W, H, (90, 80, 120))
    for x in range(0, W, 60): d.line([x * S, 1330 * S, (x - 40) * S, H * S], fill=(100, 90, 132), width=6 * S)

def bg_chat(d, S, Rr):
    Rr(0, 0, W, H, (238, 228, 216))
    for xx in range(0, W, 140):
        for yy in range(0, H, 140):
            d.ellipse([(xx + 50) * S, (yy + 50) * S, (xx + 70) * S, (yy + 70) * S], fill=(225, 212, 198))
    Rr(0, 0, W, 170, (30, 120, 100))
    d.text((150 * S, 55 * S), 'LES GARS', font=font(LUCK, 60 * S), fill=WHITE)
    d.ellipse([40 * S, 40 * S, 120 * S, 120 * S], fill=(250, 170, 40), outline=BLACK, width=4 * S)

for k, f in {'gym': bg_gym, 'coiffeur': bg_coiffeur, 'tgv': bg_tgv, 'chat': bg_chat}.items(): J.BG[k] = f

# ---------- objets ----------
FRAG = lambda: flacon('FRAGAMOUR', (240, 120, 150), WHITE, (160, 30, 70))
VPOW = lambda: flacon('VANILLA POWDER', (250, 235, 200), WHITE, (140, 100, 50))
ULTI = lambda: flacon('ULTIMATE SEDUCTION', (40, 40, 60), (220, 190, 110), BLACK)
TOPAZ = lambda: flacon('TOPAZ', (240, 170, 50), WHITE, (150, 90, 10))
IMAG = lambda: flacon('IMAGINATION', (120, 225, 225), WHITE, (20, 100, 110), 'DÉCANTE')

def story(lt):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 420 * S, 760 * S], 50 * S, fill=(25, 25, 30), outline=BLACK, width=7 * S)
        d.rounded_rectangle([18 * S, 40 * S, 402 * S, 720 * S], 32 * S, fill=(250, 200, 215))
        for i in range(3): d.rounded_rectangle([(36 + i * 118) * S, 58 * S, (140 + i * 118) * S, 66 * S], 4 * S, fill=WHITE if i == 0 else (255, 235, 240))
        d.ellipse([36 * S, 84 * S, 96 * S, 144 * S], fill=(250, 170, 40), outline=WHITE, width=4 * S)
        d.text((110 * S, 96 * S), 'ton_pote', font=font(ANTON, 34 * S), fill=WHITE)
        # main qui tient une autre main (floue)
        d.ellipse([60 * S, 300 * S, 360 * S, 620 * S], fill=(245, 170, 190))
        d.rounded_rectangle([150 * S, 380 * S, 300 * S, 560 * S], 60 * S, fill=(196, 140, 100), outline=BLACK, width=5 * S)
        d.rounded_rectangle([210 * S, 330 * S, 330 * S, 470 * S], 50 * S, fill=(255, 120, 170), outline=BLACK, width=5 * S)
        d.text((120 * S, 200 * S), 'ELLE', font=font(LUCK, 80 * S), fill=WHITE, stroke_width=6 * S, stroke_fill=BLACK)
    return R.sprite('story', 420, 760, fn)

def chat_msg(txt, me=False, col=None):
    key = ('chatmsg', txt, me)
    f = font(LUCK, 52)
    tw = ImageDraw.Draw(Image.new('RGBA', (5, 5))).textlength(txt, font=f)
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, (tw + 60) * S, 100 * S], 30 * S, fill=col or ((210, 250, 200) if me else WHITE), outline=BLACK, width=5 * S)
        d.text((30 * S, 18 * S), txt, font=font(LUCK, 52 * S), fill=BLACK)
    return R.sprite(key, int(tw + 64), 104, fn)

def machine(img, x, y):
    def fn(d, S, im):
        d.rounded_rectangle([40 * S, 160 * S, 560 * S, 210 * S], 20 * S, fill=(40, 40, 45), outline=BLACK, width=6 * S)
        for lx in (80, 500): d.rounded_rectangle([lx * S, 200 * S, (lx + 30) * S, 330 * S], 10 * S, fill=(70, 70, 80), outline=BLACK, width=5 * S)
        for px in (40, 520): d.rounded_rectangle([px * S, 0, (px + 40) * S, 330 * S], 10 * S, fill=(120, 120, 130), outline=BLACK, width=5 * S)
    paste(img, R.sprite('machine', 600, 340, fn), x, y)

def barbell(img, x, y, lt):
    dr = ImageDraw.Draw(img)
    yy = y + math.sin(lt * 20) * 4
    dr.rounded_rectangle([x - 300, yy - 10, x + 300, yy + 10], 8, fill=(170, 170, 180), outline=BLACK, width=4)
    for px in (-300, 270):
        dr.rounded_rectangle([x + px - 10, yy - 26, x + px + 40, yy + 26], 8, fill=(240, 80, 80), outline=BLACK, width=4)

def contacts(n):
    def dr(d, S):
        d.text((40 * S, 60 * S), 'CONTACTS', font=font(LUCK, 42 * S), fill=(40, 120, 220))
        for i, nm in enumerate(('SARAH', 'INÈS', 'LÉA')[:n]):
            d.rounded_rectangle([30 * S, (130 + i * 110) * S, 270 * S, (215 + i * 110) * S], 16 * S, fill=(220, 240, 255), outline=BLACK, width=4 * S)
            d.text((50 * S, (148 + i * 110) * S), nm + ' <3', font=font(LUCK, 40 * S), fill=BLACK)
    return phone_scr(('contacts', n), dr)

def scissors(img, x, y, lt, cut=True):
    dr = ImageDraw.Draw(img)
    a = (math.sin(lt * 18) * 0.35 if cut else 0.05)
    for sg in (1, -1):
        ang = sg * a
        ex, ey = x + math.cos(ang) * 120, y + math.sin(ang) * 120
        dr.line([x, y, ex, ey], fill=(190, 190, 200), width=14)
        dr.line([x, y, ex, ey], fill=BLACK, width=3)
        hx, hy = x - math.cos(-ang) * 60, y - math.sin(-ang) * 60
        dr.ellipse([hx - 26, hy - 20, hx + 26, hy + 20], outline=BLACK, width=10)

def big_head(lt):
    def fn(d, S, im):
        skin = (196, 140, 100)
        d.ellipse([60 * S, 70 * S, 540 * S, 570 * S], fill=skin, outline=BLACK, width=9 * S)
        # moitié gauche : boucles
        for i in range(6):
            cx = 90 + i * 34
            d.ellipse([(cx - 50) * S, 50 * S, (cx + 50) * S, 190 * S], fill=ST.HAIR)
        d.chord([70 * S, 80 * S, 300 * S, 330 * S], 160, 300, fill=ST.HAIR)
        # moitié droite : rasée
        for i in range(60):
            px = 320 + (i * 37) % 200; py = 110 + (i * 53) % 140
            d.ellipse([px * S, py * S, (px + 6) * S, (py + 6) * S], fill=(120, 85, 60))
        d.line([300 * S, 60 * S, 300 * S, 260 * S], fill=(150, 40, 40), width=6 * S)
        for ex in (210, 390):
            d.ellipse([(ex - 40) * S, 270 * S, (ex + 40) * S, 360 * S], fill=WHITE, outline=BLACK, width=6 * S)
            d.ellipse([(ex - 16) * S, 300 * S, (ex + 16) * S, 340 * S], fill=BLACK)
        d.ellipse([250 * S, 430 * S, 350 * S, 520 * S], fill=(90, 30, 30), outline=BLACK, width=6 * S)
        for cx in (150, 450): d.ellipse([(cx - 30) * S, 380 * S, (cx + 30) * S, 420 * S], fill=(240, 120, 120))
    return R.sprite('bighead', 600, 620, fn)

def ticket():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 760 * S, 380 * S], 30 * S, fill=WHITE, outline=BLACK, width=8 * S)
        d.rounded_rectangle([0, 0, 760 * S, 90 * S], 30 * S, fill=(160, 30, 80), outline=BLACK, width=8 * S)
        d.text((40 * S, 14 * S), 'BILLET TGV', font=font(LUCK, 60 * S), fill=WHITE)
        d.text((40 * S, 130 * S), 'PARIS', font=font(LUCK, 90 * S), fill=BLACK)
        d.text((40 * S, 240 * S), 'LILLE', font=font(LUCK, 90 * S), fill=(220, 40, 40))
        d.line([380 * S, 190 * S, 470 * S, 190 * S], fill=BLACK, width=10 * S)
        d.polygon([470 * S, 165 * S, 510 * S, 190 * S, 470 * S, 215 * S], fill=BLACK)
        d.text((520 * S, 150 * S), 'VOIT. 7', font=font(ANTON, 50 * S), fill=(90, 90, 90))
    return R.sprite('ticket', 760, 380, fn)

def landscape(img, lt):
    dr = ImageDraw.Draw(img)
    for wx in (60, 560):
        x0, y0, x1, y1 = wx, 230, wx + 460, 640
        sub = Image.new('RGBA', (x1 - x0, y1 - y0), (150, 210, 250, 255)); sd = ImageDraw.Draw(sub)
        for i in range(6):
            hx = (i * 170 - lt * 900) % 1100 - 200
            sd.ellipse([hx, 260, hx + 340, 560], fill=(110, 190, 110), outline=BLACK, width=4)
        for i in range(5):
            px = (i * 230 - lt * 2200) % 1300 - 200
            sd.rectangle([px, 120, px + 14, 420], fill=(90, 90, 90))
        img.alpha_composite(sub, (x0, y0))
        dr.rounded_rectangle([x0 - 10, y0 - 10, x1 + 10, y1 + 10], 40, outline=(60, 60, 90), width=22)
        dr.rounded_rectangle([x0 - 10, y0 - 10, x1 + 10, y1 + 10], 40, outline=BLACK, width=5)

def seats(img):
    def fn(d, S, im):
        for x in (0, 520):
            d.rounded_rectangle([x * S, 0, (x + 500) * S, 520 * S], 60 * S, fill=(140, 40, 90), outline=BLACK, width=7 * S)
            d.rounded_rectangle([(x + 60) * S, 30 * S, (x + 440) * S, 120 * S], 30 * S, fill=(190, 190, 210), outline=BLACK, width=5 * S)
    paste(img, R.sprite('seats', 1020, 520, fn), 540, 1000)

def seat_front(img):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 1100 * S, 160 * S], 40 * S, fill=(120, 30, 75), outline=BLACK, width=7 * S)
        d.rounded_rectangle([120 * S, 40 * S, 980 * S, 80 * S], 16 * S, fill=(90, 90, 100), outline=BLACK, width=4 * S)
    paste(img, R.sprite('seatfront', 1100, 160, fn), 540, 1400)

# ================= SOFT LAUNCH (tendance « Who's that? ») =================
def sc_s_hook(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('chambre'))
    pcs(img, character(POTE, mood_for('x', lt, 'proud'), 'spray'), 260, 1200, 1.0, sq=sq(lt))
    paste(img, story(lt), 700, 1060, 0.85 * pop(lt, 0.05, 0.35), rot=-4 + math.sin(lt * 3) * 2)
    hearts(img, lt, 3, 760, 900, 120)
    hook_txt(['TON POTE', 'SOFT LAUNCH'], lt)
    if lt > 1.3: dp(img, panel(['SA NOUVELLE COPINE'], (255, 120, 170), 58), 540, 700, pop(lt, 1.3), rot=-2)

def sc_s_chat(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('chat'))
    msgs = [("C'est qui ?!", BLUE, 0.0), ('WHO IS THAT ??', None, 0.15), ('Montre !!!', None, 0.3), ('???', None, 0.45), ('Frère réponds', None, 0.6)]
    for i, (m, c, t0) in enumerate(msgs):
        if lt > t0:
            sp = chat_msg(m)
            dp(img, sp, 110 + sp.width / 2 + (i % 2) * 120, 330 + i * 112, pop(lt, t0, 0.2))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'shock'), 'up', 'bow'), 300, 1230, 0.95, sq=sq(lt, 3, 0.04))
    pcs(img, character(TURQ, 'shock', 'up'), 780, 1230, 0.95, sq=sq(lt, 3, 0.04, 0.3))

def sc_s_reveal(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(background('purple'))
    k = clamp((lt - 0.35) / 0.5)
    dr = ImageDraw.Draw(img)
    # rideau qui s'ouvre
    paste(img, FRAG(), 540, 1050 + bob(lt, 2, 10), 1.5 * (0.6 + 0.4 * ease_out_back(k)), rot=math.sin(lt * 3) * 4)
    dr.rectangle([0, 0, int(540 * (1 - ease_out(k))), H], fill=(160, 20, 40))
    dr.rectangle([W - int(540 * (1 - ease_out(k))), 0, W, H], fill=(160, 20, 40))
    if k > 0.3:
        for i, (x, y) in enumerate([(200, 760), (880, 700), (230, 1300), (860, 1320)]): paste(img, heart(90), x, y, 0.6 + 0.3 * math.sin(lt * 6 + i))
        dp(img, text_sprite('FRAGAMOUR', 120, WHITE, 14), 540, 430, pop(lt, 0.4))
    else:
        dp(img, text_sprite('ELLE S\'APPELLE...', 80, YELLOW, 12), 540, 430, pop(lt, 0.0))

def sc_s_ask(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('chambre'))
    pcs(img, character(BLUE, mood_for('mehdi', lt, 'love'), 'point'), 330, 1190, 1.15, sq=sq(lt, 3, 0.04))
    pcs(img, character(POTE, 'proud', 'down'), 800, 1200, 1.0)
    paste(img, FRAG(), 920, 900, 0.35, rot=10)
    dp(img, bubble('Frère, elle a une sœur ?', 62, 520, tail='left'), 480, 560, pop(lt, -0.1))

def sc_s_soeur(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(background('burst'))
    paste(img, FRAG(), 330, 1080, 1.0, rot=-6)
    paste(img, VPOW(), 750, 1080 + bob(lt, 2, 10), 1.0 * pop(lt, 0.1, 0.35), rot=6)
    hearts(img, lt, 5, 540, 1000, 380)
    dp(img, panel(['LA SŒUR :', 'VANILLA POWDER'], YELLOW, 70), 540, 480, pop(lt, 0.15), rot=-3)

# ================= SALLE DE SPORT =================
def sc_g_hook(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('gym'))
    pcs(img, character(TURQ, 'proud', 'spray'), 380, 1200, 1.1, sq=sq(lt))
    paste(img, ULTI(), 640, 880, 0.5, rot=-20)
    mist(img, lt, 610, 820, 1, 18, (255, 230, 170))
    hook_txt(['ULTIMATE SEDUCTION', 'AVANT LA SALLE'], lt)

def sc_g_queue(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('gym'))
    machine(img, 300, 1150)
    pcs(img, character(TURQ, 'gene', 'down'), 300, 1150, 0.9)
    cols = [(CRUSH, 'bow'), ((200, 120, 230), None), ((255, 120, 170), 'bow'), ((245, 245, 245), None)]
    for i, (c, ex) in enumerate(cols):
        x = 640 + i * 130 + (1 - pop(lt, i * 0.15, 0.3)) * 400
        pcs(img, character(c, 'love', 'down', ex), x, 1240 - i * 15, 0.7, sq=sq(lt, 3, 0.04, i * 0.2))
    hearts(img, lt, 5, 820, 900, 200)
    dp(img, panel(["FILE D'ATTENTE"], (255, 120, 170), 64), 540, 420, pop(lt, 0.0), rot=2)
    mins = int(5 + 40 * clamp(lt / max(0.1, d)))
    dp(img, panel(['%d MIN' % mins], WHITE, 60), 540, 580, 1.0)

def sc_g_coach(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('gym'))
    pcs(img, character(BLUE, mood_for('mehdi', lt, 'shock'), 'point'), 700, 1190, 1.2, sq=sq(lt, 3, 0.04))
    dr = ImageDraw.Draw(img)
    dr.text((610, 870), 'COACH', font=font(LUCK, 44), fill=WHITE, stroke_width=5, stroke_fill=BLACK)
    pcs(img, character(TURQ, 'proud', 'hip'), 250, 1200, 0.95)
    dp(img, bubble("Frère, t'es venu t'entraîner ou te marier ?", 56, 560, tail='right'), 560, 560, pop(lt, -0.1))

def sc_g_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('gym'))
    num = lt > C('num', 0.9)
    pcs(img, character(TURQ, 'gene' if not num else 'proud', 'up'), 330, 1210, 1.05, sq=sq(lt, 4, 0.04))
    barbell(img, 330, 820, lt)
    dp(img, panel(['0 KG'], (255, 80, 60), 80), 300, 470, pop(lt, 0.0), rot=-4)
    if num:
        paste(img, contacts(3), 800, 1100, 0.9 * pop(lt, C('num', 0.9), 0.3), rot=5)
        dp(img, panel(['3 NUMÉROS'], YELLOW, 70), 760, 470, pop(lt, C('num', 0.9)), rot=4)

# ================= COIFFEUR =================
def salon(img, lt, hero='normal', coif='normal', cut=True, lean=0.0):
    img.alpha_composite(bg('coiffeur'))
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 360 * S, 300 * S], 50 * S, fill=(30, 30, 35), outline=BLACK, width=7 * S)
        d.rounded_rectangle([150 * S, 290 * S, 210 * S, 420 * S], 10 * S, fill=(150, 150, 160), outline=BLACK, width=5 * S)
    paste(img, R.sprite('fauteuil', 360, 420, fn), 400, 1260)
    pcs(img, character(TURQ, hero, 'down'), 400, 1130, 1.0)
    pcs(img, character(MOM, coif, 'up', 'bun'), 760 - lean * 180, 1180, 1.05, rot=lean * 12, sq=sq(lt, 2, 0.03, 0.4))
    if cut: scissors(img, 560, 800, lt, cut)

def sc_c_hook(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'proud', B2.mood_for('x', lt, 'normal', 1))
    paste(img, TOPAZ(), 180, 900, 0.4, rot=-12)
    hook_txt(["T'AS MIS TOPAZ", 'AVANT LE COIFFEUR'], lt)

def sc_c_sniff(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'shock', mood_for('mom', lt, 'love'), False, ease_out(clamp(lt / 0.4)))
    SE.sniff(img, lt, 560, 760)
    hearts(img, lt, 3, 640, 820, 120)
    dp(img, bubble("Attends... c'est quoi ce parfum ?", 60, 540, tail='right'), 560, 500, pop(lt, -0.1))

def sc_c_stop(img, lt, d):
    J.img_ref[0] = img
    salon(img, lt, 'gene', 'love', False, 0.9)
    SE.sniff(img, lt, 520, 760)
    mins = min(10, 1 + int(lt * 4.5))
    dp(img, panel(['%d MIN' % mins], (255, 80, 60) if mins >= 10 else WHITE, 70), 820, 380, 1.0)
    dp(img, panel(['ELLE COUPE PLUS'], YELLOW, 60), 360, 380, pop(lt, 0.0), rot=-3)

def sc_c_end(img, lt, d):
    J.img_ref[0] = img; img.alpha_composite(bg('coiffeur'))
    paste(img, big_head(lt), 540, 1050, 1.25 * pop(lt, -0.1, 0.3), rot=math.sin(lt * 4) * 2)
    pcs(img, character(MOM, 'happy', 'up', 'bun'), 920, 1350, 0.6)
    dp(img, panel(["D'UN SEUL CÔTÉ"], YELLOW, 70), 540, 430, pop(lt, C('cote', 0.9)), rot=3) if lt > C('cote', 0.9) else dp(img, panel(['LE DÉGRADÉ'], WHITE, 70), 540, 430, pop(lt, 0.0))

# ================= TGV =================
def train(img, lt, hero='normal', girl='normal', lean=0.0, girl_arms='down'):
    img.alpha_composite(bg('tgv')); landscape(img, lt); seats(img)
    pcs(img, character(TURQ, hero, 'down'), 300, 1230, 1.0, sq=sq(lt, 2, 0.02))
    pcs(img, character(CRUSH, girl, girl_arms, 'bow'), 780 - lean * 160, 1230, 1.0, rot=lean * 12, sq=sq(lt, 2, 0.02, 0.3))
    seat_front(img)

def sc_t_hook(img, lt, d):
    J.img_ref[0] = img
    train(img, lt, 'proud', B2.mood_for('x', lt, 'normal', 1))
    hook_txt(['3 H DE TGV'], lt)
    if lt > C('ima', 1.9): dp(img, panel(['IMAGINATION'], (120, 225, 225), 72), 540, 600, pop(lt, C('ima', 1.9)), rot=-3)

def sc_t_ask(img, lt, d):
    J.img_ref[0] = img
    train(img, lt, 'shock', mood_for('fille', lt, 'love'), ease_out(clamp(lt / 0.4)))
    SE.sniff(img, lt, 560, 820)
    dp(img, bubble('Pardon... vous descendez où ?', 60, 520, tail='right'), 580, 480, pop(lt, -0.1))

def sc_t_rep(img, lt, d):
    J.img_ref[0] = img
    train(img, lt, 'proud', 'love', 0.6)
    dp(img, panel(['MARSEILLE'], YELLOW, 90), 540, 480, pop(lt, C('mars', 0.6)), rot=-3) if lt > C('mars', 0.6) else None

def sc_t_aussi(img, lt, d):
    J.img_ref[0] = img
    train(img, lt, 'happy', mood_for('fille', lt, 'love'), 0.8, 'hug')
    hearts(img, lt, 5, 680, 900, 200)
    dp(img, bubble('Ah... moi aussi !', 70, 520, tail='right'), 600, 480, pop(lt, -0.1))

def sc_t_end(img, lt, d):
    J.img_ref[0] = img
    train(img, lt, 'shock', 'love', 0.8, 'hug')
    sweat(img, 380, 800, lt)
    paste(img, ticket(), 540, 560, 1.0 * pop(lt, -0.05, 0.3), rot=-4)
    if lt > 0.5: dp(img, text_sprite('?!', 130, (255, 80, 60), 12), 920, 340, pop(lt, 0.5))

for n, f in list(globals().items()):
    if n[:5] in ('sc_s_', 'sc_g_', 'sc_c_', 'sc_t_'): R.SCENES[n[3:]] = f
R.TITLES.update({'s_hook': 'SOFT LAUNCH', 's_chat': 'LE GROUPE', 's_reveal': 'WHO IS THAT ?', 's_ask': 'TON POTE', 's_soeur': 'LE VERDICT',
                 'g_hook': 'LA SALLE', 'g_queue': 'LA MACHINE', 'g_coach': 'LE COACH', 'g_end': 'LE BILAN',
                 'c_hook': 'LE COIFFEUR', 'c_sniff': 'LA COIFFEUSE', 'c_stop': 'LA PAUSE', 'c_end': 'LE RÉSULTAT',
                 't_hook': 'LE TGV', 't_ask': 'TA VOISINE', 't_rep': 'TOI', 't_aussi': 'TA VOISINE', 't_end': 'SON BILLET'})
R.KEY |= {'SOFT', 'LAUNCH', 'COPINE.', 'FRAGAMOUR.', 'SŒUR', 'VANILLA', 'POWDER.', 'ULTIMATE', 'SEDUCTION', 'SALLE.', 'QUEUE...', 'MACHINE.',
          'MARIER', 'RIEN.', 'NUMÉROS.', 'TOPAZ', 'COIFFEUR.', 'PARFUM', 'COUPER.', 'RENIFLE', 'DÉGRADÉ...', 'SEUL', 'CÔTÉ.', 'TGV,',
          'IMAGINATION.', 'MARSEILLE.', 'AUSSI', 'PARIS-LILLE.', 'BILLET'}
