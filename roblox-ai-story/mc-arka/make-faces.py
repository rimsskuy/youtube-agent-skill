"""ARKA face atlas: transparent 1024x1024 decals, one per expression (drawn 4x supersampled with PIL).

usage: python3 make-faces.py            -> mc-arka/faces/face-<expr>.png + faces/atlas.png
The decal sits on the flat front of the head (see build-arka.py). Big readable eyes are the point:
eye white ~150 px wide on 1024, iris ~60% of the eye, two catchlights, heavy upper lash line,
so the face still reads at thumbnail size (research: the face must read in the first second).
"""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'faces')
SS = 4                     # supersampling
W = 1024 * SS
HAIR = (20, 26, 46)        # brows = hair base (midnight navy)
LASH = (16, 12, 14)
IRIS_OUT, IRIS_MID, IRIS_IN = (28, 16, 10), (92, 52, 24), (170, 112, 58)   # warm amber-brown
SKIN_SH = (150, 78, 44)

# expression: lid open, brow inner dy, brow outer dy, brow angle tilt, mouth, look (dx, dy), extras
# lid: 0 closed .. 1 normal .. 1.25 wide. negative dy = up.
EXPR = {
    'neutral':    dict(lid=1.0, bi=0, bo=0, mouth='flat'),
    'cool':       dict(lid=0.86, bi=10, bo=-4, mouth='smirk'),
    'smirk':      dict(lid=0.9, bi=4, bo=-10, mouth='smirk', browL=-14),
    'smile':      dict(lid=0.9, bi=-6, bo=-8, mouth='smile'),
    'grin':       dict(lid=0.8, bi=-8, bo=-10, mouth='grin'),
    'laugh':      dict(lid=0.0, bi=-14, bo=-14, mouth='laugh', happy=True),
    'happyClosed':dict(lid=0.0, bi=-8, bo=-8, mouth='smile', happy=True),
    'wink':       dict(lid=1.0, bi=-6, bo=-10, mouth='smirk', winkR=True),
    'surprised':  dict(lid=1.22, bi=-34, bo=-26, mouth='o', pupil=0.75),
    'shocked':    dict(lid=1.28, bi=-40, bo=-30, mouth='scream', pupil=0.55, sweat=True),
    'worried':    dict(lid=1.05, bi=-28, bo=8, mouth='wobble', sweat=True),
    'scared':     dict(lid=1.2, bi=-34, bo=12, mouth='scream', pupil=0.5, look=(0, 4), sweat=True),
    'sad':        dict(lid=0.85, bi=-24, bo=14, mouth='frown', look=(0, 10)),
    'cry':        dict(lid=0.8, bi=-28, bo=16, mouth='cry', tears=True, look=(0, 8)),
    'angry':      dict(lid=0.85, bi=30, bo=-14, mouth='teeth'),
    'determined': dict(lid=0.84, bi=22, bo=-12, mouth='tight'),
    'suspicious': dict(lid=0.62, bi=14, bo=0, mouth='side', browL=-26, look=(-14, 0)),
    'deadpan':    dict(lid=0.58, bi=6, bo=2, mouth='flat'),
    'annoyed':    dict(lid=0.52, bi=16, bo=-4, mouth='side', look=(12, 0)),
    'embarrassed':dict(lid=0.85, bi=-20, bo=6, mouth='wobble', blush=True, look=(16, 6), sweat=True),
    'sleepy':     dict(lid=0.3, bi=0, bo=6, mouth='flat'),
    'thinking':   dict(lid=0.9, bi=-10, bo=4, mouth='side', look=(18, -16), browL=-16),
    'noticing':   dict(lid=0.78, bi=18, bo=-6, mouth='flat', pupil=0.8, look=(-6, 0), glint=True),
    'lookLeft':   dict(lid=1.0, bi=0, bo=0, mouth='flat', look=(-22, 0)),
    'lookRight':  dict(lid=1.0, bi=0, bo=0, mouth='flat', look=(22, 0)),
    'yell':       dict(lid=1.1, bi=24, bo=-18, mouth='scream'),
}


def S(v): return v * SS


