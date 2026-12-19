"""Constellation Studio drawing kit (Pillow + NumPy).

Every graphic beat of the style, drawn in code at any size (1920x1080 by default).
Call the functions once per frame and animate their numbers over time (t, p).
Run this file on its own for a smoke test: it writes one still per beat to /tmp/cs-smoke/.

Fonts: Poppins (Bold, Medium) and Inter (Regular, Medium, SemiBold, Bold), free from
Google Fonts. Put them in kit/fonts/ or install them; set CS_FONTS to another folder.
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080

# ---- palette (sampled from the style's reference frames) ----
BLACK = (11, 11, 13)          # stage base #0B0B0D
VIOLET = (76, 28, 150)        # glow core #4C1C96
VIOLET_D = (43, 17, 82)       # glow edge #2B1152
LILAC = (135, 70, 236)        # filled squares, number chips #8746EC
LILAC_L = (201, 166, 245)     # badges, key words #C9A6F5
EMPTY = (41, 25, 74)          # empty squares #29194A
RIM = (235, 154, 233)         # sphere rim #EB9AE9
RIM_HOT = (255, 226, 254)     # sphere rim highlight #FFE2FE
BLOOM = (128, 24, 99)         # magenta bloom #801863
CARD = (24, 20, 34)           # dark cards #181422
CARD_EDGE = (62, 48, 96)      # card outline #3E3060
WHITE = (255, 255, 255)
GREY = (185, 169, 214)        # sub-lines #B9A9D6
DIM = (120, 112, 140)

# ---- fonts ----
_FONT_DIRS = [os.environ.get("CS_FONTS", ""), os.path.join(os.path.dirname(__file__), "fonts"),
              os.path.expanduser("~/Library/Fonts"), "/Library/Fonts", "/usr/share/fonts/opentype/inter",
              "/usr/share/fonts/truetype", os.path.expanduser("~/.fonts")]
_FONT_FILES = {
    "head": ["Poppins-ExtraBold.ttf", "Poppins-Bold.ttf"],
    "head_m": ["Poppins-SemiBold.ttf", "Poppins-Medium.ttf"],
    "body": ["Inter-Regular.otf", "Inter-Regular.ttf", "Inter.ttf"],
    "body_m": ["Inter-Medium.otf", "Inter-Medium.ttf"],
    "body_sb": ["Inter-SemiBold.otf", "Inter-SemiBold.ttf"],
    "body_b": ["Inter-Bold.otf", "Inter-Bold.ttf"],
}
_cache = {}


def font(kind, size):
    key = (kind, int(size))
    if key in _cache:
        return _cache[key]
    for d in _FONT_DIRS:
        if not d or not os.path.isdir(d):
            continue
        for root, _, files in os.walk(d):
            for name in _FONT_FILES[kind]:
                if name in files:
                    f = ImageFont.truetype(os.path.join(root, name), int(size))
                    _cache[key] = f
                    return f
    f = ImageFont.truetype("DejaVuSans-Bold.ttf" if kind.startswith("head") else "DejaVuSans.ttf", int(size))
    _cache[key] = f
    return f


# ---- timing helpers ----
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(p):
    """Smooth in-out (cubic)."""
    p = clamp(p)
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


def ease_out(p):
    p = clamp(p)
    return 1 - (1 - p) ** 3


def prog(t, start, dur):
    """0 before start, 1 after start+dur."""
    return clamp((t - start) / dur) if dur > 0 else float(t >= start)


def S(w):
    """Scale factor against 1920 wide, so every size below works at 1080x1920 or 1080x1350 too."""
    return w / 1920.0


# ---- the stage ----
def stage(w=W, h=H, corner="br", strength=1.0, drift=0.0):
    """Near-black stage with a big soft violet glow rising from one corner.
    corner: 'br', 'bl', 'b' (bottom centre). drift (0-1) slides the glow a little over a beat."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx = {"br": 0.78, "bl": 0.22, "b": 0.5}[corner] * w + drift * 0.04 * w
    cy = 1.12 * h
    rx, ry = 0.62 * w, 0.78 * h
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    core = np.clip(1 - d, 0, 1) ** 1.6 * strength
    edge = np.clip(1.25 - d, 0, 1) ** 2.2 * strength
    img = np.zeros((h, w, 3), np.float32) + np.array(BLACK, np.float32)
    img += edge[..., None] * (np.array(VIOLET_D, np.float32) - np.array(BLACK, np.float32)) * 0.9
    img += core[..., None] * (np.array(VIOLET, np.float32) * 1.35 - np.array(VIOLET_D, np.float32) * 0.6)
    # fine grain so the gradient never bands after encoding
    rng = np.random.default_rng(7)
    img += rng.normal(0, 1.4, (h, w, 1)).astype(np.float32)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def glow_layer(size, draw_fn, blur, gain=1.0):
    """Draw shapes on a black layer, blur them, return the layer for screen-blending."""
    lay = Image.new("RGB", size, (0, 0, 0))
    draw_fn(ImageDraw.Draw(lay))
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    if gain != 1.0:
        a = np.asarray(lay, np.float32) * gain
        lay = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return lay


