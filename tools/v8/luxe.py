import sys, json, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v3'); sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); sys.path.insert(0, '/home/claude/amd-videos/tools/v5'); sys.path.insert(0, '/home/claude/amd-videos/tools/v6'); sys.path.insert(0, '/home/claude/amd-videos/tools/v7')
import render as R
from render import *
import bise as B
from bise import dp, CRUSH, POTE
import bise2 as B2
from bise2 import pcs, sq, mood_for
import style2 as ST
import date as DT
character = ST.character2

def bgx(kind):
    if kind in R._bg: return R._bg[kind]
    S = 2
    im = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def Rr(x0, y0, x1, y1, fill, w=0, r=0):
        d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], r*S, fill=fill, outline=BLACK if w else None, width=w*S)
    if kind == 'boutique':
        Rr(0, 0, W, H, (35, 25, 45))
        for x in range(0, W, 270): Rr(x + 20, 200, x + 250, 1320, (55, 40, 65), 0, 10)
        for y in (420, 720, 1020):
            Rr(0, y, W, y + 22, (200, 160, 70))
            for x in range(60, W, 160): Rr(x, y - 90, x + 60, y, (230, 190, 90), 4, 10)
        for x in (200, 540, 880):
            d.polygon([x*S, 0, (x - 120)*S, 600*S, (x + 120)*S, 600*S], fill=(255, 240, 200, 40))
        Rr(0, 1320, W, H, (60, 45, 70))
        d.text((300*S, 90*S), 'LUXE', font=font(LUCK, 120*S), fill=(230, 190, 90))
    elif kind == 'cuisine':
        Rr(0, 0, W, H, (250, 235, 200))
        for x in range(0, W, 90):
            for y in range(700, 1330, 90): Rr(x, y, x + 90, y + 90, (235, 225, 205), 2)
        Rr(0, 1330, W, H, (150, 110, 80))
        Rr(120, 260, 420, 600, WHITE, 6, 10)
        d.text((175*S, 280*S), 'MARS', font=font(LUCK, 80*S), fill=(220, 50, 50))
        for i in range(4):
            for j in range(5): Rr(150 + j * 52, 400 + i * 45, 190 + j * 52, 435 + i * 45, (230, 230, 230))
        Rr(600, 300, 980, 650, (150, 200, 230), 6, 10)
    im = im.resize((W, H), Image.LANCZOS); R._bg[kind] = im
    return im

def goldbottle():
    def fn(d, S, im):
        d.rounded_rectangle([110*S, 0, 190*S, 60*S], 10*S, fill=(40, 30, 20), outline=BLACK, width=5*S)
        d.rounded_rectangle([40*S, 55*S, 260*S, 420*S], 40*S, fill=(240, 195, 80), outline=BLACK, width=7*S)
        d.rounded_rectangle([65*S, 80*S, 95*S, 390*S], 12*S, fill=(255, 235, 160))
        d.rounded_rectangle([70*S, 200*S, 230*S, 300*S], 10*S, fill=(30, 25, 20), outline=BLACK, width=4*S)
        d.text((95*S, 220*S), 'LUXE', font=font(ANTON, 48*S), fill=(240, 195, 80))
    return sprite('goldbottle', 300, 430, fn)

def pasta():
    def fn(d, S, im):
        d.chord([0, 0, 220*S, 160*S], 0, 180, fill=(240, 240, 245), outline=BLACK, width=6*S)
        for i in range(7): d.arc([(20 + i * 22)*S, 30*S, (80 + i * 22)*S, 110*S], 180, 360, fill=(250, 220, 120), width=7*S)
    return sprite('pasta', 220, 170, fn)

def banknote():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 120*S, 60*S], 8*S, fill=(120, 200, 140), outline=BLACK, width=4*S)
        d.text((46*S, 2*S), '€', font=font(ANTON, 46*S), fill=(30, 90, 50))
    return sprite('note', 120, 60, fn)

def sc_l_intro(img, lt, d):
    top = background('street').crop((0, 560, W, 1520)).resize((W, 960))
    bot = background('park').crop((0, 560, W, 1520)).resize((W, 960))
    img.paste(top, (0, 0)); img.paste(bot, (0, 960))
    pcs(img, character(POTE, B2.mood_for('x', lt, 'happy'), 'down'), 340, 660, 0.75, sq=sq(lt))
    paste(img, goldbottle(), 700, 560, 0.7, rot=math.sin(lt * 3) * 5)
    pcs(img, character(TURQ, B2.mood_for('x', lt, 'proud', 1), 'down'), 340, 1500, 0.75, sq=sq(lt, ph=0.3))
    paste(img, bottle(), 700, 1390, 0.7, rot=-math.sin(lt * 3) * 5)
    dr = ImageDraw.Draw(img); dr.rectangle([0, 945, W, 975], fill=YELLOW, outline=BLACK, width=6)
    dp(img, text_sprite('LUI', 90, WHITE, 12), 150, 260); dp(img, text_sprite('LUI', 90, WHITE, 12), 150, 1220)
    dp(img, text_sprite('POV : 2 POTES, MÊME PARFUM', 70, YELLOW, 10), 540, 960)

