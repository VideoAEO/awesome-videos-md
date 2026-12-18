"""Kinetic Swiss: draw one frame of any shot type, in code.

Everything in this style is flat shapes and type, so every frame is drawn here
with Pillow and NumPy. No image generator is needed.

    from draw import Frame, SCENES
    img = SCENES["word"](Frame(1080, 1920), t=0.5, words=["MOVE"], caption="THE FOUR VERBS")

Shot types: init, word, primitives, particles, carousel, stats, blobs,
marquee, screen (promo,
with my screenshot), end. Each scene takes `p`, its progress from 0 to 1, so the same call renders a
still for the storyboard or every frame of the shot for the final video.
`hud()` draws the frame that stays on top of every shot.

Fonts (free, OFL): Archivo Black, Instrument Serif Italic, JetBrains Mono.
Put the .ttf files in ./fonts or set FONT_DIR.
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

INK = (19, 19, 17)        # #131311  dark stage
RED = (230, 64, 38)       # #E64026  the one accent, also a full stage
PAPER = (230, 227, 218)   # #E6E3DA  light stage
GREY = (62, 62, 60)       # #3E3E3C  ghost type on the dark stage
WHITE = (242, 240, 234)   # #F2F0EA  type on the dark stage

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(os.path.dirname(__file__), "fonts"))
_FONTS = {
    "heavy": "ArchivoBlack-Regular.ttf",
    "serif": "InstrumentSerif-Italic.ttf",
    "mono": "JetBrainsMono[wght].ttf",
}


def font(kind, size):
    f = ImageFont.truetype(os.path.join(FONT_DIR, _FONTS[kind]), max(6, int(size)))
    if kind == "mono":
        try:
            f.set_variation_by_axes([500])
        except Exception:
            pass
    return f


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


class Frame:
    """Size helper. `u` is one unit on a 1080 px short side."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.u = min(w, h) / 1080
        self.portrait = h > w * 1.2
        self.landscape = w > h * 1.2

    def new(self, bg):
        img = Image.new("RGB", (self.w, self.h), bg)
        return img, ImageDraw.Draw(img)


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


def fit(d, s, kind, size, max_w):
    f = font(kind, size)
    while text_w(d, s, f) > max_w and size > 12:
        size *= 0.94
        f = font(kind, size)
    return f


# ---------------------------------------------------------------- HUD

def hud(img, fr, *, series="SERIES '26", t=0.0, total=15.0, chapter=0, chapters=7,
        label="INIT", bpm=120, dark=True, since=1.0):
    """The frame on top of every shot: corner brackets, series label, timecode,
    chapter counter, BPM dot and a ruler that fills with red as the video plays."""
    d = ImageDraw.Draw(img)
    u = fr.u
    fg = WHITE if dark else INK
    dim = tuple(int(c * 0.55 + (INK if not dark else (0, 0, 0))[i] * 0.45) for i, c in enumerate(fg))
    m = 36 * u
    L = 34 * u
    lw = max(2, int(3 * u))
    for x, y, sx, sy in [(m, m, 1, 1), (fr.w - m, m, -1, 1), (m, fr.h - m, 1, -1), (fr.w - m, fr.h - m, -1, -1)]:
        d.line([(x, y + sy * L), (x, y), (x + sx * L, y)], fill=fg, width=lw)
    f = font("mono", 22 * u)
    top = m + 24 * u
    d.text((m + 22 * u, top), series.upper(), font=f, fill=fg)
    frames = int(round(t * 30))
    tc = f"00:00:{frames // 30:02d}:{frames % 30:02d}"
    d.text((fr.w - m - 22 * u - text_w(d, tc, f), top), tc, font=f, fill=fg)
    # bottom: chapter counter, BPM, ruler
    by = fr.h - m - 120 * u
    num = f"{chapter:02d}"
    d.text((m + 22 * u, by), num, font=f, fill=fg)
    x = m + 22 * u + text_w(d, num, f)
    d.text((x, by), f"/{chapters:02d} ", font=f, fill=dim)
    x += text_w(d, f"/{chapters:02d} ", f)
    lab = label.upper()
    if since < 0.25:  # the label scrambles, then settles letter by letter
        keep = int(len(lab) * since / 0.25)
        junk = "+$>=*#/%"
        lab = lab[:keep] + "".join(junk[(i * 7 + int(since * 60)) % len(junk)] for i in range(len(lab) - keep))
    d.text((x, by), lab, font=f, fill=fg)
    bt = f"{bpm} BPM"
    bx = fr.w - m - 22 * u - text_w(d, bt, f)
    d.text((bx, by), bt, font=f, fill=fg)
    r = 9 * u
    d.ellipse([bx - 2.6 * r - r, by + 13 * u - r, bx - 2.6 * r + r, by + 13 * u + r], fill=fg)
    ry = by + 52 * u
    x0, x1 = m + 22 * u, fr.w - m - 22 * u
    d.line([(x0, ry), (x1, ry)], fill=fg, width=max(1, int(2 * u)))
    for i in range(11):
        tx = x0 + (x1 - x0) * i / 10
        d.line([(tx, ry - 10 * u), (tx, ry + 10 * u)], fill=fg, width=max(1, int(2 * u)))
    prog = min(max(t / total, 0), 1)
    d.line([(x0, ry), (x0 + (x1 - x0) * prog, ry)], fill=RED, width=max(3, int(6 * u)))
    return img