def screen(base, layer):
    a = np.asarray(base, np.float32) / 255
    b = np.asarray(layer, np.float32) / 255
    return Image.fromarray(np.clip((1 - (1 - a) * (1 - b)) * 255, 0, 255).astype(np.uint8))


# ---- the sphere (hero object) ----
def sphere(img, cx, cy, r, t=0.0, stars=7, opacity=1.0, seed=3, links=True):
    """The glowing glass sphere with star points joined by faint lines.
    t (seconds) turns the stars slowly; opacity fades the whole thing in."""
    w, h = img.size
    s = S(w)
    rng = random.Random(seed)
    # interior: near-black core, a wide inner glow towards the edge (violet on the upper left,
    # hot magenta-pink on the lower right, as if lit by the stage glow), then a soft lilac rim
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / max(r, 1)
    inside = np.clip((1.0 - d) * r, 0, 1)  # anti-aliased disc
    lr = np.clip(((xx - cx) + (yy - cy)) / (2 * r) * 0.5 + 0.5, 0, 1)[..., None]  # 0 upper-left .. 1 lower-right
    edge_col = np.array((110, 45, 190), np.float32) * (1 - lr) + np.array((235, 70, 185), np.float32) * lr
    inner = np.clip(d, 0, 1) ** 4.5
    col = np.array((10, 4, 14), np.float32) * (1 - inner[..., None]) + edge_col * inner[..., None]
    ring = np.exp(-((d - 1.0) * r / (3.0 * s + 1)) ** 2)
    base = np.asarray(img, np.float32)
    out = base * (1 - inside[..., None] * opacity) + col * inside[..., None] * opacity
    out += ring[..., None] * (edge_col * 0.5 + 110) * 0.6 * opacity
    # soft bloom outside the rim, stronger on the lower right
    bloom = np.clip(1 - (d - 1.0) / 0.35, 0, 1) ** 3 * (d > 1.0)
    out += bloom[..., None] * edge_col * (0.25 + 0.35 * lr) * opacity
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    # stars (rotate slowly about the vertical axis)
    pts = []
    for i in range(stars):
        lon = rng.uniform(0, 2 * math.pi) + t * 0.25
        lat = rng.uniform(-0.9, 0.9)
        x3, z3 = math.cos(lat) * math.sin(lon), math.cos(lat) * math.cos(lon)
        px, py = cx + x3 * r * 0.72, cy + math.sin(lat) * r * 0.72
        pts.append((px, py, 0.55 + 0.45 * (z3 + 1) / 2))
    dr = ImageDraw.Draw(img, "RGBA")
    if links:  # each star joins its two nearest neighbours: a loose mesh, not a chain
        done = set()
        for i, (x, y, _) in enumerate(pts):
            near = sorted(range(len(pts)), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)[1:3]
            for j in near:
                if (j, i) in done:
                    continue
                done.add((i, j))
                dr.line([pts[i][:2], pts[j][:2]], fill=(255, 255, 255, int(80 * opacity)), width=max(1, int(2 * s)))
    star_glow = glow_layer(img.size, lambda g: [g.ellipse([x - r * 0.05 * k, y - r * 0.05 * k, x + r * 0.05 * k, y + r * 0.05 * k], fill=(255, 220, 255)) for x, y, k in pts], 8 * s, gain=opacity)
    img = screen(img, star_glow)
    dr = ImageDraw.Draw(img, "RGBA")
    for x, y, k in pts:
        rr = r * 0.028 * k
        dr.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, int(255 * opacity)))
    return img


# ---- text helpers ----
def text(img, xy, s_, size, kind="body", fill=WHITE, anchor="la", alpha=1.0, tracking=0):
    dr = ImageDraw.Draw(img, "RGBA")
    f = font(kind, size)
    col = tuple(fill[:3]) + (int(255 * alpha),)
    if tracking:
        x, y = xy
        for ch in s_:
            dr.text((x, y), ch, font=f, fill=col, anchor=anchor)
            x += f.getlength(ch) + tracking
    else:
        dr.text(xy, s_, font=f, fill=col, anchor=anchor)
    return f.getbbox(s_, anchor=anchor)


