import sys, json, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v3'); sys.path.insert(0, '/home/claude/amd-videos/tools/v4')
import render as R
from render import *
import date as DT

def bgx(kind):
    if kind in R._bg: return R._bg[kind]
    S = 2
    im = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def Rr(x0, y0, x1, y1, fill, w=0, r=0):
        if r: d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], r*S, fill=fill, outline=BLACK if w else None, width=w*S)
        else: d.rectangle([x0*S, y0*S, x1*S, y1*S], fill=fill, outline=BLACK if w else None, width=w*S)
    if kind == 'bus':
        Rr(0, 0, W, H, (215, 225, 235))
        Rr(0, 1350, W, H, (90, 95, 110))
        for i, x in enumerate((40, 390, 740)):
            Rr(x, 260, x + 300, 700, (180, 215, 245), 10, 16)
            Rr(x + 20, 280, x + 280, 680, (205, 230, 250))
        Rr(0, 180, W, 210, (250, 200, 60), 6)
        for x in range(60, W, 160):
            d.line([x*S, 210*S, x*S, 330*S], fill=(120, 120, 130), width=6*S); d.ellipse([(x - 22)*S, 325*S, (x + 22)*S, 370*S], outline=(120, 120, 130), width=6*S)
        for x in (90, 470, 850):
            Rr(x - 80, 1120, x + 80, 1360, (60, 110, 200), 6, 20)
    elif kind == 'busfront':
        Rr(0, 0, W, H, (215, 225, 235))
        Rr(0, 1350, W, H, (90, 95, 110))
        Rr(60, 220, 1020, 760, (160, 205, 240), 10, 30)
        Rr(80, 240, 1000, 740, (190, 225, 250))
        d.text((300*S, 300*S), 'LIGNE 92', font=font(LUCK, 90*S), fill=(250, 200, 60), stroke_width=4*S, stroke_fill=BLACK)
        d.ellipse([560*S, 900*S, 860*S, 1200*S], outline=BLACK, width=18*S)
        d.line([710*S, 1050*S, 710*S, 900*S], fill=BLACK, width=14*S)
        Rr(200, 1050, 460, 1360, (60, 110, 200), 6, 20)
    elif kind == 'lift':
        Rr(0, 0, W, H, (200, 195, 185))
        Rr(0, 1350, W, H, (150, 140, 130))
        Rr(190, 300, 890, 1360, (170, 175, 185), 10)
        Rr(230, 340, 850, 1350, (225, 228, 235), 6)
        Rr(460, 150, 620, 260, (30, 30, 35), 6, 10)
        d.text((485*S, 160*S), '12', font=font(LUCK, 80*S), fill=(255, 80, 60))
        Rr(900, 700, 1060, 900, (40, 160, 80), 6, 10)
        d.text((915*S, 720*S), 'ESC.', font=font(LUCK, 44*S), fill=WHITE)
        d.polygon([940*S, 800*S, 1030*S, 800*S, 1030*S, 880*S], fill=WHITE)
    im = im.resize((W, H), Image.LANCZOS); R._bg[kind] = im
    return im

DRIVER = (60, 90, 170)
def snow(img, lt, x0, x1, y0, y1):
    dr = ImageDraw.Draw(img)
    for i in range(40):
        x = x0 + (i * 53 + lt * 40) % (x1 - x0); y = y0 + (lt * 140 + i * 97) % (y1 - y0)
        dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WHITE)

def sc_r_hook(img, lt, d):
    img.alpha_composite(background('street'))
    shake = math.sin(lt * 50) * 10 * clamp(1 - lt / 0.8)
    R.draw_aura(img, lt, 540, 1060, 1.1)
    pc(img, character(TURQ, 'normal' if lt < 0.7 else 'shock', 'down'), 540 + shake, 1130 + bob(lt), 1.35)
    R.draw_stink(img, lt, 540, 760, 3, 1.1)
    if lt < 0.8: paste(img, text_sprite('TU REFOULES.', 150, YELLOW, 16), 540 + shake, 500, 1.0, rot=math.sin(lt * 8) * 3)
    else: paste(img, text_sprite('GRAVE.', 220, (255, 80, 60), 18), 540, 500, pop(lt, 0.8, 0.2), rot=math.sin(lt * 12) * 4)

