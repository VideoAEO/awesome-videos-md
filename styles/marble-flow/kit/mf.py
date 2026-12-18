"""Marble Flow preview: one continuous camera, ~11 s, 1920x1080.

frame(t) returns a PIL RGB frame. Scene times live in T and can be moved onto
the voice's word timings (render.py loads timings.json when present).

Scenes
  1 collage   stickers slap onto a navy speech bubble          "Ideas pile up everywhere."
  2 push in   three stickers spring forward, one per word      "Notes, chats, half-done drafts."
  3 condense  the collage folds into the white sun; a photo
              hand flicks; marbles roll out on white arcs      "Give each one a path,"
  4 land      camera tilts down; marbles land as avatars in
              a plan, rows tick done (signature move)          "and watch it land."
  5 end card  marbles regroup into the logo, wordmark, pill    "Tidelark. Ideas, in motion."
"""
import functools, json, math, os
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OBJ = os.environ.get("MF_OBJECTS", os.path.join(HERE, "..", "reference", "stills"))
W, H = 1920, 1080
STAGE = (235, 236, 240)
NAVY = (11, 22, 40)
WHITE = (255, 255, 255)
COL = {"yellow": (241, 197, 31), "coral": (232, 68, 95), "teal": (62, 211, 169),
       "violet": (106, 90, 224), "blue": (45, 156, 219)}
FONT_DIR = "/usr/share/fonts/opentype/inter/"

# ---- timeline (seconds). Overridden by timings.json from the voice. ----
T = {
    "s1": 0.0,          # "Ideas pile up everywhere."
    "w_notes": 2.55, "w_chats": 3.05, "w_drafts": 3.75,
    "s3": 4.6,          # "Give each one a path,"
    "flick": 5.55,
    "s4": 6.7,          # "and watch it land."
    "s5": 8.6,          # "Tidelark. Ideas, in motion."
    "end": 11.2,
}
_tp = os.path.join(HERE, "timings.json")
if os.path.exists(_tp):
    T.update(json.load(open(_tp)))


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_io(x):
    x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

def spring(x):
    """0 -> 1.05 -> 1 in x 0..1 (about 0.3 s when scaled)."""
    x = clamp(x)
    if x <= 0: return 0.0
    return 1 - math.exp(-6 * x) * math.cos(9 * x) if x < 1 else 1.0

def lerp(a, b, k):
    return a + (b - a) * k

@functools.lru_cache(maxsize=None)
def font(size, weight="Regular"):
    return ImageFont.truetype(FONT_DIR + f"Inter-{weight}.otf", size)

# ---------------- sprites ----------------
@functools.lru_cache(maxsize=None)
def sprite(name):
    im = Image.open(os.path.join(OBJ, name + ".png")).convert("RGBA")
    if name.startswith("sticker"):  # a little risograph grain so they sit with the marbles
        a = np.asarray(im).astype(np.float32)
        rng = np.random.default_rng(len(name))
        a[..., :3] += rng.normal(0, 6, a.shape[:2])[..., None]
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    return im

@functools.lru_cache(maxsize=None)
def _mip(name, k):
    """Premultiplied copy of a sprite, pre-shrunk by 2**k so the final smooth scale is never a big jump."""
    im = sprite(name)
    if k:
        im = im.resize((max(1, im.width >> k), max(1, im.height >> k)), Image.LANCZOS)
    return im.convert("RGBa")

def _affine_place(src, x, y, sx, sy, rot):
    """Transform src (RGBa) so its centre lands on (x, y) at float scale and rotation.
    Returns (image RGBA, left, top). Sub-pixel exact: nothing is rounded but the box."""
    th = math.radians(rot); co, si = math.cos(th), math.sin(th)
    hw, hh = src.width * sx / 2, src.height * sy / 2
    R = math.hypot(hw, hh) + 3
    bx, by = math.floor(x - R), math.floor(y - R)
    bw, bh = int(math.ceil(x + R)) - bx, int(math.ceil(y + R)) - by
    ox, oy = bx + 0.5 - x, by + 0.5 - y        # output pixel centres relative to (x, y)
    a, b = co / sx, -si / sx
    d, e = si / sy, co / sy
    c = a * ox + b * oy + src.width / 2 - 0.5
    f = d * ox + e * oy + src.height / 2 - 0.5
    out = src.transform((bw, bh), Image.AFFINE, (a, b, c + 0.5 * a + 0.5 * b, d, e, f + 0.5 * d + 0.5 * e), Image.BICUBIC)
    return out.convert("RGBA"), bx, by