def write_on(img, xy, s_, size, p, kind="body_m", fill=WHITE, anchor="la", cps=None):
    """Type a line on left to right. p = 0..1 of the line. The leading letter fades in, so it never pops."""
    n = len(s_)
    shown = p * n
    whole = int(shown)
    if whole > 0:
        text(img, xy, s_[:whole], size, kind, fill, anchor)
    if whole < n and shown - whole > 0:
        f = font(kind, size)
        dx = f.getlength(s_[:whole]) if anchor[0] == "l" else 0
        text(img, (xy[0] + dx, xy[1]), s_[whole], size, kind, fill, anchor, alpha=shown - whole)


def rrect(img, box, r, fill=None, outline=None, width=1, alpha=1.0):
    dr = ImageDraw.Draw(img, "RGBA")
    f = None if fill is None else tuple(fill[:3]) + (int((fill[3] if len(fill) > 3 else 255) * alpha),)
    o = None if outline is None else tuple(outline[:3]) + (int((outline[3] if len(outline) > 3 else 255) * alpha),)
    dr.rounded_rectangle(box, r, fill=f, outline=o, width=width)


# ---- beats ----
def chapter_card(img, n, title_lines, p=1.0, t=0.0):
    """Section opener: '- n -' then a two-line title, the sphere's top half rising from the bottom edge.
    p 0..1: the sphere rises and the title fades up."""
    w, h = img.size
    s = S(w)
    e = ease_out(p)
    r = 0.34 * w
    img = sphere(img, w / 2, h + r * 0.62 - e * h * 0.08, r, t=t, stars=5, opacity=e)
    a = ease(prog(p, 0.25, 0.6))
    text(img, (w / 2, h * 0.36), f"- {n} -", 36 * s, "head_m", WHITE, "mm", alpha=a)
    for i, line in enumerate(title_lines):
        text(img, (w / 2, h * 0.44 + i * 54 * s), line, 46 * s, "head", WHITE, "mm", alpha=a)
    return img


def link_line(img, a, b, p=1.0, width=2, alpha=0.8):
    """Thin white line drawn from a to b over p."""
    x = a[0] + (b[0] - a[0]) * ease(p)
    y = a[1] + (b[1] - a[1]) * ease(p)
    ImageDraw.Draw(img, "RGBA").line([a, (x, y)], fill=(255, 255, 255, int(255 * alpha)), width=width)


def avatar_badge(img, c, r, p=1.0):
    """Round lilac badge with a white person icon (the viewer or the creator)."""
    k = ease_out(p)
    if k <= 0:
        return
    rr = r * (0.8 + 0.2 * k)
    g = glow_layer(img.size, lambda d: d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=LILAC), rr * 0.5, gain=0.6 * k)
    img.paste(screen(img, g))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=LILAC + (int(255 * k),))
    hr = rr * 0.28
    dr.ellipse([c[0] - hr, c[1] - rr * 0.48, c[0] + hr, c[1] - rr * 0.48 + 2 * hr], fill=(255, 255, 255, int(255 * k)))
    dr.pieslice([c[0] - rr * 0.5, c[1] + rr * 0.02, c[0] + rr * 0.5, c[1] + rr * 0.95], 180, 360, fill=(255, 255, 255, int(255 * k)))


def square_grid(img, origin, cols, rows, cell, gap, lit, p=1.0, panel=True, lit_col=LILAC, glow=True):
    """Audience grid: rounded squares, `lit` = set of (col,row) that light up.
    p 0..1 lights them in a wave from left to right."""
    w, h = img.size
    s = S(w)
    x0, y0 = origin
    gw, gh = cols * cell + (cols - 1) * gap, rows * cell + (rows - 1) * gap
    if panel:
        pad = 40 * s
        rrect(img, [x0 - pad, y0 - pad, x0 + gw + pad, y0 + gh + pad], 26 * s, fill=(20, 14, 30, 200), outline=CARD_EDGE + (160,), width=max(1, int(2 * s)))
    on = []
    dr = ImageDraw.Draw(img, "RGBA")
    for cx in range(cols):
        for cy in range(rows):
            bx, by = x0 + cx * (cell + gap), y0 + cy * (cell + gap)
            k = 0.0
            if (cx, cy) in lit:
                k = ease(clamp(p * (cols + 3) - cx - cy * 0.3, 0, 1))
            col = tuple(int(EMPTY[i] + (lit_col[i] - EMPTY[i]) * k) for i in range(3))
            dr.rounded_rectangle([bx, by, bx + cell, by + cell], cell * 0.18, fill=col)
            if k > 0.05:
                on.append((bx, by, k))
    if glow and on:
        g = glow_layer(img.size, lambda d: [d.rounded_rectangle([bx, by, bx + cell, by + cell], cell * 0.18, fill=tuple(int(c * k) for c in lit_col)) for bx, by, k in on], cell * 0.35, gain=0.55)
        img.paste(screen(img, g))
    return (x0, y0, gw, gh)