def crosshair_grid(d, fr, color, step=None):
    step = step or 130 * fr.u
    a = 9 * fr.u
    y = step / 2
    while y < fr.h:
        x = step / 2
        while x < fr.w:
            d.line([(x - a, y), (x + a, y)], fill=color, width=1)
            d.line([(x, y - a), (x, y + a)], fill=color, width=1)
            x += step
        y += step


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


# ---------------------------------------------------------------- scenes

def scene_init(fr, p=0.5, *, ghost="'26", status="> INITIALIZING", sub="120 BPM · 30 FPS"):
    """Dark boot screen: ghost year, crosshair grid, a ring with ticks and a red dot."""
    img, d = fr.new(INK)
    crosshair_grid(d, fr, mix(INK, WHITE, 0.25))
    gf = fit(d, ghost, "heavy", 380 * fr.u, fr.w * 0.9)
    d.text((fr.w * 0.5 - text_w(d, ghost, gf) / 2 + (1 - ease_out(p * 2)) * 200 * fr.u, fr.h * 0.12), ghost, font=gf, fill=GREY)
    cx, cy, R = fr.w / 2, fr.h * 0.5, 170 * fr.u
    d.line([(0, cy), (fr.w, cy)], fill=mix(INK, WHITE, 0.2), width=1)
    d.line([(cx, 0), (cx, fr.h)], fill=mix(INK, WHITE, 0.2), width=1)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=WHITE, width=max(2, int(3 * fr.u)))
    for i in range(24):
        a = i / 24 * 2 * math.pi
        d.line([(cx + math.cos(a) * R * 1.12, cy + math.sin(a) * R * 1.12),
                (cx + math.cos(a) * R * 1.2, cy + math.sin(a) * R * 1.2)], fill=WHITE, width=max(1, int(2 * fr.u)))
    pr = (14 + 8 * abs(math.sin(p * math.pi * 4))) * fr.u
    if p < 0.3:  # drop from above the frame with one small bounce
        q = p / 0.3
        dy = -(1 - q) ** 2 * cy * 1.1 if q < 0.75 else -abs(math.sin((q - 0.75) / 0.25 * math.pi)) * 40 * fr.u
    else:
        dy = 0
    d.ellipse([cx - pr, cy + dy - pr * 1.4, cx + pr, cy + dy + pr * 1.4], fill=RED)
    f = font("mono", 30 * fr.u)
    s = status[: max(1, int(len(status) * min(1, p * 1.6)))] + ("█" if p < 0.9 else "")
    d.text((cx - text_w(d, status, f) / 2, cy + R + 110 * fr.u), s, font=f, fill=WHITE)
    f2 = font("mono", 20 * fr.u)
    d.text((cx - text_w(d, sub, f2) / 2, cy + R + 160 * fr.u), sub, font=f2, fill=GREY)
    return img


