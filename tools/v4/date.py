import sys, json, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v3')
import render as R
from render import *

def bg_extra(kind):
    if kind in R._bg: return R._bg[kind]
    S = 2
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def Rr(x0, y0, x1, y1, fill, w=0, r=0):
        if r: d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], r*S, fill=fill, outline=BLACK if w else None, width=w*S)
        else: d.rectangle([x0*S, y0*S, x1*S, y1*S], fill=fill, outline=BLACK if w else None, width=w*S)
    if kind == 'cafe':
        Rr(0, 0, W, H, (235, 200, 160))
        for xx in range(0, W, 120): Rr(xx, 0, xx + 60, 1330, (225, 188, 148))
        Rr(0, 1330, W, H, (120, 80, 55))
        for yy in range(1330, H, 90): d.line([0, yy*S, W*S, yy*S], fill=(100, 65, 45), width=4*S)
        Rr(120, 300, 520, 760, (170, 220, 245), 10, 10); d.line([320*S, 300*S, 320*S, 760*S], fill=BLACK, width=8*S); d.line([120*S, 530*S, 520*S, 530*S], fill=BLACK, width=8*S)
        Rr(620, 320, 980, 700, (50, 60, 55), 10, 10)
        f = font(LUCK, 48*S); d.text((660*S, 350*S), 'MENU', font=f, fill=(250, 250, 250))
        f2 = font(LUCK, 34*S)
        for i, t in enumerate(['CAFÉ  2€', 'CRÊPE  4€', 'MILKSHAKE  5€']): d.text((660*S, (430 + i * 75)*S), t, font=f2, fill=(250, 220, 120))
        for lx in (250, 690):
            d.line([lx*S, 0, lx*S, 150*S], fill=BLACK, width=5*S)
            d.chord([(lx - 70)*S, 130*S, (lx + 70)*S, 230*S], 180, 360, fill=(250, 200, 80), outline=BLACK, width=5*S)
    elif kind == 'terrasse':
        Rr(0, 0, W, H, (120, 130, 150))
        Rr(0, 0, W, 1330, (150, 160, 180))
        Rr(80, 250, 1000, 1330, (200, 170, 140), 8)
        Rr(160, 420, 920, 1000, (60, 70, 80), 8, 10)
        Rr(60, 220, 1020, 330, (200, 60, 60), 8)
        for xx in range(60, 1020, 120): d.polygon([xx*S, 330*S, (xx + 120)*S, 330*S, (xx + 60)*S, 390*S], fill=(240, 240, 240), outline=BLACK)
        d.text((380*S, 520*S), 'CAFÉ', font=font(LUCK, 110*S), fill=(250, 220, 120))
        Rr(0, 1330, W, H, (110, 110, 120))
    im = im.resize((W, H), Image.LANCZOS); R._bg[kind] = im
    return im

def table(img, x, y, sc=1.0):
    def fn(d, S, im):
        d.rounded_rectangle([20*S, 20*S, 380*S, 70*S], 20*S, fill=(240, 240, 240), outline=BLACK, width=6*S)
        d.rectangle([180*S, 70*S, 220*S, 250*S], fill=(80, 80, 90), outline=BLACK, width=5*S)
        d.rounded_rectangle([110*S, 240*S, 290*S, 265*S], 10*S, fill=(80, 80, 90), outline=BLACK, width=5*S)
        d.rounded_rectangle([60*S, -30*S, 110*S, 25*S], 6*S, fill=(255, 250, 240), outline=BLACK, width=4*S)
        d.rounded_rectangle([290*S, -40*S, 335*S, 25*S], 6*S, fill=(250, 150, 170), outline=BLACK, width=4*S)
    paste(img, sprite('table', 400, 280, fn), x, y, sc)

CRUSH = (255, 120, 170)
WAITER = (245, 245, 245)

def sc_date_hook(img, lt, d):
    img.alpha_composite(bg_extra('cafe'))
    pc(img, character(TURQ, 'happy', 'down'), 330, 1160 + bob(lt), 1.1)
    pc(img, character(CRUSH, 'happy', 'down', 'bow'), 750, 1160 + bob(lt + 1), 1.1)
    table(img, 540, 1330, 1.15)
    if lt < 1.85:
        paste(img, text_sprite('ELLE A DIT OUI', 110, YELLOW, 14), 540, 470, pop(lt, -0.4), rot=math.sin(lt * 6) * 2)
        for i in range(3):
            ph = (lt * 0.8 + i / 3) % 1
            paste(img, heart(70), 540 + (i - 1) * 150, 900 - ph * 250, 0.7 + ph * 0.4, alpha=clamp(1.3 - ph))
    else:
        paste(img, panel(['CHRONO : 03:00'], WHITE, 80), 540, 470, pop(lt, 1.85))