def stat_label(img, xy, label, value, s_=1.0, alpha=1.0):
    """'Users: 100M' style label: small grey word, bigger lilac number."""
    w, _ = img.size
    s = S(w)
    b = text(img, xy, label, 22 * s, "body_m", GREY, "ls", alpha)
    f = font("body_m", 22 * s)
    text(img, (xy[0] + f.getlength(label) + 10 * s, xy[1]), value, 38 * s, "head", LILAC_L, "ls", alpha)


def step_panel(img, box, title, steps, p=1.0, numbered="circle"):
    """Right-hand panel: title with a thin lilac underline, then numbered steps arriving one by one.
    steps = [(bold line, grey sub-line), ...]; p 0..1 over the whole build."""
    w, _ = img.size
    s = S(w)
    x0, y0, x1, y1 = box
    a = ease(prog(p, 0, 0.15))
    text(img, (x0, y0), title, 42 * s, "head", WHITE, "la", a)
    tw = font("head", 42 * s).getlength(title)
    ImageDraw.Draw(img, "RGBA").line([(x0, y0 + 62 * s), (x0 + (tw + 20 * s) * a, y0 + 62 * s)], fill=LILAC + (255,), width=max(2, int(3 * s)))
    n = len(steps)
    for i, (head, sub) in enumerate(steps):
        k = ease_out(prog(p, 0.15 + i * 0.85 / n, 0.85 / n * 0.6))
        if k <= 0:
            continue
        yy = y0 + 120 * s + i * 150 * s + (1 - k) * 18 * s
        cx, cy, rr = x0 + 26 * s, yy + 24 * s, 26 * s
        dr = ImageDraw.Draw(img, "RGBA")
        if numbered == "circle":
            dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=LILAC + (int(255 * k),), outline=(255, 255, 255, int(200 * k)), width=max(1, int(2 * s)))
        else:
            dr.rounded_rectangle([cx - rr, cy - rr, cx + rr, cy + rr], 8 * s, fill=LILAC + (int(255 * k),))
        text(img, (cx, cy), str(i + 1), 28 * s, "head", WHITE, "mm", k)
        text(img, (x0 + 76 * s, yy + 4 * s), head, 32 * s, "body_sb", WHITE, "la", k)
        if sub:
            text(img, (x0 + 76 * s, yy + 50 * s), sub, 24 * s, "body", GREY, "la", k * 0.9)


def block_list(img, heading_lines, items, p=1.0, highlight=None):
    """'4 ways' layout: a big left heading, numbered rows on the right.
    Rows arrive one by one; `highlight` rows turn into solid lilac blocks (the recap move)."""
    w, h = img.size
    s = S(w)
    for i, line in enumerate(heading_lines):
        text(img, (130 * s, 230 * s + i * 66 * s), line, 62 * s, "head", WHITE, "la", ease(prog(p, 0, 0.12)))
    n = len(items)
    for i, (head, sub) in enumerate(items):
        k = ease_out(prog(p, 0.12 + i * 0.8 / n, 0.5 / n))
        if k <= 0:
            continue
        x0, y0 = 1040 * s, 160 * s + i * 190 * s + (1 - k) * 16 * s
        hi = highlight and i in highlight
        if hi:
            rrect(img, [x0, y0 - 14 * s, x0 + 740 * s, y0 + 120 * s], 10 * s, fill=LILAC + (255,), alpha=k)
        rrect(img, [x0 + 12 * s, y0, x0 + 64 * s, y0 + 52 * s], 8 * s, fill=(LILAC if not hi else (255, 255, 255)) + (255,), alpha=k)
        text(img, (x0 + 38 * s, y0 + 26 * s), str(i + 1), 30 * s, "head", WHITE if not hi else LILAC, "mm", k)
        text(img, (x0 + 90 * s, y0 + 2 * s), head, 30 * s, "body_sb", WHITE, "la", k)
        if sub:
            text(img, (x0 + 90 * s, y0 + 46 * s), sub, 22 * s, "body", WHITE if hi else GREY, "la", k * 0.85)