def scene_word(fr, p=0.5, *, words=("MOVE",), caption="", kicker="", serif=False):
    """One big word on the red stage, swapped on each beat. Type guides behind it."""
    img, d = fr.new(RED)
    k = len(words)
    i = min(int(p * k), k - 1)
    w = words[i]
    kind = "serif" if serif or w.islower() else "heavy"
    size = (330 if kind == "serif" else 240) * fr.u
    f = fit(d, w, kind, size, fr.w * 0.86)
    lp = (p * k) - i
    b = d.textbbox((0, 0), w, font=f)
    tw, th = b[2] - b[0], b[3] - b[1]
    x = fr.w * 0.07
    y = fr.h * 0.46 - th / 2
    cy = fr.h * 0.46
    R = fr.w * 0.36
    d.ellipse([fr.w * 0.74 - R, cy - R, fr.w * 0.74 + R, cy + R], outline=INK, width=max(1, int(2 * fr.u)))
    for gy, gl in [(y + b[1], "CAP HEIGHT"), (y + b[3], "BASELINE")]:
        d.line([(0, gy), (fr.w, gy)], fill=INK, width=max(1, int(2 * fr.u)))
        gf = font("mono", 16 * fr.u)
        d.text((fr.w * 0.93 - text_w(d, gl, gf), gy - 26 * fr.u), gl, font=gf, fill=INK)
    # each word pops in: a short slide and a 2-frame skew on the beat
    off = (1 - ease_out(lp * 5)) * 60 * fr.u
    layer = Image.new("RGBA", (int(tw + 40 * fr.u), int(th + b[1] + 60 * fr.u)), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((10 * fr.u, 10 * fr.u), w, font=f, fill=INK)
    px, py = int(x - 10 * fr.u + off), int(y - 10 * fr.u)
    if lp < 0.12:  # first frames of each word: halves sliced and offset, then snap together
        k2 = (1 - lp / 0.12)
        hh = layer.size[1] // 2
        top, bot = layer.crop((0, 0, layer.size[0], hh)), layer.crop((0, hh, layer.size[0], layer.size[1]))
        img.paste(top, (px - int(90 * fr.u * k2), py), top)
        img.paste(bot, (px + int(90 * fr.u * k2), py + hh), bot)
    else:
        img.paste(layer, (px, py), layer)
    mf = font("mono", 22 * fr.u)
    if kicker:
        d.text((x, fr.h * 0.27), kicker.upper(), font=mf, fill=INK)
    if caption:
        d.text((x, y + b[3] + 70 * fr.u), "— " + caption.upper(), font=mf, fill=INK)
    return img


def scene_primitives(fr, p=0.5, *, word="form.", caption="FIG. 02 — COMPOSITION"):
    """Light stage with the seven primitives and one serif word."""
    img, d = fr.new(PAPER)
    u = fr.u
    for gx in (fr.w * 0.25, fr.w * 0.5, fr.w * 0.75):
        d.line([(gx, 0), (gx, fr.h)], fill=mix(PAPER, INK, 0.06), width=1)
    cx, cy = fr.w * 0.5, fr.h * 0.42
    e = ease_out(p * 2.2)
    R = 230 * u
    # dashed circle
    for i in range(90):
        a0, a1 = i / 90 * 2 * math.pi, (i + 0.5) / 90 * 2 * math.pi
        d.line([(cx + math.cos(a0) * R * 1.2, cy + math.sin(a0) * R * 1.2),
                (cx + math.cos(a1) * R * 1.2, cy + math.sin(a1) * R * 1.2)], fill=INK, width=max(1, int(2 * u)))
    r = R * 0.8 * e
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    hr = 150 * u
    hx, hy = cx - 200 * u, cy + 70 * u + (1 - e) * 300 * u
    d.pieslice([hx - hr, hy - hr, hx + hr, hy + hr], 0, 180, fill=RED)
    tx, ty = cx - 300 * u, cy - 340 * u
    rot = (1 - e) * 1.2 + p * 0.4
    pts = [(tx + math.cos(rot + k * 2.094) * 95 * u, ty + math.sin(rot + k * 2.094) * 95 * u) for k in range(3)]
    d.polygon(pts, outline=INK, width=max(2, int(5 * u)))
    dx, dy, ds = cx + 250 * u, cy + 120 * u, 80 * u
    d.polygon([(dx, dy - ds), (dx + ds, dy), (dx, dy + ds), (dx - ds, dy)], fill=INK)
    bh = 420 * u * ease_out(p * 3)
    d.rectangle([cx + 300 * u, cy - 260 * u, cx + 340 * u, cy - 260 * u + bh], fill=RED)
    sf = fit(d, word, "serif", 230 * u, fr.w * 0.55)
    d.text((fr.w * 0.08, cy + R * 1.35), word, font=sf, fill=INK)
    for i in range(4):
        for j in range(4):
            if (i + j) % 3 == 0 and p < 0.5:
                continue
            ox, oy = cx + 200 * u + i * 34 * u, cy + R * 1.5 + j * 34 * u
            d.ellipse([ox - 7 * u, oy - 7 * u, ox + 7 * u, oy + 7 * u], fill=INK)
    mf = font("mono", 20 * u)
    d.text((fr.w * 0.08, cy + R * 1.35 + 260 * u), caption.upper(), font=mf, fill=INK)
    return img


def _card(d, box, u, line=INK):
    d.rounded_rectangle(box, radius=18 * u, outline=line, width=max(2, int(3 * u)))


def scene_stats(fr, p=0.5, *, big=("FRAMES RENDERED", 450), small=(("EASING CURVES", 37), ("KEYFRAMES BY HAND", 0)),
                banner="RENDER COMPLETE", chart="MOTION ENERGY"):
    """Light stage UI dashboard: numbers count up, bars grow, a toggle flips, a line draws."""
    img, d = fr.new(PAPER)
    u = fr.u
    x0, x1 = fr.w * 0.09, fr.w * 0.91
    y = fr.h * 0.17 if fr.portrait else fr.h * 0.16
    lab = font("mono", 19 * u)
    e = ease_out(p * 1.4)
    if p > 0.55:
        d.rounded_rectangle([x0, y - 70 * u, x1, y - 20 * u], radius=25 * u, fill=INK)
        d.ellipse([x0 + 22 * u, y - 52 * u, x0 + 36 * u, y - 38 * u], fill=RED)
        d.text((x0 + 52 * u, y - 58 * u), banner.upper(), font=lab, fill=WHITE)
    H = 300 * u
    gap = 26 * u
    # 16:9 puts the big card on the left and the rest in a column on the right
    bx1 = (x0 + x1) / 2 - gap / 2 if fr.landscape else x1
    _card(d, [x0, y, bx1, y + (2 * H + gap if fr.landscape else H)], u)
    d.text((x0 + 28 * u, y + 26 * u), big[0], font=lab, fill=INK)
    d.rounded_rectangle([bx1 - 120 * u, y + 22 * u, bx1 - 26 * u, y + 56 * u], radius=17 * u, fill=RED)
    d.text((bx1 - 108 * u, y + 28 * u), "30 FPS", font=font("mono", 16 * u), fill=WHITE)
    d.text((x0 + 26 * u, y + 70 * u), str(int(big[1] * e)), font=font("heavy", (230 if fr.landscape else 170) * u), fill=INK)
    if fr.landscape:
        x0 = bx1 + gap
        y2 = y
    else:
        y2 = y + H + gap
    cw = (x1 - x0 - gap) / 2
    for k, (name, val) in enumerate(small):
        bx = x0 + k * (cw + gap)
        _card(d, [bx, y2, bx + cw, y2 + H], u)
        d.text((bx + 24 * u, y2 + 24 * u), name, font=lab, fill=INK)
        d.text((bx + 22 * u, y2 + 64 * u), str(int(val * e)), font=font("heavy", 110 * u), fill=INK)
        if k == 0:
            for j, hgt in enumerate([0.4, 0.7, 0.5, 0.9, 0.6, 1.0, 0.3]):
                hh = 80 * u * hgt * ease_out(p * 2 - j * 0.08)
                c = RED if j == 5 else INK
                d.rectangle([bx + 26 * u + j * 40 * u, y2 + H - 30 * u - hh, bx + 52 * u + j * 40 * u, y2 + H - 30 * u], fill=c)
        else:
            on = p > 0.6
            tx, ty = bx + 26 * u, y2 + H - 90 * u
            d.rounded_rectangle([tx, ty, tx + 110 * u, ty + 52 * u], radius=26 * u, outline=INK, fill=RED if on else None, width=max(2, int(3 * u)))
            kx = tx + (84 if on else 26) * u
            d.ellipse([kx - 20 * u, ty + 6 * u, kx + 20 * u, ty + 46 * u], fill=INK)
            d.text((tx + 130 * u, ty + 14 * u), "AUTOMATED " + ("ON" if on else "OFF"), font=lab, fill=INK)
    y3 = y2 + H + 26 * u
    _card(d, [x0, y3, x1, y3 + H], u)
    d.text((x0 + 28 * u, y3 + 26 * u), chart, font=lab, fill=INK)
    n = 60
    pts = []
    for i in range(int(n * min(1, p * 1.3)) + 1):
        t = i / n
        pts.append((x0 + 30 * u + t * (x1 - x0 - 60 * u),
                    y3 + H - 50 * u - (t * 120 + 25 * math.sin(t * 14)) * u))
    if len(pts) > 1:
        d.line(pts, fill=RED, width=max(3, int(5 * u)))
        ex, ey = pts[-1]
        d.ellipse([ex - 9 * u, ey - 9 * u, ex + 9 * u, ey + 9 * u], fill=INK)
    return img


def scene_blobs(fr, p=0.5, *, word="fluid."):
    """Dark stage, red metaballs that merge and split, one serif word in white."""
    img, d = fr.new(INK)
    u = fr.u
    cx, cy = fr.w * 0.5, fr.h * 0.42
    for k in range(4):
        rr = (180 + k * 110) * u
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=mix(INK, WHITE, 0.1), width=1)
    s = 4
    W, H = fr.w // s, fr.h // s
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    field = np.zeros((H, W), np.float32)
    t = p * 2 * math.pi
    balls = [(0, 0, 105), (60 + math.cos(t) * 170, -40 + math.sin(t) * 110, 80), (math.cos(-t * 1.3) * 90, 260 + math.sin(t) * 50, 72),
             (-230, -230 + math.sin(t * 2) * 40, 46), (250, 300 + 40 * math.cos(t * 0.7), 22), (-260, 170, 30)]
    for bx, by, br in balls:
        px, py, pr = (cx + bx * u) / s, (cy + by * u) / s, br * u / s
        field += pr ** 2 / ((xx - px) ** 2 + (yy - py) ** 2 + 1)
    mask = Image.fromarray(((field > 1.6) * 255).astype(np.uint8)).resize((fr.w, fr.h), Image.BILINEAR)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2 * u))
    img.paste(Image.new("RGB", img.size, RED), (0, 0), mask)
    sf = fit(d, word, "serif", 230 * u, fr.w * 0.6)
    n = max(1, int(len(word) * min(1, p * 2)))
    d.text((fr.w * 0.06, fr.h * 0.66), word[:n], font=sf, fill=WHITE)
    return img


