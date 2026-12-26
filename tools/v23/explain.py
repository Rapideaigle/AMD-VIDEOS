# Moteur « EXPLICATION » AMD Parfum (v23, 18 déc. 2026) : vidéos longues (> 1 min) style épuré et premium.
# Fond noir chaud, ivoire + or champagne, typographie Lora (serif) + Poppins, un flacon unique qui se remplit,
# chiffres géants qui défilent, cadran de tenue, particules, sous-titres mot à mot, barre de progression.
# Épisode 1 : les concentrations. Lancer depuis tools/v23/wd :
#   python3 explain.py ep1 [preview t1 t2 ...]
import sys, os, math, random, json, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, '/home/claude/amd-videos/tools/v4'); sys.path.insert(0, '/home/claude/amd-videos/tools/v3')
import ambient as AM, sfx as SX

W, H, FPS = 1080, 1920, 30
GF = '/usr/share/fonts/truetype/google-fonts/'
SERIF, SERIF_I = GF + 'Lora-Variable.ttf', GF + 'Lora-Italic-Variable.ttf'
SANS_L, SANS_R, SANS_M, SANS_B = GF + 'Poppins-Light.ttf', GF + 'Poppins-Regular.ttf', GF + 'Poppins-Medium.ttf', GF + 'Poppins-Bold.ttf'
IVORY, GOLD, GOLD_D, INK = (246, 238, 224), (222, 186, 122), (170, 125, 60), (10, 9, 11)
_F, _S = {}, {}

def font(p, s):
    k = (p, s)
    if k not in _F: _F[k] = ImageFont.truetype(p, s)
    return _F[k]
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def back(x): x = clamp(x); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------- sprites texte ----------
def txt(s, path, size, fill=IVORY, track=0):
    k = ('t', s, path, size, fill, track)
    if k in _S: return _S[k]
    f = font(path, size)
    if track:
        ws = [f.getlength(c) for c in s]; tw = int(sum(ws) + track * (len(s) - 1)) + 8
    else:
        tw = int(f.getlength(s)) + 8
    asc, desc = f.getmetrics(); th = asc + desc + 8
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track:
        x = 4
        for c, w_ in zip(s, ws): d.text((x, 4), c, font=f, fill=fill); x += w_ + track
    else:
        d.text((4, 4), s, font=f, fill=fill)
    _S[k] = im
    return im

def put(img, spr, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.01: return
    if scale != 1.0:
        spr = spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.BICUBIC)
    if alpha < 0.999:
        a = spr.getchannel('A').point(lambda v: int(v * alpha)); spr = spr.copy(); spr.putalpha(a)
    x, y = int(cx - spr.width / 2), int(cy - spr.height / 2)
    if x + spr.width <= 0 or y + spr.height <= 0 or x >= W or y >= H: return
    img.alpha_composite(spr, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

def reveal(img, spr, cx, cy, t, t0, dur=0.5, dy=40, out=None):
    # texte qui monte en fondu (et disparaît en fondu si out)
    k = ease((t - t0) / dur)
    a = k
    if out is not None: a *= 1 - ease((t - out) / 0.35)
    put(img, spr, cx, cy + (1 - k) * dy, a)

def glow(r, col=GOLD, strength=1.0):
    k = ('g', r, col, round(strength, 2))
    if k in _S: return _S[k]
    n = int(r * 2.4)
    yy, xx = np.mgrid[0:n, 0:n] - n / 2
    d = np.sqrt(xx ** 2 + yy ** 2) / r
    a = np.clip(np.exp(-d * d * 2.2) * np.clip((1.2 - d) / 0.6, 0, 1) * 255 * strength, 0, 255).astype(np.uint8)
    im = Image.new('RGBA', (n, n), col + (0,)); im.putalpha(Image.fromarray(a))
    _S[k] = im
    return im

# ---------- fond ----------
def make_bg():
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 820) / 1300) ** 2)
    k = np.clip(1 - d, 0, 1) ** 1.6
    c0, c1 = np.array([7, 6, 8]), np.array([40, 30, 27])
    arr = (c0 + (c1 - c0) * k[..., None]).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    return im