def tip_cards(img, items, box, p=1.0, icon=True):
    """Dark rounded cards stacked on the right: small round icon, 'Title • No. n' in bold, a grey line under."""
    w, _ = img.size
    s = S(w)
    x0, y0, x1 = box
    n = len(items)
    for i, (head, sub) in enumerate(items):
        k = ease_out(prog(p, i / n, 0.6 / n))
        if k <= 0:
            continue
        yy = y0 + i * 128 * s + (1 - k) * 14 * s
        rrect(img, [x0, yy, x1, yy + 112 * s], 10 * s, fill=CARD + (235,), outline=CARD_EDGE + (200,), width=max(1, int(2 * s)), alpha=k)
        if icon:
            avatar_badge(img, (x0 + 40 * s, yy + 40 * s), 18 * s, k)
        text(img, (x0 + 74 * s, yy + 22 * s), f"{head} \u2022 No. {i + 1}", 26 * s, "body_b", WHITE, "la", k)
        text(img, (x0 + 74 * s, yy + 62 * s), sub, 21 * s, "body", GREY, "la", k * 0.85)


def face_card(img, face, box, p=1.0, radius=18):
    """The presenter small in a rounded card (lower left) while a list fills the rest.
    face = an RGB frame of the presenter (any size); it is cropped to the box's shape."""
    w, _ = img.size
    s = S(w)
    x0, y0, x1, y1 = [int(v) for v in box]
    k = ease_out(p)
    bw, bh = x1 - x0, y1 - y0
    fw, fh = face.size
    sc = max(bw / fw, bh / fh)
    f = face.resize((int(fw * sc) + 1, int(fh * sc) + 1), Image.LANCZOS)
    f = f.crop(((f.width - bw) // 2, int((f.height - bh) * 0.25), (f.width - bw) // 2 + bw, int((f.height - bh) * 0.25) + bh))
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], int(radius * s), fill=int(255 * k))
    img.paste(f, (x0, y0 + int((1 - k) * 20 * s)), mask)
    rrect(img, [x0, y0, x1, y1], radius * s, outline=CARD_EDGE + (220,), width=max(1, int(2 * s)), alpha=k)


def question_card(img, label, line, xy, p=1.0, blur_bg=True):
    """Frosted dark card over the (blurred) presenter: lilac 'Question:' label, one white line.
    Call with the presenter frame as img; blur_bg softens the area behind the card."""
    w, _ = img.size
    s = S(w)
    k = ease_out(p)
    x0, y0 = xy
    f = font("body_m", 24 * s)
    cw = max(f.getlength(line), 260 * s) + 60 * s
    box = [int(x0), int(y0), int(x0 + cw), int(y0 + 120 * s)]
    if blur_bg:
        reg = img.crop(box).filter(ImageFilter.GaussianBlur(18 * s))
        img.paste(Image.blend(img.crop(box), reg, k), box[:2])
    rrect(img, box, 14 * s, fill=(60, 40, 110, 150), outline=(150, 120, 230, 170), width=max(1, int(2 * s)), alpha=k)
    text(img, (x0 + 30 * s, y0 + 22 * s), label, 22 * s, "body_sb", LILAC_L, "la", k)
    text(img, (x0 + 30 * s, y0 + 60 * s), line, 24 * s, "body_m", WHITE, "la", k)


def chip(img, c, label, p=1.0, icon="funnel"):
    """Frosted chip with an icon square and a label, for things orbiting the sphere."""
    w, _ = img.size
    s = S(w)
    k = ease_out(p)
    f = font("body_m", 30 * s)
    cw, ch = f.getlength(label) + 120 * s, 84 * s
    x0, y0 = c[0] - cw / 2, c[1] - ch / 2 + (1 - k) * 12 * s
    rrect(img, [x0, y0, x0 + cw, y0 + ch], 12 * s, fill=(30, 18, 52, 220), outline=(130, 90, 220, 230), width=max(1, int(2 * s)), alpha=k)
    dr = ImageDraw.Draw(img, "RGBA")
    ix, iy, ir = x0 + 44 * s, y0 + ch / 2, 18 * s
    if icon == "funnel":
        dr.polygon([(ix - ir, iy - ir), (ix + ir, iy - ir), (ix + ir * 0.25, iy + ir * 0.1), (ix + ir * 0.25, iy + ir), (ix - ir * 0.25, iy + ir * 0.7), (ix - ir * 0.25, iy + ir * 0.1)], fill=LILAC + (int(255 * k),))
    else:
        dr.rounded_rectangle([ix - ir, iy - ir, ix + ir, iy + ir], 5 * s, fill=LILAC + (int(255 * k),))
    text(img, (x0 + 84 * s, y0 + ch / 2), label, 30 * s, "body_m", WHITE, "lm", k)