def scene_marquee(fr, p=0.5, *, word="MOTION"):
    """Red stage packed with rows of the same word that slide in opposite directions."""
    img, d = fr.new(RED)
    u = fr.u
    hf = font("heavy", 120 * u)
    sf = font("serif", 140 * u)
    rows = int(fr.h / (150 * u)) + 1
    for r in range(rows):
        heavy = r % 2 == 0
        f = hf if heavy else sf
        unit = (word.upper() if heavy else word.lower()) + "  •  "
        uw = text_w(d, unit, f)
        y = r * 150 * u - 20 * u
        direction = 1 if r % 2 else -1
        x = (direction * p * uw * 2.5) % uw - uw
        if heavy and r % 4 == 0:
            d.rectangle([0, y + 15 * u, fr.w, y + 150 * u], fill=INK)
        col = RED if (heavy and r % 4 == 0) else INK
        while x < fr.w:
            d.text((x, y), unit, font=f, fill=col)
            x += uw
    return img


def scene_end(fr, p=0.5, *, name="BRAND", line="made for you", url="example.com"):
    """Dark end card: the name builds in, a red dot, one serif line, one pill."""
    img, d = fr.new(INK)
    u = fr.u
    glow = Image.new("L", (fr.w, fr.h), 0)
    ImageDraw.Draw(glow).ellipse([fr.w * 0.1, fr.h * 0.3, fr.w * 0.9, fr.h * 0.6], fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(160 * u))
    img.paste(Image.new("RGB", img.size, (120, 30, 18)), (0, 0), glow)
    d = ImageDraw.Draw(img)
    hf = fit(d, name, "heavy", 150 * u, fr.w * 0.74)
    x, y = fr.w * 0.09, fr.h * 0.40
    b = d.textbbox((x, y), name, font=hf)
    lh = int(b[3] - y + 10 * u)
    cx0 = x
    for i, ch in enumerate(name):  # letters rise from below a hidden baseline, 0.05 of the shot apart
        q = ease_out((p - i * 0.04) / 0.18)
        if q > 0:
            cw = int(text_w(d, ch, hf) + 4 * u)
            lay = Image.new("RGBA", (cw, lh), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((0, 0), ch, font=hf, fill=WHITE)
            lay = lay.crop((0, 0, cw, lh))
            off = int((1 - q) * lh)
            img.paste(lay.crop((0, 0, cw, lh - off)), (int(cx0), int(y + off)), lay.crop((0, 0, cw, lh - off)))
        cx0 += d.textlength(ch, font=hf)
    d = ImageDraw.Draw(img)
    if p > 0.45:
        r = 12 * u
        d.ellipse([b[2] + 6 * u, b[1] - 4 * u, b[2] + 6 * u + 2 * r, b[1] - 4 * u + 2 * r], fill=RED)
        d.text((x, b[3] + 20 * u), line, font=font("serif", 80 * u), fill=RED)
    if p > 0.6:
        yy = b[3] + 150 * u
        d.line([(x, yy), (fr.w * 0.91, yy)], fill=GREY, width=1)
        pf = font("mono", 18 * u)
        pw = text_w(d, url.upper(), pf) + 70 * u
        d.rounded_rectangle([x, yy + 60 * u, x + pw, yy + 104 * u], radius=22 * u, outline=WHITE, width=max(1, int(2 * u)))
        d.ellipse([x + 18 * u, yy + 76 * u, x + 30 * u, yy + 88 * u], fill=RED)
        d.text((x + 44 * u, yy + 70 * u), url.upper(), font=pf, fill=WHITE)
    return img


def scene_screen(fr, p=0.5, *, image=None, caption="FIG. 03 — THE PRODUCT", word=""):
    """Light stage with one of my product screenshots in a rounded ink card (promo only)."""
    img, d = fr.new(PAPER)
    u = fr.u
    for gx in (fr.w * 0.25, fr.w * 0.5, fr.w * 0.75):
        d.line([(gx, 0), (gx, fr.h)], fill=mix(PAPER, INK, 0.06), width=1)
    maxw, maxh = fr.w * 0.82, fr.h * (0.48 if fr.landscape else 0.52)
    shot = Image.open(image).convert("RGB") if image else Image.new("RGB", (1600, 1000), WHITE)
    k = min(maxw / shot.width, maxh / shot.height)
    shot = shot.resize((int(shot.width * k), int(shot.height * k)), Image.LANCZOS)
    r = int(18 * u)
    mask = Image.new("L", shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, shot.width - 1, shot.height - 1], radius=r, fill=255)
    x = int((fr.w - shot.width) / 2)
    y = int(fr.h * (0.4 if fr.landscape else 0.42) - shot.height / 2 + (1 - ease_out(p * 2.5)) * 120 * u)
    img.paste(shot, (x, y), mask)
    d.rounded_rectangle([x, y, x + shot.width, y + shot.height], radius=r, outline=INK, width=max(2, int(3 * u)))
    d.ellipse([x + 24 * u, y - 46 * u, x + 40 * u, y - 30 * u], fill=RED)
    mf = font("mono", 20 * u)
    d.text((x + 52 * u, y - 50 * u), caption.upper(), font=mf, fill=INK)
    if word:
        sf = fit(d, word, "serif", (110 if fr.landscape else 200) * u, fr.w * 0.8)
        d.text((x, y + shot.height + (10 if fr.landscape else 40) * u), word, font=sf, fill=INK)
    return img


