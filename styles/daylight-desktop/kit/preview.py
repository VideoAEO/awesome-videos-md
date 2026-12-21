"""Daylight Desktop example: a 15.8 s, 1920x1080 clip for a made-up
project app ("Taskmoss"), general vibe, no voice. Every frame is drawn in
code; the two wallpapers come from OpenArt.

    python3 preview.py still 2.0 out.png    # one frame at 2.0 s
    python3 preview.py range 0 81 frames/   # frames 0..80 as PNGs

Why it stays steady while the camera moves: the app window is drawn once,
at 3x its on-screen size, for each state of the screen (a letter typed, a
box ticked). Each frame then crops that big picture with sub-pixel
precision and scales it down. Text is never redrawn at a new size per
frame, so it cannot shimmer or hop between pixels.
"""
import os
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import daylight as dl  # noqa: E402  (the style's kit)

W, H, FPS = 1920, 1080, 30
SS = 3                           # window is drawn at 3x (max push-in is 3x)
ACCENT = (47, 158, 110)          # Taskmoss green #2F9E6E
INK = (32, 32, 30)
SUB = (120, 120, 116)
FAINT = (170, 170, 166)
BORDER = (230, 230, 226)
SIDEBAR = (247, 247, 245)
SEL = (234, 234, 230)

# ---------- timeline (seconds) ----------
S1, S2, S3, S4, S5, S6, END = 0.0, 1.7, 9.8, 11.2, 12.9, 14.3, 15.8


@lru_cache(maxsize=256)
def F(size, weight="Regular"):
    return ImageFont.truetype(dl.FONT.format(weight), max(6, int(round(size))))


def ease(t):
    return dl.ease(t)


def seg(t, a, b):
    """0..1 progress of t between a and b."""
    return min(max((t - a) / (b - a), 0.0), 1.0)


def lerp(a, b, k):
    return a + (b - a) * k


def wall_path(name):
    """objects/ in the working folder, ../reference/stills/ in the repo."""
    for p in (os.path.join(HERE, "objects", f"wall-{name}-raw.png"),
              os.path.join(HERE, "..", "reference", "stills", f"wallpaper-{name}.jpg")):
        if os.path.exists(p):
            return p
    raise FileNotFoundError(name)