def put(canvas, name, x, y, w, rot=0.0, alpha=1.0, sy=1.0, shadow=0.35, blur=0):
    """Place a sprite centred on screen point (x, y), w px wide, at sub-pixel precision."""
    if w < 2 or alpha <= 0.01: return
    full = sprite(name).width
    k = 0
    while (full >> (k + 1)) >= w * 1.05 and k < 5: k += 1
    src = _mip(name, k)
    sc = w / src.width
    im, ox, oy = _affine_place(src, x, y, sc, sc * sy, rot)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 1:
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    if shadow:
        sh = Image.new("RGBA", im.size, (40, 50, 70, 0))
        sh.putalpha(im.getchannel("A").point(lambda v: int(v * shadow)))
        sh = sh.filter(ImageFilter.GaussianBlur(max(2, w / 28)))
        _paste_f(canvas, sh, ox + w / 60 + 2, oy + w / 30 + 3)
    canvas.alpha_composite(im, (ox, oy))

def _paste_f(canvas, im, x, y):
    """Composite at a float offset (soft things like shadows): shift by the fraction first."""
    ix, iy = math.floor(x), math.floor(y); fx, fy = x - ix, y - iy
    if fx or fy:
        im = im.convert("RGBa").transform(im.size, Image.AFFINE, (1, 0, -fx, 0, 1, -fy), Image.BILINEAR).convert("RGBA")
    canvas.alpha_composite(im, (ix, iy))

# ---- world layers: draw once at a fixed scale in world space, then scale smoothly to the screen ----
LAYER_S = 2.0

def world_layer(c, cam, box, fn, s=LAYER_S):
    """Run fn(layer, layer_cam) on an offscreen canvas that covers world box (x0, y0, x1, y1)
    at a fixed scale s, then map it onto the screen with one smooth affine transform.
    Text, lines and shapes inside never change size by whole pixels, so nothing shakes."""
    global W, H
    x0, y0, x1, y1 = box
    LW, LH = int(math.ceil((x1 - x0) * s)), int(math.ceil((y1 - y0) * s))
    sw, sh_ = W, H
    W, H = LW, LH
    try:
        layer = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        lc = (x0 + LW / 2 / s, y0 + LH / 2 / s, s)
        fn(layer, lc)
    finally:
        W, H = sw, sh_
    cx, cy, z = cam
    # screen (u, v) -> layer: l = ((u - W/2) / z + cx - x0) * s
    a = s / z; cc = (-W / 2 / z + cx - x0) * s
    e = s / z; ff = (-H / 2 / z + cy - y0) * s
    out = layer.convert("RGBa").transform((W, H), Image.AFFINE, (a, 0, cc + 0.5 * a - 0.5, 0, e, ff + 0.5 * e - 0.5), Image.BICUBIC)
    c.alpha_composite(out.convert("RGBA"))

