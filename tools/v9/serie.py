import sys, json, math
for p in ['/home/claude/amd-videos/tools/v3', '/home/claude/amd-videos/tools/v4', '/home/claude/amd-videos/tools/v5', '/home/claude/amd-videos/tools/v6', '/home/claude/amd-videos/tools/v7', '/home/claude/amd-videos/tools/v8']: sys.path.insert(0, p)
import render as R
from render import *
import bise as B
from bise import dp, CRUSH, POTE
import bise2 as B2
from bise2 import pcs, sq, mood_for
import style2 as ST
import luxe as LX
character = ST.character2
RECRU = (60, 90, 170); MOM = (150, 110, 220)

def bgy(kind):
    if kind in R._bg: return R._bg[kind]
    S = 2
    im = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def Rr(x0, y0, x1, y1, fill, w=0, r=0):
        d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], r*S, fill=fill, outline=BLACK if w else None, width=w*S)
    if kind == 'bureau':
        Rr(0, 0, W, H, (215, 228, 235))
        Rr(0, 1330, W, H, (120, 130, 145))
        Rr(100, 220, 980, 760, (170, 210, 235), 8, 10)
        for x in (393, 686): d.line([x*S, 220*S, x*S, 760*S], fill=BLACK, width=6*S)
        for i, h in enumerate((300, 380, 260, 420, 340, 460)):
            Rr(130 + i * 140, 760 - h, 230 + i * 140, 760, (140, 160, 185))
        Rr(820, 900, 1000, 1330, (160, 120, 90), 6, 8)
        d.ellipse([870*S, 820*S, 950*S, 900*S], fill=(80, 170, 80), outline=BLACK, width=5*S)
    im = im.resize((W, H), Image.LANCZOS); R._bg[kind] = im
    return im

def desk(img, x, y, sc=1.0):
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 700*S, 60*S], 16*S, fill=(150, 105, 70), outline=BLACK, width=6*S)
        d.rectangle([30*S, 60*S, 670*S, 300*S], fill=(130, 90, 60), outline=BLACK, width=6*S)
        d.rounded_rectangle([420*S, -110*S, 600*S, 0], 8*S, fill=(40, 40, 50), outline=BLACK, width=5*S)
        d.rectangle([500*S, -20*S, 520*S, 0], fill=(40, 40, 50))
    paste(img, sprite('desk', 700, 300, fn), x, y, sc)

def phone(lines):
    key = ('phone', tuple(lines))
    if key in R._sc: return R._sc[key]
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 360*S, 640*S], 50*S, fill=(25, 25, 30), outline=BLACK, width=6*S)
        d.rounded_rectangle([20*S, 40*S, 340*S, 600*S], 30*S, fill=WHITE)
        d.text((60*S, 90*S), 'MA BANQUE', font=font(ANTON, 40*S), fill=(30, 60, 140))
        d.text((60*S, 180*S), 'Solde', font=font(ANTON, 34*S), fill=(120, 120, 120))
        d.text((60*S, 230*S), lines[0], font=font(ANTON, 96*S), fill=(220, 40, 40))
        d.text((60*S, 380*S), lines[1], font=font(ANTON, 30*S), fill=(90, 90, 90))
    im = R.sprite(key, 360, 640, fn)
    return im

def sniff(img, lt, x, y):
    dr = ImageDraw.Draw(img)
    for i in range(3):
        ph = (lt * 1.5 + i / 3) % 1
        xx = x - ph * 120
        dr.arc([xx - 30, y - 20 - i * 25, xx + 30, y + 20 - i * 25], 200, 340, fill=(80, 80, 90), width=6)

def stamp(txt, col=(220, 30, 40)):
    key = ('stamp', txt)
    if key in R._sc: return R._sc[key]
    f = font(LUCK, 120)
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10))); tw = int(tmp.textlength(txt, font=f))
    im = Image.new('RGBA', (tw + 80, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, tw + 74, 194], 20, outline=col, width=12)
    d.text((40, 30), txt, font=f, fill=col)
    R._sc[key] = im
    return im

# ---- Entretien ----
def sc_e_hook(img, lt, d):
    img.alpha_composite(bgy('bureau'))
    L0 = B.CFG.get('lean', 1.9)
    lean = ease_out(clamp((lt - L0) / 0.5))
    pcs(img, character(RECRU, 'normal' if lt < L0 else 'shock', 'down', 'glasses'), 720 - lean * 60, 1080, 1.0, rot=lean * 10, sq=sq(lt))
    desk(img, 640, 1350, 1.0)
    pcs(img, character(TURQ, B2.mood_for('x', lt, 'normal', 1), 'down'), 280, 1180, 1.1, sq=sq(lt, ph=0.3))
    if lean > 0.3: sniff(img, lt, 560, 840)
    dp(img, text_sprite('POV :', 90, WHITE, 12), 540, 340)
    dp(img, text_sprite("ENTRETIEN D'EMBAUCHE", 84, YELLOW, 12), 540, 470)

