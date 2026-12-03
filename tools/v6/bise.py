import sys, json, math
sys.path.insert(0, '/home/claude/amd-videos/tools/v3'); sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); sys.path.insert(0, '/home/claude/amd-videos/tools/v5')
import render as R
from render import *
import date as DT
import refoule as RF

CRUSH = (255, 120, 170); POTE = (250, 170, 40)
DEFER = []
def dp(img, spr, x, y, sc=1.0, rot=0, alpha=1.0): DEFER.append((spr, x, y, sc, rot, alpha))

def dog():
    def fn(d, S, im):
        for lx in (60, 100, 170, 210):
            d.rounded_rectangle([lx*S, 150*S, (lx + 22)*S, 215*S], 8*S, fill=(150, 100, 60), outline=BLACK, width=4*S)
        d.rounded_rectangle([40*S, 90*S, 240*S, 170*S], 40*S, fill=(180, 120, 70), outline=BLACK, width=6*S)
        d.line([240*S, 110*S, 275*S, 70*S], fill=BLACK, width=10*S)
        d.ellipse([-10*S, 20*S, 110*S, 130*S], fill=(180, 120, 70), outline=BLACK, width=6*S)
        d.polygon([0, 30*S, 20*S, -10*S, 45*S, 30*S], fill=(130, 80, 40), outline=BLACK)
        d.polygon([60*S, 30*S, 85*S, -10*S, 105*S, 30*S], fill=(130, 80, 40), outline=BLACK)
        for ex in (25, 70):
            d.line([(ex - 12)*S, 55*S, (ex + 12)*S, 65*S], fill=BLACK, width=6*S)
            d.ellipse([(ex - 7)*S, 62*S, (ex + 7)*S, 76*S], fill=BLACK)
        d.rounded_rectangle([5*S, 85*S, 95*S, 120*S], 10*S, fill=WHITE, outline=BLACK, width=4*S)
        for tx in range(15, 95, 16): d.polygon([tx*S, 85*S, (tx + 8)*S, 100*S, (tx + 16)*S, 85*S], fill=BLACK)
    return sprite('dog', 280, 220, fn)

def sc_b_hook(img, lt, d):
    img.alpha_composite(background('park'))
    rec = ease_out(clamp((lt - 1.0) / 0.5))
    R.draw_aura(img, lt, 330, 1060, 0.95)
    pc(img, character(TURQ, 'happy' if lt < 1.0 else 'shock', 'down'), 330, 1160, 1.15)
    gx = 560 + rec * 330
    pc(img, character(CRUSH, 'happy' if lt < 0.9 else 'gene', 'down' if lt < 0.9 else 'nose', 'bow'), gx, 1160 - abs(math.sin(lt * 14)) * 18 * rec, 1.15, rot=-rec * 18)
    if rec > 0.3:
        dr = ImageDraw.Draw(img)
        for i in range(4):
            y = 1050 + i * 70; dr.line([gx - 150 - i * 20, y, gx - 260 - i * 30, y], fill=WHITE, width=10)
        dr.line([420, 1500, 420 + int(rec * 440), 1500], fill=YELLOW, width=12)
        dp(img, text_sprite('3 MÈTRES', 80, YELLOW, 10), 640, 1440, pop(lt, 1.3))
    dp(img, text_sprite('POV :', 90, WHITE, 12), 540, 340, 1.0)
    if lt < 1.0: dp(img, text_sprite('ELLE TE FAIT LA BISE...', 84, YELLOW, 12), 540, 470, 1.0)
    else: dp(img, text_sprite('...ET ELLE RECULE', 100, (255, 80, 60), 14), 540, 470, pop(lt, 1.0, 0.2), rot=math.sin(lt * 10) * 3)

def sc_b_chien(img, lt, d):
    img.alpha_composite(background('park'))
    pc(img, character(CRUSH, 'gene', 'nose', 'bow'), 820, 1160, 1.05)
    R.draw_aura(img, lt, 260, 1060, 0.8)
    pc(img, character(TURQ, 'shock', 'down'), 260, 1170, 1.0)
    shake = math.sin(lt * 40) * 6
    paste(img, dog(), 600 + shake, 1300, 1.3)
    dp(img, text_sprite('GRRRR !', 120, (255, 80, 60), 14), 600, 980, pop(lt, 0.15), rot=math.sin(lt * 20) * 5)

def sc_b_pote(img, lt, d):
    img.alpha_composite(background('couloir'))
    R.draw_aura(img, lt, 330, 1060, 0.85)
    pc(img, character(TURQ, 'shock', 'down'), 330, 1170, 1.05)
    pc(img, character(POTE, 'happy', 'point').transpose(Image.FLIP_LEFT_RIGHT), 780, 1170 + abs(math.sin(lt * 10)) * -18, 1.05)
    dp(img, bubble('Un kebab à la chaussette ou quoi ?', 58, 560, tail='right'), 600, 560, pop(lt, -0.1))

