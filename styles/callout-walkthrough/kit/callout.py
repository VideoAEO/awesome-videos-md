"""Callout Walkthrough style: draws every graphic of the style in code.

Pillow + NumPy, 1920x1080 by default (pass W, H for other shapes).
Each function draws ONE frame for a time t in seconds since that move
started, so a render loop calls it once per frame at 30 fps.

Parts (all names match "Look" in ../VIDEO.md):
  hook_split      warm panel of option words + a presenter frame on the right;
                  the active word lifts into a white pill, ticks/crosses pop,
                  question marks scatter
  numbered_cards  dark title card: mono title, a grid of numbered cards building
  bar_compare     dark title card: two labelled bars growing to compare
  counter_circles dark title card: a row of circles filling orange + counter
  chapter_opener  black/white wedge wipe, outlined condensed title sweeping in,
                  fills white, small blue "CHAPTER #n" under it
  screen_window   a screen in a rounded window on the dark dotted backdrop
  push_in         crop-zoom toward a point (sub-pixel, no shimmer)
  callout         dim + soften the screen, trace a yellow box on the target,
                  dot + line to a white caption card that types in
  pills           two white labels sliding up in the lower left
  face_card       the presenter in a rounded card at the right edge
  fast_forward    the big black double-triangle over sped-up footage
  rgb_glitch      2 to 4 frame RGB split transition between two screens
  lower_third     black slanted label in condensed capitals

Fonts (free, Google Fonts): Inter, JetBrains Mono, Oswald. Set the paths
below if yours live elsewhere. Run this file on its own for a smoke test
that writes one still per part to /tmp/cw-*.png.
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-{}.ttf"
OSWALD = os.environ.get("OSWALD_TTF", os.path.join(os.path.dirname(__file__), "Oswald.ttf"))

# Colours (see "Look")
PANEL = (237, 230, 223)       # hook panel            #EDE6DF
PILL_W = (250, 248, 244)      # active word pill      #FAF8F4
WORD_DIM = (127, 132, 148)    # inactive option words #7F8494
INK = (17, 17, 17)            # dark text             #111111
TICK = (34, 166, 74)          # green tick            #22A64A
CROSS = (214, 48, 58)         # red cross             #D6303A
QMARK = (214, 94, 73)         # question marks        #D65E49
DARK = (15, 15, 15)           # title-card stage      #0F0F0F
CARD = (24, 24, 24)           # numbered card         #181818
CARD_EDGE = (44, 44, 44)      # card outline          #2C2C2C
ORANGE = (200, 138, 45)       # numbers, counters     #C88A2D
CALLOUT = (226, 176, 21)      # callout box + line    #E2B015
BLUE = (26, 95, 180)          # chapter sub-line      #1A5FB4
GOLD = (242, 180, 29)         # opener accent lines   #F2B41D
WHITE = (255, 255, 255)


# ---------- helpers ----------
def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def back_out(t, s=1.7):
    """Overshoot pop (ticks, crosses, numbers)."""
    t = min(max(t, 0.0), 1.0) - 1
    return 1 + (s + 1) * t ** 3 + s * t ** 2


def inter(size, w="Medium"):
    return ImageFont.truetype(INTER.format(w), int(size))


def mono(size, w="Bold"):
    return ImageFont.truetype(MONO.format(w), int(size))


def oswald(size, w=b"Bold"):
    if not os.path.exists(OSWALD):          # fallback if Oswald is missing
        return ImageFont.truetype(INTER.format("Bold"), int(size * .82))
    f = ImageFont.truetype(OSWALD, int(size))
    try:
        f.set_variation_by_name(w)
    except Exception:
        pass
    return f


def spaced(d, xy, text, font, fill, track, anchor_center=True):
    """Draw letter-spaced text (mono titles use wide tracking)."""
    widths = [d.textlength(c, font=font) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x, y = xy
    if anchor_center:
        x -= total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill, anchor="lm")
        x += w + track
    return total


def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], r, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img.convert("RGBA"), (0, 0), m)
    return out


def shadow(size, r, blur=24, alpha=110):
    pad = blur * 3
    s = Image.new("RGBA", (size[0] + pad * 2, size[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([pad, pad, pad + size[0], pad + size[1]], r, fill=(0, 0, 0, alpha))
    return s.filter(ImageFilter.GaussianBlur(blur)), pad


def dotted_stage(W, H, seed=3):
    """The near-black backdrop with faint scattered dots and plus signs."""
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for _ in range(int(W * H / 26000)):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        c = rnd.randint(38, 70)
        if rnd.random() < .25:
            d.line([x - 5, y, x + 5, y], fill=(c, c, c), width=1)
            d.line([x, y - 5, x, y + 5], fill=(c, c, c), width=1)
        else:
            d.ellipse([x - 1.2, y - 1.2, x + 1.2, y + 1.2], fill=(c, c, c))
    return img


# ---------- 1. split-screen hook ----------
def hook_split(W, H, presenter, words, t, beats, logo=None):
    """Options on a warm panel (left half) beside the presenter (right half).

    words: 3 or 4 option words, top to bottom.
    beats: list of (time, index, mark) where mark is 'focus', 'tick', 'cross'
           or 'question'. 'focus' lifts that word into the white pill and
           makes it 1.3x; 'question' scatters red ? marks round the focus word.
    presenter: an RGB frame of the presenter (any size; cropped to fill).
    """
    img = Image.new("RGB", (W, H), PANEL)
    half = W // 2
    pr = presenter.copy()
    s = max(half / pr.width, H / pr.height)
    pr = pr.resize((int(pr.width * s + .5), int(pr.height * s + .5)), Image.LANCZOS)
    ox = (pr.width - half) // 2
    img.paste(pr.crop((ox, 0, ox + half, H)), (half, 0))
    d = ImageDraw.Draw(img, "RGBA")
    if logo is not None:
        lg = logo.convert("RGBA").resize((int(H * .07),) * 2, Image.LANCZOS)
        img.paste(lg, (int(H * .03), int(H * .03)), lg)

    n = len(words)
    cx = half * .5
    ys = [H * (.2 + .6 * i / (n - 1)) for i in range(n)]
    focus, focus_t = None, 0
    marks = {}
    question_t = None
    for bt, i, mark in beats:
        if t < bt:
            continue
        if mark == "focus":
            focus, focus_t = i, bt
        elif mark == "question":
            question_t = bt
        else:
            marks[i] = (mark, bt)
    base = H * .06
    for i, w in enumerate(words):
        k = ease_out((t - focus_t) / .25) if i == focus else 0
        size = base * (1 + .32 * k)
        f = inter(size, "Regular")
        tw = d.textlength(w, font=f)
        if i == focus:
            px, py = size * .45, size * .32
            box = [cx - tw / 2 - px, ys[i] - size * .62 - py * .2, cx + tw / 2 + px, ys[i] + size * .62 + py * .2]
            d.rounded_rectangle(box, int(size * .22), fill=PILL_W + (int(255 * k),))
        col = tuple(int(a + (b - a) * k) for a, b in zip(WORD_DIM, INK)) if i == focus else WORD_DIM
        d.text((cx, ys[i]), w, font=f, fill=col, anchor="mm")
        if i in marks:
            mark, mt = marks[i]
            p = back_out((t - mt) / .28)
            if p > 0:
                r = H * .028 * p
                mx = cx + half * .3
                d.ellipse([mx - r, ys[i] - r, mx + r, ys[i] + r], fill=TICK if mark == "tick" else CROSS)
                lw = max(2, int(r * .22))
                if mark == "tick":
                    d.line([(mx - r * .45, ys[i]), (mx - r * .1, ys[i] + r * .35), (mx + r * .5, ys[i] - r * .35)], fill=WHITE, width=lw, joint="curve")
                else:
                    a = r * .38
                    d.line([mx - a, ys[i] - a, mx + a, ys[i] + a], fill=WHITE, width=lw)
                    d.line([mx - a, ys[i] + a, mx + a, ys[i] - a], fill=WHITE, width=lw)
    if question_t is not None and focus is not None:
        rnd = random.Random(7)
        fq = inter(H * .035, "Regular")
        for j in range(9):
            delay = j * .05
            p = back_out((t - question_t - delay) / .2)
            if p <= 0:
                continue
            ang = rnd.uniform(0, 2 * math.pi)
            rx, ry = rnd.uniform(.28, .42) * half, rnd.uniform(.08, .14) * H
            qx, qy = cx + math.cos(ang) * rx, ys[focus] + math.sin(ang) * ry
            d.text((qx, qy), "?", font=fq, fill=QMARK + (int(255 * min(1, p)),), anchor="mm")
    return img


# ---------- 2. numbered cards ----------
def numbered_cards(W, H, title, count, t, labels=None, step=.33, icon=None):
    """Dark card: spaced mono title top centre, cards 01..N building one by one
    (about a third of a second apart) in up to two centred rows."""
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img, "RGBA")
    ft = mono(H * .03, "Bold")
    tw = spaced(d, (W / 2 + (H * .03 if icon else 0), H * .1), title.upper(), ft, (230, 230, 230), H * .006)
    if icon is not None:
        ic = icon.convert("RGBA").resize((int(H * .045),) * 2, Image.LANCZOS)
        img.paste(ic, (int(W / 2 - tw / 2 - H * .03), int(H * .1 - ic.height / 2)), ic)
    per_row = min(4, count)
    rows = [list(range(i, min(i + per_row, count))) for i in range(0, count, per_row)]
    cw, ch, gap = W * .21, H * .25, W * .012
    fn = mono(H * .026, "Bold")
    fl = inter(H * .02, "Medium")
    for r, row in enumerate(rows):
        x0 = W / 2 - (len(row) * cw + (len(row) - 1) * gap) / 2
        y0 = H * .2 + r * (ch + gap * 1.4)
        for j, k in enumerate(row):
            p = ease_out((t - k * step) / .35)
            if p <= 0:
                continue
            a = int(255 * p)
            x, y = x0 + j * (cw + gap), y0 + (1 - p) * H * .02
            d.rounded_rectangle([x, y, x + cw, y + ch], int(H * .018), fill=CARD + (a,), outline=CARD_EDGE + (a,), width=2)
            d.text((x + cw * .08, y + ch * .2), f"{k + 1:02d}", font=fn, fill=ORANGE + (a,), anchor="lm")
            if labels and k < len(labels):
                d.text((x + cw * .08, y + ch * .52), labels[k], font=fl, fill=(220, 220, 220, a), anchor="lm")
            else:
                d.rounded_rectangle([x + cw * .08, y + ch * .48, x + cw * .78, y + ch * .48 + 6], 3, fill=(60, 60, 60, a))
                d.rounded_rectangle([x + cw * .08, y + ch * .6, x + cw * .55, y + ch * .6 + 6], 3, fill=(48, 48, 48, a))
    return img


# ---------- 3. bar compare ----------
def bar_compare(W, H, title, rows, t):
    """Dark card: mono title, then two or three labelled bars growing from the
    left (a quick visual comparison). rows = [(label, fraction, rgb), ...]."""
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img, "RGBA")
    spaced(d, (W / 2, H * .2), title.upper(), mono(H * .03, "Bold"), (230, 230, 230), H * .006)
    fl = mono(H * .022, "Bold")
    for i, (label, frac, col) in enumerate(rows):
        y = H * (.4 + .16 * i)
        x0, x1 = W * .2, W * .8
        d.text((x0, y - H * .03), label.upper(), font=fl, fill=col, anchor="lm")
        d.rounded_rectangle([x0, y, x1, y + H * .032], int(H * .008), fill=(30, 30, 30))
        p = ease((t - .3 - i * .25) / .9)
        if p > 0:
            d.rounded_rectangle([x0, y, x0 + (x1 - x0) * frac * p, y + H * .032], int(H * .008), fill=col)
    return img


# ---------- 4. counter circles ----------
def counter_circles(W, H, title, total, filled_times, t, label="STEP"):
    """Dark card: a row of outlined circles 1..total; each fills orange at its
    time in filled_times (seconds), and a counter under the row ticks up."""
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img, "RGBA")
    spaced(d, (W / 2, H * .3), title.upper(), mono(H * .036, "Bold"), (235, 235, 235), H * .008)
    r = H * .03
    gap = r * 2 + H * .022
    x0 = W / 2 - gap * (total - 1) / 2
    fn = mono(H * .017, "Bold")
    done = 0
    for i in range(total):
        cx, cy = x0 + i * gap, H * .5
        appear = ease_out((t - i * .04) / .3)
        p = ease_out((t - filled_times[i]) / .2) if i < len(filled_times) else 0
        if p > 0:
            done = i + 1
        grey = (60, 60, 60, int(255 * appear))
        col = tuple(int(g + (o - g) * p) for g, o in zip((60, 60, 60), ORANGE)) + (int(255 * appear),)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col if p > 0 else grey, width=3)
        d.text((cx, cy), str(i + 1), font=fn, fill=col if p > 0 else grey, anchor="mm")
    if done:
        fc = mono(H * .026, "Bold")
        spaced(d, (W / 2 - H * .1, H * .62), label.upper(), mono(H * .018, "Bold"), ORANGE, H * .005)
        d.text((W / 2 + H * .07, H * .62), f"{done} / {total}", font=fc, fill=ORANGE, anchor="mm")
    return img


# ---------- 5. chapter opener ----------
def chapter_opener(W, H, title, sub, t, under=None):
    """Wedge wipe (0 to .55 s), outlined title sweeping in tilted and large
    (.55 to .85 s), title fills white (.85 s), sub-line in blue rises (1.0 s).
    under: optional frame shown inside a big dark triangle after 1.6 s (the
    presenter set), as the long version of the opener."""
    if t < .55:
        # black and white zig-zag wedges crossing the frame bottom to top
        p = ease(t / .55)
        img = Image.new("RGB", (W, H), WHITE if p > .5 else DARK)
        d = ImageDraw.Draw(img)
        teeth = 3
        tw = W / teeth
        y = H * (1.2 - 1.6 * p)
        col = DARK if p > .5 else WHITE
        pts = [(0, H * 2)]
        for i in range(teeth + 1):
            pts += [(i * tw, y + H * .45), (i * tw + tw / 2, y)]
        pts += [(W, y + H * .45), (W, H * 2)]
        d.polygon(pts, fill=col)
        return img
    img = dotted_stage(W, H)
    if under is not None and t > 1.6:
        p = ease((t - 1.6) / .5)
        bg = under.resize((W, H), Image.LANCZOS)
        m = Image.new("L", (W, H), 255)
        md = ImageDraw.Draw(m)
        s = .5 + .6 * p
        md.polygon([(W / 2, H * (1 - 1.15 * s)), (W / 2 - W * .62 * s, H), (W / 2 + W * .62 * s, H)], fill=0)
        img = Image.composite(img, bg, m.point(lambda v: v)) if p > 0 else img
    d = ImageDraw.Draw(img, "RGBA")
    big = oswald(H * .075)
    if t < .85:
        p = ease_out((t - .55) / .3)
        size = H * (.2 - .125 * p)
        f = oswald(size)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.text((W / 2 + (1 - p) * W * .25, H * .5), title.upper(), font=f, fill=(0, 0, 0, 0),
                stroke_width=max(1, int(size * .02)), stroke_fill=(220, 220, 220, 255), anchor="mm")
        layer = layer.rotate(-9 * (1 - p), resample=Image.BICUBIC, center=(W / 2, H / 2))
        img.paste(layer, (0, 0), layer)
        return img
    d.text((W / 2, H * .5), title.upper(), font=big, fill=WHITE, anchor="mm")
    # thin blue slash passing through
    sp = (t - .85) / .35
    if 0 < sp < 1:
        x = W * (.4 + .25 * sp)
        d.line([x - H * .05, H * .58, x + H * .05, H * .42], fill=BLUE + (200,), width=3)
    if sub:
        p = ease_out((t - 1.0) / .3)
        if p > 0:
            d.text((W / 2, H * .57 + (1 - p) * H * .02), sub.upper(), font=oswald(H * .036, b"Medium"),
                   fill=BLUE + (int(255 * p),), anchor="mm")
    return img


# ---------- 6. screen window + push-in ----------
def screen_window(W, H, screen, scale=.86, bulge=0.0, stage=None):
    """The screen as a rounded window on the dark dotted stage.
    bulge 0 to .06 bows the window like a lens for a quick in or out move."""
    stage = stage.copy() if stage is not None else dotted_stage(W, H)
    w = int(W * scale)
    h = int(w * screen.height / screen.width)
    if h > H * .92:
        h = int(H * .92)
        w = int(h * screen.width / screen.height)
    sc = screen.resize((w, h), Image.LANCZOS)
    if bulge:
        a = np.asarray(sc)
        yy, xx = np.mgrid[0:h, 0:w].astype(float)
        nx, ny = xx / w * 2 - 1, yy / h * 2 - 1
        k = 1 - bulge * (1 - ny ** 2)
        sx = ((nx * k + 1) / 2 * (w - 1)).clip(0, w - 1).astype(int)
        a = a[yy.astype(int), sx]
        sc = Image.fromarray(a)
    win = rounded(sc, int(H * .018))
    sh, pad = shadow(win.size, int(H * .018), 30, 140)
    x, y = (W - w) // 2, (H - h) // 2
    stage.paste(sh, (x - pad, y - pad + 10), sh)
    stage.paste(win, (x, y), win)
    return stage


def push_in(frame, cx, cy, zoom, W=None, H=None):
    """Crop-zoom toward (cx, cy) in frame pixels. zoom 1 = whole frame.
    Uses an affine transform with float coordinates, so text slides and grows
    smoothly instead of hopping between pixels."""
    W = W or frame.width
    H = H or frame.height
    vw, vh = frame.width / zoom, frame.height / zoom
    x0 = min(max(cx - vw / 2, 0), frame.width - vw)
    y0 = min(max(cy - vh / 2, 0), frame.height - vh)
    sx, sy = vw / W, vh / H
    return frame.transform((W, H), Image.AFFINE, (sx, 0, x0, 0, sy, y0), resample=Image.BICUBIC)


# ---------- 7. callout ----------
def callout(frame, box, caption, t, caption_at=None, dim=.55, hold_out=None):
    """The style's signature: everything but the target dims and softens, a
    yellow rounded box traces round the target, a dot lands on its corner, a
    thin line runs to a white caption card that wipes open and types in.

    box: (x0, y0, x1, y1) of the target in frame pixels.
    caption_at: (x, y) top-left of the caption card; default below the box.
    hold_out: time the callout starts to leave (fades out over .25 s).
    Timeline: dim 0 to .4 s, box trace .2 to .45 s, line .45 to .6 s,
    card wipe .55 to .75 s, letters .7 s on at 45 a second.
    """
    W, H = frame.size
    out_p = 1 - ease((t - hold_out) / .25) if hold_out is not None else 1
    pd = ease(t / .4) * dim * out_p
    soft = frame.filter(ImageFilter.GaussianBlur(2.5))
    dark = Image.blend(soft, Image.new("RGB", frame.size, (0, 0, 0)), pd)
    img = Image.blend(frame, dark, min(1, pd / dim) if dim else 0)
    x0, y0, x1, y1 = box
    pad = H * .008
    a = int(255 * out_p)
    lw = max(3, int(H * .0035))
    r = int(H * .012)
    keep = frame.crop((int(x0 - pad), int(y0 - pad), int(x1 + pad), int(y1 + pad)))
    km = Image.new("L", keep.size, 0)
    ImageDraw.Draw(km).rounded_rectangle([0, 0, keep.size[0] - 1, keep.size[1] - 1], r, fill=255)
    img.paste(keep, (int(x0 - pad), int(y0 - pad)), km)
    d = ImageDraw.Draw(img, "RGBA")
    # box trace: draw the outline as a path and reveal it from the top-left
    p = ease_out((t - .2) / .25)
    if p > 0:
        bx = [x0 - pad, y0 - pad, x1 + pad, y1 + pad]
        per = 2 * ((bx[2] - bx[0]) + (bx[3] - bx[1]))
        pts = [(bx[0], bx[1]), (bx[2], bx[1]), (bx[2], bx[3]), (bx[0], bx[3]), (bx[0], bx[1])]
        if p >= 1:
            d.rounded_rectangle(bx, r, outline=CALLOUT + (a,), width=lw)
        else:
            left = per * p
            for (ax, ay), (bx2, by2) in zip(pts, pts[1:]):
                seg = math.hypot(bx2 - ax, by2 - ay)
                f = min(1, left / seg) if seg else 0
                d.line([ax, ay, ax + (bx2 - ax) * f, ay + (by2 - ay) * f], fill=CALLOUT + (a,), width=lw)
                left -= seg
                if left <= 0:
                    break
    fc = inter(H * .028, "Regular")
    tw = d.textlength(caption, font=fc)
    cw, chh = tw + H * .05, H * .062
    cx, cy = caption_at if caption_at else (x0, y1 + H * .09)
    dot = (x1 + pad, y1 + pad)
    end = (cx + cw * .5, cy)
    lp = ease_out((t - .45) / .15)
    if lp > 0:
        d.line([dot, (dot[0] + (end[0] - dot[0]) * lp, dot[1] + (end[1] - dot[1]) * lp)], fill=CALLOUT + (a,), width=max(2, lw - 1))
        rr = H * .007
        d.ellipse([dot[0] - rr, dot[1] - rr, dot[0] + rr, dot[1] + rr], fill=CALLOUT + (a,))
    wp = ease_out((t - .55) / .2)
    if wp > 0:
        d.rounded_rectangle([cx, cy, cx + cw * wp, cy + chh], int(H * .008), fill=(255, 255, 255, a))
        n = int(max(0, (t - .7)) * 45)
        if n:
            d.text((cx + H * .025, cy + chh / 2), caption[:n], font=fc, fill=(20, 20, 20, a), anchor="lm")
    return img


# ---------- 8. pills ----------
def pills(img, left, right, t, out_t=None):
    """Two white labels in the lower left ("Example 2" | "Processing PDFs").
    They slide up from below the frame, the second .08 s after the first, and
    stay for the whole example."""
    W, H = img.size
    d = ImageDraw.Draw(img, "RGBA")
    f = inter(H * .026, "Regular")
    x = W * .018
    for k, text in enumerate((left, right)):
        p = ease_out((t - k * .08) / .35)
        if out_t is not None:
            p *= 1 - ease((t - out_t) / .25)
        if p <= 0:
            continue
        tw = d.textlength(text, font=f)
        w, h = tw + H * .03, H * .058
        y = H - H * .02 - h + (1 - p) * (h + H * .03)
        d.rounded_rectangle([x, y, x + w, y + h], int(H * .008), fill=(255, 255, 255, 250), outline=(20, 20, 20, 255), width=2)
        d.text((x + w / 2, y + h / 2), text, font=f, fill=(15, 15, 15), anchor="mm")
        x += w + H * .008
    return img


# ---------- 9. face card ----------
def face_card(img, face, t, corner="right", out_t=None):
    """The presenter in a rounded portrait card at the right edge, about 12%
    of the frame wide, sliding in from off-frame over .35 s."""
    W, H = img.size
    cw, ch = int(W * .12), int(W * .12 * 1.45)
    f = face.copy()
    s = max(cw / f.width, ch / f.height)
    f = f.resize((int(f.width * s + .5), int(f.height * s + .5)), Image.LANCZOS)
    f = f.crop(((f.width - cw) // 2, 0, (f.width - cw) // 2 + cw, ch))
    card = rounded(f, int(H * .02))
    p = ease_out(t / .35)
    if out_t is not None:
        p *= 1 - ease((t - out_t) / .3)
    x = int(W - cw - W * .012 + (1 - p) * (cw + W * .03))
    y = int(H * .5 - ch / 2) if corner == "right" else int(H - ch - H * .03)
    sh, pad = shadow(card.size, int(H * .02), 18, 120)
    img.paste(sh, (x - pad, y - pad + 6), sh)
    img.paste(card, (x, y), card)
    return img


# ---------- 10. fast forward ----------
def fast_forward(img, t):
    """Big black double triangle (about 40% of the frame wide) popping over
    footage that plays at 2 to 4 times speed. Pop in .12 s, hold, gone at cut."""
    W, H = img.size
    d = ImageDraw.Draw(img, "RGBA")
    p = back_out(t / .15, 1.2)
    if p <= 0:
        return img
    s = H * .2 * p
    cx, cy = W * .5, H * .5
    for dx in (-s * .55, s * .55):
        d.polygon([(cx + dx - s * .55, cy - s), (cx + dx - s * .55, cy + s), (cx + dx + s * .55, cy)], fill=(0, 0, 0, 255))
    return img


# ---------- 11. RGB glitch ----------
def rgb_glitch(a, b, t, dur=.2):
    """Screen-to-screen transition: the frame scales up a little, the red, green
    and blue channels split sideways and blur, and it lands on the next screen.
    3 to 5 frames at 30 fps."""
    p = min(max(t / dur, 0), 1)
    src = a if p < .5 else b
    k = math.sin(p * math.pi)
    W, H = src.size
    z = 1 + .06 * k
    src = push_in(src, W / 2, H / 2, z)
    r, g, bl = src.split()
    off = int(W * .025 * k)
    r = r.transform(src.size, Image.AFFINE, (1, 0, -off, 0, 1, 0))
    bl = bl.transform(src.size, Image.AFFINE, (1, 0, off, 0, 1, 0))
    out = Image.merge("RGB", (r, g, bl))
    return out.filter(ImageFilter.GaussianBlur(3 * k))


# ---------- 12. lower third ----------
def lower_third(img, text, t):
    """Black slanted label with white condensed capitals, bottom centre
    (e.g. a "LINK BELOW" nudge). Slides up .25 s."""
    W, H = img.size
    d = ImageDraw.Draw(img, "RGBA")
    f = oswald(H * .05)
    tw = d.textlength(text.upper(), font=f)
    p = ease_out(t / .25)
    w, h = tw + H * .08, H * .085
    x, y = W / 2 - w / 2, H * .86 + (1 - p) * H * .2
    sk = h * .25
    d.polygon([(x + sk, y), (x + w + sk, y), (x + w - sk, y + h), (x - sk, y + h)], fill=(10, 10, 10, 255))
    d.text((W / 2, y + h / 2), text.upper(), font=f, fill=WHITE, anchor="mm")
    return img


if __name__ == "__main__":
    import demo  # noqa: F401  (generic screens and a stand-in presenter)
    W, H = 1920, 1080
    scr, face = demo.generic_app(W, H), demo.stand_in_presenter(W // 2, H)
    hook_split(W, H, face, ["Draft", "Review", "Publish"], 2.5,
               [(.3, 0, "focus"), (.6, 0, "tick"), (1.2, 2, "focus"), (1.5, 2, "cross"), (1.9, 1, "focus"), (2.1, 1, "question")]
               ).save("/tmp/cw-hook.png")
    numbered_cards(W, H, "Four things it does", 6, 3).save("/tmp/cw-cards.png")
    bar_compare(W, H, "Memory", [("Before", .35, (70, 110, 180)), ("After", .9, ORANGE)], 2).save("/tmp/cw-bars.png")
    counter_circles(W, H, "Steps", 8, [.4 + .3 * i for i in range(5)], 2.2).save("/tmp/cw-counter.png")
    chapter_opener(W, H, "Shared folders", "Chapter #1", 1.6).save("/tmp/cw-opener.png")
    f = screen_window(W, H, scr)
    ws, wy = .86, H * .5 - (W * .86 * H / W) / 2     # window scale and top
    box = (W * .07 + W * .215 * ws, wy + H * .195 * ws, W * .07 + W * .45 * ws, wy + H * .245 * ws)
    callout(f, box, "Forty invoices, all in one folder", 2.0, caption_at=(box[0], box[3] + H * .1)).save("/tmp/cw-callout.png")
    pills(face_card(screen_window(W, H, scr), face, 1), "Example 1", "Monthly invoices", 1).save("/tmp/cw-pills.png")
    fast_forward(screen_window(W, H, scr), .3).save("/tmp/cw-ff.png")
    rgb_glitch(f, f, .1).save("/tmp/cw-glitch.png")
    print("wrote /tmp/cw-*.png")