def sc_e_ask(img, lt, d):
    img.alpha_composite(bgy('bureau'))
    pcs(img, character(RECRU, mood_for('recru', lt, 'shock'), 'point', 'glasses'), 700, 1080, 1.0, sq=sq(lt))
    desk(img, 640, 1350, 1.0)
    pcs(img, character(TURQ, 'normal', 'down'), 280, 1180, 1.1)
    dp(img, bubble('Vous sentez le succès. Un flacon à 300 euros ?', 56, 560, tail='right'), 600, 560, pop(lt, -0.1))

def sc_e_rep(img, lt, d):
    img.alpha_composite(background('burst'))
    pcs(img, character(TURQ, 'proud', 'hip'), 360, 1170, 1.15, sq=sq(lt))
    paste(img, bottle(), 760, 1000 + bob(lt, 2, 10), 1.0 * pop(lt, 0, 0.3), rot=math.sin(lt * 3) * 5)
    dp(img, panel(['NON.', 'UNE DÉCANTE À 100 EUROS'], YELLOW, 70), 540, 470, pop(lt, -0.1), rot=-3)

def sc_e_hire(img, lt, d):
    img.alpha_composite(bgy('bureau'))
    pcs(img, character(RECRU, mood_for('recru', lt, 'happy'), 'up', 'glasses'), 700, 1080, 1.0, sq=sq(lt, 3, 0.05))
    desk(img, 640, 1350, 1.0)
    pcs(img, character(TURQ, 'proud', 'up'), 280, 1180, 1.1, sq=sq(lt, 3, 0.05))
    dp(img, bubble('Embauché. Vous savez gérer un budget.', 58, 560, tail='right'), 600, 520, pop(lt, -0.1))
    if lt > B.CFG.get('stamp', 0.6): dp(img, stamp('EMBAUCHÉ'), 540, 860, 1.4 - 0.4 * ease_out(clamp((lt - B.CFG.get('stamp', 0.6)) / 0.15)), rot=-12)

# ---- Maman ----
def sc_m_hook(img, lt, d):
    img.alpha_composite(background('salon'))
    pcs(img, character(TURQ, B2.mood_for('x', lt, 'proud', 1), 'down'), 300, 1170, 1.1, sq=sq(lt))
    paste(img, LX.goldbottle(), 520, 950, 0.6, rot=-10)
    paste(img, panel(['300 EUROS'], (255, 90, 90), 52), 600, 760, 1.0, rot=10)
    pcs(img, character(MOM, 'normal' if lt < 1.0 else 'shock', 'down', 'bun'), 800, 1170, 1.1, sq=sq(lt, ph=0.3))
    dp(img, text_sprite('POV :', 90, WHITE, 12), 540, 340)
    dp(img, text_sprite('TA MÈRE VOIT TON PARFUM', 80, YELLOW, 12), 540, 470)

def sc_m_cri(img, lt, d):
    img.alpha_composite(background('salon'))
    shake = math.sin(lt * 50) * 8
    pcs(img, character(MOM, mood_for('mom', lt, 'shock'), 'up', 'bun'), 700 + shake, 1150, 1.25, sq=sq(lt, 4, 0.05))
    pcs(img, character(TURQ, 'shock', 'down'), 280, 1180, 1.0)
    dp(img, bubble("300 euros pour un parfum ?! T'es malade ?", 60, 540, tail='right'), 600, 560, pop(lt, -0.1), rot=math.sin(lt * 9) * 2)

def sc_m_rep(img, lt, d):
    img.alpha_composite(background('burst'))
    pcs(img, character(TURQ, 'proud', 'hip'), 360, 1170, 1.15, sq=sq(lt))
    paste(img, bottle(), 760, 1000 + bob(lt, 2, 10), 1.0 * pop(lt, 0, 0.3), rot=math.sin(lt * 3) * 5)
    dp(img, panel(['DÉCANTE : 100 EUROS', 'MÊME ODEUR'], YELLOW, 70), 540, 470, pop(lt, -0.1), rot=-3)

