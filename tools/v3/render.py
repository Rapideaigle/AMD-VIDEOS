import math, random, json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
A = '/home/claude/amd-videos/tools/assets/'
LUCK = A + 'luckiest.ttf'
ANTON = A + 'anton.ttf'
_fc = {}
PUNCH = False
SUBBOX = False
def font(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

BLACK = (20, 20, 24)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 10)
CREAM = (250, 240, 220)
TURQ = (38, 196, 190)
GREEN_STINK = (140, 200, 60)

def ease_out_back(x):
    x = max(0, min(1, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease_out(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def clamp(x, a=0, b=1): return max(a, min(b, x))

# ---------- sprite helpers (drawn at 2x, downsampled) ----------
_sc = {}
def sprite(key, w, h, fn):
    if key in _sc: return _sc[key]
    S = 2
    im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fn(d, S, im)
    im = im.resize((w, h), Image.LANCZOS)
    _sc[key] = im
    return im

def paste(base, spr, cx, cy, scale=1.0, rot=0, alpha=1.0):
    s = spr
    if scale != 1.0:
        nw, nh = max(1, int(s.width * scale)), max(1, int(s.height * scale))
        s = s.resize((nw, nh), Image.BILINEAR)
    if rot: s = s.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = s.getchannel('A').point(lambda v: int(v * alpha))
        s = s.copy(); s.putalpha(a)
    base.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def ol(d, S, box, fill, width=6, kind='ellipse', r=0):
    box = [v * S for v in box]
    if kind == 'ellipse': d.ellipse(box, fill=fill, outline=BLACK, width=width * S)
    else: d.rounded_rectangle(box, r * S, fill=fill, outline=BLACK, width=width * S)

# ---------- character ----------
def character(color, mood='normal', arms='down', extra=None):
    key = ('char', color, mood, arms, extra)
    def fn(d, S, im):
        # legs
        for lx in (120, 165):
            d.rounded_rectangle([lx * S, 380 * S, (lx + 30) * S, 450 * S], 10 * S, fill=(40, 50, 90), outline=BLACK, width=5 * S)
            d.ellipse([(lx - 8) * S, 438 * S, (lx + 40) * S, 462 * S], fill=WHITE, outline=BLACK, width=5 * S)
        # arms
        def arm(x0, y0, x1, y1):
            d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=BLACK, width=30 * S)
            d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=color, width=20 * S)
            d.ellipse([(x1 - 16) * S, (y1 - 16) * S, (x1 + 16) * S, (y1 + 16) * S], fill=BLACK)
        L = {'down': (70, 300), 'up': (40, 170), 'hip': (55, 340), 'wave': (40, 160), 'nose': (120, 165), 'spray': (60, 250), 'point': (60, 330), 'hug': (60, 260)}
        R = {'down': (230, 300), 'up': (260, 170), 'hip': (245, 340), 'wave': (275, 150), 'nose': (175, 175), 'spray': (215, 170), 'point': (285, 240), 'hug': (250, 260)}
        arm(100, 255, *L.get(arms, L['down']))
        arm(200, 255, *R.get(arms, R['down']))
        # body (hoodie)
        d.rounded_rectangle([88 * S, 230 * S, 212 * S, 395 * S], 45 * S, fill=color, outline=BLACK, width=6 * S)
        d.line([150 * S, 300 * S, 150 * S, 360 * S], fill=BLACK, width=3 * S)
        d.rounded_rectangle([115 * S, 330 * S, 185 * S, 365 * S], 10 * S, outline=BLACK, width=4 * S)
        # head
        d.ellipse([40 * S, 20 * S, 260 * S, 240 * S], fill=BLACK)
        # eyes
        if mood == 'blink':
            for ex in (105, 195):
                d.line([(ex - 26) * S, 128 * S, (ex + 26) * S, 128 * S], fill=WHITE, width=9 * S)
        elif mood in ('happy', 'proud'):
            for ex in (105, 195):
                d.arc([(ex - 28) * S, 95 * S, (ex + 28) * S, 150 * S], 200, 340, fill=WHITE, width=10 * S)
        elif mood == 'gene':
            for ex, sgn in ((105, 1), (195, -1)):
                d.line([(ex - 26) * S, (110 - 10 * sgn) * S, (ex + 26) * S, (110 + 10 * sgn) * S], fill=WHITE, width=10 * S)
                d.line([(ex - 26) * S, (130 + 4) * S, (ex + 26) * S, (130 - 4) * S], fill=WHITE, width=10 * S)
        elif mood == 'love':
            for ex in (105, 195):
                hx, hy = ex, 125
                d.ellipse([(hx - 26) * S, (hy - 22) * S, hx * S, (hy + 4) * S], fill=(255, 70, 110))
                d.ellipse([hx * S, (hy - 22) * S, (hx + 26) * S, (hy + 4) * S], fill=(255, 70, 110))
                d.polygon([(hx - 25) * S, (hy - 4) * S, (hx + 25) * S, (hy - 4) * S, hx * S, (hy + 28) * S], fill=(255, 70, 110))
        else:
            big = mood == 'shock'
            for ex in (105, 195):
                rw, rh = (34, 44) if big else (28, 36)
                d.ellipse([(ex - rw) * S, (125 - rh) * S, (ex + rw) * S, (125 + rh) * S], fill=WHITE)
                pr = 10 if big else 13
                d.ellipse([(ex - pr) * S, (130 - pr) * S, (ex + pr) * S, (130 + pr) * S], fill=BLACK)
        # mouth
        if mood in ('happy', 'proud', 'love'):
            d.chord([115 * S, 160 * S, 185 * S, 215 * S], 0, 180, fill=WHITE)
        elif mood == 'shock':
            d.ellipse([132 * S, 170 * S, 168 * S, 215 * S], fill=WHITE)
        elif mood == 'talk':
            d.chord([112 * S, 158 * S, 188 * S, 225 * S], 0, 180, fill=WHITE)
            d.chord([128 * S, 195 * S, 172 * S, 222 * S], 0, 180, fill=(230, 80, 90))
        elif mood == 'gene':
            d.line([120 * S, 195 * S, 135 * S, 185 * S, 150 * S, 195 * S, 165 * S, 185 * S, 180 * S, 195 * S], fill=WHITE, width=6 * S)
        else:
            d.arc([125 * S, 165 * S, 175 * S, 200 * S], 20, 160, fill=WHITE, width=6 * S)
        if extra == 'bow':
            d.polygon([150 * S, 30 * S, 110 * S, 5 * S, 110 * S, 55 * S], fill=(255, 90, 140), outline=BLACK)
            d.polygon([150 * S, 30 * S, 190 * S, 5 * S, 190 * S, 55 * S], fill=(255, 90, 140), outline=BLACK)
            d.ellipse([138 * S, 18 * S, 162 * S, 42 * S], fill=(255, 60, 120), outline=BLACK, width=3 * S)
        if extra == 'bun':
            d.ellipse([110 * S, -0 * S, 190 * S, 60 * S], fill=BLACK)
        if extra == 'glasses':
            for ex in (105, 195):
                d.ellipse([(ex - 40) * S, 85 * S, (ex + 40) * S, 165 * S], outline=(200, 200, 210), width=6 * S)
    return sprite(key, 300, 470, fn)

def bottle():
    def fn(d, S, im):
        # cap / sprayer
        d.rounded_rectangle([120 * S, 10 * S, 180 * S, 60 * S], 10 * S, fill=(210, 210, 220), outline=BLACK, width=6 * S)
        d.rectangle([135 * S, 60 * S, 165 * S, 90 * S], fill=(170, 170, 180), outline=BLACK, width=5 * S)
        d.rounded_rectangle([70 * S, 85 * S, 230 * S, 480 * S], 30 * S, fill=(120, 225, 225), outline=BLACK, width=7 * S)
        d.rounded_rectangle([90 * S, 110 * S, 115 * S, 440 * S], 12 * S, fill=(200, 250, 250))
        d.rounded_rectangle([82 * S, 210 * S, 218 * S, 390 * S], 10 * S, fill=CREAM, outline=BLACK, width=5 * S)
        f1 = font(ANTON, 25 * S); f2 = font(ANTON, 22 * S)
        for txt, y, f in (('IMAGINATION', 230, f1), ('DÉCANTE', 290, f2), ('50 ML', 330, f2)):
            tw = d.textlength(txt, font=f)
            d.text((150 * S - tw / 2, y * S), txt, font=f, fill=BLACK)
    return sprite('bottle', 300, 500, fn)

def stink():
    def fn(d, S, im):
        for (x, y, r) in [(60, 90, 45), (110, 60, 55), (165, 85, 48), (90, 120, 40), (140, 120, 45)]:
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=GREEN_STINK + (255,), outline=(60, 110, 20), width=5 * S)
        for x in (80, 120, 160):
            d.arc([(x - 15) * S, 140 * S, (x + 15) * S, 200 * S], 90, 270, fill=(60, 110, 20), width=6 * S)
    return sprite('stink', 220, 210, fn)