# ---------- wallpapers ----------
@lru_cache(maxsize=4)
def wall(name):
    raw = Image.open(wall_path(name)).convert("RGB")
    k = raw.size[0] / W
    raw = raw.resize((raw.size[0], round(H * k)), Image.BICUBIC)
    img = raw.filter(ImageFilter.GaussianBlur(6 * k))
    a = np.asarray(img).astype(np.float32)
    a += np.random.default_rng(3).normal(0, 3.5, (a.shape[0], a.shape[1], 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), k


# ---------- camera ----------
class Cam:
    def __init__(self, zoom=1.0, focus=(W / 2, H / 2)):
        self.z = zoom
        cw, ch = W / zoom, H / zoom
        cx = min(max(focus[0], cw / 2), W - cw / 2)
        cy = min(max(focus[1], ch / 2), H - ch / 2)
        self.x0, self.y0, self.cw, self.ch = cx - cw / 2, cy - ch / 2, cw, ch

    def p(self, x, y):
        return ((x - self.x0) * self.z, (y - self.y0) * self.z)


# window in world coordinates
WX, WY, WW, WH = 210, 150, 1500, 780
SBW = 300                     # sidebar width (window units)


def background(cam, name):
    img, k = wall(name)
    box = (cam.x0 * k, cam.y0 * k, (cam.x0 + cam.cw) * k, (cam.y0 + cam.ch) * k)
    return img.resize((W, H), Image.BICUBIC, box=box)


@lru_cache(maxsize=1)
def shadow_world():
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([WX, WY + 24, WX + WW, WY + WH + 24], 14, fill=70)
    return sh.filter(ImageFilter.GaussianBlur(38))


def compose(cam, wallname, win):
    """Wallpaper + shadow + the 3x window picture, all through the camera."""
    img = background(cam, wallname)
    sh = shadow_world().resize((W, H), Image.BICUBIC,
                               box=(cam.x0, cam.y0, cam.x0 + cam.cw, cam.y0 + cam.ch))
    img.paste((40, 40, 40), (0, 0), sh)
    ax, ay = cam.p(WX, WY)
    bx, by = cam.p(WX + WW, WY + WH)
    ox0, oy0 = max(int(np.floor(ax)), 0), max(int(np.floor(ay)), 0)
    ox1, oy1 = min(int(np.ceil(bx)), W), min(int(np.ceil(by)), H)
    if ox1 <= ox0 or oy1 <= oy0:
        return img

    def src(o, a, b, n):          # exact (fractional) source pixel for output pixel o
        return min(max((o - a) / (b - a) * n, 0), n)
    box = (src(ox0, ax, bx, win.size[0]), src(oy0, ay, by, win.size[1]),
           src(ox1, ax, bx, win.size[0]), src(oy1, ay, by, win.size[1]))
    part = win.resize((ox1 - ox0, oy1 - oy0), Image.LANCZOS, box=box)
    img.paste(part, (ox0, oy0), part)
    return img


class Pen:
    """Draws window-unit shapes and text onto the 3x window picture."""

    def __init__(self, img):
        self.d = ImageDraw.Draw(img)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0, corners=None):
        self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], radius * SS, fill=fill,
                                 outline=outline, width=int(round(width * SS)) if outline else 0,
                                 corners=corners)

    def circle(self, x, y, r, fill):
        self.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=fill)

    def text(self, x, y, s, size, fill=INK, weight="Regular", anchor="lm"):
        f = F(size * SS, weight)
        self.d.text((x * SS, y * SS), s, font=f, fill=fill, anchor=anchor)
        return self.d.textlength(s, font=f) / SS

    def line(self, pts, fill, width):
        self.d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=int(round(width * SS)),
                    joint="curve")

    def tlen(self, s, size, weight="Regular"):
        return self.d.textlength(s, font=F(size * SS, weight)) / SS

    def caret(self, x, y, size):
        self.rect(x + 2, y - size * .62, x + 4, y + size * .62, fill=INK)


def logo_mark(pen, x, y, s):
    """Taskmoss mark: green rounded square with a white tick."""
    pen.rect(x, y, x + s, y + s, fill=ACCENT, radius=s * .28)
    pen.line([(x + s * .27, y + s * .52), (x + s * .44, y + s * .68), (x + s * .74, y + s * .34)],
             (255, 255, 255), s * .12)


def avatar(pen, x, y, letter, col, r=13):
    pen.circle(x, y, r, col)
    pen.text(x, y + .5, letter, r * 1.05, (255, 255, 255), "SemiBold", "mm")


def checkbox(pen, x, y, k):
    """k: 0 empty, 1 ticked (in between: fill pops in)."""
    s = 24
    if k <= 0:
        pen.rect(x, y - s / 2, x + s, y + s / 2, fill=(255, 255, 255), outline=(196, 196, 192), width=2, radius=6)
    else:
        g = .8 + .2 * dl.ease_out(min(k * 2, 1))
        m = s * (1 - g) / 2
        pen.rect(x + m, y - s / 2 + m, x + s - m, y + s / 2 - m, fill=ACCENT, radius=6)
        pen.line([(x + 6, y + 1), (x + 10.5, y + 5.5), (x + 18.5, y - 5)], (255, 255, 255), 3)