def sc_m_fin(img, lt, d):
    img.alpha_composite(background('salon'))
    pcs(img, character(MOM, mood_for('mom', lt, 'love'), 'hug', 'bun'), 680, 1160, 1.15, sq=sq(lt))
    pcs(img, character(TURQ, 'shock', 'down'), 300, 1170, 1.1)
    for i in range(4):
        ph = (lt * 0.9 + i / 4) % 1
        paste(img, heart(80), 680 + math.sin(i * 3 + lt * 2) * 160, 900 - ph * 400, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    dp(img, bubble('Bon... prends-en un pour moi aussi.', 60, 540, tail='right'), 600, 560, pop(lt, -0.1))

# ---- Paie ----
def sc_p_hook(img, lt, d):
    img.alpha_composite(LX.bgx('boutique'))
    pcs(img, character(POTE, 'happy', 'up'), 330, 1170, 1.15, sq=sq(lt))
    paste(img, LX.goldbottle(), 600, 820, 0.8, rot=math.sin(lt * 4) * 4)
    for i in range(6):
        ph = (lt * 0.7 + i / 6) % 1
        paste(img, LX.banknote(), 150 + i * 150, 1500 - ph * 900, 0.9, rot=math.sin(i + lt * 4) * 25, alpha=clamp(1.4 - ph))
    dp(img, text_sprite('POV :', 90, WHITE, 12), 540, 340)
    dp(img, text_sprite('LE JOUR DE PAIE', 110, YELLOW, 14), 540, 470)

def sc_p_banque(img, lt, d):
    img.alpha_composite(LX.bgx('cuisine'))
    pcs(img, character(POTE, 'shock' if lt > 0.6 else 'normal', 'down'), 300, 1170, 1.1, sq=sq(lt, 4, 0.04))
    paste(img, phone(['3,12 €', 'Le 2 du mois']), 740, 1030, pop(lt, 0.1, 0.3), rot=-6)
    dp(img, text_sprite('LE 2 DU MOIS...', 110, (255, 80, 60), 14), 540, 470, pop(lt, -0.1))

for n, f in list(globals().items()):
    if n[:5] in ('sc_e_', 'sc_m_', 'sc_p_'): R.SCENES[n[3:]] = f
R.TITLES.update({'e_hook': 'LUXE VS DÉCANTE', 'e_ask': 'LE RECRUTEUR', 'e_rep': 'LA RÉPONSE', 'e_hire': 'LE VERDICT',
                 'm_hook': 'LUXE VS DÉCANTE', 'm_cri': 'MAMAN', 'm_rep': 'LA RÉPONSE', 'm_fin': 'LE VERDICT',
                 'p_hook': 'LUXE VS DÉCANTE', 'p_banque': 'LUI', 'l_decante': 'LUI', 'l_chute': 'PENDANT CE TEMPS'})
R.KEY |= {'ENTRETIEN', "D'EMBAUCHE.", 'RENIFLE.', 'SUCCÈS.', 'EUROS', 'DÉCANTE', 'BALLES.', 'EMBAUCHÉ.', 'BUDGET.', 'MÈRE', 'MALADE', 'MAMAN.', 'PAIE.', 'DOUZE.', 'VIVRE.', 'CINQ', 'TOI.'}

# ---- Bianco Latte (viral) ----
def bianco():
    def fn(d, S, im):
        d.rounded_rectangle([110*S, 0, 190*S, 70*S], 12*S, fill=(220, 190, 120), outline=BLACK, width=6*S)
        d.rounded_rectangle([40*S, 65*S, 260*S, 440*S], 50*S, fill=(250, 245, 235), outline=BLACK, width=7*S)
        d.rounded_rectangle([65*S, 90*S, 92*S, 410*S], 12*S, fill=WHITE)
        d.rounded_rectangle([70*S, 200*S, 230*S, 320*S], 12*S, fill=(240, 228, 205), outline=BLACK, width=4*S)
        d.text((88*S, 215*S), 'BIANCO', font=font(ANTON, 40*S), fill=(120, 90, 50))
        d.text((100*S, 262*S), 'LATTE', font=font(ANTON, 40*S), fill=(120, 90, 50))
    return R.sprite('bianco', 300, 450, fn)

def hud(img, lt, clock, count):
    dp(img, panel(['🕒 ' + clock if False else clock], YELLOW, 56), 170, 250, 1.0)
    c = panel(['COMPLIMENTS : ' + str(count)], (255, 120, 170), 48)
    dp(img, c, 680, 250, 1.0)

def hearts_burst(img, lt, n, cx, cy, spread=300):
    for i in range(n):
        ph = (lt * 0.9 + i / n) % 1
        paste(img, heart(70), cx + math.sin(i * 2.7 + lt * 2) * spread, cy - ph * 450, 0.5 + ph * 0.5, alpha=clamp(1.3 - ph))

def sc_bl_hook(img, lt, d):
    img.alpha_composite(background('bathroom'))
    pcs(img, character(TURQ, B2.mood_for('x', lt, 'proud', 1), 'spray'), 420, 1180, 1.2, sq=sq(lt))
    paste(img, bianco(), 760, 980 + bob(lt, 2, 8), 0.7, rot=20)
    dr = ImageDraw.Draw(img)
    for i in range(12):
        ph = (lt * 1.6 + i / 12) % 1
        x = 700 - ph * 200; y = 880 + math.sin(i * 7) * 50 * ph; r = 8 + ph * 16
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 235, int(200 * (1 - ph))))
    dp(img, text_sprite('LE PARFUM LE PLUS', 84, WHITE, 12), 540, 400)
    dp(img, text_sprite('VIRAL DE TIKTOK', 110, YELLOW, 14), 540, 515)
    dp(img, panel(['24H POUR TESTER'], (255, 120, 170), 60), 540, 660, pop(lt, 1.2))
    hud(img, lt, '07:59', 0)