def topic_card(img, box, label, p=1.0, glyph="?"):
    """Tall dark card with a big lilac glyph and a small label (topic or category)."""
    w, _ = img.size
    s = S(w)
    k = ease_out(p)
    x0, y0, x1, y1 = box
    y0 += (1 - k) * 16 * s
    y1 += (1 - k) * 16 * s
    rrect(img, [x0, y0, x1, y1], 14 * s, fill=(26, 20, 40, 230), outline=CARD_EDGE + (220,), width=max(1, int(2 * s)), alpha=k)
    text(img, ((x0 + x1) / 2, y0 + (y1 - y0) * 0.42), glyph, 84 * s, "head", LILAC_L if glyph != "?" else WHITE, "mm", k)
    if label:
        text(img, ((x0 + x1) / 2, y1 - 36 * s), label, 20 * s, "body_m", WHITE, "mm", k)


def chapter_menu(img, titles, current, p=1.0, t=0.0):
    """Recap menu: chapter titles stacked centre, the current one bright and larger, a lilac play
    triangle on the left, the sphere rising at the bottom. p scrolls from current-1 to current."""
    w, h = img.size
    s = S(w)
    r = 0.26 * w
    img = sphere(img, w / 2, h + r * 0.35, r, t=t, stars=5)
    pos = current - 1 + ease(p)
    for i, tl in enumerate(titles):
        dy = (i - pos) * 96 * s
        a = clamp(1 - abs(i - pos) * 0.45)
        if a <= 0.05:
            continue
        big = 1 - min(1, abs(i - pos))
        text(img, (w / 2, h * 0.42 + dy), tl, (30 + 10 * big) * s, "head", WHITE, "mm", a)
    dr = ImageDraw.Draw(img, "RGBA")
    tx, ty, tr = 300 * s, h * 0.42, 22 * s
    dr.polygon([(tx - tr * 0.6, ty - tr), (tx + tr, ty), (tx - tr * 0.6, ty + tr)], fill=LILAC + (255,))
    return img


def screen_card(img, shot, p=1.0, top=0.12, width=0.72):
    """A real screenshot on a white rounded card, floating over a strong violet glow at the bottom.
    shot = PIL image of the screen. Pushes in 3% over p."""
    w, h = img.size
    s = S(w)
    k = ease_out(clamp(p * 3))
    cw = width * w * (1 + 0.03 * p)
    ch = cw * shot.height / shot.width
    ch = min(ch, h * 0.78)
    x0, y0 = (w - cw) / 2, top * h + (1 - k) * 30 * s
    g = glow_layer(img.size, lambda d: d.ellipse([x0 - 80 * s, y0 + ch * 0.75, x0 + cw + 80 * s, y0 + ch + 160 * s], fill=(150, 60, 255)), 70 * s, gain=0.9 * k)
    img.paste(screen(img, g))
    card = Image.new("RGB", (int(cw), int(ch)), (255, 255, 255))
    inner = shot.resize((int(cw - 24 * s), int(ch - 24 * s)), Image.LANCZOS)
    card.paste(inner, (int(12 * s), int(12 * s)))
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, card.width - 1, card.height - 1], int(16 * s), fill=int(255 * k))
    img.paste(card, (int(x0), int(y0)), mask)


def lower_third(img, name, xy, p=1.0):
    """Name pill at the bottom centre over the presenter: dark navy, small round avatar, bold name."""
    w, _ = img.size
    s = S(w)
    k = ease_out(p)
    f = font("body_b", 26 * s)
    cw, ch = f.getlength(name) + 110 * s, 70 * s
    x0, y0 = xy[0] - cw / 2, xy[1] + (1 - k) * 14 * s
    rrect(img, [x0, y0, x0 + cw, y0 + ch], 12 * s, fill=(28, 40, 90, 230), outline=(90, 110, 200, 200), width=max(1, int(2 * s)), alpha=k)
    avatar_badge(img, (x0 + 40 * s, y0 + ch / 2), 20 * s, k)
    text(img, (x0 + 74 * s, y0 + ch / 2), name, 26 * s, "body_b", WHITE, "lm", k)


def caption_line(img, line, p=1.0):
    """Small grey caption line low over the presenter (a key phrase, not a full subtitle)."""
    w, h = img.size
    s = S(w)
    text(img, (w * 0.06, h * 0.86), line, 24 * s, "body_m", (205, 200, 215), "la", ease(p) * 0.85)


def label_chip(img, box, small, bold, p=1.0):
    """Small dark chip on a branch: lilac icon square, a grey line ('Listening with') over a bold line."""
    w, _ = img.size
    s = S(w)
    k = ease_out(p)
    x0, y0, x1, y1 = box
    x0 += (1 - k) * 14 * s
    x1 += (1 - k) * 14 * s
    rrect(img, [x0, y0, x1, y1], 8 * s, fill=(22, 18, 32, 235), outline=CARD_EDGE + (200,), width=max(1, int(2 * s)), alpha=k)
    ih = (y1 - y0) * 0.5
    rrect(img, [x0 + 16 * s, (y0 + y1) / 2 - ih / 2, x0 + 16 * s + ih, (y0 + y1) / 2 + ih / 2], 6 * s, fill=LILAC + (255,), alpha=k)
    text(img, (x0 + 30 * s + ih, (y0 + y1) / 2 - 2 * s), small, 18 * s, "body", GREY, "ls", k)
    text(img, (x0 + 30 * s + ih, (y0 + y1) / 2 + 2 * s), bold, 21 * s, "body_b", WHITE, "lt", k)