def chrome(pen, active_tab, title="Spring launch", caret=False, header=True):
    """Window frame, title bar, sidebar, page header (shared by both views)."""
    pen.rect(0, 0, WW, WH, fill=(255, 255, 255), radius=14)
    pen.rect(0, 0, SBW, WH, fill=SIDEBAR, radius=14, corners=(True, False, False, True))
    pen.rect(SBW - 1, 0, SBW, WH, fill=BORDER)
    for i, c in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
        pen.circle(24 + i * 22, 24, 6.5, c)
    pen.text(SBW + 32, 26, "Projects  /  " + (title or "Untitled"), 15, SUB)
    pen.text(WW - 110, 26, "Share", 15, SUB, "Medium")
    logo_mark(pen, 22, 56, 26)
    pen.text(58, 69, "Taskmoss", 17, INK, "SemiBold")
    pen.rect(18, 102, SBW - 18, 134, fill=(239, 239, 236), radius=8)
    pen.text(32, 118, "Search", 15, FAINT)
    y = 166
    for item in ["Home", "Inbox", "My tasks"]:
        pen.rect(30, y - 7, 44, y + 7, outline=(150, 150, 146), width=1.6, radius=3)
        pen.text(56, y, item, 16, (80, 80, 76), "Medium")
        y += 34
    pen.text(28, y + 18, "Projects", 13, FAINT, "Medium")
    y += 52
    for i, item in enumerate([title or "Untitled", "Website refresh", "Hiring plan", "Team notes"]):
        if i == 0:
            pen.rect(16, y - 16, SBW - 16, y + 16, fill=SEL, radius=7)
        pen.rect(30, y - 7, 44, y + 7, fill=ACCENT if i == 0 else (205, 205, 200), radius=3)
        col = (INK if title else FAINT) if i == 0 else (80, 80, 76)
        pen.text(56, y, item, 16, col, "Medium")
        y += 36
    X = SBW + 80
    logo_mark(pen, X, 78, 44)
    if title:
        w = pen.text(X, 172, title, 40, INK, "Bold")
    else:
        w = 0
        pen.text(X, 172, "Untitled", 40, (218, 218, 214), "Bold")
    if caret:
        pen.caret(X + w, 172, 40)
    if not header:
        return
    py = 230
    for lab, val in [("Due", "Mar 14"), ("Owner", None), ("Status", "On track")]:
        w = pen.text(X, py, lab, 15, SUB)
        vx = X + w + 14
        if val is None:
            for i, (l, c) in enumerate([("M", (122, 132, 220)), ("J", (226, 136, 92)), ("R", (90, 170, 160))]):
                avatar(pen, vx + 11 + i * 20, py, l, c, 11)
            X += w + 104 + 36
            continue
        if lab == "Status":
            tw = pen.tlen(val, 15, "Medium")
            pen.rect(vx - 2, py - 13, vx + tw + 20, py + 13, fill=(222, 241, 232), radius=13)
            pen.text(vx + 9, py, val, 15, ACCENT, "Medium")
        else:
            pen.text(vx, py, val, 15, INK, "Medium")
        X += w + pen.tlen(val, 15, "Medium") + 50
    X = SBW + 80
    tx = X
    for tab in ["List", "Board", "Timeline"]:
        col = INK if tab == active_tab else SUB
        w = pen.text(tx, 286, tab, 16, col, "Medium")
        if tab == active_tab:
            pen.rect(tx, 304, tx + w, 306.5, fill=INK)
        tx += w + 30
    pen.rect(X, 306, WW - 70, 307, fill=BORDER)


TASKS = [("Book the venue", "Mar 3", "Venue", ("M", (122, 132, 220))),
         ("Draft the press note", "Mar 5", "Comms", ("J", (226, 136, 92))),
         ("Send invites", "Mar 7", "Comms", ("J", (226, 136, 92))),
         ("Order the merch", "Mar 9", "Brand", ("R", (90, 170, 160))),
         ("Final walk-through", "Mar 13", "Ops", ("M", (122, 132, 220)))]
TAGC = {"Venue": ((237, 233, 250), (120, 96, 200)), "Comms": ((252, 236, 222), (200, 110, 50)),
        "Brand": ((222, 240, 246), (50, 130, 170)), "Ops": ((238, 238, 235), (110, 110, 106))}
ROW0, ROWH = 352, 58


def row_y(i):
    return ROW0 + i * ROWH


