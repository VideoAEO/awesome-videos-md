"""Daylight Desktop example: a 10.8 s, 1920x1080 clip for a made-up
project app ("Taskmoss"), general vibe, no voice. Every frame is drawn in code; the two wallpapers
come from OpenArt (../reference/stills/wallpaper-*.jpg).

    python3 preview.py still 2.0 out.png    # one frame at 2.0 s
    python3 preview.py range 0 81 frames/   # frames 0..80 as PNGs

The desktop shots are drawn as vectors through a camera (zoom + focus), so
push-ins stay sharp at any zoom: the screen is redrawn at the zoomed size
instead of cropping and enlarging a small picture.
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
ACCENT = (47, 158, 110)          # Taskmoss green #2F9E6E
INK = (32, 32, 30)
SUB = (120, 120, 116)
FAINT = (170, 170, 166)
BORDER = (230, 230, 226)
SIDEBAR = (247, 247, 245)
SEL = (234, 234, 230)

# ---------- timeline (seconds) ----------
S1, S2, S3, S4, S5, S6, END = 0.0, 1.7, 4.8, 6.2, 7.9, 9.3, 10.8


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


# ---------- wallpapers ----------
@lru_cache(maxsize=4)
def wall(name):
    raw = Image.open(os.path.join(HERE, "..", "reference", "stills", f"wallpaper-{name}.jpg")).convert("RGB")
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

    def r(self, x0, y0, x1, y1):
        a, b = self.p(x0, y0)
        c, d = self.p(x1, y1)
        return [a, b, c, d]

    def s(self, v):
        return v * self.z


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


def draw_shadow(img, cam):
    sh = shadow_world().resize((W, H), Image.BICUBIC,
                               box=(cam.x0, cam.y0, cam.x0 + cam.cw, cam.y0 + cam.ch))
    img.paste((40, 40, 40), (0, 0), sh)


class Pen:
    """Draws window-unit shapes and text through the camera."""

    def __init__(self, img, cam):
        self.d = ImageDraw.Draw(img)
        self.c = cam
        self.img = img

    def P(self, x, y):
        return self.c.p(WX + x, WY + y)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0, corners=None):
        box = self.c.r(WX + x0, WY + y0, WX + x1, WY + y1)
        if box[2] < -50 or box[0] > W + 50 or box[3] < -50 or box[1] > H + 50:
            return
        self.d.rounded_rectangle(box, self.c.s(radius), fill=fill, outline=outline,
                                 width=max(1, int(round(self.c.s(width)))) if outline else 0,
                                 corners=corners)

    def circle(self, x, y, r, fill):
        cx, cy = self.P(x, y)
        rr = self.c.s(r)
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=fill)

    def text(self, x, y, s, size, fill=INK, weight="Regular", anchor="lm"):
        px, py = self.P(x, y)
        if px > W + 400 or py < -100 or py > H + 100:
            return 0
        f = F(self.c.s(size), weight)
        self.d.text((px, py), s, font=f, fill=fill, anchor=anchor)
        return self.d.textlength(s, font=f) / self.c.z

    def line(self, pts, fill, width):
        self.d.line([self.P(*p) for p in pts], fill=fill, width=max(1, int(round(self.c.s(width)))),
                    joint="curve")

    def tlen(self, s, size, weight="Regular"):
        return self.d.textlength(s, font=F(self.c.s(size), weight)) / self.c.z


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


def chrome(pen, active_tab):
    """Window frame, title bar, sidebar, page header (shared by both views)."""
    pen.rect(0, 0, WW, WH, fill=(255, 255, 255), radius=14)
    pen.rect(0, 0, SBW, WH, fill=SIDEBAR, radius=14, corners=(True, False, False, True))
    pen.rect(SBW - 1, 0, SBW, WH, fill=BORDER)
    for i, c in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
        pen.circle(24 + i * 22, 24, 6.5, c)
    pen.text(SBW + 32, 26, "Projects  /  Spring launch", 15, SUB)
    pen.text(WW - 110, 26, "Share", 15, SUB, "Medium")
    # sidebar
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
    for item in ["Spring launch", "Website refresh", "Hiring plan", "Team notes"]:
        if item == "Spring launch":
            pen.rect(16, y - 16, SBW - 16, y + 16, fill=SEL, radius=7)
        pen.rect(30, y - 7, 44, y + 7, fill=ACCENT if item == "Spring launch" else (205, 205, 200), radius=3)
        pen.text(56, y, item, 16, INK if item == "Spring launch" else (80, 80, 76), "Medium")
        y += 36
    # page header
    X = SBW + 80
    logo_mark(pen, X, 78, 44)
    pen.text(X, 172, "Spring launch", 40, INK, "Bold")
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


def list_view(pen, ticks):
    X = SBW + 80
    for i, (name, date, tag, (l, c)) in enumerate(TASKS):
        y = row_y(i)
        k = ticks[i] if i < len(ticks) else 0
        checkbox(pen, X, y, k)
        col = INK if k <= 0 else FAINT
        w = pen.text(X + 42, y, name, 20, col, "Regular")
        if k > 0:
            sw = w * ease(min(k * 1.6, 1))
            pen.rect(X + 42, y - 1, X + 42 + sw, y + 1.2, fill=FAINT)
        avatar(pen, WW - 380, y, l, c)
        pen.text(WW - 350, y, date, 15, SUB)
        bg, fg = TAGC[tag]
        tw = pen.tlen(tag, 14, "Medium")
        pen.rect(WW - 250, y - 13, WW - 250 + tw + 20, y + 13, fill=bg, radius=6)
        pen.text(WW - 240, y, tag, 14, fg, "Medium")
        pen.rect(X, y + ROWH / 2, WW - 70, y + ROWH / 2 + 1, fill=(240, 240, 237))
    pen.text(X + 42, row_y(5), "+  New task", 17, FAINT)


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


def board_view(pen, drag):
    """drag: 0 = card in Doing, 1 = dropped at the end of Done; returns the
    card's centre (window units) for the cursor."""
    lift = seg(drag, 0.0, 0.12)
    move = ease(seg(drag, 0.12, 0.85))
    drop = seg(drag, 0.85, 1.0)
    counts = {"To do": 2, "Doing": 2 - (move > .5), "Done": 2 + (drop > 0)}
    for ci, colname in enumerate(BOARD):
        x = COLX[ci]
        pen.circle(x + 7, BOARD_Y - 34, 5.5, DOTS[colname])
        w = pen.text(x + 22, BOARD_Y - 34, colname, 17, INK, "SemiBold")
        pen.text(x + 30 + w, BOARD_Y - 34, str(counts[colname]), 16, FAINT)
        pen.rect(x - 8, BOARD_Y - 10, x + CARD_W + 8, BOARD_Y + 3 * (CARD_H + CARD_GAP) + 10,
                 fill=(250, 250, 248), radius=12)
    # To do
    for i, it in enumerate(BOARD["To do"]):
        card(pen, COLX[0], BOARD_Y + i * (CARD_H + CARD_GAP), it)
    # Doing: second card slides up once the first is lifted away
    up = ease(seg(drag, 0.25, 0.6))
    card(pen, COLX[1], BOARD_Y + (1 - up) * (CARD_H + CARD_GAP), BOARD["Doing"][1])
    # Done
    for i, it in enumerate(BOARD["Done"]):
        card(pen, COLX[2], BOARD_Y + i * (CARD_H + CARD_GAP), it, done=True)
    # the moving card
    sx, sy = COLX[1], BOARD_Y
    ex, ey = COLX[2], BOARD_Y + 2 * (CARD_H + CARD_GAP)
    x = lerp(sx, ex, move)
    y = lerp(sy, ey, move) - 10 * lift * (1 - drop) - 40 * np.sin(np.pi * move)
    card(pen, x, y, BOARD["Doing"][0], lift=lift * (1 - drop), done=drop > 0)
    return x + CARD_W * .55, y + CARD_H * .55