def dashed_box(img, box, p=1.0, dash=14, gap=10):
    """Dashed white outline marking a 'zone' (the thing being analysed). p draws it on."""
    w, _ = img.size
    s = S(w)
    x0, y0, x1, y1 = box
    dr = ImageDraw.Draw(img, "RGBA")
    per = 2 * ((x1 - x0) + (y1 - y0))
    limit = per * ease(p)
    pos = 0.0
    for (ax, ay, bx, by) in [(x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)]:
        L = abs(bx - ax) + abs(by - ay)
        d = 0.0
        while d < L and pos + d < limit:
            e = min(d + dash * s, L)
            fx, fy = ax + (bx - ax) * d / L, ay + (by - ay) * d / L
            tx, ty = ax + (bx - ax) * e / L, ay + (by - ay) * e / L
            dr.line([(fx, fy), (tx, ty)], fill=(255, 255, 255, 200), width=max(2, int(3 * s)))
            d = e + gap * s
        pos += L


def branch(img, start, ends, p=1.0, width=2):
    """Bracket from one point to several: a stub out, a vertical spine, then a stub to each end.
    Used to split the sphere into its parts (sphere -> three label chips -> a dashed zone)."""
    w, _ = img.size
    s = S(w)
    sx, sy = start
    mx = sx + (min(e[0] for e in ends) - sx) * 0.45
    ys = [e[1] for e in ends]
    k = ease(p)
    dr = ImageDraw.Draw(img, "RGBA")
    col = (255, 255, 255, 190)
    wd = max(1, int(width * s))
    dr.line([(sx, sy), (sx + (mx - sx) * clamp(k * 3), sy)], fill=col, width=wd)
    if k > 0.33:
        q = clamp((k - 0.33) * 3)
        dr.line([(mx, sy - (sy - min(ys)) * q), (mx, sy + (max(ys) - sy) * q)], fill=col, width=wd)
    if k > 0.66:
        q = clamp((k - 0.66) * 3)
        for ex, ey in ends:
            dr.line([(mx, ey), (mx + (ex - mx) * q, ey)], fill=col, width=wd)