def scene_particles(fr, p=0.5, *, word="systems.", count=1200, stats=True):
    """Dark stage: a cloud of dots on a turning sphere with two orbit rings and a red glow.
    In the last third the sphere flattens to a disc and collapses to one red point."""
    img, d = fr.new(INK)
    u = fr.u
    cx, cy, R = fr.w * 0.5, fr.h * 0.42, 300 * u
    glow = Image.new("L", (fr.w, fr.h), 0)
    ImageDraw.Draw(glow).ellipse([cx - R, cy - R, cx + R, cy + R], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(120 * u))
    img.paste(Image.new("RGB", img.size, (110, 28, 16)), (0, 0), glow)
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(7)
    v = rng.normal(size=(count, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    a = p * 2.6
    x = v[:, 0] * math.cos(a) + v[:, 2] * math.sin(a)
    z = -v[:, 0] * math.sin(a) + v[:, 2] * math.cos(a)
    yv = v[:, 1]
    morph = 1.0 if p < 0.6 else max(0.0, 1 - (p - 0.6) / 0.35)   # 1 sphere, 0 point
    flat = min(1.0, max(0.0, (0.8 - p) / 0.2)) if p > 0.6 else 1.0
    gather = ease_out(min(1.0, p / 0.25))                         # dots fly in at the start
    scatter = (1 - gather) * rng.normal(size=(count, 2)) * 2.5
    sx = cx + (x * morph + scatter[:, 0]) * R
    sy = cy + (yv * flat * morph * 0.95 + scatter[:, 1]) * R
    for i in range(count):
        r = (1.6 + z[i] * 0.9) * u
        col = RED if i % 9 == 0 else mix(INK, WHITE, 0.45 + 0.4 * (z[i] + 1) / 2)
        d.ellipse([sx[i] - r, sy[i] - r, sx[i] + r, sy[i] + r], fill=col)
    if morph < 0.05:
        d.ellipse([cx - 8 * u, cy - 8 * u, cx + 8 * u, cy + 8 * u], fill=RED)
    for k, tilt in enumerate((0.35, -0.5)):
        rx, ry = R * 1.25, R * (0.35 + 0.1 * k)
        pts = []
        for j in range(121):
            t = j / 120 * 2 * math.pi
            ex, ey = math.cos(t) * rx, math.sin(t) * ry
            pts.append((cx + ex * math.cos(tilt) - ey * math.sin(tilt), cy + ex * math.sin(tilt) + ey * math.cos(tilt)))
        d.line(pts, fill=mix(INK, WHITE, 0.4), width=max(1, int(2 * u)))
    if stats:
        mf = font("mono", 19 * u)
        rows = [("PARTICLES", f"{count:,}"), ("ROT.Y", f"{(a * 57.3) % 360:05.1f}°"),
                ("STATE", "SPHERE" if morph > 0.5 else "POINT"), ("MORPH", f"{morph:.2f}")]
        for i, (k, val) in enumerate(rows):
            yy = fr.h * 0.11 + i * 30 * u
            d.text((fr.w * 0.09, yy), k, font=mf, fill=GREY if i == 3 else mix(INK, WHITE, 0.6))
            d.text((fr.w * 0.33, yy), val, font=mf, fill=WHITE)
    sf = fit(d, word, "serif", 200 * u, fr.w * 0.7)
    n = max(1, int(len(word) * min(1, p * 2.5)))
    d.text((fr.w * 0.07, fr.h * 0.68), word[:n], font=sf, fill=WHITE)
    return img


ICONS = ["triangle", "arch", "plus", "square", "ring", "bars", "dots", "wave", "circle", "diamond"]


def _icon(d, kind, cx, cy, s, col):
    if kind == "triangle":
        d.polygon([(cx, cy - s), (cx + s * 0.9, cy + s * 0.8), (cx - s * 0.9, cy + s * 0.8)], fill=col)
    elif kind == "arch":
        d.pieslice([cx - s, cy - s * 0.6, cx + s, cy + s * 1.4], 180, 360, fill=col)
    elif kind == "plus":
        w = s * 0.32
        d.rectangle([cx - w, cy - s, cx + w, cy + s], fill=col)
        d.rectangle([cx - s, cy - w, cx + s, cy + w], fill=col)
    elif kind == "square":
        d.rectangle([cx - s * 0.7, cy - s * 0.7, cx + s * 0.7, cy + s * 0.7], fill=col)
    elif kind == "ring":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=max(2, int(s * 0.25)))
    elif kind == "bars":
        for k in range(3):
            d.rectangle([cx - s, cy - s * 0.7 + k * s * 0.6, cx + s, cy - s * 0.4 + k * s * 0.6], fill=col)
    elif kind == "dots":
        for i in range(3):
            for j in range(3):
                d.ellipse([cx + (i - 1) * s * 0.6 - s * 0.18, cy + (j - 1) * s * 0.6 - s * 0.18,
                           cx + (i - 1) * s * 0.6 + s * 0.18, cy + (j - 1) * s * 0.6 + s * 0.18], fill=col)
    elif kind == "wave":
        d.line([(cx - s + k * s / 10, cy + math.sin(k / 3) * s * 0.4) for k in range(21)], fill=col, width=max(2, int(s * 0.2)))
    elif kind == "diamond":
        d.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill=col)
    else:
        d.ellipse([cx - s * 0.8, cy - s * 0.8, cx + s * 0.8, cy + s * 0.8], fill=col)