def cursor_at(img, cam, wx, wy, pressed=False):
    px, py = cam.p(WX + wx, WY + wy)
    size = min(30 * cam.z ** .8, 84)
    dl.cursor(img, (px, py), size=size, pressed=pressed)


def curve(a, b, k, bend=.18):
    """Calm mouse path: eased, slightly curved."""
    e = 1 - (1 - k) ** 3 if k < 1 else 1
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    nx, ny = -(b[1] - a[1]) * bend, (b[0] - a[0]) * bend
    cx, cy = mx + nx, my + ny
    x = (1 - e) ** 2 * a[0] + 2 * (1 - e) * e * cx + e ** 2 * b[0]
    y = (1 - e) ** 2 * a[1] + 2 * (1 - e) * e * cy + e ** 2 * b[1]
    return x, y


# ---------- scenes ----------
def scene1(t):
    times = [0.10, 0.30, 0.62, 0.80, 0.98]
    n = sum(t >= x for x in times)
    return dl.type_card(W, H, ["Forty tasks.", "One launch date."], n)


def scene2(t):
    """Signature move: window on the blossom wallpaper, cursor heads for the
    first task, the camera pushes in until the row fills the frame (white),
    two boxes tick."""
    X = SBW + 80
    cb1 = (X + 12, row_y(0))
    cb2 = (X + 12, row_y(1))
    zin = ease(seg(t, 0.35, 1.05))
    z = lerp(1.0, 3.0, zin) * (1 + 0.025 * seg(t, 1.05, 3.1))
    fx = lerp(W / 2, WX + X + 260, zin)
    fy = lerp(H / 2, WY + row_y(0) + 40 * seg(t, 1.6, 2.3), zin)
    cam = Cam(z, (fx, fy))
    img = background(cam, "blossom")
    draw_shadow(img, cam)
    pen = Pen(img, cam)
    k1 = seg(t, 1.35, 1.6) if t >= 1.35 else 0
    k2 = seg(t, 2.25, 2.5) if t >= 2.25 else 0
    chrome(pen, "List")
    list_view(pen, [k1, k2])
    start = (900, 700)
    if t < 1.0:
        pos = curve(start, cb1, seg(t, 0.15, 1.0))
    elif t < 1.75:
        pos = cb1
    else:
        pos = curve(cb1, cb2, seg(t, 1.75, 2.1), bend=-.3)
    pressed = 1.35 <= t < 1.45 or 2.25 <= t < 2.35
    cursor_at(img, cam, pos[0] + 6, pos[1] + 4, pressed)
    return img