@functools.lru_cache(maxsize=1)
def stage_img():
    rng = np.random.default_rng(0)
    a = np.zeros((H, W, 3), np.float32) + STAGE
    floor = int(H * 0.8)
    a[floor:] = a[floor:] * 0.985 + 255 * 0.015
    a += rng.normal(0, 2.2, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

@functools.lru_cache(maxsize=1)
def _far_layer():
    layer = Image.new("RGBA", (W, H + 1200), (224, 228, 232, 0))
    d = ImageDraw.Draw(layer)
    for x, w, h in [(40, 180, 420), (260, 120, 300), (1500, 200, 520), (1740, 160, 360), (1120, 90, 240)]:
        d.rectangle((x, 860 + 600 - h, x + w, 860 + 600), fill=(224, 228, 232, 200))
    return layer.filter(ImageFilter.GaussianBlur(10))

def far_blocks(c, cam_y, alpha=1.0):
    """Soft far-away blocks of a room or city, blurred, for depth (parallax 0.3), placed at sub-pixel offsets."""
    _paste_f(c, _far_layer(), 0, -600 - cam_y * 0.3)

# ---------------- camera ----------------
def camera(t):
    """World point at screen centre, and zoom."""
    cx, cy, z = 960.0, 540.0, 1.0
    # 1-2: slow push in on the collage
    z = lerp(1.0, 1.08, ease((t - T["s1"]) / (T["w_notes"] - T["s1"])))
    z = lerp(z, 1.22, ease_io((t - T["w_notes"] + .2) / 1.2))
    cx = lerp(960, 900, ease_io((t - T["w_notes"]) / 1.6))
    # 3: back out as it condenses
    k3 = ease_io((t - T["s3"]) / 0.9)
    z = lerp(z, 1.0, k3); cx = lerp(cx, 960, k3)
    # 3->4: tilt down along the arcs into the plan
    k4 = ease_io((t - (T["s4"] - 0.95)) / 1.25)
    cy = lerp(cy, 1440, k4); z = lerp(z, 1.14, k4)
    # 4b: glide right and pull out as the plan opens into a week
    kb = ease_io((t - T["s4b"]) / 1.1)
    cx = lerp(cx, 1590, kb); z = lerp(z, 0.84, kb); cy = lerp(cy, 1450, kb)
    # 5: settle on the logo
    k5 = ease_io((t - T["s5"]) / 1.3)
    z = lerp(z, 0.98, k5); cy = lerp(cy, 1480, k5); cx = lerp(cx, 1580, k5)
    # never still: tiny drift
    cx += 6 * math.sin(t * 0.7); cy += 4 * math.sin(t * 0.5)
    return cx, cy, z

def to_screen(cam, x, y):
    cx, cy, z = cam
    return (x - cx) * z + W / 2, (y - cy) * z + H / 2

# ---------------- scene 1-3: the chaos bubble ----------------
BUBBLE_C = (900, 520)
STICKERS = [  # name, world x, y, width, rot, appear time offset
    ("sticker-b-04", 640, 330, 230, -12, 0.15),   # folder
    ("sticker-a-04", 1120, 300, 200, 10, 0.35),   # alarm clock
    ("sticker-b-03", 760, 560, 170, -6, 0.5),     # bell
    ("sticker-a-07", 1060, 600, 220, 18, 0.62),   # starburst
    ("sticker-a-02", 520, 560, 170, 0, 0.75),     # crumpled ball
    ("sticker-b-08", 1250, 480, 170, -8, 0.9),    # tangled string
    ("sticker-a-08", 960, 410, 170, 6, 1.0),      # mug
    ("sticker-b-05", 1300, 680, 120, 14, 1.1),    # hourglass
    ("sticker-a-05", 610, 730, 200, -20, 1.2),    # paper plane
    ("sticker-b-07", 900, 760, 190, 12, 1.32),    # megaphone
    ("sticker-b-02", 1180, 820, 130, -14, 1.45),  # bulb
    ("sticker-b-06", 420, 410, 150, 9, 1.55),     # pinned photo
]
HEROES = [  # sprung forward one per word
    ("sticker-a-01", 600, 470, 250, -8, "w_notes"),   # sticky note
    ("sticker-a-03", 1000, 360, 270, 6, "w_chats"),   # chat bubble
    ("sticker-b-01", 1180, 640, 270, -5, "w_drafts"), # draft pages
]

def bubble_mask(cam, scale, cxw, cyw):
    """Navy speech bubble (round body, tail bottom-left)."""
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    rx, ry = 560 * scale, 380 * scale
    x0, y0 = to_screen(cam, cxw - rx, cyw - ry); x1, y1 = to_screen(cam, cxw + rx, cyw + ry)
    d.rounded_rectangle((x0, y0, x1, y1), radius=int((y1 - y0) * 0.45), fill=255)
    tail = [(cxw - 300 * scale, cyw + 300 * scale), (cxw - 470 * scale, cyw + 520 * scale), (cxw - 120 * scale, cyw + 340 * scale)]
    d.polygon([to_screen(cam, *p) for p in tail], fill=255)
    return m

def draw_chaos(c, t, cam):
    s1, s3 = T["s1"], T["s3"]
    grow = spring((t - s1 - 0.0) / 0.45)
    fold = ease_io((t - s3) / 0.75)           # everything folds into one point
    if fold >= 1: return
    sc = grow * (1 - fold)
    bx, by = lerp(BUBBLE_C[0], SUN[0], ease_io(fold)), lerp(BUBBLE_C[1], SUN[1], ease_io(fold))
    if sc > 0.01:
        m = bubble_mask(cam, sc, bx, by)
        navy = Image.new("RGBA", (W, H), NAVY + (255,)); navy.putalpha(m)
        c.alpha_composite(navy)
        # grain speckle on navy
    # a counter label stuck on the bubble (set in code)
    for name, x, y, w, rot, off in STICKERS:
        k = (t - s1 - off) / 0.28
        if k <= 0: continue
        sp = spring(k)
        x = lerp(x, SUN[0], ease_io(fold)); y = lerp(y, SUN[1], ease_io(fold))
        rot2 = rot + (1 - clamp(k)) * 25 + fold * 200
        sx, sy = to_screen(cam, x, y)
        put(c, name, sx, sy, w * cam[2] * (1.25 - 0.25 * sp) * sp * (1 - fold), rot2, alpha=clamp(k * 3))
    label_t = (t - s1 - 1.7) / 0.3
    if label_t > 0 and fold < 0.4:
        sp = spring(label_t) * (1 - fold / 0.4)
        x, y = to_screen(cam, 760, 215)
        _label(c, x, y, sp * cam[2], -6)
    for name, x, y, w, rot, key in HEROES:
        k = (t - (T[key] - 0.1)) / 0.3
        appear = (t - s1 - 0.4 - 0.3 * HEROES.index((name, x, y, w, rot, key))) / 0.3
        if appear <= 0: continue
        pop = spring(k) if k > 0 else 0
        x2 = lerp(x, SUN[0], ease_io(fold)); y2 = lerp(y, SUN[1], ease_io(fold))
        size = w * (0.8 + 0.45 * pop) * spring(appear) * (1 - fold)
        sx, sy = to_screen(cam, x2, y2)
        put(c, name, sx, sy, size * cam[2], rot * (1 - pop * 0.6) + fold * 200, shadow=0.35 + 0.25 * pop)

def _label(c, x, y, s, rot):
    if s <= 0.02: return
    w, h = int(330 * s), int(70 * s)
    if w < 4: return
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=int(10 * s), fill=(255, 255, 255, 255))
    f = font(max(6, int(34 * s)), "SemiBold")
    d.text((int(22 * s), int(14 * s)), "27", font=f, fill=COL["coral"] + (255,))
    d.text((int(78 * s), int(14 * s)), "drafts waiting", font=f, fill=(30, 31, 33, 255))
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    c.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))