def sc_b_lendemain(img, lt, d):
    img.alpha_composite(background('park'))
    pc(img, character(TURQ, 'proud', 'down'), 360, 1160, 1.15)
    close = ease_out(clamp(lt / 0.8))
    pc(img, character(CRUSH, 'love', 'down', 'bow'), 820 - close * 260, 1160 + bob(lt), 1.15)
    for i in range(5):
        ph = (lt * 0.9 + i / 5) % 1
        paste(img, heart(80), 540 + math.sin(i * 4 + lt * 2) * 300, 950 - ph * 450, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    dp(img, text_sprite('LE LENDEMAIN', 120, YELLOW, 14), 540, 470, pop(lt, -0.2))

def sc_b_compte(img, lt, d):
    img.alpha_composite(background('purple'))
    pc(img, character(TURQ, 'shock', 'down'), 380, 1160, 1.15)
    side = int(lt / 0.45) % 2
    pc(img, character(CRUSH, 'love', 'hug', 'bow'), 600 + (30 if side else -10), 1160, 1.15, rot=(8 if side else -8))
    ts = CFG.get('counts', [0.05, 0.45, 0.85, 1.45])
    n = sum(1 for t in ts if lt >= t)
    if n:
        lab = str(n) + (' !' if n == 4 else '')
        dp(img, text_sprite(lab, 300 if n < 4 else 380, YELLOW if n < 4 else (255, 80, 60), 20), 540, 520, pop(lt, ts[n - 1], 0.18), rot=math.sin(lt * 12) * 4)
    for i in range(n):
        paste(img, heart(90), 200 + i * 230, 820, 0.9)

def sc_b_paris(img, lt, d):
    img.alpha_composite(background('street'))
    dr = ImageDraw.Draw(img)
    # tour eiffel stylisée
    dr.polygon([(860, 300), (800, 1330), (920, 1330)], fill=(120, 110, 100), outline=BLACK)
    dr.rectangle([815, 900, 905, 930], fill=(90, 80, 70)); dr.rectangle([835, 650, 885, 675], fill=(90, 80, 70))
    pc(img, character(TURQ, 'proud', 'hip'), 300, 1160, 1.1)
    pc(img, character(CRUSH, 'love', 'down', 'bow'), 560, 1160 + bob(lt), 1.1)
    dp(img, panel(['4 BISES...'], WHITE, 90), 540, 380, pop(lt, -0.2))
    if lt > CFG.get('paris', 0.9): dp(img, panel(["ALORS QU'ELLE", 'EST DE PARIS'], YELLOW, 76), 540, 640, pop(lt, CFG.get('paris', 0.9)), rot=-3)

# ---- camera + slide transitions ----
def lerp(a, b, t): return a + (b - a) * t
def cam_apply(src, z, cx, cy):
    if z <= 1.001 and abs(cx - W/2) < 1 and abs(cy - H/2) < 1: return src
    cw, ch = W / z, H / z
    x0 = min(max(cx - cw / 2, 0), W - cw); y0 = min(max(cy - ch / 2, 0), H - ch)
    return src.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)

CFG = {}; TL = []; CUR_S = [0.0]; POST = []
def make_wrapper(name, fn):
    def wrapped(img, lt, d):
        idx = [i for i, e in enumerate(TL) if e[2] == name][0]
        CUR_S[0] = TL[idx][0]
        cam = TL[idx][3] if len(TL[idx]) > 3 else None
        def frame(fn_, lt_, d_, cam_):
            c = Image.new('RGBA', (W, H), (0, 0, 0, 255)); DEFER.clear(); fn_(c, lt_, d_)
            if cam_:
                u = ease_out(clamp(lt_ / max(0.01, cam_.get('dur', d_))))
                z = lerp(cam_.get('z0', 1), cam_.get('z1', 1), u)
                cx = lerp(cam_.get('x0', 540), cam_.get('x1', 540), u); cy = lerp(cam_.get('y0', 960), cam_.get('y1', 960), u)
                c = cam_apply(c, z, cx, cy)
            if not cam_:
                pass
            for f_ in POST: f_(c)
            for a in list(DEFER): paste(c, *a)
            DEFER.clear()
            return c
        cur = frame(fn, lt, d, cam)
        T = 0.22
        if idx > 0 and lt < T:
            p = TL[idx - 1]; pd = p[1] - p[0]
            CUR_S[0] = p[0]
            prev = frame(ORIG[p[2]], pd, pd, p[3] if len(p) > 3 else None)
            CUR_S[0] = TL[idx][0]
            k = ease_out(lt / T); off = int(W * k)
            img.paste(prev, (-off, 0)); img.paste(cur, (W - off, 0))
            dr = ImageDraw.Draw(img); dr.rectangle([W - off - 8, 0, W - off + 8, H], fill=BLACK)
        else:
            img.paste(cur, (0, 0))
    return wrapped

ORIG = {}
for n, f in list(globals().items()):
    if n.startswith('sc_b_'): R.SCENES[n[3:]] = f
R.TITLES.update({'b_hook': 'ALERTE ODEUR', 'b_chien': 'MÊME LE CHIEN', 'b_pote': 'LE POTE', 'b_lendemain': 'LE RETOUR', 'b_compte': 'LE RETOUR', 'b_paris': 'LE VERDICT'})
R.KEY |= {'BISE...', 'BISE', 'RECULE', 'TROIS', 'MÈTRES.', 'CHIEN', 'GROGNE.', 'KEBAB', 'CHAUSSETTE', 'QUATRE', 'QUATRE !', 'BISES.', 'PARIS.'}

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); CFG.update(cfg.get('cfg', {})); TL[:] = cfg['timeline']
    ORIG.update(R.SCENES)
    for e in TL: R.SCENES[e[2]] = make_wrapper(e[2], ORIG[e[2]])
    tl = [e[:3] for e in TL]
    if sys.argv[2] == 'preview': R.render(tl, cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else: sys.exit(R.render(tl, cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
