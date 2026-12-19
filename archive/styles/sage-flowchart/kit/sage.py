"""Sage Flowchart drawing kit.

Draws every graphic beat of the style with Pillow and NumPy, one frame at a
time, so a render script can call these functions at 30 fps and animate
their numbers over time:

    title_page      serif section title on off-white, writing on word by word
    flowchart       boxes, sage diamonds and elbow arrows building one piece at a time
    card_stage      off-white code / terminal cards sliding up on the sage wavy-line stage
    chart_page      a titled bar chart on a white card over warm grey
    pills           white pills stacking in the lower right, over a presenter frame
    side_bars       one or two terracotta bars counting up beside the presenter
    crossfade       the soft 0.4 s fade between presenter and graphic pages

Everything is laid out on a 1920x1080 grid and scaled with S (the frame's
height / 1080 for 16:9, width / 1080 for 9:16 and 4:5), so the same calls
work at every size.

Run `python3 sage.py` for a smoke test: it writes six stills to /tmp/sage-*.png.
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# ---------------------------------------------------------------- palette
PAL = {
    "page": (243, 242, 237),        # #F3F2ED off-white page
    "ink": (43, 42, 39),            # #2B2A27 titles and labels
    "ink_soft": (114, 111, 102),    # #726F66 subtitles, axis labels
    "ink_ghost": (190, 188, 180),   # a word before it has written on
    "box": (230, 228, 220),         # #E6E4DC flowchart box
    "diamond": (197, 211, 191),     # #C5D3BF sage decision diamond
    "line": (43, 42, 39),           # arrows
    "sage": (189, 210, 201),        # #BDD2C9 sage stage
    "sage_line": (207, 224, 216),   # #CFE0D8 the faint wavy lines
    "card": (249, 248, 244),        # #F9F8F4 code / terminal card
    "card_rule": (222, 220, 212),   # card header rule and gutter
    "terra": (217, 119, 87),        # #D97757 the one hot thing
    "terra_pale": (237, 195, 180),  # #EDC3B4 comparison bar
    "chart_bg": (231, 228, 219),    # #E7E4DB warm grey behind a chart
    "grid": (226, 223, 215),
    "tok_key": (196, 104, 74),      # code keys, terracotta
    "tok_str": (94, 140, 106),      # #5E8C6A code strings, sage green
    "tok_com": (160, 157, 148),     # comments
    "tok_kw": (120, 96, 200),       # terminal accent (sparingly)
    "pill": (255, 255, 255),
    "white": (255, 255, 255),
}

# ---------------------------------------------------------------- fonts
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIRS = [os.path.join(HERE, "fonts"), "/usr/share/fonts", "/Library/Fonts",
             os.path.expanduser("~/Library/Fonts"), "C:/Windows/Fonts"]
FONT_FILES = {
    "serif": ["SourceSerif4-Regular.ttf", "SourceSerif4[opsz,wght].ttf", "SourceSerif4-VariableFont_opsz,wght.ttf",
              "LiberationSerif-Regular.ttf", "DejaVuSerif.ttf"],
    "sans": ["Inter-Regular.otf", "Inter-Regular.ttf", "Inter[opsz,wght].ttf", "DejaVuSans.ttf"],
    "sans_semi": ["Inter-SemiBold.otf", "Inter-SemiBold.ttf", "Inter-Medium.otf", "DejaVuSans-Bold.ttf"],
    "mono": ["JetBrainsMono-Regular.ttf", "DejaVuSansMono.ttf"],
}
_font_cache = {}


def _find(name):
    for d in FONT_DIRS:
        for root, _, files in os.walk(d):
            if name in files:
                return os.path.join(root, name)
    return None


def font(kind, px):
    """kind: serif, sans, sans_semi or mono. Put the free Google Fonts files
    (Source Serif 4, Inter, JetBrains Mono) in kit/fonts/ to get the real look."""
    key = (kind, int(px))
    if key not in _font_cache:
        path = None
        for n in FONT_FILES[kind]:
            path = _find(n)
            if path:
                break
        _font_cache[key] = ImageFont.truetype(path, int(px)) if path else ImageFont.load_default()
    return _font_cache[key]


# ---------------------------------------------------------------- timing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    """ease in-out, 0..1"""
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def prog(t, start, dur):
    """0..1 progress of a move that starts at `start` and lasts `dur` seconds."""
    return clamp((t - start) / dur) if dur > 0 else float(t >= start)


def mix(a, b, p):
    return tuple(int(round(a[i] + (b[i] - a[i]) * p)) for i in range(3))


# ---------------------------------------------------------------- helpers
def canvas(w, h, color):
    return Image.new("RGB", (w, h), color)


def scale_of(w, h):
    """layout scale against the 1920x1080 grid"""
    return min(w / 1920, h / 1080) if w >= h else w / 1080


def soft_shadow(size, radius, blur, alpha=40):
    w, h = size
    pad = blur * 3
    sh = Image.new("L", (w + pad * 2, h + pad * 2), 0)
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + blur // 2, pad + w, pad + h + blur // 2), radius, fill=alpha)
    return sh.filter(ImageFilter.GaussianBlur(blur)), pad


def paste_layer(base, layer, xy, opacity=1.0):
    """paste an RGBA layer at integer xy with extra opacity"""
    if opacity <= 0:
        return
    if opacity < 1:
        a = layer.getchannel("A").point(lambda v: int(v * opacity))
        layer = layer.copy()
        layer.putalpha(a)
    base.paste(layer, (int(round(xy[0])), int(round(xy[1]))), layer)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


# ---------------------------------------------------------------- sage stage
_bg_cache = {}


def wavy_bg(w, h, seed=7, lines=14):
    """Pale sage covered in faint, thin, hand-drawn-looking wavy lines
    (a topographic doodle). Cached per size and seed: the stage never moves,
    so it never shimmers."""
    key = (w, h, seed, lines)
    if key in _bg_cache:
        return _bg_cache[key].copy()
    ss = 2
    W, H = w * ss, h * ss
    im = canvas(W, H, PAL["sage"])
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    S = scale_of(w, h)
    for i in range(lines):
        # each line is a slow random walk made of a few summed sines
        y0 = rnd.uniform(-0.1, 1.1) * H
        amps = [rnd.uniform(40, 110) * S * ss, rnd.uniform(15, 40) * S * ss, rnd.uniform(6, 16) * S * ss]
        freqs = [rnd.uniform(0.8, 2.0) / W * math.tau, rnd.uniform(3, 6) / W * math.tau, rnd.uniform(8, 14) / W * math.tau]
        phases = [rnd.uniform(0, math.tau) for _ in range(3)]
        tilt = rnd.uniform(-0.25, 0.25)
        pts = []
        for x in range(-40, W + 41, 6):
            y = y0 + tilt * x + sum(a * math.sin(f * x + p) for a, f, p in zip(amps, freqs, phases))
            pts.append((x, y))
        d.line(pts, fill=PAL["sage_line"], width=max(2, int(4 * S * ss)), joint="curve")
    im = im.resize((w, h), Image.LANCZOS)
    _bg_cache[key] = im
    return im.copy()


# ---------------------------------------------------------------- title page
def title_page(w, h, text, t, start=0.0, per_word=0.22, fade=0.45):
    """One serif line, centred, writing on word by word: each word fades from
    a pale ghost to dark ink. Settled words are pixel-identical frame to frame."""
    S = scale_of(w, h)
    im = canvas(w, h, PAL["page"])
    d = ImageDraw.Draw(im)
    f = font("serif", 56 * S)
    words = text.split()
    space = text_w(d, " ", f)
    total = sum(text_w(d, wd, f) for wd in words) + space * (len(words) - 1)
    x = (w - total) / 2
    asc, desc = f.getmetrics()
    y = h / 2 - (asc + desc) / 2
    for i, wd in enumerate(words):
        p = ease(prog(t, start + i * per_word, fade))
        if p > 0:
            d.text((round(x), round(y)), wd, font=f, fill=mix(PAL["page"], PAL["ink"], p) if p < 0.15
                   else mix(PAL["ink_ghost"], PAL["ink"], (p - 0.15) / 0.85))
        x += text_w(d, wd, f) + space
    return im


# ---------------------------------------------------------------- flowchart
class Node:
    """kind: 'box' (rounded, warm grey) or 'diamond' (sage decision).
    x, y: centre on the 1920x1080 grid. at: second it appears. hot: turns terracotta at hot_at."""

    def __init__(self, id, label, x, y, kind="box", at=0.0, sub=None, hot_at=None, plain=False):
        self.zoom = 1.0  # set by flowchart()
        self.id, self.label, self.x, self.y, self.kind = id, label, x, y, kind
        self.at, self.sub, self.hot_at, self.plain = at, sub, hot_at, plain


class Edge:
    """a -> b with an elbow. via: 'v' (down then across then down) or 'h'.
    at: second the arrow starts drawing (it takes 0.35 s). label: tiny text beside it."""

    def __init__(self, a, b, at=0.0, label=None, via="v", hot_at=None):
        self.a, self.b, self.at, self.label, self.via, self.hot_at = a, b, at, label, via, hot_at


def _node_size(d, n, S):
    Z = S * n.zoom
    f = font("sans", 42 * Z)
    fs = font("sans", 28 * Z)
    tw = text_w(d, n.label, f)
    if n.sub:
        tw = max(tw, text_w(d, n.sub, fs))
    if n.kind == "diamond":
        side = max(340 * Z, tw * 1.45 + 40 * Z)
        return side, side
    hh = (130 if n.sub else 108) * Z
    return max(tw + 70 * Z, 160 * Z), hh


def _node_layer(n, S, hot):
    tmp = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    bw, bh = _node_size(tmp, n, S)
    Z = S * n.zoom
    pad = int(4 * Z) + 2
    W, H = int(bw + pad * 2), int(bh + pad * 2)
    ss = 3
    lay = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fill = PAL["terra"] if hot else (PAL["diamond"] if n.kind == "diamond" else PAL["box"])
    if n.kind == "diamond":
        cx, cy = W * ss / 2, H * ss / 2
        poly = [(cx, pad * ss), (W * ss - pad * ss, cy), (cx, H * ss - pad * ss), (pad * ss, cy)]
        d.polygon(poly, fill=fill + (255,))
    elif not n.plain:
        d.rounded_rectangle((pad * ss, pad * ss, (W - pad) * ss, (H - pad) * ss), int(10 * Z * ss), fill=fill + (255,))
    lay = lay.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(lay)
    ink = PAL["white"] if hot else PAL["ink"]
    f = font("sans", 42 * Z)
    fs = font("sans", 28 * Z)
    lw = text_w(d, n.label, f)
    if n.sub:
        d.text((round((W - lw) / 2), round(H / 2 - 50 * Z)), n.label, font=f, fill=ink)
        sw = text_w(d, n.sub, fs)
        d.text((round((W - sw) / 2), round(H / 2 + 4 * Z)), n.sub, font=fs, fill=ink if hot else PAL["ink_soft"])
    else:
        asc, desc = f.getmetrics()
        d.text((round((W - lw) / 2), round(H / 2 - (asc + desc) / 2)), n.label, font=f, fill=ink)
    return lay, bw, bh


def _anchor(n, S, side, d):
    bw, bh = _node_size(d, n, S)
    cx, cy = n.x * S, n.y * S
    return {"top": (cx, cy - bh / 2), "bottom": (cx, cy + bh / 2),
            "left": (cx - bw / 2, cy), "right": (cx + bw / 2, cy)}[side]


def _polyline_part(pts, p):
    """the first p (0..1) of a polyline, by length"""
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in segs]
    total = sum(lens) or 1
    want = total * p
    out = [pts[0]]
    for (a, b), L in zip(segs, lens):
        if want >= L:
            out.append(b)
            want -= L
        else:
            r = want / L if L else 0
            out.append((a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r))
            break
    return out


def _round_corners(pts, r, steps=8):
    """replace each inner corner of an elbow line with a small arc"""
    if len(pts) < 3 or r <= 0:
        return pts
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        la, lc = math.dist(a, b), math.dist(b, c)
        rr = min(r, la / 2, lc / 2)
        if rr < 1:
            out.append(b)
            continue
        p1 = (b[0] + (a[0] - b[0]) * rr / la, b[1] + (a[1] - b[1]) * rr / la)
        p2 = (b[0] + (c[0] - b[0]) * rr / lc, b[1] + (c[1] - b[1]) * rr / lc)
        for k in range(steps + 1):
            u = k / steps  # quadratic bezier through the corner
            out.append(((1 - u) ** 2 * p1[0] + 2 * (1 - u) * u * b[0] + u * u * p2[0],
                        (1 - u) ** 2 * p1[1] + 2 * (1 - u) * u * b[1] + u * u * p2[1]))
    out.append(pts[-1])
    return out


def flowchart(w, h, nodes, edges, t, bg=None, offset=(0, 0), zoom=1.0):
    """Build a flowchart one piece at a time. Nodes fade in and rise 8 px over
    0.35 s from their `at`; arrows draw over 0.35 s from theirs, then get an
    arrowhead. Lay out top to bottom with no crossing arrows."""
    S = scale_of(w, h)
    im = bg.copy() if bg is not None else canvas(w, h, PAL["page"])
    ox, oy = offset
    for n in nodes:
        n.zoom = zoom
    Z = S * zoom
    byid = {n.id: n for n in nodes}
    # arrows first, under the nodes, drawn supersampled
    ss = 3
    ar = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    da = ImageDraw.Draw(ar)
    tmp = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    lw = max(2, int(4.5 * Z * ss))
    labels = []
    for e in edges:
        p = ease(prog(t, e.at, 0.35))
        if p <= 0:
            continue
        a, b = byid[e.a], byid[e.b]
        hot = e.hot_at is not None and t >= e.hot_at
        col = PAL["terra"] if hot else PAL["line"]
        if e.via == "v":
            p0 = _anchor(a, S, "bottom", tmp)
            p3 = _anchor(b, S, "top", tmp)
            midy = (p0[1] + p3[1]) / 2
            pts = [p0, (p0[0], midy), (p3[0], midy), p3]
        else:
            side_a = "right" if b.x > a.x else "left"
            p0 = _anchor(a, S, side_a, tmp)
            p3 = _anchor(b, S, "top", tmp)
            pts = [p0, (p3[0], p0[1]), p3]
        pts = [(x + ox * S, y + oy * S) for x, y in pts]
        hs = 26 * Z
        # stop the line where the arrowhead starts, round the elbows
        lx, ly = pts[-1]
        pts = pts[:-1] + [(lx, ly - hs * 0.8)]
        pts = _round_corners(pts, 22 * Z)
        part = _polyline_part(pts, p)
        da.line([(x * ss, y * ss) for x, y in part], fill=col + (255,), width=lw, joint="curve")
        if p >= 1:
            x, y = lx, ly
            da.polygon([(x * ss, y * ss), (x * ss - hs * 0.55 * ss, (y - hs) * ss), (x * ss + hs * 0.55 * ss, (y - hs) * ss)],
                       fill=col + (255,))
        if e.label and p >= 1:
            mid = pts[len(pts) // 2]
            labels.append((e.label, (pts[0][0] + 14 * Z, pts[0][1] + 20 * Z), prog(t, e.at + 0.35, 0.3)))
    ar = ar.resize((w, h), Image.LANCZOS)
    im.paste(ar, (0, 0), ar)
    d = ImageDraw.Draw(im)
    fl = font("sans", 26 * Z)
    for s, (x, y), p in labels:
        d.text((round(x), round(y)), s, font=fl, fill=mix(PAL["page"], PAL["ink_soft"], ease(p)))
    for n in nodes:
        p = ease_out(prog(t, n.at, 0.35))
        if p <= 0:
            continue
        hot = n.hot_at is not None and t >= n.hot_at
        lay, bw, bh = _node_layer(n, S, hot)
        rise = (1 - p) * 8 * S
        x = (n.x + ox) * S - lay.width / 2
        y = (n.y + oy) * S - lay.height / 2 + rise
        paste_layer(im, lay, (x, y), opacity=p)
    return im


# ---------------------------------------------------------------- cards
def _tokens_json(line):
    """very small JSON / settings tokenizer -> [(text, colour)]"""
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if line.startswith("//", i):
            out.append((line[i:], PAL["tok_com"]))
            break
        if c == '"':
            j = line.find('"', i + 1)
            j = len(line) - 1 if j < 0 else j
            s = line[i:j + 1]
            is_key = line[j + 1:].lstrip().startswith(":")
            out.append((s, PAL["tok_key"] if is_key else PAL["tok_str"]))
            i = j + 1
            continue
        j = i
        while j < len(line) and line[j] != '"' and not line.startswith("//", j):
            j += 1
        out.append((line[i:j], PAL["ink"]))
        i = j
    return out


def card_layer(w_px, title, lines, S, t=99.0, start=0.0, per_line=0.12, kind="code",
               highlight=None, max_lines=None):
    """An off-white card with a thin header rule. kind='code' gives line numbers
    and JSON colouring; kind='terminal' gives a plain mono prompt card.
    Lines reveal one by one from `start`. highlight: line index that gets a pale band."""
    fm = font("mono", 22 * S if kind == "code" else 18 * S)
    fh = font("mono", 20 * S if kind == "code" else 16 * S)
    lh = int((34 if kind == "code" else 27) * S)
    head = int(58 * S)
    n = len(lines) if max_lines is None else min(len(lines), max_lines)
    hgt = head + int(22 * S) + lh * n + int(26 * S)
    W, H = int(w_px), int(hgt)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ss = 2
    box = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, W * ss - 1, H * ss - 1), int(10 * S * ss), fill=PAL["card"] + (255,))
    lay.alpha_composite(box.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(lay)
    d.text((round(26 * S), round(18 * S)), title, font=fh,
           fill=PAL["ink_soft"] if kind == "code" else PAL["tok_kw"])
    d.line((0, head, W, head), fill=PAL["card_rule"], width=max(1, int(1.5 * S)))
    gutter = int(72 * S) if kind == "code" else int(26 * S)
    for i in range(n):
        p = ease(prog(t, start + i * per_line, 0.25))
        if p <= 0:
            continue
        y = head + int(22 * S) + i * lh
        if highlight is not None and i == highlight:
            d.rectangle((0, y - 4 * S, W, y + lh - 6 * S), fill=(236, 240, 226))
        if kind == "code":
            num = str(i + 1)
            d.text((round(gutter - 26 * S - text_w(d, num, fm)), y), num, font=fm,
                   fill=mix(PAL["card"], PAL["tok_com"], p))
        x = gutter
        toks = _tokens_json(lines[i]) if kind == "code" else [(lines[i], PAL["ink"])]
        for s, col in toks:
            d.text((round(x), y), s, font=fm, fill=mix(PAL["card"], col, p))
            x += text_w(d, s, fm)
    return lay


def card_stage(w, h, cards, t):
    """cards: list of dicts {layer, x, y, at} on the 1920 grid. Each slides up
    40 px and fades in over 0.45 s with a soft shadow, overlapping the last."""
    S = scale_of(w, h)
    im = wavy_bg(w, h)
    for c in cards:
        p = ease_out(prog(t, c["at"], 0.45))
        if p <= 0:
            continue
        lay = c["layer"]
        x = c["x"] * S
        y = c["y"] * S + (1 - p) * 40 * S
        sh, pad = soft_shadow(lay.size, int(10 * S), int(14 * S), alpha=int(46 * p))
        shl = Image.new("RGBA", sh.size, (60, 70, 60, 0))
        shl.putalpha(sh)
        paste_layer(im, shl, (x - pad, y - pad + 6 * S))
        paste_layer(im, lay, (x, y), opacity=p)
    return im


# ---------------------------------------------------------------- chart page
def chart_page(w, h, title, subtitle, bars, t, start=0.6, unit="%", ymax=None, note=None):
    """A bold sans title over a white card on warm grey. bars: [(label, value, hot)].
    Bars grow from zero with ease-out over 0.8 s, 0.25 s apart, the value counting up."""
    S = scale_of(w, h)
    im = canvas(w, h, PAL["chart_bg"])
    d = ImageDraw.Draw(im)
    ft = font("sans_semi", 40 * S)
    fs = font("sans", 20 * S)
    tw = text_w(d, title, ft)
    d.text((round((w - tw) / 2), round(80 * S)), title, font=ft, fill=PAL["ink"])
    sw = text_w(d, subtitle, fs)
    d.text((round((w - sw) / 2), round(140 * S)), subtitle, font=fs, fill=PAL["ink_soft"])
    cx0, cy0, cx1, cy1 = 150 * S, 200 * S, w - 150 * S, h - 130 * S
    d.rounded_rectangle((cx0, cy0, cx1, cy1), int(14 * S), fill=PAL["card"])
    if not ymax:
        raw = max(v for _, v, _ in bars) * 1.15
        step = 10 ** math.floor(math.log10(raw / 4))
        for m in (1, 1.25, 2, 2.5, 3, 5, 10):
            if raw / 4 <= m * step:
                ymax = m * step * 4
                break
        if unit == "%" and raw <= 100:
            ymax = min(ymax, 100)
    gx0, gy0, gx1, gy1 = cx0 + 110 * S, cy0 + 50 * S, cx1 - 60 * S, cy1 - 120 * S
    fa = font("sans", 16 * S)
    for k in range(5):
        y = gy1 - (gy1 - gy0) * k / 4
        d.line((gx0, y, gx1, y), fill=PAL["grid"], width=max(1, int(1.5 * S)))
        lab = f"{ymax * k / 4:g}{unit}"
        d.text((round(gx0 - 20 * S - text_w(d, lab, fa)), round(y - 10 * S)), lab, font=fa, fill=PAL["ink_soft"])
    n = len(bars)
    slot = (gx1 - gx0) / n
    fv = font("sans_semi", 22 * S)
    fl = font("sans_semi", 22 * S)
    for i, (label, val, hot) in enumerate(bars):
        p = ease_out(prog(t, start + i * 0.25, 0.8))
        cx = gx0 + slot * (i + 0.5)
        bw = min(70 * S, slot * 0.3)
        hgt = (gy1 - gy0) * (val / ymax) * p
        col = PAL["terra"] if hot else PAL["terra_pale"]
        if hgt > 0.5:
            d.rectangle((cx - bw / 2, gy1 - hgt, cx + bw / 2, gy1), fill=col)
        if p > 0:
            shown = val * p
            vs = f"{shown:.2f}{unit}" if val < 10 else f"{shown:.0f}{unit}"
            d.text((round(cx - text_w(d, vs, fv) / 2), round(gy1 - hgt - 34 * S)), vs, font=fv, fill=PAL["ink"])
        d.line((cx - slot * 0.3, gy1 + 50 * S, cx + slot * 0.3, gy1 + 50 * S), fill=PAL["ink"], width=max(1, int(2 * S)))
        d.text((round(cx - text_w(d, label, fl) / 2), round(gy1 + 62 * S)), label, font=fl, fill=PAL["ink"])
    if note:
        fn = font("sans", 15 * S)
        d.text((round((w - text_w(d, note, fn)) / 2), round(cy1 + 24 * S)), note, font=fn, fill=PAL["ink_soft"])
    return im


# ---------------------------------------------------------------- over the presenter
def placeholder_room(w, h):
    """Stand-in for a presenter frame when testing without HeyGen footage:
    a warm, softly lit room tone. Replace with the real face frame."""
    y, x = np.mgrid[0:h, 0:w]
    base = np.array([150, 108, 72], float)
    glow = np.exp(-(((x - w * 0.5) / (w * 0.45)) ** 2 + ((y - h * 0.35) / (h * 0.6)) ** 2))
    img = base[None, None, :] * (0.55 + 0.6 * glow[..., None])
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def pills(frame, labels, t, starts, corner="br"):
    """White rounded pills with small serif labels stacking upward in the lower
    right (corner='bl' for left). Each pops in over 0.3 s (fade + 10 px rise)."""
    w, h = frame.size
    S = scale_of(w, h)
    im = frame.copy()
    f = font("serif", 34 * S)
    pw, ph, gap = 420 * S, 88 * S, 30 * S
    x = w - 100 * S - pw if corner == "br" else 100 * S
    for i, (lab, st) in enumerate(zip(labels, starts)):
        p = ease_out(prog(t, st, 0.3))
        if p <= 0:
            continue
        # newest pill sits at the bottom; older ones are pushed up
        push = sum(ease_out(prog(t, s, 0.3)) for s in starts[i + 1:] if t >= s)
        y = h - 70 * S - ph - push * (ph + gap) + (1 - p) * 10 * S
        ss = 3
        lay = Image.new("RGBA", (int(pw * ss), int(ph * ss)), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle((0, 0, pw * ss - 1, ph * ss - 1), int(ph * ss / 2), fill=PAL["pill"] + (240,))
        lay = lay.resize((int(pw), int(ph)), Image.LANCZOS)
        d = ImageDraw.Draw(lay)
        asc, desc = f.getmetrics()
        d.text((round((pw - text_w(d, lab, f)) / 2), round((ph - asc - desc) / 2)), lab, font=f, fill=PAL["ink"])
        paste_layer(im, lay, (x, y), opacity=p)
    return im


def side_bars(frame, t, bars, start=0.3, title=None, note=None):
    """One or two bars standing beside the presenter (right third), growing
    from zero with the value counting up in big white type above each.
    bars: [(label, value_pct, hot)]; the hot bar is terracotta, the other pale."""
    w, h = frame.size
    S = scale_of(w, h)
    im = frame.copy()
    d = ImageDraw.Draw(im)
    fv = font("sans_semi", 54 * S)
    fl = font("sans", 20 * S)
    bw, gap = 96 * S, 70 * S
    base_y = h - 160 * S
    full = 560 * S
    x0 = w - 260 * S - (len(bars) - 1) * (bw + gap)
    if title:
        ftt = font("sans_semi", 26 * S)
        a = ease(prog(t, start - 0.2, 0.4))
        d.text((round(x0 - 60 * S), round(base_y - full - 130 * S)), title, font=ftt,
               fill=(255, 255, 255) if a >= 1 else mix((150, 110, 80), (255, 255, 255), a))
    for i, (label, val, hot) in enumerate(bars):
        p = ease_out(prog(t, start + i * 0.3, 0.9))
        if p <= 0:
            continue
        x = x0 + i * (bw + gap)
        hgt = full * val / 100 * p
        col = PAL["terra"] if hot else PAL["terra_pale"]
        d.rectangle((x, base_y - hgt, x + bw, base_y), fill=col)
        vs = f"{val * p:.0f}%"
        d.text((round(x + bw / 2 - text_w(d, vs, fv) / 2), round(base_y - hgt - 72 * S)), vs, font=fv, fill=PAL["white"])
        d.text((round(x + bw / 2 - text_w(d, label, fl) / 2), round(base_y + 14 * S)), label, font=fl, fill=PAL["white"])
    if note:
        fn = font("sans", 12 * S)
        d.text((round(x0 - 10 * S), round(base_y + 44 * S)), note, font=fn, fill=(235, 228, 220))
    return im


def crossfade(a, b, p):
    """soft fade between two frames (use about 0.4 s between presenter and graphic pages)"""
    return Image.blend(a, b, ease(p))


# ---------------------------------------------------------------- smoke test
def demo_flow():
    """the example flowchart used by the smoke test and preview.py"""
    nodes = [
        Node("req", "Request", 960, 135, at=0.0),
        Node("chk", "Check", 960, 540, kind="diamond", at=0.6),
        Node("ok", "Send", 810, 945, at=1.2),
        Node("hold", "Hold", 1140, 945, at=1.4, hot_at=2.2),
    ]
    edges = [Edge("req", "chk", at=0.35, label="new item"), Edge("chk", "ok", at=0.95), Edge("chk", "hold", at=1.15, hot_at=2.2)]
    return nodes, edges


if __name__ == "__main__":
    W, H = 1920, 1080
    title_page(W, H, "How the check works", 1.0).save("/tmp/sage-title.png")
    n, e = demo_flow()
    flowchart(W, H, n, e, 3.0).save("/tmp/sage-flow.png")
    c1 = card_layer(760 * scale_of(W, H), "settings.json",
                    ['{', '  "mode": "review",', '  "allow": ["read", "draft"],', '  "ask": ["send"],  // a person signs off', '}'],
                    scale_of(W, H))
    c2 = card_layer(560 * scale_of(W, H), "Terminal", ["$ run check", "  3 items waiting", "Send all three?", "> 1. Yes", "  2. No"],
                    scale_of(W, H), kind="terminal")
    card_stage(W, H, [dict(layer=c1, x=420, y=260, at=0.0), dict(layer=c2, x=960, y=420, at=0.5)], 2.0).save("/tmp/sage-cards.png")
    chart_page(W, H, "Errors caught before sending", "Share of test runs, by setup", [("Manual", 31, False), ("Rules", 54, False), ("Check", 88, True)], 3.0).save("/tmp/sage-chart.png")
    room = placeholder_room(W, H)
    pills(room, ["Request", "Check", "Send"], 2.0, [0.0, 0.4, 0.8]).save("/tmp/sage-pills.png")
    side_bars(room, 2.0, [("Before", 22, False), ("After", 88, True)], title="Items sent right first time").save("/tmp/sage-bars.png")
    print("wrote /tmp/sage-{title,flow,cards,chart,pills,bars}.png")