# ---------------- sun ----------------
SUN = (1450, 300, 190)

def draw_sun(c, t, cam):
    """Calm white sun in the sky; the collage folds into it in scene 3 and it swells a little."""
    x, y, r = SUN
    r *= clamp((t - T["s1"]) / 0.5) * (1 + 0.12 * math.sin(clamp((t - T["s3"] - 0.4) / 0.6) * math.pi))
    sx, sy = to_screen(cam, x, y); rr = r * cam[2]
    if rr > 1:
        ImageDraw.Draw(c).ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=WHITE + (255,))

# ---------------- scene 3-4: hand, arcs, marbles, the plan ----------------
MARBLE_ORDER = ["yellow", "coral", "teal", "violet", "blue"]
MARBLE_SPR = {"yellow": "marble-01", "coral": "marble-02", "teal": "marble-03", "violet": "marble-04", "blue": "marble-05"}
CARD = (470, 1150, 1450, 1720)      # world box of the plan card
ROW_Y0, ROW_H = 1268, 90
ROWS = ["Blog post into a video", "Launch thread", "Customer story", "Weekly tips", "Webinar recap"]
SLOT_X = 546                          # avatar column, left end of each row
P0 = (1060, 600)                     # first marble in the waiting row, by the fingertip
LEDGE_Y = 600

def bez(p0, p1, p2, p3, k):
    k = clamp(k); u = 1 - k
    return (u**3 * p0[0] + 3*u*u*k * p1[0] + 3*u*k*k * p2[0] + k**3 * p3[0],
            u**3 * p0[1] + 3*u*u*k * p1[1] + 3*u*k*k * p2[1] + k**3 * p3[1])

def start_pt(i):
    return (LAUNCH[0] + 70 + i * 78, LEDGE_Y)