BG = None
GRAIN = []
def make_grain():
    rng = np.random.default_rng(3)
    for i in range(3):
        a = (rng.random((H // 2, W // 2)) * 14).astype(np.uint8)
        g = Image.new('RGBA', (W // 2, H // 2), (255, 255, 255, 0)); g.putalpha(Image.fromarray(a))
        GRAIN.append(g.resize((W, H), Image.NEAREST))

DUST = [(random.Random(i).random() * W, random.Random(i + 99).random() * H, 6 + random.Random(i + 7).random() * 16,
         0.15 + random.Random(i + 3).random() * 0.35) for i in range(26)]
def dust(img, gt):
    for i, (x, y, r, a) in enumerate(DUST):
        yy = (y - gt * (14 + i % 5 * 6)) % H; xx = x + math.sin(gt * 0.4 + i) * 30
        put(img, glow(int(r), GOLD, 1.0), xx, yy, a * (0.6 + 0.4 * math.sin(gt * 1.3 + i)))

# ---------- flacon minimal ----------
def bottle(img, cx, cy, oil=0.1, alc=0.85, s=1.0, oil_col=(214, 160, 70), alc_col=(255, 246, 232), t=0.0, alpha=1.0, cap=GOLD, label=None):
    S = 2; bw, bh = int(380 * s), int(520 * s)
    lw, lh = bw + 40, bh + int(190 * s)
    L = Image.new('RGBA', (lw * S, lh * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0 = 20 * S, int(170 * s) * S; x1, y1 = x0 + bw * S, y0 + bh * S
    r = int(60 * s) * S
    # liquide (masqué par la forme du flacon)
    liq = Image.new('RGBA', L.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(liq)
    inner = int(14 * s) * S
    top_alc = y1 - inner - (bh * S - 2 * inner) * alc
    top_oil = y1 - inner - (bh * S - 2 * inner) * oil
    def wave_poly(ytop, amp, ph):
        pts = [(x0, y1)]
        for i in range(0, 41):
            xx = x0 + (x1 - x0) * i / 40
            pts.append((xx, ytop + math.sin(i / 40 * 6.28 * 1.5 + ph) * amp))
        pts.append((x1, y1)); return pts
    if alc > 0: dl.polygon(wave_poly(top_alc, 5 * S * s, t * 2.0), fill=alc_col + (34,))
    if oil > 0:
        dl.polygon(wave_poly(top_oil, 4 * S * s, t * 2.6 + 1), fill=oil_col + (235,))
        dl.polygon(wave_poly(top_oil + 10 * S * s, 3 * S * s, t * 2.6 + 2), fill=tuple(int(c * 0.8) for c in oil_col) + (235,))
    mask = Image.new('L', L.size, 0); ImageDraw.Draw(mask).rounded_rectangle([x0 + inner, y0 + inner, x1 - inner, y1 - inner], r - inner, fill=255)
    L.paste(liq, (0, 0), Image.composite(liq.getchannel('A'), Image.new('L', L.size, 0), mask))
    # verre
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=IVORY + (150,), width=int(3 * S * s) + 1)
    d.rounded_rectangle([x0 + inner, y0 + inner, x1 - inner, y1 - inner], r - inner, outline=IVORY + (40,), width=S)
    d.rounded_rectangle([x0 + 34 * S * s, y0 + 50 * S * s, x0 + 52 * S * s, y1 - 60 * S * s], 10 * S, fill=(255, 255, 255, 34))
    # col + bouchon doré
    nx0, nx1 = (lw / 2 - 46 * s) * S, (lw / 2 + 46 * s) * S
    d.rectangle([nx0, y0 - 26 * S * s, nx1, y0], fill=IVORY + (60,), outline=IVORY + (120,), width=S)
    cx0, cx1 = (lw / 2 - 92 * s) * S, (lw / 2 + 92 * s) * S
    cy0, cy1 = y0 - 160 * S * s, y0 - 26 * S * s
    for i in range(int(cy1 - cy0)):
        u = i / (cy1 - cy0); k = 0.75 + 0.35 * math.sin(u * 3.14)
        d.line([cx0, cy0 + i, cx1, cy0 + i], fill=tuple(min(255, int(c * k)) for c in cap) + (255,))
    d.rectangle([cx0, cy0, cx1, cy1], outline=GOLD_D + (255,), width=S)
    for i in range(1, 9):
        xx = cx0 + (cx1 - cx0) * i / 9; d.line([xx, cy0 + 6 * S, xx, cy1 - 6 * S], fill=(255, 235, 190, 60), width=S)
    if label:
        f = font(SANS_M, int(26 * s * S)); tw = d.textlength(label, font=f)
        ly = y0 + bh * S * 0.36
        d.rectangle([lw * S / 2 - tw / 2 - 18 * S * s, ly - 8 * S * s, lw * S / 2 + tw / 2 + 18 * S * s, ly + 44 * S * s], fill=(246, 238, 224, 220))
        d.text((lw * S / 2 - tw / 2, ly), label, font=f, fill=(40, 30, 30))
    L = L.resize((lw, lh), Image.LANCZOS)
    put(img, L, cx, cy - lh / 2 + bh / 2 + 85 * s, alpha)

# ---------- cadran de tenue (journée 8 h - 22 h) ----------
def dial(img, cx, cy, frac, label, sub='', R=190, alpha=1.0, t=0.0):
    S = 2; n = (R + 60) * 2
    L = Image.new('RGBA', (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = n * S / 2; r = R * S
    d.ellipse([c - r, c - r, c + r, c + r], outline=IVORY + (45,), width=4 * S)
    for h in range(15):
        a = math.radians(-90 + h / 14 * 360)
        r0 = r - (16 if h % 2 == 0 else 8) * S
        d.line([c + math.cos(a) * r0, c + math.sin(a) * r0, c + math.cos(a) * (r - 2 * S), c + math.sin(a) * (r - 2 * S)], fill=IVORY + (110,), width=2 * S)
    if frac > 0:
        d.arc([c - r, c - r, c + r, c + r], -90, -90 + 360 * frac, fill=GOLD + (255,), width=10 * S)
        a = math.radians(-90 + 360 * frac)
        d.ellipse([c + math.cos(a) * r - 13 * S, c + math.sin(a) * r - 13 * S, c + math.cos(a) * r + 13 * S, c + math.sin(a) * r + 13 * S], fill=(255, 240, 200, 255))
    L = L.resize((n, n), Image.LANCZOS)
    put(img, glow(int(R * 0.9), GOLD, 0.18 * frac), cx, cy, alpha)
    put(img, L, cx, cy, alpha)
    put(img, txt(label, SERIF, 74, IVORY), cx, cy - 12, alpha)
    if sub: put(img, txt(sub, SANS_L, 28, GOLD, 6), cx, cy + 58, alpha)
    put(img, txt('8 H', SANS_L, 24, IVORY, 3), cx, cy - R - 40, alpha * 0.7)

# ---------- montage ----------
PHR = []      # (texte, t0, t1) dans la vidéo finale
def T(i): return PHR[i - 1][1]
def TE(i): return PHR[i - 1][2]

def words_of(i):
    s, a, b = PHR[i - 1]
    ws = s.split(' ')
    L = [max(2, len(w.strip('.,:?!…'))) + 1.5 for w in ws]; tot = sum(L)
    out, acc = [], a
    for w, l in zip(ws, L):
        d = (b - a) * l / tot; out.append((w, acc, acc + d)); acc += d
    return out

def captions(img, gt):
    cur = None
    for i in range(1, len(PHR) + 1):
        if T(i) - 0.05 <= gt < TE(i) + 0.35: cur = i
    if cur is None: return
    ws = words_of(cur)
    chunks, c = [], []
    for w in ws:
        c.append(w)
        if len(c) >= 5 or w[0][-1:] in ',:': chunks.append(c); c = []
    if c:
        if len(c) == 1 and chunks and len(chunks[-1]) < 6: chunks[-1] += c
        else: chunks.append(c)
    ch = chunks[-1]
    for c in chunks:
        if gt < c[-1][2] + 0.05: ch = c; break
    f = font(SANS_M, 54); sp = f.getlength(' ')
    tot = sum(f.getlength(w[0]) for w in ch) + sp * (len(ch) - 1)
    if tot > 940:  # ligne trop large : on réduit la police
        f = font(SANS_M, int(54 * 940 / tot)); sp = f.getlength(' '); tot = sum(f.getlength(w[0]) for w in ch) + sp * (len(ch) - 1)
    x = W / 2 - tot / 2; y = 1455
    layer = Image.new('RGBA', (W, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for w, a, b in ch:
        on = a <= gt < b + 0.08
        d.text((x, 30), w, font=f, fill=GOLD if on else IVORY, stroke_width=0)
        x += f.getlength(w) + sp
    sh = layer.filter(ImageFilter.GaussianBlur(8)); sh2 = Image.new('RGBA', sh.size, (0, 0, 0, 0)); sh2.putalpha(sh.getchannel('A').point(lambda v: min(255, v * 2)))
    img.alpha_composite(sh2, (0, y - 30)); img.alpha_composite(layer, (0, y - 30))

LOGO = None
def logo_clean(width=300, col=(232, 200, 140)):
    # logo AMD Parfum seul, sans pastille, recoloré en or champagne pour rester lisible sur fond noir
    lg = Image.open('/home/claude/amd-videos/tools/assets/logo_rgba.png').convert('RGBA')
    lg = lg.crop(lg.getbbox())
    a = lg.getchannel('A')
    out = Image.new('RGBA', lg.size, col + (0,)); out.putalpha(a)
    return out.resize((width, int(lg.height * width / lg.width)), Image.LANCZOS)
def overlay(img, gt, total, chapter):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 6], fill=(60, 50, 45))
    d.rectangle([0, 0, int(W * gt / total), 6], fill=GOLD)
    put(img, txt(chapter, SANS_L, 24, IVORY, 5), 60 + txt(chapter, SANS_L, 24, IVORY, 5).width / 2, 105, 0.8)
    if LOGO: img.alpha_composite(LOGO, (W - LOGO.width - 50, 90))

def label_line(img, x0, y0, x1, y1, text, k, side='left', col=GOLD):
    if k <= 0: return
    d = ImageDraw.Draw(img)
    xm, ym = lerp(x0, x1, ease(k)), lerp(y0, y1, ease(k))
    d.line([x0, y0, xm, ym], fill=col, width=2)
    d.ellipse([x0 - 7, y0 - 7, x0 + 7, y0 + 7], fill=col)
    if k > 0.6:
        spr = text
        put(img, spr, x1 + (-spr.width / 2 - 14 if side == 'left' else spr.width / 2 + 14), y1, ease((k - 0.6) / 0.4))