def sc_r_bus(img, lt, d):
    img.alpha_composite(bgx('bus'))
    op = ease_out(clamp((lt - 1.0) / 0.6))
    dr = ImageDraw.Draw(img)
    for x in (40, 390, 740):
        dr.rectangle([x + 20, 280, x + 280, 280 + int(400 * (1 - op))], fill=(170, 200, 225))
        if op > 0: snow(img, lt, x + 20, x + 280, 280, 680)
    R.draw_aura(img, lt, 540, 1060, 0.9)
    for x, col in ((150, (250, 170, 40)), (930, (200, 120, 230))):
        pc(img, character(col, 'gene', 'up' if lt > 0.9 else 'nose'), x, 1200 + abs(math.sin(lt * 9)) * -15, 0.95)
    pc(img, character(TURQ, 'normal', 'down'), 540, 1160 + bob(lt), 1.15)
    if lt > 2.6: paste(img, text_sprite('EN DÉCEMBRE', 120, WHITE, 14), 540, 820, pop(lt, 2.6), rot=-3)
    for i in range(6):
        y = 400 + i * 50; x = (lt * 900 + i * 170) % 1200 - 60
        dr.line([x, y, x + 120, y], fill=(255, 255, 255), width=6)

def sc_r_chauffeuse(img, lt, d):
    img.alpha_composite(bgx('busfront'))
    run = ease_out(clamp((lt - 0.9) / 1.0))
    R.draw_aura(img, lt, 300, 1060, 0.8)
    pc(img, character(TURQ, 'shock', 'down'), 300, 1170, 1.0)
    pc(img, character(DRIVER, 'shock', 'up', 'bun'), 760 + run * 500, 1150 - abs(math.sin(lt * 14)) * 30, 1.0, rot=-run * 15)
    paste(img, bubble('Même la chauffeuse est descendue !', 56, 560, tail='left'), 420, 520, pop(lt, 0.05))

def sc_r_lift(img, lt, d):
    img.alpha_composite(bgx('lift'))
    R.draw_aura(img, lt, 540, 1060, 0.9)
    pc(img, character(TURQ, 'normal' if lt < 1.0 else 'shock', 'down'), 540, 1170 + bob(lt), 1.15)
    run = ease_out(clamp((lt - 0.3) / 1.0))
    for i, col in enumerate(((250, 170, 40), (230, 80, 80))):
        pc(img, character(col, 'gene', 'nose').transpose(Image.FLIP_LEFT_RIGHT), 780 + i * 120 + run * 500, 1220 - abs(math.sin(lt * 14 + i)) * 25, 0.85)
    paste(img, panel(['12 ÉTAGES', 'À PIED'], WHITE, 70), 540, 470, pop(lt, 0.6), rot=math.sin(lt * 6) * 2)

def sc_r_lendemain(img, lt, d):
    img.alpha_composite(bgx('bus'))
    close = ease_out(clamp(lt / 1.2))
    for x, col, sg in ((150, (250, 170, 40), 1), (930, (200, 120, 230), -1), (320, (230, 80, 80), 1)):
        pc(img, character(col, 'love', 'down'), x + sg * close * 110, 1210, 0.9)
    pc(img, character(TURQ, 'proud', 'hip'), 600, 1160 + bob(lt), 1.15)
    for i in range(6):
        ph = (lt * 0.9 + i / 6) % 1
        paste(img, heart(80), 540 + math.sin(i * 4 + lt * 2) * 330, 950 - ph * 450, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    paste(img, text_sprite('LE LENDEMAIN', 120, YELLOW, 14), 540, 470, pop(lt, 0.05))

def sc_r_chute(img, lt, d):
    img.alpha_composite(bgx('busfront'))
    z = 1.0 + 0.15 * ease_out(clamp(lt / 0.3))
    pc(img, character(TURQ, 'proud', 'down'), 280, 1170, 1.0)
    pc(img, character(DRIVER, 'love', 'point' if lt > 1.2 else 'down', 'bun').transpose(Image.FLIP_LEFT_RIGHT), 720, 1150 + bob(lt, 4, 8), 1.1 * z)
    if lt < 1.72: paste(img, bubble("Eh toi ! C'est quoi ton parfum ?", 60, 540, tail='right'), 580, 540, pop(lt, -0.1))
    else: paste(img, bubble('ENVOIE LE LIEN !', 84, 540, tail='right'), 580, 540, pop(lt, 1.72), rot=math.sin(lt * 9) * 3)

for n, f in list(globals().items()):
    if n.startswith('sc_r_'): R.SCENES[n[3:]] = f
R.TITLES.update({'r_hook': 'ALERTE ODEUR', 'r_bus': 'DANS LE BUS', 'r_chauffeuse': 'LA CHAUFFEUSE', 'r_lift': "L'ASCENSEUR", 'r_lendemain': 'LE RETOUR', 'r_chute': 'LA CHAUFFEUSE'})
R.KEY |= {'REFOULES.', 'GRAVE.', 'BUS...', 'FENÊTRES.', 'DÉCEMBRE.', 'CHAUFFEUSE', 'ASCENSEUR,', 'DOUZE', 'PIED.', 'RAPPROCHE.', 'LIEN', 'LIEN !'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); R.PUNCH = True
    if sys.argv[2] == 'preview': R.render(cfg['timeline'], cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else: sys.exit(R.render(cfg['timeline'], cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
