"""Wallpaper Split drawing kit (Pillow + NumPy).

Draws every part of the style at any size (the numbers below are tuned for
1920x1080 and scale with the frame height):

    wallpaper(W, H)                      the vivid gradient desktop wallpaper (free, in code)
    icon_tile(glyph, size)               a white square tile, thin grey outline, black line glyph
    table(...)                           the comparison table with ticks and crosses popping in
    branches(...)                        thin curved lines branching from one point to several
    sketch(kind, box, progress)          thin grey wireframes (browser, phone, laptop) drawing on
    title(draw, text, xy, size)          plain black Inter title
    layout_boxes(layout, W, H)           where the card, the face and the screen sit per layout
    lerp_boxes(a, b, t)                  the 0.4 s move between two layouts
    compose(...)                         one finished frame: wallpaper, card or screen, face
    pop_scale(t), ease(t)                the pop-in overshoot and the camera / layout ease

Layouts (see VIDEO.md "Look"):
    "face"    the presenter full frame inside the wallpaper border
    "split"   white card left, tall presenter frame right
    "white"   a full-bleed white slide, the face in the corner card
    "screen"  a screen recording inside the wallpaper border, the face in the corner card
    "noface"  as "white" or "screen" but with no face card (for the Light face amount)

Fonts: Inter. Put Inter-Medium.ttf / Inter-SemiBold.ttf next to this file, in
./fonts/, or anywhere on the system; the kit searches the usual places.

Run `python3 wallsplit.py` for a smoke test that writes six frames to /tmp/ws-*.png.
Text that does not move is drawn once at integer positions, so it never shakes.
Anything that scales is drawn once at 3x and resized per frame (LANCZOS).
"""
import glob
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

# Colours measured from the reference frames
WALL = {  # anchor (x, y in 0..1) -> colour
    (0.00, 0.00): "#EAAC6B",  # warm amber, top left
    (0.35, 0.00): "#F25A52",  # coral, top
    (0.75, 0.00): "#E0407A",  # pink, top right of centre
    (1.00, 0.10): "#C33586",  # magenta, top right
    (0.00, 0.50): "#20A3DA",  # bright cyan blue, left middle
    (0.00, 1.00): "#1153A1",  # cobalt, bottom left
    (0.45, 1.00): "#13258A",  # deep navy, bottom centre
    (1.00, 1.00): "#6123C5",  # violet, bottom right
    (1.00, 0.55): "#A12FA8",  # plum, right middle
}
INK = (17, 17, 17)
GREY_LINE = (205, 205, 205)
GREY_TEXT = (120, 120, 120)
TICK = (29, 155, 240)       # #1D9BF0
CROSS = (232, 56, 92)       # #E8385C
WHITE = (255, 255, 255)


# ---------------------------------------------------------------- helpers
def ease(t):
    """Ease in-out (smoothstep with softer ends), for layout moves and the camera."""
    t = min(max(t, 0.0), 1.0)
    return t * t * t * (t * (6 * t - 15) + 10)


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def pop_scale(t, dur=0.22):
    """Scale for an icon popping in: 0.80 -> 1.04 -> 1.00 over `dur` seconds. t in seconds since start."""
    if t <= 0:
        return 0.0
    if t >= dur:
        return 1.0
    u = t / dur
    if u < 0.65:
        return 0.80 + (1.04 - 0.80) * ease_out(u / 0.65)
    return 1.04 - 0.04 * ease((u - 0.65) / 0.35)