LAUNCH = (P0[0] - 4 * 78 - 70, LEDGE_Y)   # left end of the ledge, where every arc begins

def marble_path(i):
    end = (SLOT_X, ROW_Y0 + i * ROW_H + 32)
    return (LAUNCH, (LAUNCH[0] - 200, 330 + i * 25), (380 - i * 45, end[1] - 380), end)

def marble_pos(i, k):
    """Roll left along the ledge to the launch point, then ride the arc. k 0..1."""
    s = start_pt(i); led = s[0] - LAUNCH[0]; arc = 1250.0
    d = k * (led + arc)
    if d < led:
        return s[0] - d, LEDGE_Y
    return bez(*marble_path(i), (d - led) / arc)

def arc_progress(i, k):
    s = start_pt(i); led = s[0] - LAUNCH[0]; arc = 1250.0
    return clamp((k * (led + arc) - led) / arc)

def marble_appear(i):
    return T["s3"] + 0.55 + i * 0.09

def marble_times(i):
    start = T["flick"] + 0.05 + i * 0.12
    dur = 1.25 + i * 0.03
    return start, start + dur

def draw_paths(c, t, cam, fade):
    if fade <= 0: return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    kl = ease_out((t - T["s3"] - 0.35) / 0.4)
    if kl > 0:
        a = to_screen(cam, P0[0] + 60, LEDGE_Y); b = to_screen(cam, lerp(P0[0] + 60, LAUNCH[0], kl), LEDGE_Y)
        wdt = int(26 * cam[2])
        ds.line([(a[0] + 4, a[1] + 7), (b[0] + 4, b[1] + 7)], fill=(150, 156, 165, int(70 * fade)), width=wdt)
        d.line([a, b], fill=(255, 255, 255, int(255 * fade)), width=wdt)
    for i in range(5):
        st, en = marble_times(i)
        k = arc_progress(i, clamp((t - st + 0.12) / (en - st)))     # draws on just ahead of the marble
        if k <= 0: continue
        pts = [to_screen(cam, *bez(*marble_path(i), j / 80 * k)) for j in range(81)]
        wdt = int(26 * cam[2])
        ds.line([(x + 4, y + 7) for x, y in pts], fill=(150, 156, 165, int(70 * fade)), width=wdt, joint="curve")
        d.line(pts, fill=(255, 255, 255, int(255 * fade)), width=wdt, joint="curve")
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); c.alpha_composite(layer)

# ---------------- scene 4b: the plan opens into a week timeline ----------------
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
DAY_X0, DAY_W = 1010, 330
BARS = [(1010, 1600), (1340, 1950), (1500, 2240), (1840, 2300), (1940, 2290)]
TODAY_X = 1840

def card_x1(t):
    return lerp(CARD[2], 2690, ease_io((t - T["s4b"]) / 0.9))

def bar_progress(i, t):
    """0..1: the marble rolls from its avatar slot along the row, then stretches into its bar."""
    return ease_io((t - T["s4b"] - 0.35 - i * 0.09) / 1.0)

def bar_end_x(i, t):
    k = bar_progress(i, t); b0, b1 = BARS[i]
    return lerp(SLOT_X, b1, k)

def tapped(t):
    return clamp((t - T["tap"] - 0.05) / 0.15)