def plant():
    def fn(d, S, im):
        for lx in (95, 135):
            d.line([lx * S, 300 * S, (lx - 10) * S, 360 * S], fill=BLACK, width=10 * S)
            d.ellipse([(lx - 30) * S, 350 * S, (lx + 5) * S, 372 * S], fill=BLACK)
        for (a, l) in [(-60, 140), (-30, 170), (0, 180), (30, 165), (60, 135)]:
            ang = math.radians(a - 90)
            ex, ey = 120 + math.cos(ang) * l * 0.6, 180 + math.sin(ang) * l
            d.ellipse([(ex - 28) * S, (ey - 45) * S, (ex + 28) * S, (ey + 45) * S], fill=(70, 170, 70), outline=BLACK, width=5 * S)
            d.line([120 * S, 190 * S, ex * S, ey * S], fill=(40, 120, 40), width=6 * S)
        d.polygon([70 * S, 190 * S, 170 * S, 190 * S, 155 * S, 305 * S, 85 * S, 305 * S], fill=(200, 100, 50), outline=BLACK, width=6 * S)
        # eyes worried
        for ex in (102, 138):
            d.ellipse([(ex - 12) * S, 220 * S, (ex + 12) * S, 250 * S], fill=WHITE, outline=BLACK, width=3 * S)
            d.ellipse([(ex - 9) * S, 228 * S, (ex + 1) * S, 242 * S], fill=BLACK)
        # suitcase
        d.rounded_rectangle([175 * S, 250 * S, 235 * S, 320 * S], 8 * S, fill=(150, 80, 40), outline=BLACK, width=5 * S)
        d.arc([190 * S, 232 * S, 220 * S, 262 * S], 180, 360, fill=BLACK, width=6 * S)
        d.line([160 * S, 240 * S, 200 * S, 250 * S], fill=BLACK, width=8 * S)
    return sprite('plant', 260, 380, fn)