def sc_l_luxe(img, lt, d):
    img.alpha_composite(bgx('boutique'))
    pcs(img, character(POTE, 'happy', 'up'), 330, 1170, 1.15, sq=sq(lt))
    paste(img, goldbottle(), 590, 820, 0.8 * pop(lt, 0.0, 0.3), rot=math.sin(lt * 4) * 4)
    dr = ImageDraw.Draw(img)
    L = int(clamp(lt / 1.6) * 700)
    dr.rectangle([760, 900, 880, 900 + L], fill=WHITE, outline=BLACK, width=4)
    for y in range(930, 900 + L, 50): dr.line([775, y, 865, y], fill=(150, 150, 150), width=5)
    dr.rounded_rectangle([700, 820, 940, 920], 12, fill=(80, 80, 90), outline=BLACK, width=6)
    dr.text((745, 830), '€€€€', font=font(ANTON, 64), fill=(120, 255, 140))
    dp(img, text_sprite('LE FLACON DE LUXE', 100, (240, 195, 80), 14), 540, 420, pop(lt, -0.2))

def sc_l_pates(img, lt, d):
    img.alpha_composite(bgx('cuisine'))
    pcs(img, character(POTE, 'gene' if int(lt * 2) % 2 else 'normal', 'hug'), 540, 1170, 1.15, sq=sq(lt, 3, 0.04))
    paste(img, pasta(), 540, 1150, 1.0)
    for i in range(3):
        ph = (lt * 0.8 + i / 3) % 1
        x = 300 + i * 220 + math.sin(lt * 6 + i) * 40; y = 1000 - ph * 500
        dr = ImageDraw.Draw(img)
        dr.ellipse([x - 22, y - 12, x - 2, y + 12], fill=(200, 190, 170), outline=BLACK, width=3)
        dr.ellipse([x + 2, y - 12, x + 22, y + 12], fill=(200, 190, 170), outline=BLACK, width=3)
    dp(img, text_sprite("PÂTES JUSQU'EN MARS", 96, YELLOW, 14), 540, 760, pop(lt, -0.2), rot=-3)

def sc_l_decante(img, lt, d):
    img.alpha_composite(background('burst'))
    pcs(img, character(TURQ, 'proud', 'hip'), 360, 1170, 1.15, sq=sq(lt))
    paste(img, bottle(), 760, 1000 + bob(lt, 2, 10), 1.0 * pop(lt, 0, 0.3), rot=math.sin(lt * 3) * 5)
    for i in range(7):
        ph = (lt * 0.7 + i / 7) % 1
        paste(img, banknote(), 120 + i * 140, 1500 - ph * 900, 0.9, rot=math.sin(i + lt * 4) * 25, alpha=clamp(1.4 - ph))
    dp(img, text_sprite('LA DÉCANTE', 120, WHITE, 14), 540, 400, pop(lt, -0.2))
    if lt > B.CFG.get('meme', 1.2): dp(img, panel(['MÊME ODEUR'], YELLOW, 84), 540, 580, pop(lt, B.CFG.get('meme', 1.2)), rot=-3)

def sc_l_date(img, lt, d):
    img.alpha_composite(DT.bg_extra('cafe'))
    DT.table(img, 540, 1330, 1.15)
    pcs(img, character(TURQ, 'proud', 'down'), 330, 1160, 1.1, sq=sq(lt))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'down', 'bow'), 750, 1160, 1.1, sq=sq(lt, ph=0.4))
    for i in range(5):
        ph = (lt * 0.9 + i / 5) % 1
        paste(img, heart(80), 540 + math.sin(i * 4 + lt * 2) * 300, 950 - ph * 450, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    if lt < B.CFG.get('tsb', 1.5): dp(img, text_sprite('IL INVITE SA CRUSH', 100, YELLOW, 14), 540, 420, pop(lt, -0.2))
    else: dp(img, bubble('Tu sens trop bon !', 72, 540, tail='right'), 640, 600, pop(lt, B.CFG.get('tsb', 1.5)))

def sc_l_chute(img, lt, d):
    img.alpha_composite(bgx('cuisine'))
    pcs(img, character(POTE, mood_for('pote', lt, 'normal'), 'point'), 540, 1170, 1.25, sq=sq(lt, 3, 0.05))
    paste(img, pasta(), 380, 1330, 0.8)
    dp(img, bubble('Frère... tu me prêtes 10 balles ?', 64, 560, tail='left'), 560, 560, pop(lt, -0.1))

for n, f in list(globals().items()):
    if n.startswith('sc_l_'): R.SCENES[n[3:]] = f
R.TITLES.update({'l_intro': 'LUXE VS DÉCANTE', 'l_luxe': 'LUI', 'l_pates': 'LUI', 'l_decante': 'LUI', 'l_date': 'LE BONUS', 'l_chute': 'PENDANT CE TEMPS'})
R.KEY |= {'POV', 'POV :', 'PARFUM.', 'LUXE...', 'PÂTES', 'MARS.', 'IMAGINATION', 'DÉCANTE.', 'ODEUR.', 'CRUSH.', 'BON !', 'BALLES ?', 'DIX'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); B.CFG.update(cfg.get('cfg', {})); B.TL[:] = cfg['timeline']
    B.POST.append(lambda c: c.alpha_composite(ST.vignette())); R.SUBBOX = True
    B.ORIG.update(R.SCENES)
    for e in B.TL: R.SCENES[e[2]] = B.make_wrapper(e[2], B.ORIG[e[2]])
    tl = [e[:3] for e in B.TL]
    if sys.argv[2] == 'preview': R.render(tl, cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else: sys.exit(R.render(tl, cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