def scene_carousel(fr, p=0.5, *, word="DEPTH", labels=None, icons=None):
    """Red stage: a ring of ten cards turning in 3D. It starts small and seen from above,
    then swings round and in close, front card in off-white. Outlined repeats of one word
    scroll above and below, with mono stats."""
    img, d = fr.new(RED)
    u = fr.u
    icons = icons or ICONS
    labels = labels or [k.upper() for k in icons]
    of = font("heavy", 190 * u)
    unit = word.upper() + " "
    uw = text_w(d, unit, of)
    for row, yy, dirn in ((0, fr.h * 0.10, -1), (1, fr.h * 0.66, 1)):
        x = (dirn * p * uw * 1.2) % uw - uw
        while x < fr.w:
            d.text((x, yy), unit, font=of, fill=RED, stroke_width=max(1, int(2 * u)), stroke_fill=INK)
            x += uw
    n = len(icons)
    near = ease_in_out(min(1.0, p / 0.7))              # far and tilted -> close and level
    R = (170 + 330 * near) * u
    tilt = 0.55 * (1 - near) + 0.12
    cx, cy = fr.w / 2, fr.h * 0.45
    rot = -p * 2.2
    cards = []
    for i in range(n):
        a = rot + i / n * 2 * math.pi
        z = math.cos(a)
        cards.append((z, i, math.sin(a)))
    cards.sort()
    for z, i, sx in cards:
        sc = (0.55 + 0.45 * (z + 1) / 2) * (0.45 + 0.75 * near)
        w, h = 210 * u * sc * (0.35 + 0.65 * abs(z) if z < 0 else 1), 300 * u * sc
        x0 = cx + sx * R - w / 2
        y0 = cy + z * R * tilt - h / 2
        front = z > 0.93
        col = PAPER if front else (INK if i % 3 else (150, 150, 146))
        d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=14 * u * sc, fill=col)
        ic = INK if front or col != INK else PAPER
        _icon(d, icons[i], x0 + w / 2, y0 + h * 0.5, min(w, h) * 0.26, ic)
        if sc > 0.6:
            mf = font("mono", 15 * u * sc / 0.8)
            d.text((x0 + 16 * u * sc, y0 + 14 * u * sc), f"{i + 1:02d}", font=mf, fill=ic)
            d.text((x0 + 16 * u * sc, y0 + h - 36 * u * sc), labels[i], font=mf, fill=ic)
    mf = font("mono", 18 * u)
    for k, (a, b) in enumerate([("CARDS", str(n)), ("PERSPECTIVE", "1600PX"), ("ROT.Y", f"{int(rot * 57.3) % 360 - 360}°")]):
        d.text((fr.w * 0.09, fr.h * 0.25 + k * 26 * u), a, font=mf, fill=mix(RED, INK, 0.5))
        d.text((fr.w * 0.36, fr.h * 0.25 + k * 26 * u), b, font=mf, fill=INK)
    return img


SCENES = {
    "init": scene_init,
    "word": scene_word,
    "primitives": scene_primitives,
    "stats": scene_stats,
    "blobs": scene_blobs,
    "particles": scene_particles,
    "carousel": scene_carousel,
    "marquee": scene_marquee,
    "screen": scene_screen,
    "end": scene_end,
}
DARK = {"init", "blobs", "particles", "end"}
