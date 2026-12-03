import sys, json, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v3'); sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); sys.path.insert(0, '/home/claude/amd-videos/tools/v5'); sys.path.insert(0, '/home/claude/amd-videos/tools/v6')
import render as R
from render import *
import bise as B
from bise import dp, dog, CRUSH, POTE
import style2 as ST
ST.install(); character = ST.character2

def talking(who, lt):
    t = B.CUR_S[0] + lt
    for s, e, w in B.CFG.get('talk', []):
        if w == who and s <= t < e: return int(t * 9) % 2 == 0
    return False
def blinking(lt, seed=0):
    return ((lt + seed * 0.7) % 2.6) < 0.12
def mood_for(who, lt, base, seed=0):
    if talking(who, lt): return 'talk'
    if base in ('normal',) and blinking(lt, seed): return 'blink'
    return base
def pcs(img, ch, x, y, s=1.0, rot=0, sq=0.0):
    s2 = s * 1.28
    w, h = int(ch.width * s2 * (1 - sq * 0.6)), int(ch.height * s2 * (1 + sq))
    ST.shadow(img, x, y - 70 + ch.height * s2 / 2 - 8, int(80 * s2))
    c = ch.resize((max(1, w), max(1, h)), Image.BILINEAR)
    if rot: c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(c, (int(x - c.width / 2), int(y - 70 + ch.height * s2 / 2 - c.height)))
def sq(lt, f=2.2, a=0.05, ph=0): return math.sin((lt + ph) * f * 2 * math.pi) * a

def lips():
    def fn(d, S, im):
        d.ellipse([0, 0, 60*S, 30*S], fill=(230, 30, 70)); d.ellipse([0, 22*S, 60*S, 50*S], fill=(200, 20, 60))
        d.line([8*S, 26*S, 52*S, 26*S], fill=(120, 0, 30), width=4*S)
    return sprite('lips', 60, 50, fn)

def karcher():
    def fn(d, S, im):
        d.rounded_rectangle([40*S, 40*S, 200*S, 120*S], 20*S, fill=(250, 210, 0), outline=BLACK, width=6*S)
        d.rounded_rectangle([70*S, 110*S, 120*S, 200*S], 14*S, fill=(40, 40, 40), outline=BLACK, width=5*S)
        d.rectangle([200*S, 70*S, 380*S, 92*S], fill=(60, 60, 60), outline=BLACK, width=4*S)
        d.text((60*S, 55*S), 'KÄRCHER', font=font(ANTON, 34*S), fill=BLACK)
    return sprite('karcher', 390, 210, fn)

def sc_c_hook(img, lt, d):
    img.alpha_composite(background('park'))
    lean = ease_out(clamp(lt / 0.5))
    R.draw_aura(img, lt, 380, 1060, 0.9)
    pcs(img, character(TURQ, mood_for('hero', lt, 'happy' if lt < 1.2 else 'shock'), 'down'), 400, 1160, 1.15, sq=sq(lt))
    pcs(img, character(CRUSH, 'happy' if lt < 1.1 else 'gene', 'hug' if lt < 1.1 else 'nose', 'bow'), 700 - lean * 120, 1160, 1.15, rot=lean * 14 if lt < 1.1 else -10, sq=sq(lt, ph=0.3))
    if 0.55 < lt < 1.3: dp(img, text_sprite('SMACK !', 120, (255, 70, 110), 14), 560, 820, pop(lt, 0.55, 0.15), rot=-8)
    dp(img, text_sprite('POV :', 90, WHITE, 12), 540, 340)
    dp(img, text_sprite('ELLE TE FAIT LA BISE...', 84, YELLOW, 12), 540, 470)

def sc_c_karcher(img, lt, d):
    img.alpha_composite(background('bathroom'))
    shake = math.sin(lt * 45) * 8
    pcs(img, character(CRUSH, 'gene', 'up', 'bow'), 600 + shake, 1160, 1.25, sq=sq(lt, 4, 0.04))
    kx, ky = 330, 960
    paste(img, karcher(), kx + shake, ky, 1.0, rot=-15)
    dr = ImageDraw.Draw(img)
    for i in range(22):
        ph = (lt * 3 + i / 22) % 1
        x = kx + 170 + ph * 90; y = ky - 30 + math.sin(i * 7) * 30 * ph - ph * 40
        r = 6 + ph * 16
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(120, 200, 255, int(230 * (1 - ph * 0.6))), outline=(40, 120, 200))
    for i in range(8):
        y = 300 + i * 160; x = (lt * 1400 + i * 233) % 1300 - 100
        dr.line([x, y, x + 160, y], fill=(255, 255, 255, 200), width=8)
    if lt > CFG_get('kar', 1.25): dp(img, text_sprite('AU KÄRCHER', 140, YELLOW, 16), 540, 470, pop(lt, CFG_get('kar', 1.25)), rot=math.sin(lt * 10) * 4)