def list_view(pen, ticks, rows=4, first=TASKS[0][0], caret=False):
    """rows: how many of rows 1..4 have built in. first: None shows the
    '+ New task' placeholder in row 0, else the letters typed so far."""
    X = SBW + 80
    for i, (name, date, tag, (l, c)) in enumerate(TASKS):
        y = row_y(i)
        if i == 0 and first is None:
            pen.text(X + 4, y, "+  New task", 18, FAINT)
            pen.rect(X, y + ROWH / 2, WW - 70, y + ROWH / 2 + 1, fill=(240, 240, 237))
            continue
        if i > rows:
            continue
        txt = name if i > 0 else first
        k = ticks[i] if i < len(ticks) else 0
        checkbox(pen, X, y, k)
        col = INK if k <= 0 else FAINT
        w = pen.text(X + 42, y, txt, 20, col, "Regular")
        if caret and i == 0:
            pen.caret(X + 42 + w, y, 20)
        if k > 0:
            sw = w * ease(min(k * 1.6, 1))
            pen.rect(X + 42, y - 1, X + 42 + sw, y + 1.2, fill=FAINT)
        if i > 0 or txt == name:
            avatar(pen, WW - 380, y, l, c)
            pen.text(WW - 350, y, date, 15, SUB)
            bg, fg = TAGC[tag]
            tw = pen.tlen(tag, 14, "Medium")
            pen.rect(WW - 250, y - 13, WW - 250 + tw + 20, y + 13, fill=bg, radius=6)
            pen.text(WW - 240, y, tag, 14, fg, "Medium")
        pen.rect(X, y + ROWH / 2, WW - 70, y + ROWH / 2 + 1, fill=(240, 240, 237))


# board: three columns
COLX = [SBW + 80 + i * 360 for i in range(3)]
CARD_W, CARD_H, CARD_GAP, BOARD_Y = 336, 96, 14, 360
BOARD = {"To do": [("Order the merch", "Mar 9", ("R", (90, 170, 160))),
                   ("Final walk-through", "Mar 13", ("M", (122, 132, 220)))],
         "Doing": [("Send invites", "Mar 7", ("J", (226, 136, 92))),
                   ("Print name badges", "Mar 8", ("R", (90, 170, 160)))],
         "Done": [("Book the venue", "Mar 3", ("M", (122, 132, 220))),
                  ("Draft the press note", "Mar 5", ("J", (226, 136, 92)))]}
DOTS = {"To do": (180, 180, 176), "Doing": (242, 180, 60), "Done": ACCENT}


def card(pen, x, y, item, lift=0.0, done=False):
    name, date, (l, c) = item
    if lift > 0:
        pen.rect(x + 4, y + 10, x + CARD_W + 4, y + CARD_H + 12, fill=(225, 225, 221), radius=10)
    pen.rect(x, y, x + CARD_W, y + CARD_H, fill=(255, 255, 255), outline=BORDER, width=1.5, radius=10)
    pen.text(x + 18, y + 32, name, 20, INK, "Medium")
    avatar(pen, x + 31, y + 67, l, c, 11)
    pen.text(x + 52, y + 67, date, 15, SUB)
    if done:
        pen.rect(x + CARD_W - 40, y + 56, x + CARD_W - 18, y + 78, fill=ACCENT, radius=6)
        pen.line([(x + CARD_W - 35, y + 67), (x + CARD_W - 31, y + 71), (x + CARD_W - 23, y + 62)],
                 (255, 255, 255), 2.5)


def card_pos(drag):
    lift = seg(drag, 0.0, 0.12)
    move = ease(seg(drag, 0.12, 0.85))
    drop = seg(drag, 0.85, 1.0)
    x = lerp(COLX[1], COLX[2], move)
    y = lerp(BOARD_Y, BOARD_Y + 2 * (CARD_H + CARD_GAP), move) - 10 * lift * (1 - drop) - 40 * np.sin(np.pi * move)
    return x, y, lift, move, drop