def draw_card(c, t, cam, fade):
    k = spring((t - (T["s4"] - 0.6)) / 0.45)
    if k <= 0 or fade <= 0: return
    x0, y0, _, y1 = CARD; x1 = card_x1(t)
    kb = ease((t - T["s4b"]) / 0.35)          # list details fade out
    kd = ease((t - T["s4b"] - 0.45) / 0.5)    # day columns fade in
    lift = (1 - k) * 80
    # the card opens downwards as its rows slide in
    y1 = lerp(y0 + 100, y1, ease_io((t - (T["s4"] - 0.5)) / 0.75))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    p0 = to_screen(cam, x0, y0 + lift); p1 = to_screen(cam, x1, y1 + lift); z = cam[2]
    d.rounded_rectangle((*p0, *p1), radius=int(12 * z), fill=(255, 255, 255, 255))
    hx, hy = p0[0] + 34 * z, p0[1] + 30 * z
    d.rounded_rectangle((hx, hy, hx + 30 * z, hy + 30 * z), radius=int(7 * z), fill=COL["violet"] + (255,))
    title = "Content plan"[:int(clamp((t - (T["s4"] - 0.55)) * 18, 0, 12))]   # types in, ~18 letters a second
    d.text((hx + 46 * z, hy - 1 * z), title, font=font(int(26 * z), "SemiBold"), fill=(30, 31, 33, 255))
    if kb < 1:
        for j, wd in enumerate([110, 90, 80]):
            bx = p0[0] + (640 + j * 120) * z
            d.rounded_rectangle((bx, hy + 10 * z, bx + wd * z * 0.8, hy + 19 * z), radius=int(5 * z), fill=(214, 217, 222, int(255 * (1 - kb))))
    if kd > 0:
        for j, day in enumerate(DAYS):
            dx = DAY_X0 + j * DAY_W
            a = to_screen(cam, dx, y0 + lift + 30); bb = to_screen(cam, dx, y1 + lift - 20)
            d.line((a[0], a[1] + 60 * z, bb[0], bb[1]), fill=(236, 238, 242, int(255 * kd)), width=max(1, int(2 * z)))
            d.text((a[0] + 14 * z, a[1] + 2 * z), day, font=font(int(20 * z), "Medium"), fill=(120, 125, 132, int(255 * kd)))
    d.line((p0[0], p0[1] + 88 * z, p1[0], p0[1] + 88 * z), fill=(232, 234, 238, 255), width=max(1, int(2 * z)))
    main_d = d
    for i, label in enumerate(ROWS):
        ki = (t - (T["s4"] - 0.45 + i * 0.1)) / 0.4       # each row slides in from the right, one after another
        if ki <= 0: continue
        dx = (1 - spring(ki)) * 260
        if ki < 1:
            rl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rl)
        else:
            rl = None; d = main_d
        ry = ROW_Y0 + i * ROW_H + lift
        a, b = to_screen(cam, x0 + 28 + dx, ry), to_screen(cam, x1 - 28 + dx, ry + 64)
        _, land = marble_times(i)
        done = clamp((t - land - 0.12) / 0.2) if i < 4 else tapped(t)
        d.rounded_rectangle((*a, *b), radius=int(10 * z), fill=(247, 248, 250, 255))
        ar = 34 * z
        if kb < 1:
            d.ellipse((a[0] + 48 * z - ar * 0.9, a[1] + 32 * z - ar * 0.9, a[0] + 48 * z + ar * 0.9, a[1] + 32 * z + ar * 0.9), outline=(214, 217, 222, int(255 * (1 - kb))), width=max(1, int(2 * z)))
        cc = COL["teal"] if done > 0.5 else (190, 196, 204)
        ex, ey = a[0] + 100 * z, a[1] + 18 * z
        d.ellipse((ex, ey, ex + 28 * z, ey + 28 * z), outline=cc + (255,), width=max(1, int(3 * z)),
                  fill=(COL["teal"] + (255,)) if done > 0.5 else None)
        if done > 0.5:
            d.line([(ex + 7 * z, ey + 14 * z), (ex + 12 * z, ey + 20 * z), (ex + 21 * z, ey + 9 * z)], fill=(255, 255, 255, 255), width=max(1, int(3 * z)))
        d.text((a[0] + 146 * z, a[1] + 17 * z), label, font=font(int(26 * z)), fill=(58, 61, 66, 255))
        if kb < 1:
            al = int(255 * (1 - kb))
            d.rounded_rectangle((a[0] + 590 * z, a[1] + 28 * z, a[0] + 680 * z, a[1] + 37 * z), radius=int(5 * z), fill=(214, 217, 222, al))
            if done > 0 and i < 4:
                pc = COL[MARBLE_ORDER[i]]
                d.rounded_rectangle((a[0] + 840 * z, a[1] + 20 * z, a[0] + (840 + 64 * done) * z, a[1] + 44 * z), radius=int(12 * z), fill=pc + (int(al * done),))
        # the bar the marble stretches into
        bp = bar_progress(i, t)
        if bp > 0:
            b0 = BARS[i][0]; ex_ = bar_end_x(i, t)
            if ex_ > b0:
                q0 = to_screen(cam, b0, ry + 12); q1 = to_screen(cam, ex_, ry + 52)
                d.rounded_rectangle((*q0, *q1), radius=int(20 * z), fill=COL[MARBLE_ORDER[i]] + (255,))
        if rl is not None:
            al = clamp(ki * 2.5)
            m = Image.new("L", (W, H), 0)
            ImageDraw.Draw(m).rounded_rectangle((*p0, *p1), radius=int(12 * z), fill=int(255 * al))
            rl.putalpha(ImageChops.multiply(rl.getchannel("A"), m))
            layer.alpha_composite(rl)
    d = main_d
    # today flag
    kf = spring((t - T["today"]) / 0.4)
    if kf > 0:
        fx, _ = to_screen(cam, TODAY_X, 0)
        top = to_screen(cam, 0, y0 + lift)[1]; bot = to_screen(cam, 0, y1 + lift - 16)[1]
        fy = lerp(top - 140 * z, top + 4 * z, kf)
        d.line((fx, fy + 30 * z, fx, lerp(fy + 30 * z, bot, ease_out((t - T["today"] - 0.1) / 0.4))), fill=COL["blue"] + (255,), width=max(1, int(3 * z)))
        w2, h2 = 92 * z, 40 * z
        d.rounded_rectangle((fx - w2 / 2, fy, fx + w2 / 2, fy + h2), radius=int(8 * z), fill=COL["blue"] + (255,))
        d.polygon([(fx - 10 * z, fy + h2 - 1), (fx + 10 * z, fy + h2 - 1), (fx, fy + h2 + 12 * z)], fill=COL["blue"] + (255,))
        d.text((fx, fy + h2 / 2), "Today", font=font(int(20 * z), "SemiBold"), fill=(255, 255, 255, 255), anchor="mm")
    if fade < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * fade)))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((p0[0] + 6, p0[1] + 14, p1[0] + 6, p1[1] + 14), radius=int(14 * z), fill=(60, 70, 90, int(45 * fade)))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); c.alpha_composite(layer)