def sc_date_fuite(img, lt, d):
    img.alpha_composite(bg_extra('cafe'))
    lean = ease_out(clamp(lt / 0.5))
    flee = ease_out(clamp((lt - 1.15) / 0.7))
    R.draw_aura(img, lt, 380, 1060, 0.85)
    table(img, 560, 1330, 1.15)
    pc(img, character(TURQ, 'happy' if lt < 1.15 else 'shock', 'down'), 330 + lean * 60, 1160, 1.1, rot=-lean * 8)
    pc(img, character(CRUSH, 'gene' if lt > 0.5 else 'happy', 'nose' if lt > 0.5 else 'down', 'bow'), 760 + flee * 420, 1160 - abs(math.sin(lt * 12)) * 20 * flee, 1.1)
    if lt > 1.2: paste(img, text_sprite('ELLE CHANGE DE TABLE', 82, YELLOW, 12), 540, 470, pop(lt, 1.2))

def sc_serveur(img, lt, d):
    img.alpha_composite(bg_extra('terrasse'))
    dr = ImageDraw.Draw(img)
    for i in range(50):
        x = (i * 97 + lt * 80) % W; y = ((lt * 1200 + i * 131) % H)
        dr.line([x, y, x - 8, y + 40], fill=(180, 200, 230), width=5)
    R.draw_aura(img, lt, 330, 1080, 0.75)
    table(img, 330, 1360, 0.9)
    pc(img, character(TURQ, 'shock', 'down'), 330, 1190, 1.0)
    pc(img, character(WAITER, 'happy', 'point').transpose(Image.FLIP_LEFT_RIGHT), 790, 1170 + bob(lt), 1.1)
    if lt < 1.3: paste(img, bubble('Je vous mets en terrasse ?', 58, 520, tail='right'), 650, 600, pop(lt, 0.05))
    else: paste(img, bubble('TOUT SEUL ?', 80, 520, tail='right'), 650, 600, pop(lt, 1.3), rot=math.sin(lt * 8) * 3)

def sc_date2(img, lt, d):
    img.alpha_composite(bg_extra('cafe'))
    close = ease_out(clamp(lt / 1.6))
    table(img, 540, 1330, 1.15)
    pc(img, character(TURQ, 'proud', 'down'), 330, 1160, 1.1)
    pc(img, character(CRUSH, 'love', 'down', 'bow'), 760 - close * 230, 1160 + bob(lt), 1.1)
    for i in range(5):
        ph = (lt * 0.9 + i / 5) % 1
        paste(img, heart(80), 540 + math.sin(i * 4 + lt * 2) * 260, 950 - ph * 450, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    paste(img, text_sprite('DEUXIÈME DATE', 110, YELLOW, 14), 540, 470, pop(lt, 0.05))

def sc_verdict(img, lt, d, split=None):
    img.alpha_composite(bg_extra('cafe'))
    split = CFG.get('split', 2.0)
    # pote in background with aura
    R.draw_aura(img, lt, 880, 950, 0.55)
    pc(img, character((250, 170, 40), 'happy' if lt < split else 'normal', 'down'), 880, 1000, 0.7)
    table(img, 480, 1330, 1.15)
    pc(img, character(TURQ, 'proud', 'down'), 280, 1160, 1.1)
    pc(img, character(CRUSH, 'love' if lt < split else 'gene', 'down' if lt < split else 'point', 'bow'), 600, 1160 + bob(lt), 1.1)
    if lt < split: paste(img, bubble("Tu sens trop bon ! C'est quoi ton parfum ?", 54, 540, tail='right'), 560, 560, pop(lt, 0.05))
    else: paste(img, bubble('Par contre ton pote derrière... il pue.', 56, 540, tail='right'), 560, 560, pop(lt, split))

def sc_quoi(img, lt, d):
    img.alpha_composite(bg_extra('cafe'))
    z = 1.6 + 0.4 * ease_out(clamp(lt / 0.25))
    shake = math.sin(lt * 60) * 8
    R.draw_aura(img, lt, 540, 1000, 1.1)
    pc(img, character((250, 170, 40), 'shock', 'up'), 540 + shake, 1080, z)
    paste(img, text_sprite('QUOI ?!', 200, YELLOW, 18), 540, 440, pop(lt, 0.0, 0.2), rot=math.sin(lt * 20) * 4)

CFG = {}
for n, f in list(globals().items()):
    if n.startswith('sc_'): R.SCENES[n[3:]] = f
R.TITLES.update({'date_hook': 'LE DATE', 'date_fuite': 'ALERTE ODEUR', 'serveur': 'LE SERVEUR', 'date2': 'LE RETOUR', 'verdict': 'LE VERDICT', 'quoi': 'LE VERDICT'})
R.KEY |= {'CRUSH', 'DATE.', 'TROIS', 'MINUTES.', 'TABLE.', 'TERRASSE', 'SEUL', 'PSCHITTS', 'RESTE,', 'SOURIT.', 'PUE.', 'QUOI', 'BON', 'PARFUM', 'IMAGINATION,', 'DÉCANTE.', 'COU,', 'POIGNETS.'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); CFG.update(cfg.get('cfg', {})); R.PUNCH = True
    if sys.argv[2] == 'preview':
        R.render(cfg['timeline'], cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else:
        sys.exit(R.render(cfg['timeline'], cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