def board_view(pen, drag):
    """drag: 0 = card in Doing, 1 = dropped at the end of Done."""
    x, y, lift, move, drop = card_pos(drag)
    counts = {"To do": 2, "Doing": 2 - (move > .5), "Done": 2 + (drop > 0)}
    for ci, colname in enumerate(BOARD):
        cx = COLX[ci]
        pen.circle(cx + 7, BOARD_Y - 34, 5.5, DOTS[colname])
        w = pen.text(cx + 22, BOARD_Y - 34, colname, 17, INK, "SemiBold")
        pen.text(cx + 30 + w, BOARD_Y - 34, str(counts[colname]), 16, FAINT)
        pen.rect(cx - 8, BOARD_Y - 10, cx + CARD_W + 8, BOARD_Y + 3 * (CARD_H + CARD_GAP) + 10,
                 fill=(250, 250, 248), radius=12)
    for i, it in enumerate(BOARD["To do"]):
        card(pen, COLX[0], BOARD_Y + i * (CARD_H + CARD_GAP), it)
    up = ease(seg(drag, 0.25, 0.6))
    card(pen, COLX[1], BOARD_Y + (1 - up) * (CARD_H + CARD_GAP), BOARD["Doing"][1])
    for i, it in enumerate(BOARD["Done"]):
        card(pen, COLX[2], BOARD_Y + i * (CARD_H + CARD_GAP), it, done=True)
    card(pen, x, y, BOARD["Doing"][0], lift=lift * (1 - drop), done=drop > 0)


@lru_cache(maxsize=48)
def window_img(state):
    """The window at 3x for one screen state (cached: states repeat a lot)."""
    img = Image.new("RGBA", (WW * SS, WH * SS), (0, 0, 0, 0))
    pen = Pen(img)
    if state[0] == "list":
        _, title, tcaret, header, rows, first, fcaret, t1, t2 = state
        chrome(pen, "List", title, tcaret, header)
        if header:
            list_view(pen, [t1, t2], rows, first, fcaret)
    else:
        chrome(pen, "Board")
        board_view(pen, state[1])
    return img


# ---------- cursor (anti-aliased, clean rim) ----------
ARROW = [(0, 0), (0, 16.2), (3.9, 12.4), (6.6, 18.6), (9.2, 17.5), (6.6, 11.5), (12, 11.5)]