HAND_TIP = (-0.485, -0.235)   # fingertip, as a fraction of the hand sprite's width/height from its centre

def draw_hand(c, t, cam):
    # flick in scene 3
    f = T["flick"]
    k_in = ease_out((t - (f - 0.45)) / 0.4); k_out = ease_io((t - (f + 0.35)) / 0.4)
    if k_in > 0 and k_out < 1:
        flick = math.sin(clamp((t - f) / 0.18) * math.pi) * 10
        x = lerp(2250, 1585, k_in) + lerp(0, 800, k_out)
        sx, sy = to_screen(cam, x, 620)
        put(c, "hand-01", sx, sy, 900 * cam[2], rot=flick, shadow=0.22)
    # tap in scene 4b: fingertip touches the end of the last bar
    tp = T["tap"]
    k_in = ease_out((t - (tp - 0.45)) / 0.4); k_out = ease_io((t - (tp + 0.3)) / 0.45)
    if k_in > 0 and k_out < 1:
        hw = 760; im = sprite("hand-01"); hh = hw * im.height / im.width
        tipx, tipy = BARS[4][1] + 30, ROW_Y0 + 4 * ROW_H + 32
        press = math.sin(clamp((t - tp) / 0.16) * math.pi) * 14
        cx_ = tipx - HAND_TIP[0] * hw - press + lerp(700, 0, k_in) + lerp(0, 900, k_out)
        cy_ = tipy - HAND_TIP[1] * hh
        sx, sy = to_screen(cam, cx_, cy_)
        put(c, "hand-01", sx, sy, hw * cam[2], shadow=0.22)

LOGO_C = (1360, 1420)
def logo_pos(i, t):
    ang = -math.pi / 2 + i * 2 * math.pi / 5 + ease_io((t - T["s5"]) / 1.6) * 0.6 + 0.12 * max(0.0, t - T["s5"])
    r = 80
    return LOGO_C[0] + r * math.cos(ang), LOGO_C[1] + r * math.sin(ang)