def font(size, weight="Medium"):
    names = [f"Inter-{weight}.ttf", f"Inter-{weight}.otf", f"Inter_18pt-{weight}.ttf", "Inter-VariableFont_opsz,wght.ttf", "Inter.ttf"]
    dirs = [HERE, os.path.join(HERE, "fonts"), os.path.expanduser("~/Library/Fonts"), "/Library/Fonts",
            "/usr/share/fonts", os.path.expanduser("~/.fonts")]
    for d in dirs:
        for n in names:
            hits = glob.glob(os.path.join(d, "**", n), recursive=True)
            if hits:
                return ImageFont.truetype(hits[0], size)
    for fallback in ("DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(fallback, size)
        except OSError:
            pass
    return ImageFont.load_default()


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rounded_mask(size, radius, scale=3):
    w, h = size
    m = Image.new("L", (w * scale, h * scale), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * scale - 1, h * scale - 1], radius * scale, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def paste_rounded(base, img, box, radius, shadow=True):
    """Paste `img` resized into box (x0, y0, x1, y1) with rounded corners and a soft shadow."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    w, h = max(1, x1 - x0), max(1, y1 - y0)
    if shadow:
        s = Image.new("L", base.size, 0)
        off = max(2, int(base.size[1] * 0.006))
        ImageDraw.Draw(s).rounded_rectangle([x0, y0 + off, x1, y1 + off], radius, fill=70)
        s = s.filter(ImageFilter.GaussianBlur(base.size[1] * 0.012))
        base.paste((10, 10, 30), (0, 0), s)
    tile = img if img.size == (w, h) else img.resize((w, h), Image.LANCZOS)
    base.paste(tile.convert("RGB"), (x0, y0), rounded_mask((w, h), radius))


# ---------------------------------------------------------------- wallpaper
def wallpaper(W, H, grain=0.012, seed=3):
    """The glossy desktop gradient, drawn in code (inverse-distance blend of the anchor colours)."""
    sw, sh = 192, max(2, int(192 * H / W))
    ys, xs = np.mgrid[0:sh, 0:sw]
    xs = xs / (sw - 1)
    ys = ys / (sh - 1)
    acc = np.zeros((sh, sw, 3))
    wsum = np.zeros((sh, sw, 1))
    for (ax, ay), col in WALL.items():
        d2 = (xs - ax) ** 2 * (W / H) ** 2 + (ys - ay) ** 2
        w = 1.0 / (d2 + 0.02) ** 1.6
        acc += w[..., None] * np.array(hexrgb(col), float)
        wsum += w[..., None]
    small = Image.fromarray(np.clip(acc / wsum, 0, 255).astype(np.uint8))
    img = small.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(H * 0.01))
    if grain:
        rng = np.random.default_rng(seed)
        a = np.asarray(img).astype(float)
        a += rng.normal(0, 255 * grain, (H, W, 1))
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return img


# ---------------------------------------------------------------- layouts
def layout_boxes(layout, W, H):
    """Boxes (x0, y0, x1, y1) for 'card', 'face', 'screen' in a layout. Measured at 1920x1080."""
    k = H / 1080.0
    border = 33 * k
    corner = (W - 37 * k - 291 * k, H - 22 * k - 303 * k, W - 37 * k, H - 22 * k)
    if W < H:  # 9:16: card on top, face below, same wallpaper
        return {
            "split": {"card": (border, 120 * k, W - border, 120 * k + (W - 2 * border) * 0.75),
                      "face": (W * 0.14, H * 0.47, W * 0.86, H - 90 * k)},
            "face": {"face": (border, border, W - border, H - border)},
            "white": {"card": (0, 0, W, H), "face": (W - 30 * k - W * 0.30, H - 40 * k - W * 0.36, W - 30 * k, H - 40 * k)},
            "screen": {"screen": (border, H * 0.18, W - border, H * 0.62),
                       "face": (W - 30 * k - W * 0.30, H - 40 * k - W * 0.36, W - 30 * k, H - 40 * k)},
            "noface": {"card": (0, 0, W, H)},
        }[layout]
    return {
        "split": {"card": (81 * k, 165 * k, 81 * k + 0.62 * W, 915 * k),
                  "face": (W - 82 * k - 0.27 * W, 75 * k, W - 82 * k, 1005 * k)},
        "face": {"face": (border, border, W - border, H - border)},
        "white": {"card": (0, 0, W, H), "face": corner},
        "screen": {"screen": (border, border * 0.6, W - border, H - border * 0.6), "face": corner},
        "noface": {"card": (0, 0, W, H)},
    }[layout]


def lerp_boxes(a, b, t):
    """Move every box from layout a to layout b. t is 0..1 progress; eased here (about 0.4 s)."""
    e = ease(t)
    out = {}
    for key in set(a) | set(b):
        ba = a.get(key)
        bb = b.get(key)
        if ba is None:   # grows from the centre of where it lands
            cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            ba = (cx, cy, cx, cy)
        if bb is None:
            cx, cy = (ba[0] + ba[2]) / 2, (ba[1] + ba[3]) / 2
            bb = (cx, cy, cx, cy)
        out[key] = tuple(p + (q - p) * e for p, q in zip(ba, bb))
    return out


def presenter_placeholder(size):
    """A neutral stand-in for the HeyGen face, used only in storyboards and smoke tests."""
    w, h = size
    img = Image.new("RGB", (w, h), (44, 52, 56))
    d = ImageDraw.Draw(img)
    for i in range(h):
        c = int(40 + 30 * i / h)
        d.line([(0, i), (w, i)], fill=(c, c + 8, c + 14))
    cx = w / 2
    d.ellipse([cx - w * 0.16, h * 0.22, cx + w * 0.16, h * 0.22 + w * 0.36], fill=(196, 160, 138))
    d.rounded_rectangle([cx - w * 0.36, h * 0.58, cx + w * 0.36, h * 1.1], w * 0.2, fill=(20, 140, 130))
    return img


def compose(W, H, boxes, card=None, face=None, screen=None, wall=None):
    """One frame. `boxes` from layout_boxes or lerp_boxes. card/face/screen are PIL images (any size)."""
    frame = (wall or wallpaper(W, H)).copy()
    k = H / 1080.0
    if "screen" in boxes and screen is not None:
        paste_rounded(frame, screen, boxes["screen"], int(14 * k), shadow=False)
    if "card" in boxes:
        b = boxes["card"]
        full = b[2] - b[0] >= W - 1 and b[3] - b[1] >= H - 1
        radius = 0 if full else int(16 * k)
        paste_rounded(frame, card if card is not None else Image.new("RGB", (8, 8), WHITE), b, radius,
                      shadow=not full)
    if "face" in boxes:
        b = boxes["face"]
        bw, bh = int(b[2] - b[0]), int(b[3] - b[1])
        if bw > 2 and bh > 2:
            src = face if face is not None else presenter_placeholder((bw, bh))
            paste_rounded(frame, cover(src, (bw, bh)), b, int(16 * k))
    return frame


def cover(img, size):
    """Crop img to fill size (centre, biased a little up so the head stays in)."""
    w, h = size
    sw, sh = img.size
    s = max(w / sw, h / sh)
    nw, nh = int(math.ceil(sw * s)), int(math.ceil(sh * s))
    r = img.resize((nw, nh), Image.LANCZOS)
    x = (nw - w) // 2
    y = int((nh - h) * 0.35)
    return r.crop((x, y, x + w, y + h))


# ---------------------------------------------------------------- slide parts
def _glyph(d, g, c, r, lw):
    x, y = c
    if g == "cube":
        top = [(x, y - r), (x + r * 0.87, y - r * 0.5), (x, y), (x - r * 0.87, y - r * 0.5)]
        d.polygon(top, fill=INK)
        d.polygon([(x - r * 0.87, y - r * 0.4), (x - r * 0.05, y + r * 0.08), (x - r * 0.05, y + r), (x - r * 0.87, y + r * 0.5)], fill=INK)
        d.polygon([(x + r * 0.87, y - r * 0.4), (x + r * 0.05, y + r * 0.08), (x + r * 0.05, y + r), (x + r * 0.87, y + r * 0.5)], fill=INK)
    elif g == "orb":
        d.ellipse([x - r, y - r, x + r, y + r], fill=INK)
        d.ellipse([x - r * 0.55, y - r * 0.62, x - r * 0.05, y - r * 0.12], fill=WHITE)
    elif g == "ring":
        d.ellipse([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], outline=INK, width=lw)
        d.line([(x - r, y + r), (x + r, y - r)], fill=INK, width=lw)
    elif g == "spark":
        for a in range(4):
            ang = a * math.pi / 2
            d.polygon([(x + math.cos(ang) * r, y + math.sin(ang) * r),
                       (x + math.cos(ang + 0.6) * r * 0.25, y + math.sin(ang + 0.6) * r * 0.25),
                       (x, y), (x + math.cos(ang - 0.6) * r * 0.25, y + math.sin(ang - 0.6) * r * 0.25)], fill=INK)
    elif g == "play":
        d.rounded_rectangle([x - r, y - r * 0.75, x + r, y + r * 0.75], r * 0.2, outline=INK, width=lw)
        d.polygon([(x - r * 0.25, y - r * 0.35), (x + r * 0.4, y), (x - r * 0.25, y + r * 0.35)], fill=INK)
    elif g == "chat":
        d.rounded_rectangle([x - r, y - r * 0.8, x + r, y + r * 0.5], r * 0.3, outline=INK, width=lw)
        d.polygon([(x - r * 0.4, y + r * 0.45), (x - r * 0.55, y + r), (x, y + r * 0.45)], fill=INK)
    elif g == "plus":
        d.line([(x - r, y), (x + r, y)], fill=INK, width=lw)
        d.line([(x, y - r), (x, y + r)], fill=INK, width=lw)
    elif g == "store":
        d.rectangle([x - r, y - r * 0.2, x + r, y + r], outline=INK, width=lw)
        d.polygon([(x - r * 1.1, y - r * 0.2), (x - r * 0.8, y - r * 0.9), (x + r * 0.8, y - r * 0.9), (x + r * 1.1, y - r * 0.2)], outline=INK, width=lw)
        d.rectangle([x - r * 0.25, y + r * 0.3, x + r * 0.25, y + r], outline=INK, width=lw)
    elif g == "doc":
        d.rounded_rectangle([x - r * 0.7, y - r, x + r * 0.7, y + r], r * 0.15, outline=INK, width=lw)
        for i in range(3):
            yy = y - r * 0.45 + i * r * 0.4
            d.line([(x - r * 0.4, yy), (x + r * 0.4, yy)], fill=INK, width=lw)
    else:  # a plain dot for anything unknown
        d.ellipse([x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4], fill=INK)


_TILE_CACHE = {}


def icon_tile(glyph, size):
    """A square white tile with a thin grey outline and a black glyph. Drawn once at 3x, cached."""
    key = (glyph, size)
    if key not in _TILE_CACHE:
        S = size * 3
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, S - 1, S - 1], int(S * 0.06), fill=WHITE, outline=GREY_LINE, width=max(3, S // 60))
        _glyph(d, glyph, (S / 2, S / 2), S * 0.24, max(4, S // 26))
        _TILE_CACHE[key] = img
    return _TILE_CACHE[key]


def paste_scaled(base, img3x, centre, size, scale, alpha=1.0):
    """Paste a 3x-drawn RGBA image at `size` px times `scale`, centred on `centre` (floats ok)."""
    if scale <= 0.01:
        return
    s = max(1, int(round(size * scale)))
    im = img3x.resize((s, s), Image.LANCZOS)
    if alpha < 1:
        a = im.split()[3].point(lambda v: int(v * alpha))
        im.putalpha(a)
    base.paste(im, (int(round(centre[0] - s / 2)), int(round(centre[1] - s / 2))), im)


def title(draw, text, xy, size, anchor="mm", weight="Medium", fill=INK):
    """Plain black title. Keep xy whole numbers while it holds still."""
    draw.text((int(xy[0]), int(xy[1])), text, font=font(size, weight), fill=fill, anchor=anchor)


def tick_mark(base, centre, r, t, cross=False):
    """A blue tick (or red cross) in a filled circle, popping in. t = seconds since it started."""
    s = pop_scale(t, 0.18)
    if s <= 0:
        return
    S = int(r * 6)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, S - 1, S - 1], fill=CROSS if cross else TICK)
    lw = max(3, S // 9)
    if cross:
        d.line([(S * .32, S * .32), (S * .68, S * .68)], fill=WHITE, width=lw)
        d.line([(S * .68, S * .32), (S * .32, S * .68)], fill=WHITE, width=lw)
    else:
        d.line([(S * .28, S * .52), (S * .44, S * .67), (S * .72, S * .36)], fill=WHITE, width=lw, joint="curve")
    paste_scaled(base, img, centre, 2 * r, s)


def table(base, box, rows, cols, cells, t, col_gap=0.35, k=1.0):
    """Comparison table. rows: names down the left. cols: (glyph, label) across the top.
    cells[r][c]: True tick, False cross, a short string ("4x"), or None. Ticks pop in column by
    column, `col_gap` seconds apart, starting at t = 0. Returns nothing; draws on base."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(base)
    head_h = 120 * k
    row_h = (y1 - y0 - head_h) / max(1, len(rows))
    name_w = (x1 - x0) * 0.26
    col_w = (x1 - x0 - name_w) / max(1, len(cols))
    for c, (g, label) in enumerate(cols):
        cx = x0 + name_w + col_w * (c + 0.5)
        _glyph(d, g, (cx, y0 + 38 * k), 16 * k, max(2, int(3 * k)))
        title(d, label, (cx, y0 + 82 * k), int(18 * k), fill=GREY_TEXT)
    for r, name in enumerate(rows):
        yc = y0 + head_h + row_h * (r + 0.5)
        title(d, name, (x0 + 6 * k, yc), int(30 * k), anchor="lm")
        yl = int(y0 + head_h + row_h * (r + 1))
        for xx in range(int(x0), int(x1), int(10 * k)):  # dotted rule
            d.line([(xx, yl), (xx + 4 * k, yl)], fill=(225, 225, 225), width=max(1, int(k)))
        for c in range(len(cols)):
            v = cells[r][c]
            cx = x0 + name_w + col_w * (c + 0.5)
            tc = t - c * col_gap - r * 0.06
            if v is True or v is False:
                tick_mark(base, (cx, yc), 13 * k, tc, cross=(v is False))
            elif v and tc > 0:
                title(d, v, (cx, yc), int(26 * k), weight="SemiBold")


def _bezier(p0, p1, p2, p3, n=48):
    pts = []
    for i in range(n + 1):
        u = i / n
        a = (1 - u) ** 3
        b = 3 * u * (1 - u) ** 2
        c = 3 * u * u * (1 - u)
        e = u ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return pts


def branches(base, start, ends, progress, width=2, colour=INK, dashed=False, horizontal=True):
    """Thin curved lines from one point to several, drawing on (progress 0..1, eased).
    Supersampled 3x so the lines stay smooth while they grow."""
    W, H = base.size
    S = 3
    layer = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(layer)
    p = ease(progress)
    for e in ends:
        if horizontal:
            mx = (start[0] + e[0]) / 2
            pts = _bezier(start, (mx, start[1]), (mx, e[1]), e)
        else:
            my = (start[1] + e[1]) / 2
            pts = _bezier(start, (start[0], my), (e[0], my), e)
        n = max(2, int(len(pts) * p))
        pts = [(x * S, y * S) for x, y in pts[:n]]
        if dashed:
            for i in range(0, len(pts) - 1, 2):
                d.line(pts[i:i + 2], fill=255, width=width * S)
        else:
            d.line(pts, fill=255, width=width * S, joint="curve")
    m = layer.resize((W, H), Image.LANCZOS)
    base.paste(colour, (0, 0), m)


def sketch(base, kind, box, progress, colour=(150, 150, 150), width=2):
    """Thin grey wireframes drawing on: 'browser', 'phone', 'laptop', 'box' (a button box)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    segs = []
    if kind == "browser":
        segs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0)),
                ((x0, y0 + h * .12), (x1, y0 + h * .12))]
        segs += [((x0 + w * .1, y0 + h * (.3 + i * .14)), (x0 + w * (.85 - .15 * (i % 2)), y0 + h * (.3 + i * .14))) for i in range(4)]
    elif kind == "phone":
        segs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
        segs += [((x0 + w * .15, y0 + h * (.2 + i * .1)), (x0 + w * .85, y0 + h * (.2 + i * .1))) for i in range(3)]
    elif kind == "laptop":
        segs = [((x0 + w * .08, y0), (x1 - w * .08, y0)), ((x1 - w * .08, y0), (x1 - w * .08, y1 - h * .12)),
                ((x1 - w * .08, y1 - h * .12), (x0 + w * .08, y1 - h * .12)), ((x0 + w * .08, y1 - h * .12), (x0 + w * .08, y0)),
                ((x0, y1 - h * .12), (x1, y1 - h * .12)), ((x1, y1 - h * .12), (x1 - w * .04, y1)), ((x1 - w * .04, y1), (x0 + w * .04, y1)),
                ((x0 + w * .04, y1), (x0, y1 - h * .12))]
        segs += [((x0 + w * .2, y0 + h * (.25 + i * .15)), (x1 - w * .2, y0 + h * (.25 + i * .15))) for i in range(3)]
    else:  # box
        segs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    S = 3
    W, H = base.size
    layer = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(layer)
    total = sum(math.dist(a, b) for a, b in segs)
    left = ease(progress) * total
    for a, b in segs:
        L = math.dist(a, b)
        if left <= 0:
            break
        f = min(1.0, left / L)
        d.line([(a[0] * S, a[1] * S), ((a[0] + (b[0] - a[0]) * f) * S, (a[1] + (b[1] - a[1]) * f) * S)], fill=255, width=width * S)
        left -= L
    base.paste(colour, (0, 0), layer.resize((W, H), Image.LANCZOS))


def icon_row_card(size, glyphs, t, gap=0.28, fly=None, k=1.0, label=None, label_t=None):
    """The opening build in the white card: icons pop in one by one (`gap` s apart), then, if `fly`
    (seconds since the fly started) is given, they slide together into an overlapping stack and
    shrink toward the top left while `label` fades in beside it. Returns an RGB card image."""
    w, h = size
    card = Image.new("RGB", (w, h), WHITE)
    tile = int(96 * k)
    n = len(glyphs)
    span = n * tile + (n - 1) * 24 * k
    sx = (w - span) / 2 + tile / 2
    cy = h / 2
    f = 0 if fly is None else ease(min(1, fly / 0.55))
    stack_c = (w * 0.22, h * 0.5)
    for i, g in enumerate(glyphs):
        s = pop_scale(t - i * gap)
        home = (sx + i * (tile + 24 * k), cy)
        tgt = (stack_c[0] + i * 10 * k, stack_c[1] - i * 10 * k)
        c = (home[0] + (tgt[0] - home[0]) * f, home[1] + (tgt[1] - home[1]) * f)
        paste_scaled(card, icon_tile(g, tile), c, tile, s * (1 - 0.35 * f))
    if label and label_t is not None and label_t > 0:
        d = ImageDraw.Draw(card)
        a = min(1.0, label_t / 0.25)
        col = tuple(int(255 + (v - 255) * a) for v in INK)
        title(d, label, (int(w * 0.30), int(h * 0.5)), int(40 * k), anchor="lm", fill=col)
    return card


# ---------------------------------------------------------------- smoke test
if __name__ == "__main__":
    W, H = 1920, 1080
    k = H / 1080
    wall = wallpaper(W, H)
    glyphs = ["ring", "orb", "cube", "spark"]

    # 1 split, icons popping in
    b = layout_boxes("split", W, H)
    cw, ch = int(b["card"][2] - b["card"][0]), int(b["card"][3] - b["card"][1])
    compose(W, H, b, card=icon_row_card((cw, ch), glyphs, 0.75, k=k), wall=wall).save("/tmp/ws-1-split.png")
    # 2 split, stacked + title
    compose(W, H, b, card=icon_row_card((cw, ch), glyphs, 2.0, fly=0.6, k=k, label="One plan, four tools", label_t=0.3),
            wall=wall).save("/tmp/ws-2-title.png")
    # 3 white slide with the table, face in the corner
    card = Image.new("RGB", (W, H), WHITE)
    table(card, (160 * k, 170 * k, 1560 * k, 760 * k), ["Starter", "Plus", "Pro", "Team"],
          [("ring", "Chat"), ("orb", "Search"), ("cube", "Build"), ("spark", "Agents"), ("play", "Video"), ("doc", "Usage")],
          [[True, True, False, False, False, "1x"], [True, True, True, False, False, "4x"],
           [True, True, True, True, True, "15x"], [True, True, True, True, True, "50x"]], 1.4, k=k)
    compose(W, H, layout_boxes("white", W, H), card=card, wall=wall).save("/tmp/ws-3-table.png")
    # 4 branches + sketches
    card = Image.new("RGB", (W, H), WHITE)
    for i, g in enumerate(["chat", "spark", "plus"]):
        paste_scaled(card, icon_tile(g, int(84 * k)), (560 * k + i * 400 * k, 260 * k), int(84 * k), 1)
    branches(card, (960 * k, 640 * k), [(560 * k, 302 * k), (960 * k, 302 * k), (1360 * k, 302 * k)], 0.9, width=3, horizontal=False)
    paste_scaled(card, icon_tile("orb", int(110 * k)), (960 * k, 700 * k), int(110 * k), 1)
    compose(W, H, layout_boxes("white", W, H), card=card, wall=wall).save("/tmp/ws-4-branches.png")
    card = Image.new("RGB", (W, H), WHITE)
    sketch(card, "browser", (420 * k, 330 * k, 900 * k, 660 * k), 1.0)
    sketch(card, "phone", (960 * k, 320 * k, 1080 * k, 640 * k), 0.8)
    sketch(card, "laptop", (1130 * k, 380 * k, 1560 * k, 660 * k), 0.5)
    compose(W, H, layout_boxes("white", W, H), card=card, wall=wall).save("/tmp/ws-5-sketch.png")
    # 6 mid-transition split -> screen
    scr = Image.new("RGB", (W, H), (22, 22, 24))
    ImageDraw.Draw(scr).text((W // 2, H // 2), "your screen recording", font=font(int(44 * k)), fill=(200, 200, 200), anchor="mm")
    mid = lerp_boxes(layout_boxes("split", W, H), layout_boxes("screen", W, H), 0.5)
    compose(W, H, mid, card=Image.new("RGB", (8, 8), WHITE), screen=scr, wall=wall).save("/tmp/ws-6-move.png")
    print("wrote /tmp/ws-1..6 *.png")