def hook_title(bg, person_rgba, words, p=1.0, size=170):
    """The title in huge white capitals BETWEEN the set and the presenter.
    bg = the presenter frame (RGB); person_rgba = the same frame cut out (RGBA, person opaque).
    words = list of one or two lines. Letters fade up and settle over p."""
    w, h = bg.size
    s = S(w)
    img = bg.copy()
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    k = ease_out(p)
    f = font("head", size * s)
    for i, line in enumerate(words):
        y = h * 0.14 + i * size * s * 0.92 + (1 - k) * 20 * s
        ImageDraw.Draw(lay).text((w / 2, y), line, font=f, fill=(255, 255, 255, int(255 * k)), anchor="ma")
    shadow = lay.filter(ImageFilter.GaussianBlur(14 * s))
    img = Image.alpha_composite(img.convert("RGBA"), Image.eval(shadow, lambda v: v // 3))
    img = Image.alpha_composite(img, lay)
    img = Image.alpha_composite(img, person_rgba)
    return img.convert("RGB")


def camera(img, p, amount=0.03, focus=(0.5, 0.5)):
    """Slow push in on a graphic stage: scales by `amount` over p about `focus`, sub-pixel smooth."""
    w, h = img.size
    z = 1 + amount * ease(p)
    cw, ch = w / z, h / z
    fx, fy = focus[0] * w, focus[1] * h
    x0 = clamp(fx - cw * focus[0], 0, w - cw)
    y0 = clamp(fy - ch * focus[1], 0, h - ch)
    return img.transform((w, h), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)


def placeholder_face(w=W, h=H):
    """Grey silhouette in a dark room with cyan and amber strips: the storyboard stand-in for a face shot."""
    img = Image.new("RGB", (w, h), (14, 16, 22))
    s = S(w)
    dr = ImageDraw.Draw(img, "RGBA")
    for x in (0.06, 0.9):
        dr.rectangle([w * x, h * 0.1, w * x + 14 * s, h * 0.75], fill=(40, 200, 230, 255))
    dr.rectangle([w * 0.62, h * 0.25, w * 0.625, h * 0.45], fill=(255, 190, 90, 255))
    g = glow_layer(img.size, lambda d: [d.rectangle([w * x - 20 * s, h * 0.1, w * x + 34 * s, h * 0.75], fill=(20, 120, 150)) for x in (0.06, 0.9)], 40 * s)
    img = screen(img, g)
    dr = ImageDraw.Draw(img, "RGBA")
    dr.ellipse([w * 0.44, h * 0.18, w * 0.56, h * 0.44], fill=(90, 90, 100, 255))
    dr.rounded_rectangle([w * 0.33, h * 0.46, w * 0.67, h * 1.05], 120 * s, fill=(70, 70, 80, 255))
    dr.rectangle([w * 0.49, h * 0.46, w * 0.51, h * 0.8], fill=(25, 25, 28, 255))  # mic arm
    return img


# ---- smoke test ----
if __name__ == "__main__":
    out = "/tmp/cs-smoke"
    os.makedirs(out, exist_ok=True)
    im = stage()
    im = sphere(im, 1200, 470, 330, t=1.0)
    im.save(f"{out}/01-sphere.png")
    im = chapter_card(stage(corner="b"), 2, ["How Does The Ranking", "Engine Pick a Winner?"], 1.0, t=0.5)
    im.save(f"{out}/02-chapter.png")
    im = stage()
    text(im, (960, 190), "First Test Audience", 40, "head", WHITE, "mm")
    stat_label(im, (300, 285), "Readers:", "40K")
    stat_label(im, (1390, 285), "Sample size:", "300")
    square_grid(im, ((1920 - (12 * 64 + 11 * 22)) / 2, 340), 12, 6, 64, 22, {(c, r) for c in range(4, 8) for r in range(1, 5)}, 1.0)
    im.save(f"{out}/03-grid.png")
    face = placeholder_face()
    im = face.copy().crop((0, 0, 640, 1080)).resize((640, 1080))
    st = stage()
    st.paste(face.crop((640, 0, 1280, 1080)), (0, 0))
    step_panel(st, (720, 120, 1840, 1000), "Win the Feed in 2 Steps", [("Give the system a clear topic", "So it knows who to test your post on first"), ("Make the first viewers stay", "Watch time decides if it goes wider")], 1.0)
    st.save(f"{out}/04-step-panel.png")
    im = stage()
    block_list(im, ["4 Ways", "to hold", "attention", "longer"], [("Open on the problem", "Say it in the first line"), ("Promise one useful thing", "Then deliver it fast"), ("Say it plainly", "Short words, short lines"), ("Make it easy to act on", "One step they can take today")], 1.0, highlight={0, 1})
    im.save(f"{out}/05-block-list.png")
    im = stage()
    text(im, (90, 150), "5 THINGS", 84, "head", WHITE, "la")
    text(im, (92, 250), "you can do to get more replies", 26, "body_m", LILAC_L, "la")
    face_card(im, placeholder_face(), (90, 330, 420, 900), 1.0)
    tip_cards(im, [("Pick a side", "People answer when they disagree"), ("Ask one question", "End on it, out loud"), ("Name the myth", "Then break it"), ("Leave a gap", "Let them fill it in")], (640, 150, 1500), 1.0)
    im.save(f"{out}/06-face-list.png")
    im = placeholder_face().filter(ImageFilter.GaussianBlur(2))
    question_card(im, "Question:", "What can you change to get tested wider?", (120, 420), 1.0)
    im.save(f"{out}/07-question.png")
    im = chapter_menu(stage(corner="b"), ["Why feeds rank", "First tests", "How Does The Ranking Engine Pick?", "Watch time"], 2, 1.0)
    im.save(f"{out}/08-menu.png")
    im = stage()
    im = sphere(im, 960, 560, 420, t=2.0, stars=8)
    chip(im, (960, 600), "Making focused posts", 1.0)
    im.save(f"{out}/09-chip.png")
    im = stage()
    im = sphere(im, 300, 540, 150, t=0.5, stars=6)
    ys = [300, 540, 780]
    branch(im, (460, 540), [(640, y) for y in ys], 1.0)
    for y, (a, b) in zip(ys, [("Reading the", "spoken words"), ("Looking at", "every frame"), ("Checking all", "captions and tags")]):
        label_chip(im, (640, y - 38, 1000, y + 38), a, b, 1.0)
    branch(im, (1000, 540), [(1180, 540)], 1.0)
    dashed_box(im, (1180, 150, 1780, 930), 1.0)
    text(im, (1480, 540), "Your post", 40, "head", LILAC_L, "mm")
    im.save(f"{out}/10-branch.png")
    print("wrote", out)