@lru_cache(maxsize=64)
def cursor_sprite(size):
    """Black arrow with a white rim, drawn 8x and scaled down; size = height in px.
    The rim is a dilation of the arrow's shape, not a stroked outline, so it
    has no spikes or stray lines at the corners."""
    k = 8
    s = size * k / 18.6
    pad = int(size * k * .15) + 8
    wpx, hpx = int(12 * s) + pad * 2, int(18.6 * s) + pad * 2
    m = Image.new("L", (wpx, hpx), 0)
    ImageDraw.Draw(m).polygon([(pad + x * s, pad + y * s) for x, y in ARROW], fill=255)
    rim = max(2, int(round(size * k * .065)))
    outer = m
    while rim > 0:                 # grow the shape by `rim` pixels in steps
        step = min(rim, 4)
        outer = outer.filter(ImageFilter.MaxFilter(step * 2 + 1))
        rim -= step
    sprite = Image.new("RGBA", (wpx, hpx), (255, 255, 255, 0))
    sprite.putalpha(outer)
    sprite.paste(Image.new("RGBA", (wpx, hpx), (12, 12, 12, 255)), (0, 0), m)
    return sprite.resize((max(1, wpx // k), max(1, hpx // k)), Image.LANCZOS), pad / k


def cursor_at(img, cam, wx, wy, pressed=False):
    px, py = cam.p(WX + wx, WY + wy)
    size = int(round(min(26 * cam.z ** .8, 66) * (.92 if pressed else 1)))
    spr, off = cursor_sprite(size)
    img.paste(spr, (int(round(px - off)), int(round(py - off))), spr)


def curve(a, b, k, bend=.18):
    """Calm mouse path: eased, slightly curved."""
    e = 1 - (1 - k) ** 3
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    cx, cy = mx - (b[1] - a[1]) * bend, my + (b[0] - a[0]) * bend
    x = (1 - e) ** 2 * a[0] + 2 * (1 - e) * e * cx + e ** 2 * b[0]
    y = (1 - e) ** 2 * a[1] + 2 * (1 - e) * e * cy + e ** 2 * b[1]
    return x, y


def typed(text, t, start, per):
    if t < start:
        return ""
    return text[:min(len(text), 1 + int((t - start) / per))]


# ---------- scenes ----------
def scene1(t):
    n = sum(t >= x for x in [0.10, 0.30, 0.62, 0.80, 0.98])
    return dl.type_card(W, H, ["Forty tasks.", "One launch date."], n)


# scene 2 beats (local seconds)
T_TITLE, T_BUILD, T_CLICK, T_TASK, T_PUSH, T_TICK1, T_TICK2 = 0.5, 2.3, 3.65, 3.8, 5.15, 6.2, 7.1
TITLE, TASK, PER = "Spring launch", "Book the venue", 0.09
X0 = SBW + 80


def scene2_cam(t):
    """In on the title while it types, back out as the page builds, then the
    push in to white on the new task (the signature move)."""
    tz = ease(seg(t, 0.0, 0.6)) * (1 - ease(seg(t, 1.9, 2.5)))
    tk = ease(seg(t, T_CLICK - 0.35, T_CLICK + 0.35))      # ease in on the new task as it types
    k_in = ease(seg(t, T_PUSH, T_PUSH + 0.75))
    z0 = lerp(lerp(1.0, 1.5, tz), 1.6, tk)
    z = lerp(z0, 3.0, k_in) * (1 + 0.025 * seg(t, T_PUSH + .75, 8.1))
    fx0 = lerp(lerp(W / 2, WX + X0 + 230, tz), WX + X0 + 300, tk)
    fy0 = lerp(lerp(H / 2, WY + 175, tz), WY + row_y(0) + 60, tk)
    fx = lerp(fx0, WX + X0 + 260, k_in)
    fy = lerp(fy0, WY + row_y(0) + 40 * seg(t, 6.4, 7.0), k_in)
    return Cam(z, (fx, fy))


def scene2(t):
    cam = scene2_cam(t)
    title = typed(TITLE, t, T_TITLE, PER)
    tcaret = t < T_BUILD - 0.25 and (title != TITLE or int(t * 2.5) % 2 == 0)
    header = t >= T_BUILD - 0.25
    rows = 0 if t < T_BUILD else min(4, 1 + int((t - T_BUILD) / 0.13))
    first = None if t < T_CLICK else typed(TASK, t, T_TASK, PER)
    fcaret = T_CLICK <= t < T_PUSH + 0.6 and (first != TASK or int(t * 2.5) % 2 == 0)
    k1 = round(seg(t, T_TICK1, T_TICK1 + .25), 2) if t >= T_TICK1 else 0
    k2 = round(seg(t, T_TICK2, T_TICK2 + .25), 2) if t >= T_TICK2 else 0
    img = compose(cam, "blossom", window_img(("list", title, tcaret, header, rows, first, fcaret, k1, k2)))
    cb1, cb2 = (X0 + 12, row_y(0)), (X0 + 12, row_y(1))
    rest, new_task, aside = (X0 + 560, 210), (X0 + 70, row_y(0) + 2), (X0 + 330, row_y(0) + 80)
    if t < 2.9:
        pos = curve((X0 + 760, 430), rest, seg(t, 0.0, 0.8))
    elif t < T_CLICK:
        pos = curve(rest, new_task, seg(t, 2.9, T_CLICK - .3))
    elif t < T_PUSH:
        pos = curve(new_task, aside, seg(t, T_CLICK + .2, T_CLICK + .8))
    elif t < T_TICK2 - .55:
        pos = curve(aside, cb1, seg(t, T_PUSH + .2, T_TICK1 - .4))
    else:
        pos = curve(cb1, cb2, seg(t, T_TICK2 - .55, T_TICK2 - .2), bend=-.3)
    pressed = any(a <= t < a + .1 for a in (T_CLICK, T_TICK1, T_TICK2))
    cursor_at(img, cam, pos[0] + 6, pos[1] + 4, pressed)
    return img


def scene3(t):
    if t < 0.75:
        page = dl.status_pill(W, H, "Shifting 3 dates...", icon="spin", t=t)
        k = dl.ease_out(seg(t, 0, .2))
        if k < 1:   # pop in from 92% to 100%: shrink the drawn page about its centre
            s = .92 + .08 * k
            bg = Image.new("RGB", (W, H), dl.PAPER)
            sm = page.resize((round(W * s), round(H * s)), Image.LANCZOS)
            bg.paste(sm, ((W - sm.size[0]) // 2, (H - sm.size[1]) // 2))
            return bg
        return page
    return dl.status_pill(W, H, "On track", icon="tick")


def scene4(t):
    z = lerp(1.0, 1.32, ease(seg(t, 0.0, 1.7)))
    cam = Cam(z, (lerp(W / 2, WX + COLX[2] - 40, ease(seg(t, 0, 1.7))), H / 2 + 60))
    drag = round(seg(t, 0.25, 1.25), 3)
    img = compose(cam, "warm", window_img(("board", drag)))
    x, y, *_ = card_pos(drag)
    cx, cy = x + CARD_W * .55, y + CARD_H * .55
    if t < 0.25:
        cx, cy = curve((COLX[1] + 120, BOARD_Y + 300), (cx, cy), seg(t, 0, .22))
    cursor_at(img, cam, cx, cy, pressed=0.25 <= t < 1.25)
    return img


def scene5(t):
    n = sum(t >= x for x in [0.08, 0.24, 0.40, 0.56])
    return dl.type_card(W, H, ["Plans that keep up."], n)


@lru_cache(maxsize=1)
def mark_big():
    s = 96
    mark = Image.new("RGBA", (s * SS, s * SS), (0, 0, 0, 0))
    logo_mark(Pen(mark), 0, 0, s)
    return mark


def scene6(t):
    img = Image.new("RGB", (W, H), dl.PAPER)
    name = "Taskmoss"
    f = F(84, "SemiBold")
    tw = ImageDraw.Draw(img).textlength(name, font=f)
    s, gap = 96, 30
    slide = ease(seg(t, 0.25, 0.65))
    mx = round(lerp(W / 2 - s / 2, W / 2 - (s + gap + tw) / 2, slide))
    sz = round(s * (.85 + .15 * dl.ease_out(seg(t, 0.0, 0.2))))
    mk = mark_big().resize((sz, sz), Image.LANCZOS)
    img.paste(mk, (mx + (s - sz) // 2, H // 2 - sz // 2), mk)
    if slide > 0:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((round(mx + s + gap - 40 * (1 - slide)), H // 2 + 2), name, font=f,
                                   fill=dl.INK + (int(255 * min(slide * 1.6, 1)),), anchor="lm")
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rectangle([mx + s + 6, 0, W, H], fill=255)
        layer.putalpha(Image.fromarray(np.minimum(np.asarray(layer.getchannel("A")), np.asarray(mask))))
        img.paste(layer, (0, 0), layer)
    return img


SCENES = [(S1, S2, scene1), (S2, S3, scene2), (S3, S4, scene3), (S4, S5, scene4),
          (S5, S6, scene5), (S6, END, scene6)]


def frame(t):
    for a, b, fn in SCENES:
        if a <= t < b:
            img = fn(t - a)
            break
    else:
        img = scene6(END - S6)
    # the page slides away sideways into the first desktop shot (5 frames)
    if S2 - 5 / FPS <= t < S2:
        k = ease((t - (S2 - 5 / FPS)) / (5 / FPS))
        img = scene2(0).copy()
        img.paste(scene1(S2 - S1 - .001), (int(round(-W * k)), 0))
    return img.convert("RGB")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        frame(float(sys.argv[2])).save(sys.argv[3])
    elif sys.argv[1] == "range":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        os.makedirs(out, exist_ok=True)
        for f in range(a, b):
            frame(f / FPS).save(os.path.join(out, f"{f:04d}.png"), compress_level=1)