def scene3(t):
    if t < 0.75:
        img = dl.status_pill(W, H, "Shifting 3 dates...", icon="spin", t=t)
        k = dl.ease_out(seg(t, 0, .2))
        if k < 1:
            s = .92 + .08 * k
            sm = img.resize((int(W * s), int(H * s)), Image.LANCZOS)
            bg = Image.new("RGB", (W, H), dl.PAPER)
            bg.paste(sm, ((W - sm.size[0]) // 2, (H - sm.size[1]) // 2))
            img = bg
        return img
    return dl.status_pill(W, H, "On track", icon="tick")


def scene4(t):
    z = lerp(1.0, 1.32, ease(seg(t, 0.0, 1.7)))
    cam = Cam(z, (lerp(W / 2, WX + COLX[2] - 40, ease(seg(t, 0, 1.7))), H / 2 + 60))
    img = background(cam, "warm")
    draw_shadow(img, cam)
    pen = Pen(img, cam)
    chrome(pen, "Board")
    drag = seg(t, 0.25, 1.25)
    cx, cy = board_view(pen, drag)
    if t < 0.25:
        cx, cy = curve((COLX[1] + 120, BOARD_Y + 300), (cx, cy), seg(t, 0, .22))
    cursor_at(img, cam, cx, cy, pressed=0.25 <= t < 1.25)
    return img


def scene5(t):
    times = [0.08, 0.24, 0.40, 0.56]
    n = sum(t >= x for x in times)
    return dl.type_card(W, H, ["Plans that keep up."], n)


def scene6(t):
    img = Image.new("RGB", (W, H), dl.PAPER)
    cam = Cam(1.0)
    pen = Pen(img, cam)
    name = "Taskmoss"
    f = F(84, "SemiBold")
    tw = ImageDraw.Draw(img).textlength(name, font=f)
    s = 96
    gap = 30
    total = s + gap + tw
    slide = ease(seg(t, 0.25, 0.65))
    # mark starts centred, moves left as the name slides out
    mx = lerp(W / 2 - s / 2, W / 2 - total / 2, slide)
    pop = dl.ease_out(seg(t, 0.0, 0.2))
    sz = s * (.85 + .15 * pop)
    my = H / 2 - sz / 2
    # draw in world coords (the pen offsets by the window origin)
    logo_mark(pen, mx - WX + (s - sz) / 2, my - WY, sz)
    if slide > 0:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((mx + s + gap - 40 * (1 - slide), H / 2 + 2), name, font=f,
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
    # page slides away sideways into the first desktop shot (5 frames, blurred)
    if S2 - 5 / FPS <= t < S2:
        k = ease((t - (S2 - 5 / FPS)) / (5 / FPS))
        subs = []
        for j in range(3):
            kk = min(k + j * .025, 1)
            base = scene2(0).copy()
            card = scene1(S2 - S1 - .001)
            base.paste(card, (int(-W * kk), 0))
            subs.append(np.asarray(base).astype(np.float32))
        img = Image.fromarray((sum(subs) / len(subs)).astype(np.uint8))
    return img.convert("RGB")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        frame(float(sys.argv[2])).save(sys.argv[3])
    elif sys.argv[1] == "range":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        os.makedirs(out, exist_ok=True)
        for f in range(a, b):
            frame(f / FPS).save(os.path.join(out, f"{f:04d}.png"), compress_level=1)