def sc_bl_bus(img, lt, d):
    img.alpha_composite(RF.bgx('bus'))
    pcs(img, character((200, 120, 230), 'love', 'down'), 800, 1200, 0.95, sq=sq(lt, ph=0.4))
    pcs(img, character(TURQ, 'proud', 'down'), 420, 1170, 1.1, sq=sq(lt))
    if lt > 1.2: hearts_burst(img, lt, 3, 800, 900, 120)
    hud(img, lt, '08:00', 1 if lt > 1.3 else 0)

def sc_bl_taf(img, lt, d):
    img.alpha_composite(bgy('bureau'))
    for i, (x, col) in enumerate(((180, (250, 170, 40)), (880, (230, 80, 80)), (700, (200, 120, 230)))):
        pcs(img, character(col, 'love', 'down', 'glasses' if i == 1 else None), x, 1220, 0.85, sq=sq(lt, ph=i * 0.3))
    pcs(img, character(TURQ, 'proud', 'hip'), 420, 1170, 1.1, sq=sq(lt))
    hearts_burst(img, lt, 5, 540, 900, 350)
    hud(img, lt, '12:00', min(5, 1 + int(lt * 4)))

def sc_bl_soir(img, lt, d):
    img.alpha_composite(background('purple'))
    pcs(img, character(TURQ, 'shock', 'up'), 540, 1150, 1.25, sq=sq(lt, 4, 0.06))
    hearts_burst(img, lt, 12, 540, 1000, 420)
    n = 6 + int(lt * 37)
    hud(img, lt, '18:00', n if lt < 1.2 else '99+')
    dp(img, text_sprite("J'ARRIVE PLUS À COMPTER", 80, YELLOW, 12), 540, 480, pop(lt, 0.6))

def sc_bl_girl(img, lt, d):
    img.alpha_composite(DT_bg('cafe'))
    pcs(img, character(TURQ, 'proud', 'down'), 330, 1160, 1.1, sq=sq(lt))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'down', 'bow'), 760, 1160, 1.1, sq=sq(lt, ph=0.4))
    hearts_burst(img, lt, 4, 760, 900, 140)
    dp(img, bubble("Attends... tu sens le lait vanillé ! C'est quoi ?", 56, 540, tail='right'), 600, 620, pop(lt, -0.1))
    hud(img, lt, '21:00', '99+')

def sc_bl_end(img, lt, d):
    img.alpha_composite(background('burst'))
    paste(img, bianco(), 540, 1000 + bob(lt, 2, 12), 1.5 * pop(lt, -0.1, 0.3), rot=math.sin(lt * 3) * 4)
    for i, (x, y) in enumerate([(200, 760), (880, 700), (230, 1260), (860, 1300)]):
        paste(img, sparkle(80), x, y, 0.6 + 0.4 * math.sin(lt * 6 + i))
    dp(img, text_sprite('BIANCO LATTE', 130, WHITE, 16), 540, 420, pop(lt, -0.1))
    dp(img, panel(['DISPO CHEZ AMD PARFUM'], YELLOW, 64), 540, 1450, pop(lt, 0.8))

import date as DTm
import refoule as RF
def DT_bg(k): return DTm.bg_extra(k)
for n, f in list(globals().items()):
    if n.startswith('sc_bl_'): R.SCENES[n[3:]] = f
R.TITLES.update({'bl_hook': 'TEST 24H', 'bl_bus': '08:00', 'bl_taf': '12:00', 'bl_soir': '18:00', 'bl_girl': '21:00', 'bl_end': 'LE VERDICT'})
R.KEY |= {'VIRAL', 'TIKTOK', 'BIANCO', 'LATTE.', 'BUS...', 'COMPLIMENT.', 'TAF...', 'CINQ.', 'COMPTER.', 'VANILLÉ', 'AMD', 'PARFUM.'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); B.CFG.update(cfg.get('cfg', {})); B.TL[:] = cfg['timeline']
    B.POST.append(lambda c: c.alpha_composite(ST.vignette())); R.SUBBOX = True
    B.ORIG.update(R.SCENES)
    for e in B.TL: R.SCENES[e[2]] = B.make_wrapper(e[2], B.ORIG[e[2]])
    tl = [e[:3] for e in B.TL]
    if sys.argv[2] == 'preview': R.render(tl, cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else: sys.exit(R.render(tl, cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
