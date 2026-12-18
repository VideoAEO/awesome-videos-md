"""Violet Glow 10.5 s preview: renders frames to OUT/frames/%04d.png. No voice; words timed to the music beat."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vg import *

OUT = sys.argv[1]
ARG = sys.argv[2] if len(sys.argv) > 2 else None
ONLY = None if (ARG is None or ARG.startswith("r")) else [float(x) for x in ARG.split(",")]
os.makedirs(OUT + "/frames", exist_ok=True)
FPS = 30
DUR = 11.5
GREY = (120, 110, 135)


def ease(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3


def lerp(a, b, x): return a + (b - a) * x


def mix(c1, c2, x): return tuple(int(lerp(a, b, x)) for a, b in zip(c1, c2))


# ---------- cached assets ----------
_obj = {}
def objimg(kind, size, rot, gain):
    k = (kind, int(size), int(rot), gain)
    if k not in _obj:
        o = Image.open(os.path.join(HERE, "objects", kind + ".png")).convert("RGBA")
        s = size / max(o.size); o = o.resize((max(1, int(o.width * s)), max(1, int(o.height * s))), Image.LANCZOS)
        if gain != 1.0:
            r, g, b, a = o.split(); rgb = Image.merge("RGB", (r, g, b)).point(lambda v: min(255, int(v * gain)))
            o = Image.merge("RGBA", (*rgb.split(), a))
        if rot: o = o.rotate(rot, resample=Image.BICUBIC, expand=True)
        _obj[k] = o
    return _obj[k]


def ob(im, kind, cx, cy, size, blur=0, rot=0, alpha=1.0, gain=0.92):
    if alpha <= 0.01 or size < 4: return
    put(im, objimg(kind, size, rot, gain), cx, cy, blur, alpha)


_stage = {}
def stage_at(key, sphere, glow_at, t, drift=(0, 0)):
    """Big stage rendered once; we crop a drifting window so the sphere slides."""
    if key not in _stage:
        global W, H
        _stage[key] = stage(sphere=sphere, glow_at=glow_at, seed=hash(key) % 100)
    st = _stage[key]
    if drift == (0, 0): return st.copy()
    dx, dy = drift[0] * t, drift[1] * t
    out = Image.new("RGBA", (W, H), (5, 0, 11, 255))
    out.alpha_composite(st, (int(dx), int(dy)))
    return out


# ---------- type builds ----------
def chars_layer(txt, f, fills, tracking=-0.04):
    widths = [f.getlength(c) for c in txt]
    tw = int(sum(widths) + tracking * f.size * (len(txt) - 1)) + 40
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 40, asc + desc + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 20
    for c, w, fl in zip(txt, widths, fills):
        if fl is not None: d.text((x, 20), c, font=f, fill=fl)
        x += w + tracking * f.size
    return im


def build_word(im, txt, cx, cy, size, t, t0, weight="ExtraBold", italic=False, color=WHITE, dur=0.14, tight=True):
    """Word arrives out of a blur, dim grey first, full colour ~0.1 s later."""
    if t < t0: return
    p = (t - t0) / dur
    blur = 12 * (1 - ease(p))
    col = mix(GREY, color, ease((t - t0 - 0.06) / 0.1))
    put(im, text_layer(txt, font(size, weight, italic, tight), col), cx, cy, blur, min(1, 0.3 + p))


def build_letters(im, txt, cx, cy, size, t, t0, order, step=0.07, weight="ExtraBold", italic=False, color=WHITE):
    f = font(size, weight, italic)
    fills = []
    for i, c in enumerate(txt):
        ti = t0 + order.index(i) * step
        if t < ti: fills.append(None)
        else: fills.append(mix(GREY, color, ease((t - ti) / 0.12)) + (255,))
    if all(x is None for x in fills): return
    lastt = t0 + (len(txt) - 1) * step
    blur = 8 * (1 - ease((t - t0) / (lastt - t0 + 0.15)))
    put(im, chars_layer(txt, f, fills), cx, cy, blur)


def word_box(txt, size, cx, cy, weight="ExtraBold", italic=False):
    f = font(size, weight, italic); L = text_layer(txt, f, WHITE)
    w = L.width - 80; asc = f.getmetrics()[0]
    top = cy - L.height / 2 + 20 + asc - size * 0.80; bot = cy - L.height / 2 + 20 + asc - size * 0.17
    return cx - w / 2, top, w, bot


def glow_word(im, txt, cx, cy, size, fill, halo, strength=0.8, italic=True, letters=None):
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if letters: letters(hl, halo)
    else: word(hl, txt, cx, cy, size, "ExtraBold", italic=italic, fill=halo)
    hl = hl.filter(ImageFilter.GaussianBlur(28)); hl.putalpha(hl.getchannel("A").point(lambda v: int(v * strength)))
    im.alpha_composite(hl)


def phrase(im, words, cx, cy, size, t, t0, step, weight="Bold", italic=False, align="center"):
    f = font(size, weight, italic); sp = f.getlength(" ") * 0.9
    ws = [f.getlength(w) for w in words]; total = sum(ws) + sp * (len(words) - 1)
    x = cx - total / 2 if align == "center" else cx
    for i, (w, wl) in enumerate(zip(words, ws)):
        build_word(im, w, x + wl / 2, cy, size, t, t0 + i * step, weight, italic)
        x += wl + sp


# ---------- scenes (local time u from scene start) ----------
def s1(t):
    im = stage_at("s1", (250, 1700, 760), (0.5, 0.42), t, drift=(-14, 22))
    cx, cy, size = 540, 790, 190
    x0, top, w, bot = word_box("ideas", size, cx, cy)
    sel = ease((t - 0.75) / 0.4)
    if t > 0.75:
        ImageDraw.Draw(im).rectangle([x0 - 14, top, x0 - 14 + (w + 28) * sel, bot], fill=VIOLET + (255,))
    phrase(im, ["your", "best"], x0, 665, 54, t, 0.15, 0.17, align="left")
    build_letters(im, "ideas", cx, cy, size, t, 0.45, [0, 2, 4, 1, 3], 0.06)
    phrase(im, ["are", "stuck", "in", "a", "blog"], 560, 915, 46, t, 1.15, 0.11, "Medium", True)
    if t > 0.55:
        px = x0 - 20 + (w + 30) * sel if t > 0.75 else x0 - 30
        pointer(im, px, bot - 34 + (1 - ease((t - 0.55) / 0.2)) * 30)
    return im


def s2(t):
    im = stage_at("s2", None, (0.55, 0.45), t)
    ob(im, "bubble", 980 - t * 20, 1520 - t * 30, 260, blur=26, rot=10, alpha=0.6)
    right = 1000; size = 170; ybig = 900
    f = font(size, "ExtraBold"); L = text_layer("scroll", f, WHITE); bw = L.width - 80
    cx = right - bw / 2
    x0, top, w, bot = word_box("scroll", size, cx, ybig)
    # mouse slides in from left, sharpens
    p = ease((t - 0.05) / 0.5)
    ob(im, "scroll", lerp(-200, cx - bw / 2 - 200, p), 890 - t * 6, 330, blur=lerp(18, 0, p), rot=-8 + t * 3)
    build_word(im, "buyers", cx - bw / 2 + font(56, "Bold").getlength("buyers") / 2 + 20, ybig - size * 0.62 - 52, 56, t, 0.35, "Bold")
    build_word(im, "don't", cx - bw / 2 + font(56, "Bold").getlength("don't") / 2 + 20, ybig - size * 0.62, 56, t, 0.55, "Bold")
    if t > 0.95:
        g = ease((t - 0.95) / 0.25)
        ImageDraw.Draw(im).rectangle([x0 - 12, top, x0 - 12 + (w + 24) * g, bot], fill=(200, 40, 230, 255))
    if t >= 0.75:
        col = GREY if t < 0.95 else mix(GREY, WHITE, ease((t - 0.95) / 0.1))
        put(im, text_layer("scroll", f, col), cx, ybig, 10 * (1 - ease((t - 0.75) / 0.14)))
    build_word(im, "anymore", right - font(52, "Bold").getlength("anymore") / 2, ybig + size * 0.48, 52, t, 1.35, "Bold")
    return im


def s3(t):
    im = stage_at("s3", (820, 1950, 820), (0.5, 0.42), t, drift=(-10, 18))
    ob(im, "bubble", 170 + t * 40, 420 - t * 30, 380, blur=abs(10 - t * 9) + 3, rot=12 - t * 4, alpha=0.95)
    ob(im, "magnifier", 930 - t * 50, 1230 - t * 40, 420, blur=22 - t * 4, rot=-14 + t * 5, alpha=0.85)
    ob(im, "play", 100 + t * 30, 1420 + t * 20, 220, blur=30, rot=20, alpha=0.6)
    build_word(im, "they", 540, 690, 64, t, 0.15, "Bold")
    order = [1, 0, 2]
    def letters(layer, color):
        build_letters(layer, "ask", 560, 830, 260, t, 0.4, order, 0.13, italic=True, color=color)
    if t > 0.4:
        glow_word(im, "ask", 560, 830, 260, None, MAGENTA, 0.8, letters=letters)
        letters(im, (190, 60, 245))
    return im


def s4(t):
    im = stage_at("s4", (-150, 1950, 720), (0.5, 0.40), t, drift=(12, 14))
    ob(im, "magnifier", 960 - t * 30, 330 + t * 20, 300, blur=26, rot=24, alpha=0.6)
    p = ease(t / 0.6)
    ob(im, "play", 540, lerp(760, 640, p) - t * 8, lerp(300, 430, p), blur=lerp(20, 0, p), rot=lerp(-12, 0, p) + t * 2, alpha=min(1, 0.2 + p))
    phrase(im, ["pulled", "from", "a"], 540, 935, 54, t, 0.75, 0.15)
    if t > 1.3:
        glow_word(im, "video", 540, 1060, 200, None, MAGENTA, 0.45 * ease((t - 1.3) / 0.3), italic=False)
    build_word(im, "video", 540, 1060, 200, t, 1.3)
    return im


def s5(t):
    im = stage_at("s5", (820, 1950, 760), (0.5, 0.48), t, drift=(-8, 16))
    ob(im, "play", 830 + t * 15, 520 - t * 20, 340, blur=8 + t * 8, rot=-10 + t * 4, alpha=0.9)
    ob(im, "scroll", 180 + t * 25, 1350 - t * 10, 300, blur=26, rot=14, alpha=0.6)
    build_word(im, "make", 540, 710, 112, t, 0.1)
    build_word(im, "it", 540, 830, 175, t, 0.3)
    if t > 0.6:
        p = ease((t - 0.6) / 0.35)
        word(im, "move", 540, 990, 260, "ExtraBold", fill=mix((40, 10, 70), (120, 40, 190), p), blur=lerp(16, 6, p))
    return im


SCENES = [(0.0, 2.0, s1, 0.05), (2.0, 3.9, s2, 0.06), (3.9, 5.4, s3, 0.05), (5.4, 7.2, s4, 0.06), (9.6, DUR, s5, 0.05)]
POST = (7.2, 9.6)
WIPE = (1.95, 2.45)


def scene_frame(t):
    for a, b, fn, push in SCENES:
        if a <= t < b or (fn is s5 and t >= a):
            u = t - a
            im = fn(u)
            z = 1 + push * ((u) / (b - a))
            if z > 1.001:
                big = im.resize((int(W * z), int(H * z)), Image.BILINEAR)
                ox, oy = (big.width - W) // 2, int((big.height - H) * 0.45)
                im = big.crop((ox, oy, ox + W, oy + H))
            return im


# ---------- zoom out to the post card ----------
_F = {}
def s4_final():
    if "f" not in _F:
        _F["f"] = bloom_fringe(scene_frame(7.199), strength=0.45, fringe=3)
    return _F["f"]


def feed_bg():
    if "bg" not in _F:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
        g = 232 - v * 110
        _F["bg"] = Image.fromarray(np.stack([g, g - 2, g + 1], 2).clip(0, 255).astype(np.uint8)).convert("RGBA")
    return _F["bg"].copy()


def rounded_mask(size, box, r):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle(box, r, fill=255); return m


DARK = (28, 26, 32)
def heart(d, x, y, s, col):
    d.ellipse([x, y, x + s * 0.55, y + s * 0.55], outline=col, width=4)
    d.ellipse([x + s * 0.45, y, x + s, y + s * 0.55], outline=col, width=4)
    d.line([(x + 2, y + s * 0.38), (x + s / 2, y + s * 0.92), (x + s - 2, y + s * 0.38)], fill=col, width=4)


def post_layer(card, t):
    """Card plus handle, icons, counts and typed caption on a transparent canvas."""
    cw = card.width
    L = Image.new("RGBA", (cw + 40, cw + 330), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    a = ease((t - 0.35) / 0.25)
    col = (DARK[0], DARK[1], DARK[2], int(255 * a))
    hf = font(34, "SemiBold", tight=False)
    d.ellipse([20, 20, 76, 76], fill=(60, 20, 110, int(255 * a)))
    d.text((92, 30), "videoaeo", font=hf, fill=col)
    for k in range(3): d.ellipse([cw - 20 + k * 14, 46, cw - 12 + k * 14, 54], fill=col)
    L.alpha_composite(card, (20, 100))
    y = 100 + cw + 26
    b = ease((t - 0.5) / 0.25); ic = (DARK[0], DARK[1], DARK[2], int(255 * b))
    heart(d, 24, y, 44, ic); likes = int(lerp(6, 248, ease((t - 0.7) / 1.2)))
    d.text((80, y + 2), str(likes), font=font(32, "Medium", tight=False), fill=ic)
    d.ellipse([170, y, 214, y + 44], outline=ic, width=4); d.polygon([(176, y + 34), (170, y + 50), (190, y + 40)], fill=ic)
    d.text((226, y + 2), "31", font=font(32, "Medium", tight=False), fill=ic)
    d.polygon([(300, y + 22), (346, y), (330, y + 46)], outline=ic, width=4)
    d.text((360, y + 2), "12", font=font(32, "Medium", tight=False), fill=ic)
    # caption types in word by word, wraps
    words = ["your", "blog", "post,", "now", "a", "video", "people", "actually", "find"]
    cf = font(34, "Medium", tight=False); x, yy = 24 + hf.getlength("videoaeo") + 14, y + 72
    if t > 0.75: d.text((24, yy), "videoaeo", font=hf, fill=(DARK[0], DARK[1], DARK[2], 255))
    for i, w in enumerate(words):
        if t < 0.85 + i * 0.11: break
        wl = cf.getlength(w + " ")
        if x + wl > cw: x, yy = 24, yy + 46
        d.text((x, yy), w, font=cf, fill=(70, 66, 76, 255)); x += wl
    return L


def post_scene(t):
    F = s4_final()
    sq = 1080; y0 = 300
    CW = 760
    zp = ease(t / 0.32)
    flash = 1 + 0.35 * max(0, 1 - t / 0.1)
    # card content: square crop of the last frame
    card_src = F.crop((0, y0, sq, y0 + sq))
    bg = feed_bg()
    # final placement of the post layer (tilting, drifting up)
    drift = t * 34
    lift = 0.055 * ease((t - 0.3) / 0.8)
    if zp < 1:
        sc = lerp(1, CW / sq, zp)
        big = F.resize((int(W * sc), int(H * sc)), Image.BILINEAR)
        # where the square region lands
        tx = lerp(0, (W - CW) / 2, zp); ty = lerp(y0, 560 - drift, zp)
        ox, oy = tx, ty - y0 * sc
        canvas = bg.copy()
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.alpha_composite(big, (int(ox), int(oy)) if ox >= 0 and oy >= 0 else (0, 0))
        if ox < 0 or oy < 0:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.paste(big, (int(ox), int(oy)))
        # visible window shrinks from the frame to the square
        box = (lerp(0, tx, zp), lerp(0, ty, zp), lerp(W, tx + CW, zp), lerp(H, ty + CW, zp))
        m = rounded_mask((W, H), box, int(lerp(0, 34, zp)))
        canvas.paste(layer, (0, 0), m)
        im = canvas
    else:
        card = card_src.resize((CW, CW), Image.LANCZOS)
        card.putalpha(rounded_mask((CW, CW), (0, 0, CW, CW), 34))
        pl = post_layer(card, t)
        pl = tilt(pl, lift, "right") if lift > 0.002 else pl
        sh = Image.new("RGBA", (pl.width + 160, pl.height + 160), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 70), (80, 110), pl.getchannel("A")); sh = sh.filter(ImageFilter.GaussianBlur(36))
        im = bg
        cx, cy = W / 2, 560 - drift - 100 + pl.height / 2
        put(im, sh, cx + 10, cy + 20); put(im, pl, cx, cy)
    if flash > 1: im = Image.eval(im.convert("RGB"), lambda v: min(255, int(v * flash))).convert("RGBA")
    im = scanlines(im, 0.07)
    return bloom_fringe(im, strength=0.0, fringe=3)


def light_bar(new, old, p):
    """Vertical bar of violet light sweeps left->right; new scene to the left."""
    x = lerp(-W * 0.15, W * 1.15, p)
    xs = np.arange(W, dtype=np.float32)
    m = (xs < x).astype(np.float32)
    mask = Image.fromarray((np.repeat(m[None, :], H, 0) * 255).astype(np.uint8))
    out = Image.composite(new, old, mask)
    a = np.asarray(out.convert("RGB")).astype(np.float32)
    bw = W / 8
    core = np.exp(-((xs - x) / 6) ** 2)
    haze = np.exp(-((xs - x) / (bw / 2)) ** 2)
    add = core[None, :, None] * np.array([255, 240, 255]) * 0.9 + haze[None, :, None] * np.array([158, 40, 230]) * 0.75
    a = a + add
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def frame(i):
    t = i / FPS
    if WIPE[0] <= t < WIPE[1]:
        p = (t - WIPE[0]) / (WIPE[1] - WIPE[0])
        im = light_bar(s2(t - 2.0) if t >= 2.0 else s2(0), scene_frame(min(t, 1.999)), ease(p) if p < 1 else 1)
        fr = 5
    elif POST[0] <= t < POST[1]:
        out = post_scene(t - POST[0])
        a = np.asarray(out.convert("RGB")).astype(np.float32) + np.random.default_rng(i).normal(0, 2.0, (H, W, 1))
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    else:
        im = scene_frame(t); fr = 3
    # hit flashes: brighter for 2 frames on cuts
    if any(abs(t - c) < 0.05 for c in (3.9, 5.4, 9.6)):
        im = Image.eval(im.convert("RGB"), lambda v: min(255, int(v * 1.25))).convert("RGBA")
    out = bloom_fringe(im, strength=0.45, fringe=fr)
    # per-frame grain
    a = np.asarray(out.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(i).normal(0, 2.5, (H, W, 1))
    if t > DUR - 0.2: a *= max(0, (DUR - t) / 0.2)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


n = int(DUR * FPS)
idx = [int(round(x * FPS)) for x in ONLY] if ONLY else (range(*map(int, ARG[1:].split(":"))) if ARG else range(n))
for i in idx:
    frame(i).save(f"{OUT}/frames/{i:04d}.png")
print("done", len(list(idx)))