def draw_marbles(c, t, cam):
    for i, col in enumerate(MARBLE_ORDER):
        st, en = marble_times(i)
        ap = (t - marble_appear(i)) / 0.3
        if ap <= 0: continue
        r = 34
        if t < st:
            x, y = start_pt(i); rot = 0; sq = 1.0; r = 34 * spring(ap)
        elif t < en:
            k = (t - st) / (en - st); k = k ** 1.35   # speeds up as it drops
            x, y = marble_pos(i, k); rot = -k * 720; sq = 1.0
        else:
            y = ROW_Y0 + i * ROW_H + 32
            land = (t - en) / 0.2
            sq = 1 - 0.12 * math.sin(clamp(land) * math.pi)
            x = bar_end_x(i, t)                       # 4b: rolls along its row, pulling its bar
            rot = -720 - (x - SLOT_X) / (2 * math.pi * 34) * 360
            if i == 4 and tapped(t) > 0:              # the tapped marble gives a little hop
                y -= math.sin(tapped(t) * math.pi) * 18
            g = (t - T["s5"] - i * 0.07) / 0.8         # 5: regroup into the logo
            if g > 0:
                gk = ease_io(g); lx, ly = logo_pos(i, t)
                x, y = lerp(x, lx, gk), lerp(y, ly, gk) - math.sin(gk * math.pi) * 140
                rot = rot - gk * 360
        sx, sy = to_screen(cam, x, y)
        put(c, MARBLE_SPR[col], sx, sy, 2 * r * cam[2], rot=rot % 360, sy=sq, shadow=0.3)

END_CX = LOGO_C[0] + 220

def draw_end(c, t, cam):
    k = (t - T["s5"] - 0.4) / 0.35
    if k <= 0: return
    sp = spring(k)
    x, y = to_screen(cam, LOGO_C[0] + 150, LOGO_C[1])
    f = font(int(92 * cam[2]), "SemiBold")
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.text((x - 40 * (1 - sp), y), "Tidelark", font=f, fill=(30, 31, 33, int(255 * clamp(k * 2))), anchor="lm")
    kp = spring((t - T["s5"] - 1.35) / 0.35)
    if kp > 0:
        pw, ph = 300 * kp * cam[2], 64 * kp * cam[2]
        px, py = to_screen(cam, END_CX, LOGO_C[1] + 185)
        d.rounded_rectangle((px - pw / 2, py - ph / 2, px + pw / 2, py + ph / 2), radius=int(ph / 2), fill=(30, 31, 33, 255))
        if kp > 0.6:
            cr = 15 * cam[2]; cx0 = px - pw / 2 + 36 * cam[2]
            d.ellipse((cx0 - cr, py - cr, cx0 + cr, py + cr), fill=COL["teal"] + (255,))
            d.line([(cx0 - 7 * cam[2], py), (cx0 - 2 * cam[2], py + 6 * cam[2]), (cx0 + 8 * cam[2], py - 6 * cam[2])], fill=(255, 255, 255, 255), width=3)
            d.text((cx0 + 30 * cam[2], py), "Start for free", font=font(int(26 * cam[2]), "Medium"), fill=(255, 255, 255, 255), anchor="lm")
    c.alpha_composite(layer)

# ---------------- frame ----------------
def frame(t):
    cam = camera(t)
    c = stage_img().copy()
    far_blocks(c, cam[1] - 540)
    world_layer(c, cam, (SUN[0] - 260, SUN[1] - 260, SUN[0] + 260, SUN[1] + 260), lambda L, lc: draw_sun(L, t, lc))
    if t < T["s3"] + 0.8:
        world_layer(c, cam, (150, 0, 1750, 1200), lambda L, lc: draw_chaos(L, t, lc), s=1.6)
    fade5 = 1 - ease((t - T["s5"] - 0.1) / 0.6)
    pf = min(fade5, 1 - ease((t - T["s4b"]) / 0.6))
    if pf > 0 and t > T["s3"]:
        world_layer(c, cam, (100, 300, 1350, 1800), lambda L, lc: draw_paths(L, t, lc, pf), s=1.5)
    if t > T["s4"] - 0.7 and fade5 > 0:
        world_layer(c, cam, (400, 920, 2760, 1880), lambda L, lc: draw_card(L, t, lc, fade5), s=1.5)
    draw_hand(c, t, cam)
    draw_marbles(c, t, cam)
    if t > T["s5"]:
        world_layer(c, cam, (1150, 1250, 2000, 1700), lambda L, lc: draw_end(L, t, lc))
    return c.convert("RGB")

if __name__ == "__main__":
    import sys
    for s in sys.argv[1:]:
        frame(float(s)).save(f"t{float(s):05.2f}.jpg", quality=88)
