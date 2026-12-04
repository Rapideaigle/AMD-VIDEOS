import math
import render as R
from render import *

SKIN = {TURQ: (196, 140, 100), (255, 120, 170): (240, 196, 165), (250, 170, 40): (140, 95, 62), (60, 90, 170): (225, 175, 140), (230, 80, 80): (170, 115, 80), (200, 120, 230): (235, 190, 150), (150, 110, 220): (215, 165, 130), (245, 245, 245): (200, 150, 110), (95, 110, 80): (150, 195, 120), (120, 90, 110): (160, 200, 130), (80, 95, 120): (140, 185, 125)}
HAIR = (35, 25, 20)

def character2(color, mood='normal', arms='down', extra=None):
    key = ('char2', color, mood, arms, extra)
    if key in R._sc: return R._sc[key]
    skin = SKIN.get(color, (205, 150, 110))
    def fn(d, S, im):
        if extra == 'bow':  # long hair behind
            d.rounded_rectangle([55*S, 70*S, 245*S, 300*S], 70*S, fill=(70, 40, 25), outline=BLACK, width=5*S)
        for lx in (120, 165):
            d.rounded_rectangle([lx*S, 380*S, (lx + 30)*S, 450*S], 10*S, fill=(45, 55, 95), outline=BLACK, width=5*S)
            d.rounded_rectangle([(lx - 10)*S, 436*S, (lx + 42)*S, 464*S], 12*S, fill=WHITE, outline=BLACK, width=5*S)
        def arm(x0, y0, x1, y1):
            d.line([x0*S, y0*S, x1*S, y1*S], fill=BLACK, width=32*S)
            d.line([x0*S, y0*S, x1*S, y1*S], fill=color, width=22*S)
            d.ellipse([(x1 - 17)*S, (y1 - 17)*S, (x1 + 17)*S, (y1 + 17)*S], fill=skin, outline=BLACK, width=4*S)
        L = {'down': (70, 300), 'up': (40, 170), 'hip': (55, 340), 'wave': (40, 160), 'nose': (120, 175), 'spray': (60, 250), 'point': (60, 330), 'hug': (60, 260), 'zomb': (25, 215)}
        Rr = {'down': (230, 300), 'up': (260, 170), 'hip': (245, 340), 'wave': (275, 150), 'nose': (175, 180), 'spray': (215, 170), 'point': (285, 240), 'hug': (250, 260), 'zomb': (275, 215)}
        arm(100, 255, *L.get(arms, L['down'])); arm(200, 255, *Rr.get(arms, Rr['down']))
        d.rounded_rectangle([86*S, 228*S, 214*S, 395*S], 45*S, fill=color, outline=BLACK, width=6*S)
        d.arc([105*S, 215*S, 195*S, 265*S], 0, 180, fill=BLACK, width=5*S)
        for x in (132, 168): d.line([x*S, 255*S, x*S, 300*S], fill=WHITE, width=5*S)
        d.rounded_rectangle([115*S, 330*S, 185*S, 365*S], 10*S, outline=BLACK, width=4*S)
        # head
        d.ellipse([55*S, 35*S, 245*S, 235*S], fill=skin, outline=BLACK, width=6*S)
        for ex in (68, 232): d.ellipse([(ex - 16)*S, 120*S, (ex + 16)*S, 160*S], fill=skin, outline=BLACK, width=5*S)
        # hair
        if extra == 'bow':
            d.chord([55*S, 30*S, 245*S, 170*S], 180, 360, fill=(70, 40, 25), outline=BLACK, width=5*S)
            d.polygon([150*S, 30*S, 110*S, 5*S, 110*S, 55*S], fill=(255, 90, 140), outline=BLACK)
            d.polygon([150*S, 30*S, 190*S, 5*S, 190*S, 55*S], fill=(255, 90, 140), outline=BLACK)
            d.ellipse([138*S, 18*S, 162*S, 42*S], fill=(255, 60, 120), outline=BLACK, width=3*S)
        elif extra == 'bun':
            d.ellipse([110*S, -5*S, 190*S, 65*S], fill=(110, 90, 80), outline=BLACK, width=5*S)
            d.chord([55*S, 30*S, 245*S, 160*S], 180, 360, fill=(110, 90, 80), outline=BLACK, width=5*S)
        elif color == (250, 170, 40):
            d.chord([50*S, 25*S, 250*S, 150*S], 180, 360, fill=(220, 40, 40), outline=BLACK, width=5*S)
            d.rounded_rectangle([140*S, 75*S, 270*S, 100*S], 10*S, fill=(220, 40, 40), outline=BLACK, width=5*S)
        else:
            for i in range(9):
                cx = 70 + i * 20
                d.ellipse([(cx - 22)*S, 25*S, (cx + 22)*S, 85*S], fill=HAIR)
            d.chord([58*S, 38*S, 242*S, 150*S], 180, 360, fill=HAIR)
        if extra == 'glasses':
            for ex in (115, 185): d.ellipse([(ex - 34)*S, 100*S, (ex + 34)*S, 160*S], outline=BLACK, width=5*S)
        # face
        for cx in (90, 210): d.ellipse([(cx - 16)*S, 160*S, (cx + 16)*S, 180*S], fill=(240, 120, 120))
        if mood == 'blink':
            for ex in (115, 185): d.arc([(ex - 20)*S, 115*S, (ex + 20)*S, 140*S], 20, 160, fill=BLACK, width=6*S)
        elif mood in ('happy', 'proud'):
            for ex in (115, 185): d.arc([(ex - 20)*S, 110*S, (ex + 20)*S, 145*S], 200, 340, fill=BLACK, width=7*S)
        elif mood == 'gene':
            for ex, sg in ((115, 1), (185, -1)):
                d.line([(ex - 20)*S, (118 - 8*sg)*S, (ex + 20)*S, (118 + 8*sg)*S], fill=BLACK, width=7*S)
                d.line([(ex - 18)*S, 135*S, (ex + 18)*S, 135*S], fill=BLACK, width=7*S)
        elif mood == 'love':
            for ex in (115, 185):
                hy = 128
                d.ellipse([(ex - 20)*S, (hy - 16)*S, ex*S, (hy + 4)*S], fill=(240, 40, 80))
                d.ellipse([ex*S, (hy - 16)*S, (ex + 20)*S, (hy + 4)*S], fill=(240, 40, 80))
                d.polygon([(ex - 19)*S, (hy - 2)*S, (ex + 19)*S, (hy - 2)*S, ex*S, (hy + 22)*S], fill=(240, 40, 80))
        else:
            big = mood == 'shock'
            for ex in (115, 185):
                rw, rh = (24, 30) if big else (19, 24)
                d.ellipse([(ex - rw)*S, (128 - rh)*S, (ex + rw)*S, (128 + rh)*S], fill=WHITE, outline=BLACK, width=4*S)
                pr = 8 if big else 11
                d.ellipse([(ex - pr)*S, (132 - pr)*S, (ex + pr)*S, (132 + pr)*S], fill=BLACK)
                d.ellipse([(ex - 3)*S, (126 - 4)*S, (ex + 4)*S, (126 + 3)*S], fill=WHITE)
        if mood in ('happy', 'proud', 'love'):
            d.chord([122*S, 165*S, 178*S, 212*S], 0, 180, fill=(120, 30, 40), outline=BLACK, width=4*S)
        elif mood == 'shock':
            d.ellipse([136*S, 172*S, 164*S, 212*S], fill=(120, 30, 40), outline=BLACK, width=4*S)
        elif mood == 'talk':
            for ex in (115, 185):
                d.ellipse([(ex - 19)*S, 104*S, (ex + 19)*S, 152*S], fill=WHITE, outline=BLACK, width=4*S)
                d.ellipse([(ex - 11)*S, 121*S, (ex + 11)*S, 143*S], fill=BLACK)
            d.chord([120*S, 162*S, 180*S, 220*S], 0, 180, fill=(120, 30, 40), outline=BLACK, width=4*S)
            d.chord([134*S, 196*S, 166*S, 218*S], 0, 180, fill=(240, 110, 120))
        elif mood == 'gene':
            d.line([125*S, 195*S, 137*S, 187*S, 150*S, 195*S, 163*S, 187*S, 175*S, 195*S], fill=BLACK, width=5*S)
        else:
            d.arc([130*S, 170*S, 170*S, 200*S], 20, 160, fill=BLACK, width=5*S)
    im = R.sprite(key, 300, 470, fn)
    return im

_vig = {}
def vignette():
    if 'v' in _vig: return _vig['v']
    v = Image.new('L', (W // 4, H // 4), 0); d = ImageDraw.Draw(v)
    d.ellipse([-60, -40, W // 4 + 60, H // 4 + 40], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(40)).resize((W, H))
    a = v.point(lambda x: int((255 - x) * 0.45))
    im = Image.new('RGBA', (W, H), (20, 10, 30, 0)); im.putalpha(a)
    _vig['v'] = im
    return im

def shadow(img, x, y, w=170):
    lay = Image.new('RGBA', (w * 2 + 40, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([20, 20, 20 + w * 2, 60], fill=(0, 0, 0, 70))
    img.alpha_composite(lay, (int(x - w - 20), int(y - 40)))

def install():
    R.character = character2