def qbez(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def thick_curve(d, pts, w0, w1, col):
    """tapered stroke along polyline (widths in 1024-space)."""
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((S(x + nx * w), S(y + ny * w))); right.append((S(x - nx * w), S(y - ny * w)))
    d.polygon(left + right[::-1], fill=col)


def draw_face(e):
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lid = e['lid']; bi, bo = e['bi'], e['bo']; lx, ly = e.get('look', (0, 0))
    EY, EXS = 478, (334, 690)
    for idx, cx in enumerate(EXS):
        s = -1 if idx == 0 else 1              # outer side direction
        right_eye = idx == 1
        ew = 128                               # half width of eye
        # ---- brow: thick tapered wedge, slight arch ----
        bL = e.get('browL', 0) if idx == 0 else 0
        inner = (cx - s * 70, EY - 118 + bi + bL)
        outer = (cx + s * 120, EY - 128 + bo + bL)
        mid = (cx + s * 20, EY - 150 + (bi + bo) / 2 + bL)
        thick_curve(d, qbez(inner, mid, outer), 34, 12, HAIR + (255,))
        closed = lid <= 0.01 or (e.get('winkR') and right_eye)
        if closed:
            if e.get('happy') or e.get('winkR'):   # ^ shape
                thick_curve(d, qbez((cx - ew, EY + 14), (cx, EY - 60), (cx + ew, EY + 14)), 18, 18, LASH + (255,))
            else:
                thick_curve(d, qbez((cx - ew, EY), (cx, EY + 34), (cx + ew, EY)), 16, 16, LASH + (255,))
            continue
        eh = 150 * lid                          # eye opening height
        top_y = EY - eh * 0.55
        bot_y = EY + eh * 0.42
        # almond: outer corner lifted a little
        top = qbez((cx - s * ew, EY + 8), (cx - s * 10, top_y - eh * 0.42), (cx + s * ew, EY - 10))
        bot = qbez((cx + s * ew, EY - 10), (cx + s * 10, bot_y + eh * 0.28), (cx - s * ew, EY + 8))
        eye_poly = [(S(x), S(y)) for x, y in top + bot]
        mask = Image.new('L', (W, W), 0); ImageDraw.Draw(mask).polygon(eye_poly, fill=255)
        layer = Image.new('RGBA', (W, W), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        ld.rectangle([0, 0, W, W], fill=(252, 249, 244, 255))
        # iris + pupil (radial gradient via rings)
        ir = 66; ix, iy = cx + lx - s * 4, EY + ly + 2
        for k in range(40, -1, -1):
            t = k / 40; r = ir * (0.35 + 0.65 * t)
            if t > 0.75: col = tuple(int(IRIS_OUT[j] + (IRIS_MID[j] - IRIS_OUT[j]) * (1 - (t - 0.75) / 0.25)) for j in range(3))
            else: col = tuple(int(IRIS_MID[j] + (IRIS_IN[j] - IRIS_MID[j]) * (1 - t / 0.75) * 0.8) for j in range(3))
            ld.ellipse([S(ix - r), S(iy - r * 1.06), S(ix + r), S(iy + r * 1.06)], fill=col + (255,))
        pr = 26 * e.get('pupil', 1.0)
        ld.ellipse([S(ix - pr), S(iy - pr * 1.1), S(ix + pr), S(iy + pr * 1.1)], fill=(10, 6, 4, 255))
        # upper-lid shadow inside the eye
        sh = Image.new('RGBA', (W, W), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        sd.polygon([(S(x), S(y + 26)) for x, y in top] + [(S(cx + s * ew), 0), (S(cx - s * ew), 0)], fill=(60, 30, 20, 90))
        sh = sh.filter(ImageFilter.GaussianBlur(S(10)))
        layer = Image.alpha_composite(layer, sh)
        ld = ImageDraw.Draw(layer)
        # catchlights (big + small): sell the "alive" look
        g = 1.25 if e.get('glint') else 1.0
        ld.ellipse([S(ix + 14), S(iy - 40), S(ix + 14 + 30 * g), S(iy - 40 + 30 * g)], fill=(255, 255, 255, 255))
        ld.ellipse([S(ix - 30), S(iy + 18), S(ix - 18), S(iy + 30)], fill=(255, 255, 255, 230))
        img.paste(layer, (0, 0), mask)
        d = ImageDraw.Draw(img)
        # heavy upper lash line with an outer flick, thin lower line
        thick_curve(d, top, 14, 20, LASH + (255,))
        tip = top[-1]
        thick_curve(d, [tip, (tip[0] + s * 26, tip[1] - 18)], 18, 4, LASH + (255,))
        thick_curve(d, bot[4:-6], 3, 6, (60, 30, 20, 170))
    # nose: soft side shade + tip
    thick_curve(d, qbez((520, 520), (540, 590), (514, 620)), 9, 5, SKIN_SH + (120,))
    # mouth
    m = e['mouth']; MX, MY = 512, 720
    ink = (70, 26, 18, 255)
    if m == 'flat': thick_curve(d, [(MX - 56, MY), (MX + 56, MY + 2)], 9, 9, ink)
    elif m == 'smirk': thick_curve(d, qbez((MX - 60, MY + 4), (MX + 10, MY + 14), (MX + 66, MY - 18)), 9, 10, ink)
    elif m == 'side': thick_curve(d, qbez((MX - 30, MY + 6), (MX + 20, MY + 2), (MX + 58, MY - 6)), 9, 9, ink)
    elif m == 'smile': thick_curve(d, qbez((MX - 72, MY - 10), (MX, MY + 40), (MX + 72, MY - 10)), 10, 10, ink)
    elif m == 'frown': thick_curve(d, qbez((MX - 62, MY + 16), (MX, MY - 20), (MX + 62, MY + 16)), 10, 10, ink)
    elif m == 'tight': thick_curve(d, qbez((MX - 52, MY + 6), (MX, MY - 4), (MX + 52, MY + 6)), 11, 11, ink)
    elif m == 'wobble':
        pts = [(MX - 60 + i * 6, MY + 8 * math.sin(i * 0.9)) for i in range(21)]; thick_curve(d, pts, 8, 8, ink)
    else:   # open mouths
        if m == 'o': box = (MX - 42, MY - 44, MX + 42, MY + 50); d.ellipse([S(v) for v in box], fill=(70, 22, 22, 255))
        else:
            shape = dict(grin=(96, -6, 66), laugh=(110, -14, 104), scream=(76, -44, 124), cry=(84, -22, 80), teeth=(84, -8, 50))[m]
            hw, top_y, h = shape
            poly = qbez((MX - hw, MY + top_y), (MX, MY + top_y - 10), (MX + hw, MY + top_y)) + \
                   qbez((MX + hw, MY + top_y), (MX, MY + top_y + h * 1.6), (MX - hw, MY + top_y))
            d.polygon([(S(x), S(y)) for x, y in poly], fill=(78, 22, 24, 255))
            # teeth strip + tongue
            if m in ('grin', 'laugh', 'teeth', 'scream', 'yell'):
                tp = qbez((MX - hw + 8, MY + top_y + 2), (MX, MY + top_y - 6), (MX + hw - 8, MY + top_y + 2))
                tp2 = qbez((MX + hw - 12, MY + top_y + 2), (MX, MY + top_y + 22), (MX - hw + 12, MY + top_y + 2))
                d.polygon([(S(x), S(y)) for x, y in tp + tp2], fill=(250, 246, 240, 255))
            if m in ('laugh', 'scream', 'cry'):
                d.ellipse([S(MX - hw * 0.5), S(MY + top_y + h * 0.48), S(MX + hw * 0.45), S(MY + top_y + h * 0.78)], fill=(196, 84, 84, 255))
    # extras
    if e.get('blush'):
        bl = Image.new('RGBA', (W, W), (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
        for cx in EXS: bd.ellipse([S(cx - 80), S(590), S(cx + 80), S(650)], fill=(230, 90, 90, 120))
        img = Image.alpha_composite(img, bl.filter(ImageFilter.GaussianBlur(S(14)))); d = ImageDraw.Draw(img)
        for cx in EXS:
            for k in range(3): thick_curve(d, [(cx - 40 + k * 30, 600), (cx - 54 + k * 30, 634)], 6, 6, (200, 60, 60, 200))
    if e.get('tears'):
        for cx in EXS:
            pts = [(cx + 40 + 6 * math.sin(i * 0.5), 520 + i * 14) for i in range(14)]
            thick_curve(d, pts, 26, 18, (150, 210, 255, 200))
    if e.get('sweat'):
        x, y = 800, 300
        d.polygon([(S(x), S(y)), (S(x - 26), S(y + 56)), (S(x + 26), S(y + 56))], fill=(160, 215, 255, 230))
        d.ellipse([S(x - 27), S(y + 34), S(x + 27), S(y + 88)], fill=(160, 215, 255, 230))
        d.ellipse([S(x - 8), S(y + 46), S(x + 4), S(y + 60)], fill=(255, 255, 255, 230))
    # crop the middle and blow it up 1.3x: bigger eyes on the head = readable at thumbnail size
    c = 117 * SS
    return img.crop((c, 90 * SS, W - c, 90 * SS + (W - 2 * c))).resize((1024, 1024), Image.LANCZOS)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    for name, e in EXPR.items():
        im = draw_face(e); im.save(os.path.join(OUT, f'face-{name}.png')); tiles.append((name, im))
    cols = 6; rows = math.ceil(len(tiles) / cols); T = 340
    sheet = Image.new('RGB', (cols * T, rows * (T + 40)), (217, 154, 108))
    dr = ImageDraw.Draw(sheet)
    try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    except OSError: font = None
    for i, (name, im) in enumerate(tiles):
        x, y = (i % cols) * T, (i // cols) * (T + 40)
        sheet.paste(im.resize((T, T), Image.LANCZOS), (x, y), im.resize((T, T), Image.LANCZOS))
        dr.text((x + 12, y + T + 4), name, fill=(30, 20, 14), font=font)
    sheet.save(os.path.join(OUT, 'atlas.png'))
    print(len(tiles), 'faces')