def sc_c_chien(img, lt, d):
    img.alpha_composite(background('street'))
    walk = lt * 120
    pcs(img, character(POTE, mood_for('pote', lt, 'happy'), 'point'), 270, 1170, 1.0, sq=sq(lt, 3, 0.04))
    bounce = abs(math.sin(lt * 10)) * -12
    dx = 620 + walk
    paste(img, dog(), dx, 1290 + bounce, 1.15)
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([dx + 90, 1240 + bounce, dx + 190, 1320 + bounce], 10, fill=(150, 80, 40), outline=BLACK, width=5)
    dr.line([dx + 30, 1180 + bounce, dx + 30, 1000 + bounce], fill=(120, 80, 40), width=10)
    paste(img, panel(['CHERCHE', 'NOUVEAU', 'MAÎTRE'], WHITE, 38), dx + 30, 930 + bounce, 1.0, rot=4)

def sc_c_lendemain(img, lt, d):
    img.alpha_composite(background('park'))
    close = ease_out(clamp(lt / 0.7))
    pcs(img, character(TURQ, mood_for('hero', lt, 'proud' if lt < 1.6 else 'shock', 1), 'down'), 380, 1160, 1.15, sq=sq(lt))
    pcs(img, character(CRUSH, mood_for('fille', lt, 'love'), 'hug', 'bow'), 860 - close * 290, 1160, 1.15, rot=close * 8, sq=sq(lt, ph=0.4))
    for i in range(5):
        ph = (lt * 0.9 + i / 5) % 1
        paste(img, heart(80), 540 + math.sin(i * 4 + lt * 2) * 300, 950 - ph * 450, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    if 0.5 < lt < 1.4: dp(img, text_sprite('SMACK !', 120, (255, 70, 110), 14), 520, 820, pop(lt, 0.5, 0.15), rot=8)
    dp(img, text_sprite('LE LENDEMAIN', 120, YELLOW, 14), 540, 400, pop(lt, -0.2))
    if lt > CFG_get('ask', 1.7): dp(img, bubble("Attends... on s'en refait une ?", 60, 540, tail='right'), 620, 620, pop(lt, CFG_get('ask', 1.7)))

def sc_c_paris(img, lt, d):
    img.alpha_composite(background('street'))
    dr = ImageDraw.Draw(img)
    dr.polygon([(880, 300), (820, 1330), (940, 1330)], fill=(120, 110, 100), outline=BLACK)
    dr.rectangle([835, 900, 925, 930], fill=(90, 80, 70)); dr.rectangle([855, 650, 905, 675], fill=(90, 80, 70))
    pcs(img, character(TURQ, 'proud', 'hip'), 420, 1150, 1.35, sq=sq(lt, 3, 0.05))
    for i, (x, y, r) in enumerate([(330, 1010, -20), (500, 990, 15), (360, 1090, 10), (490, 1080, -12), (420, 940, 0)]):
        if lt > i * 0.18: paste(img, lips(), x, y, 1.1 * pop(lt, i * 0.18, 0.15), rot=r)
    dp(img, text_sprite('5E BISE', 200, (255, 70, 110), 18), 540, 430, pop(lt, -0.2), rot=-4)
    if lt > CFG_get('paris', 1.4): dp(img, panel(['ON EST À PARIS'], YELLOW, 84), 540, 650, pop(lt, CFG_get('paris', 1.4)), rot=3)

def CFG_get(k, d): return B.CFG.get(k, d)

for n, f in list(globals().items()):
    if n.startswith('sc_c_'): R.SCENES[n[3:]] = f
R.TITLES.update({'c_hook': 'ALERTE ODEUR', 'c_karcher': 'LA RÉACTION', 'c_chien': 'MÊME LE CHIEN', 'c_lendemain': 'LE RETOUR', 'c_paris': 'LE VERDICT'})
R.KEY |= {'POV', 'POV :', 'JOUE.', 'KÄRCHER.', 'CHIEN', 'PROPRIÉTAIRE.', 'ATTENDS...', 'REFAIT', 'CINQUIÈME', 'BISE.', 'PARIS.'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); B.CFG.update(cfg.get('cfg', {})); B.TL[:] = cfg['timeline']
    B.POST.append(lambda c: c.alpha_composite(ST.vignette())); R.SUBBOX = True
    B.ORIG.update(R.SCENES)
    for e in B.TL: R.SCENES[e[2]] = B.make_wrapper(e[2], B.ORIG[e[2]])
    tl = [e[:3] for e in B.TL]
    if sys.argv[2] == 'preview': R.render(tl, cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else: sys.exit(R.render(tl, cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