def heart(size=80, color=(255, 70, 110)):
    def fn(d, S, im):
        s = size
        d.ellipse([0, 0, s * 0.55 * S, s * 0.55 * S], fill=color)
        d.ellipse([s * 0.45 * S, 0, s * S, s * 0.55 * S], fill=color)
        d.polygon([s * 0.03 * S, s * 0.35 * S, s * 0.97 * S, s * 0.35 * S, s * 0.5 * S, s * 0.95 * S], fill=color)
    return sprite(('heart', size, color), size, size, fn)

def sparkle(size=70, color=YELLOW):
    def fn(d, S, im):
        c = size / 2 * S; r = size / 2 * S; q = r * 0.22
        d.polygon([c, 0, c + q, c - q, size * S, c, c + q, c + q, c, size * S, c - q, c + q, 0, c, c - q, c - q], fill=color, outline=BLACK)
    return sprite(('spk', size, color), size, size, fn)

# ---------- text ----------
def text_sprite(txt, size, fill=WHITE, stroke=10, path=LUCK, color_words=None):
    key = ('txt', txt, size, fill, stroke, path, str(color_words))
    if key in _sc: return _sc[key]
    f = font(path, size)
    words = txt.split(' ')
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    sp = tmp.textlength(' ', font=f)
    widths = [tmp.textlength(w, font=f) for w in words]
    tw = sum(widths) + sp * (len(words) - 1)
    asc, desc = f.getmetrics()
    im = Image.new('RGBA', (int(tw + stroke * 2 + 10), asc + desc + stroke * 2 + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = stroke + 5
    for w, ww in zip(words, widths):
        c = fill
        if color_words and w.strip('.,!?:…').upper() in color_words: c = YELLOW
        d.text((x, stroke + 5), w, font=f, fill=c, stroke_width=stroke, stroke_fill=BLACK)
        x += ww + sp
    _sc[key] = im
    return im

def bubble(txt, size=58, maxw=620, tail='left'):
    key = ('bub', txt, size, maxw, tail)
    if key in _sc: return _sc[key]
    f = font(LUCK, size)
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    lines, cur = [], ''
    for w in txt.split(' '):
        t = (cur + ' ' + w).strip()
        if tmp.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lh = int(size * 1.15)
    tw = max(tmp.textlength(l, font=f) for l in lines)
    bw, bh = int(tw + 80), int(lh * len(lines) + 60)
    im = Image.new('RGBA', (bw + 20, bh + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    tx = 70 if tail == 'left' else bw - 70
    d.polygon([(tx - 30, bh - 10), (tx + 30, bh - 10), (tx + (-25 if tail == 'left' else 25), bh + 55)], fill=WHITE, outline=BLACK)
    d.rounded_rectangle([5, 5, bw, bh], 40, fill=WHITE, outline=BLACK, width=7)
    d.polygon([(tx - 24, bh - 12), (tx + 24, bh - 12), (tx + (-22 if tail == 'left' else 22), bh + 45)], fill=WHITE)
    d.line([(tx - 30, bh), (tx + (-25 if tail == 'left' else 25), bh + 55), (tx + 30, bh)], fill=BLACK, width=7)
    for i, l in enumerate(lines):
        lw = tmp.textlength(l, font=f)
        d.text(((bw + 5) / 2 - lw / 2, 30 + i * lh), l, font=f, fill=BLACK)
    _sc[key] = im
    return im

def panel(lines, bg=YELLOW, size=64):
    key = ('panel', tuple(lines), bg, size)
    if key in _sc: return _sc[key]
    f = font(LUCK, size)
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    tw = max(tmp.textlength(l, font=f) for l in lines)
    lh = int(size * 1.2)
    bw, bh = int(tw + 90), lh * len(lines) + 60
    im = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 14, bw + 14, bh + 14], 30, fill=BLACK)
    d.rounded_rectangle([4, 4, bw, bh], 30, fill=bg, outline=BLACK, width=7)
    for i, l in enumerate(lines):
        lw = tmp.textlength(l, font=f)
        d.text((bw / 2 - lw / 2, 30 + i * lh), l, font=f, fill=BLACK)
    _sc[key] = im
    return im

# ---------- logo ----------
def logo_pill():
    def fn(d, S, im):
        d.rounded_rectangle([0, 0, 380 * S, 120 * S], 60 * S, fill=CREAM, outline=(180, 140, 70), width=4 * S)
    pill = sprite('pill', 380, 120, fn).copy()
    lg = Image.open(A + 'logo_rgba.png').convert('RGBA').crop((31, 0, 625, 120))
    lg = lg.resize((int(lg.width * 0.55), int(lg.height * 0.55)), Image.LANCZOS)
    pill.alpha_composite(lg, ((pill.width - lg.width) // 2, (pill.height - lg.height) // 2))
    return pill

# ---------- backgrounds ----------
_bg = {}
def background(kind):
    if kind in _bg: return _bg[kind]
    S = 2
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    def R(x0, y0, x1, y1, fill, w=0, r=0):
        if r: d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=BLACK if w else None, width=w * S)
        else: d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=BLACK if w else None, width=w * S)
    if kind == 'street':
        R(0, 0, W, H, (140, 205, 245))
        d.ellipse([780 * S, 260 * S, 960 * S, 440 * S], fill=(255, 225, 90))
        cols = [(240, 150, 110), (250, 205, 120), (170, 150, 220), (130, 200, 170)]
        x = -40
        for i in range(6):
            bw = 230; bh = 650 + (i * 137) % 380
            R(x, 1330 - bh, x + bw, 1340, cols[i % 4], 6)
            for wy in range(1330 - bh + 50, 1280, 120):
                for wx in (x + 35, x + 130):
                    R(wx, wy, wx + 65, wy + 75, (255, 245, 200), 5)
            x += bw - 10
        R(0, 1330, W, 1500, (190, 190, 195), 6)
        R(0, 1500, W, H, (90, 90, 100))
        for xx in range(40, W, 220): R(xx, 1690, xx + 120, 1710, (240, 240, 240))
    elif kind == 'classroom':
        R(0, 0, W, H, (250, 225, 170))
        R(0, 1320, W, H, (180, 120, 70))
        for yy in range(1320, H, 70): d.line([0, yy * S, W * S, yy * S], fill=(150, 95, 55), width=4 * S)
        R(140, 300, 940, 760, (40, 90, 70), 10, 10)
        R(120, 760, 960, 790, (160, 110, 60), 6)
        f = font(LUCK, 70 * S)
        d.text((200 * S, 400 * S), 'COURS DE MATHS', font=f, fill=(240, 240, 240))
        d.text((220 * S, 520 * S), '2 + 2 = ?', font=font(LUCK, 90 * S), fill=(240, 240, 240))
        R(30, 1060, 330, 1110, (200, 140, 80), 6); R(50, 1110, 70, 1330, (120, 80, 40)); R(290, 1110, 310, 1330, (120, 80, 40))
    elif kind == 'couloir':
        R(0, 0, W, H, (200, 225, 240))
        R(0, 1350, W, H, (170, 175, 185))
        for i, xx in enumerate(range(-20, W, 180)):
            c = [(90, 140, 220), (230, 90, 90), (250, 190, 60)][i % 3]
            R(xx, 520, xx + 170, 1350, c, 6)
            for vy in (580, 610, 640): R(xx + 40, vy, xx + 130, vy + 12, BLACK)
            d.ellipse([(xx + 135) * S, 900 * S, (xx + 152) * S, 917 * S], fill=BLACK)
    elif kind == 'bathroom':
        R(0, 0, W, H, (180, 225, 235))
        for yy in range(0, 1350, 120):
            for xx in range(0, W, 120): R(xx, yy, xx + 120, yy + 120, (195, 235, 245), 3)
        R(0, 1350, W, H, (230, 230, 235))
        R(330, 280, 750, 820, (220, 240, 250), 10, 30)
        R(355, 305, 725, 795, (170, 210, 230), 0, 20)
        d.line([420 * S, 380 * S, 520 * S, 330 * S], fill=WHITE, width=10 * S)
        R(250, 920, 830, 1000, WHITE, 8, 20)
    elif kind == 'park':
        R(0, 0, W, H, (255, 200, 140))
        d.ellipse([-200 * S, 1000 * S, 800 * S, 1700 * S], fill=(110, 190, 90), outline=BLACK, width=6 * S)
        d.ellipse([400 * S, 1050 * S, 1400 * S, 1700 * S], fill=(90, 175, 80), outline=BLACK, width=6 * S)
        R(0, 1360, W, H, (120, 200, 100))
        for tx in (120, 900):
            R(tx - 25, 950, tx + 25, 1370, (130, 85, 50), 6)
            d.ellipse([(tx - 150) * S, 700 * S, (tx + 150) * S, 1000 * S], fill=(70, 160, 70), outline=BLACK, width=6 * S)
    elif kind == 'salon':
        R(0, 0, W, H, (245, 215, 225))
        for xx in range(0, W, 90): R(xx, 0, xx + 45, 1340, (240, 200, 215))
        R(0, 1340, W, H, (170, 120, 90))
        R(110, 300, 450, 620, (255, 250, 240), 8)
        d.ellipse([200 * S, 380 * S, 360 * S, 540 * S], fill=(255, 150, 160), outline=BLACK, width=5 * S)
        R(560, 980, 1040, 1180, (90, 120, 200), 8, 30)
        R(540, 1150, 1060, 1300, (70, 100, 180), 8, 30)
    elif kind == 'shower':
        R(0, 0, W, H, (160, 200, 230))
        for yy in range(0, H, 140):
            for xx in range(0, W, 140): R(xx, yy, xx + 140, yy + 140, (175, 215, 240), 3)
        R(430, 120, 650, 170, (190, 190, 200), 6, 20)
        d.ellipse([480 * S, 150 * S, 600 * S, 230 * S], fill=(200, 200, 210), outline=BLACK, width=6 * S)
    elif kind == 'burst':
        R(0, 0, W, H, (255, 140, 30))
        cx, cy = W / 2 * S, 950 * S
        for i in range(24):
            if i % 2: continue
            a0 = math.radians(i * 15); a1 = math.radians((i + 1) * 15)
            d.polygon([cx, cy, cx + math.cos(a0) * 4000, cy + math.sin(a0) * 4000, cx + math.cos(a1) * 4000, cy + math.sin(a1) * 4000], fill=(255, 170, 50))
    elif kind == 'purple':
        R(0, 0, W, H, (150, 90, 230))
        cx, cy = W / 2 * S, 950 * S
        for i in range(24):
            if i % 2: continue
            a0 = math.radians(i * 15); a1 = math.radians((i + 1) * 15)
            d.polygon([cx, cy, cx + math.cos(a0) * 4000, cy + math.sin(a0) * 4000, cx + math.cos(a1) * 4000, cy + math.sin(a1) * 4000], fill=(175, 120, 245))
    im = im.resize((W, H), Image.LANCZOS)
    _bg[kind] = im
    return im

# ---------- scenes ----------
def pc(img, ch, x, y, s=1.0, rot=0):
    paste(img, ch, x, y - 70, s * 1.28, rot)

TURQ_C = TURQ
def bob(t, f=3.0, a=8): return math.sin(t * f * 2 * math.pi / 3) * a

def draw_stink(img, t, x, y, n=3, sc=1.0):
    sp = stink()
    for i in range(n):
        ph = (t * 0.6 + i / n) % 1
        paste(img, sp, x + math.sin((ph + i) * 6) * 50 + (i - 1) * 90 * sc, y - ph * 300 * sc, sc * (0.6 + ph * 0.6), alpha=clamp(1.2 - ph))

def pop(lt, start=0, dur=0.35): return ease_out_back(clamp((lt - start) / dur))

def sc_hook(img, lt, d):
    img.alpha_composite(background('street'))
    shake = math.sin(lt * 50) * 10 * clamp(1 - lt / 0.8)
    pc(img, character(TURQ, 'normal' if lt < 2.5 else 'shock', 'down'), 540 + shake, 1130 + bob(lt), 1.35)
    draw_stink(img, lt, 540, 760, 3, 1.1)
    if lt < 2.6:
        s = pop(lt, 0, 0.3)
        paste(img, text_sprite('TU PUES', 200, YELLOW, 16), 540 + shake, 470, s * 1.0, rot=math.sin(lt * 8) * 3)
        if lt > 0.45: paste(img, text_sprite('TA GRAND-MÈRE', 120, WHITE, 14), 540 + shake, 650, pop(lt, 0.45, 0.25), rot=-math.sin(lt * 8) * 3)
    else:
        s = pop(lt, 2.6, 0.3)
        paste(img, panel(['PAS DE', 'PANIQUE !'], WHITE, 90), 540, 560, s)

def sc_solution(img, lt, d):
    img.alpha_composite(background('burst'))
    s = pop(lt, 0, 0.45)
    paste(img, bottle(), 540, 980 + bob(lt, 2, 12), s * 1.55, rot=math.sin(lt * 3) * 4)
    for i, (x, y) in enumerate([(230, 700), (850, 620), (300, 1250), (820, 1300), (180, 980), (900, 1000)]):
        ss = 0.6 + 0.4 * math.sin(lt * 6 + i)
        paste(img, sparkle(80), x, y, ss * pop(lt, 0.1 + i * 0.05))
    paste(img, panel(['DÉCANTE 50 ML'], YELLOW, 70), 540, 470, pop(lt, 0.5))

def sc_bonjour(img, lt, d):
    img.alpha_composite(background('street'))
    flee = ease_out(clamp((lt - 1.5) / 1.4))
    pc(img, character((240, 120, 80), 'gene' if lt < 1.2 else 'shock', 'nose', 'glasses'), 760 + flee * 600, 1150 + bob(lt, 5, 6), 1.15, rot=-flee * 15)
    pc(img, character(TURQ, 'happy', 'wave'), 330, 1150 + bob(lt), 1.2)
    draw_stink(img, lt, 330, 820, 3, 1.0)
    paste(img, bubble('Bonjour !', 70, tail='left'), 380, 640, pop(lt, 0.2))

def aura_sprite():
    if 'aura' in _sc: return _sc['aura']
    im = Image.new('RGBA', (700, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([90, 90, 610, 810], fill=(110, 220, 30, 200))
    d.ellipse([170, 170, 530, 730], fill=(150, 245, 50, 170))
    im = im.filter(ImageFilter.GaussianBlur(45))
    _sc['aura'] = im
    return im

def draw_aura(img, lt, x, y, sc=1.0):
    p = 1 + 0.06 * math.sin(lt * 7)
    paste(img, aura_sprite(), x, y, sc * p, alpha=0.9)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(3):
        ph = (lt * 0.9 + i / 3) % 1
        rx, ry = (230 + ph * 520) * sc, (300 + ph * 620) * sc
        d.ellipse([x - rx, y - ry, x + rx, y + ry], outline=(110, 210, 40, int(230 * (1 - ph))), width=int(26 * (1 - ph)) + 4)
    for i in range(10):
        ph = (lt * 0.7 + i / 10) % 1
        a = i * 2.4 + lt * 0.5
        px, py = x + math.cos(a) * (200 + ph * 380) * sc, y + math.sin(a) * (260 + ph * 500) * sc
        r = 14 + ph * 22
        d.ellipse([px - r, py - r, px + r, py + r], fill=(140, 220, 60, int(200 * (1 - ph))), outline=(60, 110, 20, int(220 * (1 - ph))), width=3)
    img.alpha_composite(lay)

def sc_cours(img, lt, d):
    img.alpha_composite(background('classroom'))
    away = ease_out(clamp((lt - 0.55) / 0.9))
    draw_aura(img, lt, 540, 1060, 1.0)
    for x, col, sgn in ((210, (250, 170, 40), -1), (870, (200, 120, 230), 1)):
        ch = character(col, 'gene' if lt > 0.4 else 'normal', 'nose')
        if sgn > 0: ch = ch.transpose(Image.FLIP_LEFT_RIGHT)
        pc(img, ch, x + sgn * away * 330, 1220 + abs(math.sin(lt * 14)) * -18 * away, 0.95, rot=-sgn * away * 12)
    pc(img, character(TURQ, 'normal' if lt < 0.9 else 'shock', 'down'), 540, 1150 + bob(lt), 1.2)
    if lt > 0.85:
        paste(img, panel(['ZONE', 'CONTAMINÉE'], (140, 230, 60), 64), 540, 470, pop(lt, 0.85), rot=math.sin(lt * 8) * 3)

def sc_diffuseur(img, lt, d):
    img.alpha_composite(background('couloir'))
    draw_aura(img, lt, 540, 1060, 0.9)
    pc(img, character(TURQ, 'shock', 'down'), 540, 1180 + bob(lt), 1.15)
    dr = ImageDraw.Draw(img)
    for i in range(6):
        ph = (lt * 1.1 + i / 6) % 1
        x = 430 + i * 45; y = 620 + ph * 260
        dr.ellipse([x - 14, y - 20, x + 14, y + 20], fill=(120, 210, 40), outline=(50, 100, 20), width=4)
    for x, flip in ((170, 1), (910, -1)):
        ch = character((250, 170, 40) if flip > 0 else (230, 80, 80), 'happy', 'point')
        if flip < 0: ch = ch.transpose(Image.FLIP_LEFT_RIGHT)
        pc(img, ch, x, 1200 + abs(math.sin(lt * 10)) * -20, 0.95)
    paste(img, bubble('LE GLUANT !', 80, tail='left'), 360, 560, pop(lt, 0.08), rot=math.sin(lt * 6) * 3)

def sc_emploi(img, lt, d):
    img.alpha_composite(background('bathroom'))
    pc(img, character(TURQ, 'happy', 'spray'), 470, 1180, 1.25)
    paste(img, bottle(), 760, 960 + bob(lt, 2, 6), 0.55, rot=25)
    # spray mist
    for i in range(14):
        ph = (lt * 1.6 + i / 14) % 1
        x = 700 - ph * 220; y = 900 - ph * 30 + math.sin(i * 7) * 60 * ph
        r = 8 + ph * 18
        ImageDraw.Draw(img).ellipse([x - r, y - r, x + r, y + r], fill=(200, 250, 255, int(200 * (1 - ph))))
    if lt < 2.0: paste(img, panel(['COU x2', 'POIGNETS x1'], YELLOW, 72), 540, 520, pop(lt, 0.2))
    else: paste(img, panel(['TIENT + LONGTEMPS', 'QUE TA DOUCHE'], WHITE, 62), 540, 520, pop(lt, 2.0))

def sc_confiance(img, lt, d):
    img.alpha_composite(background('park'))
    grow = ease_out(clamp(lt / 0.8))
    pc(img, character(TURQ, 'proud', 'hip'), 540, 1150 - grow * 30, 1.3 + grow * 0.1)
    for i in range(6):
        a = lt * 1.5 + i * math.pi / 3
        paste(img, sparkle(70), 540 + math.cos(a) * 330, 1000 + math.sin(a) * 300, 0.8 + 0.3 * math.sin(lt * 5 + i))
    paste(img, text_sprite('CONFIANCE +100', 100, YELLOW, 14), 540, 520, pop(lt, 0.1))
    if lt > 1.8:
        for x in (150, 930):
            pc(img, character((200, 120, 230), 'shock', 'down'), x, 1250, 0.8)

def sc_crush(img, lt, d):
    img.alpha_composite(background('street'))
    pc(img, character((255, 120, 170), 'love', 'down', 'bow'), 760, 1170 + bob(lt), 1.15)
    pc(img, character(TURQ, 'shock', 'down'), 300, 1170, 1.15)
    for i in range(4):
        ph = (lt * 0.8 + i / 4) % 1
        paste(img, heart(70), 760 + math.sin(i * 3 + lt * 3) * 120, 900 - ph * 400, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    paste(img, bubble('Tu sens trop bon ! C\'est quoi ton parfum ?', 56, 560, tail='right'), 640, 660, pop(lt, 0.05))

def sc_toi(img, lt, d):
    img.alpha_composite(background('purple'))
    z = 1.2 + 0.25 * ease_out(clamp(lt / 0.5))
    pc(img, character(TURQ, 'shock', 'down'), 540, 1150, z)
    paste(img, text_sprite('OUI, TOI !', 160, YELLOW, 16), 540, 560, pop(lt, 0.05), rot=-4)

def sc_calins(img, lt, d):
    img.alpha_composite(background('park'))
    pc(img, character((255, 120, 170), 'love', 'hug', 'bow'), 610, 1170, 1.15)
    pc(img, character(TURQ, 'happy', 'hug'), 470, 1170, 1.15)
    for i in range(7):
        ph = (lt * 0.7 + i / 7) % 1
        paste(img, heart(80), 540 + math.sin(i * 5 + lt * 2) * 330, 1000 - ph * 600, 0.5 + ph * 0.6, alpha=clamp(1.3 - ph))
    labels = [(0.3, 'COMPLIMENTS ✓'), (1.3, 'CÂLINS > 2 SEC ✓'), (3.0, 'CRUSH ✓')]
    for i, (t0, lab) in enumerate(labels):
        if lt > t0:
            paste(img, panel([lab.replace(' ✓', ' OK')], (130, 230, 120), 56), 540, 360 + i * 150, pop(lt, t0))

def sc_mere(img, lt, d):
    img.alpha_composite(background('salon'))
    pc(img, character((150, 110, 220), 'happy', 'up', 'bun'), 760, 1170 + bob(lt), 1.15)
    pc(img, character(TURQ, 'proud', 'hip'), 320, 1170, 1.15)
    paste(img, bubble('Mon fils... tu sens bon !', 60, 520, tail='right'), 640, 660, pop(lt, 0.1))
    if lt > 1.6:
        paste(img, panel(['ELLE MENT JAMAIS'], YELLOW, 66), 540, 360, pop(lt, 1.6))

def sc_douche(img, lt, d):
    img.alpha_composite(background('shower'))
    dr = ImageDraw.Draw(img)
    for i in range(40):
        x = 380 + (i * 37) % 330
        y = (230 + ((lt * 900 + i * 97) % 900))
        dr.line([x, y, x - 4, y + 34], fill=(90, 160, 230), width=6)
    pc(img, character(TURQ, 'happy', 'up'), 540, 1180, 1.2)
    if lt < 1.0: paste(img, text_sprite('ATTENTION', 140, (255, 70, 70), 16), 540, 520, pop(lt, 0.05), rot=math.sin(lt * 10) * 3)
    else: paste(img, panel(['LE PARFUM', 'REMPLACE PAS', 'LA DOUCHE'], WHITE, 62), 540, 520, pop(lt, 1.0))

def sc_inarretable(img, lt, d):
    img.alpha_composite(background('burst'))
    pc(img, character(TURQ, 'proud', 'up'), 540, 1150 + bob(lt, 4, 10), 1.35)
    paste(img, text_sprite('DOUCHE + PARFUM', 90, WHITE, 12), 540, 470, pop(lt, 0.05))
    paste(img, text_sprite('= INARRÊTABLE', 110, YELLOW, 14), 540, 600, pop(lt, 0.3))
    for i in range(5):
        paste(img, sparkle(80), 200 + i * 170, 1560 + math.sin(lt * 5 + i) * 30, 0.9)

CONF = []
def sc_fin(img, lt, d):
    img.alpha_composite(background('burst'))
    dr = ImageDraw.Draw(img)
    rnd = random.Random(7)
    cols = [YELLOW, (255, 70, 110), TURQ, WHITE, (130, 90, 230)]
    for i in range(70):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(300, 600); ph = rnd.uniform(0, 3)
        y = ((lt + ph) * sp) % (H + 100) - 50
        x = x0 + math.sin((lt + ph) * 3) * 40
        a = (lt + ph) * 5
        pts = [(x + math.cos(a + k * math.pi / 2) * 14, y + math.sin(a + k * math.pi / 2) * 8) for k in range(4)]
        dr.polygon(pts, fill=cols[i % 5])
    paste(img, bottle(), 250, 900 + bob(lt, 2, 10), 0.95, rot=-8)
    paste(img, text_sprite('IMAGINATION', 100, WHITE, 12), 540, 360, pop(lt, 0.05))
    p = pop(lt, 0.25)
    paste(img, text_sprite('100 €', 230, YELLOW, 18), 720, 720, p)
    old = text_sprite('120 €', 90, WHITE, 10).copy()
    ImageDraw.Draw(old).line([10, old.height * 0.55, old.width - 10, old.height * 0.5], fill=(230, 30, 30), width=12)
    paste(img, old, 760, 900, p)
    paste(img, panel(['2 = 180 €', '3 = 250 €'], WHITE, 64), 760, 1100, pop(lt, 0.6))
    paste(img, panel(['LIEN EN BIO', 'amdparfum.fr'], YELLOW, 66), 540, 1350, pop(lt, 0.9))

def sc_final(img, lt, d):
    img.alpha_composite(background('park'))
    pc(img, character(TURQ, 'proud', 'hip'), 300, 1170, 1.15)
    pc(img, character((255, 120, 170), 'love', 'up' if lt > 1.95 else 'down', 'bow'), 770, 1170 + abs(math.sin(lt * 8)) * -25, 1.2)
    for i in range(6):
        ph = (lt * 0.9 + i / 6) % 1
        paste(img, heart(80), 770 + math.sin(i * 3 + lt * 3) * 200, 950 - ph * 500, 0.6 + ph * 0.5, alpha=clamp(1.3 - ph))
    if lt < 1.95: paste(img, bubble('Ah mais tu sens trop bonnn !', 64, 560, tail='right'), 620, 640, pop(lt, 0.05))
    else: paste(img, bubble("J'aime trop trop trop !", 70, 560, tail='right'), 620, 640, pop(lt, 1.95), rot=math.sin(lt * 9) * 3)

SCENES = {k[3:]: v for k, v in globals().items() if k.startswith('sc_')}

TITLES = {'hook': 'ALERTE ODEUR', 'solution': 'LA SOLUTION', 'bonjour': 'ALERTE ODEUR', 'cours': 'EN COURS', 'diffuseur': 'LE SURNOM',
          'emploi': "MODE D'EMPLOI", 'confiance': 'LA CONFIANCE', 'crush': 'COMPLIMENTS', 'toi': 'OUI, TOI', 'calins': 'LES RÉSULTATS',
          'mere': 'MÊME TA MÈRE', 'douche': 'ATTENTION', 'inarretable': 'LE COMBO', 'fin': 'BLACK FRIDAY', 'final': 'LE VERDICT'}

KEY = {'GLUANT.', 'GLUANT', 'PERSONNE', 'PRÈS', 'BONNN', 'BONNN !', 'TROP,', 'TROOOP', 'TROOOP !', 'PUE...', 'PUE', 'GRAND-MÈRE.', 'PUES', 'GRAND-MÈRE,', 'GRAND-MÈRE', 'PANIQUE', 'IMAGINATION', 'DÉCANTE', 'SAUVER', 'BONJOUR', 'PLANTE', 'VERTE', "S'ENFUIR", 'DIFFUSEUR', 'COU', 'POIGNETS', 'DOUCHE',
       'CONFIANCE', 'DROIT', 'SOUFFLE', 'BON', 'PARFUM', 'TOI', 'COMPLIMENTS', 'CÂLINS', 'CRUSH', 'TROTTOIR', 'MÈRE', 'MENTI', 'INARRÊTABLE',
       'BIO', 'AMDPARFUM.FR', 'POTE', 'GRAVE', 'ATTENTION', 'SECONDES'}

def chunks_for(segs):
    out = []
    for s, e, txt in segs:
        words = txt.split()
        groups, i = [], 0
        while i < len(words):
            n = 3 if len(' '.join(words[i:i + 3])) <= 18 else 2
            if len(words) - (i + n) == 1: n += 1 if len(' '.join(words[i:i + n + 1])) <= 22 else -1 if n > 1 else 0
            n = max(1, n)
            groups.append(' '.join(words[i:i + n])); i += n
        tot = sum(len(g) + 2 for g in groups); t = s
        for g in groups:
            dur = (e - s) * (len(g) + 2) / tot
            out.append((t, t + dur, g)); t += dur
    return out

def render(timeline, segs, out, t0=0.0, t1=None, only_frames=None):
    total = timeline[-1][1]
    t1 = total if t1 is None else t1
    subs = chunks_for(segs)
    logo = logo_pill()
    def frame_at(t):
        img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
        for ent in timeline:
            s, e, name = ent[:3]
            if s <= t < e or (t >= total - 1e-6 and name == timeline[-1][2]):
                lt = (t - s) * (ent[3] if len(ent) > 3 else 1.0)
                SCENES[name](img, lt, e - s)
                if PUNCH and (t - s) < 0.22 and s > 0:
                    z = 1 + 0.09 * (1 - (t - s) / 0.22)
                    cw, ch = int(W / z), int(H / z)
                    img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
                # title
                tt = text_sprite(TITLES[name], 64, YELLOW, 9)
                img.alpha_composite(tt, (34, 70))
                break
        img.alpha_composite(logo, (W - logo.width - 30, 62))
        # subtitles
        for s, e, g in subs:
            if s <= t < e:
                sp = text_sprite(g.upper(), 96, WHITE, 12, color_words=KEY)
                sc = 0.85 + 0.15 * ease_out_back(clamp((t - s) / 0.12))
                if sp.width * sc > W - 60: sc = (W - 60) / sp.width
                if SUBBOX:
                    bw, bh = int(sp.width * sc) + 50, int(sp.height * sc) + 10
                    box = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle([0, 0, bw - 1, bh - 1], 30, fill=(15, 15, 25, 190))
                    img.alpha_composite(box, (540 - bw // 2, 1575 - bh // 2))
                paste(img, sp, 540, 1575, sc)
                break
        return img.convert('RGB')
    if only_frames:
        for t in only_frames:
            frame_at(t).save(f'{os.getcwd()}/preview_{t:05.2f}.png')
        return
    tmp = out.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    for n in range(n0, n1):
        p.stdin.write(frame_at(n / FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, out)
    return p.returncode

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'preview':
        render(cfg['timeline'], cfg['segs'], None, only_frames=[float(x) for x in sys.argv[3:]])
    else:
        sys.exit(render(cfg['timeline'], cfg['segs'], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])))
