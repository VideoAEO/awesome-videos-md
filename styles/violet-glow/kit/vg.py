"""Violet Glow drawing kit: stage, glow, fringe, type, screen mockups. Storyboard frames."""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "fonts")
WHITE = (245, 240, 250)
VIOLET = (158, 5, 221)
MAGENTA = (220, 67, 241)
RED = (221, 22, 24)
GREEN = (23, 156, 43)


def font(size, weight="ExtraBold", italic=False, tight=True):
    if tight:
        f = ImageFont.truetype(os.path.join(FD, "InterTight-Italic-VF.ttf" if italic else "InterTight-VF.ttf"), size)
        f.set_variation_by_name((weight + " Italic") if italic and weight != "Regular" else ("Italic" if italic else weight))
        return f
    name = {"Medium": "Inter-Medium.otf", "SemiBold": "Inter-SemiBold.otf", "Bold": "Inter-Bold.otf",
            "Regular": "Inter-Regular.otf"}[weight]
    return ImageFont.truetype("/usr/share/fonts/opentype/inter/" + name, size)


def stage(sphere=None, glow_at=(0.5, 0.42), seed=1):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = glow_at[0] * W, glow_at[1] * H
    d = np.sqrt(((xx - cx) / (W * 0.75)) ** 2 + ((yy - cy) / (H * 0.5)) ** 2)
    t = np.clip(1 - d, 0, 1) ** 1.6
    a = np.array([5, 0, 11], np.float32); b = np.array([25, 0, 54], np.float32)
    img = a + (b - a) * t[..., None]
    if sphere:
        sx, sy, r = sphere
        ds = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
        m = np.clip((r - ds) / 3, 0, 1)
        # lit from top-left, shadow rim at right edge
        lit = np.clip(1 - (np.sqrt((xx - (sx - r * 0.35)) ** 2 + (yy - (sy - r * 0.45)) ** 2) / (r * 1.5)), 0, 1)
        col = np.array([20, 4, 44], np.float32) + (np.array([62, 22, 118], np.float32) - np.array([20, 4, 44], np.float32)) * (lit[..., None] ** 1.3)
        img = img * (1 - m[..., None]) + col * m[..., None]
        # soft shadow outside the right rim
        sh = np.clip(1 - np.abs(ds - r) / 60, 0, 1) * (xx > sx) * 0.5 * (1 - m)
        img *= (1 - sh[..., None])
    # vignette
    v = np.sqrt(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    img *= np.clip(1.08 - v ** 2.2 * 0.85, 0.12, 1)[..., None]
    rng = np.random.default_rng(seed)
    img += rng.normal(0, 2.2, (H, W, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def text_layer(txt, f, fill, tracking=-0.04, size=None):
    """Return RGBA image tightly holding the text, with manual tracking."""
    size = size or f.size
    widths = [f.getlength(c) for c in txt]
    tw = int(sum(widths) + tracking * size * (len(txt) - 1)) + 40
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 40, asc + desc + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 20
    for c, w in zip(txt, widths):
        d.text((x, 20), c, font=f, fill=fill)
        x += w + tracking * size
    return im


def put(base, layer, cx, cy, blur=0, alpha=1.0):
    if blur:
        pad = int(blur * 3)
        big = Image.new("RGBA", (layer.width + pad * 2, layer.height + pad * 2), (0, 0, 0, 0))
        big.paste(layer, (pad, pad)); layer = big.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 1:
        layer = layer.copy(); layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)))


def word(base, txt, cx, cy, size, weight="ExtraBold", italic=False, fill=WHITE, blur=0, alpha=1.0, tight=True, tracking=-0.04):
    f = font(size, weight, italic, tight)
    L = text_layer(txt, f, fill, tracking)
    put(base, L, cx, cy, blur, alpha)
    return L.width - 80, L.height


def bloom_fringe(img, strength=0.38, fringe=3, radius=30, tint=MAGENTA):
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    lum = rgb @ np.array([0.3, 0.59, 0.11], np.float32)
    bright = rgb * np.clip((lum - 85) / 90, 0, 1)[..., None]
    b = Image.fromarray(bright.astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    b2 = Image.fromarray(bright.astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius * 3))
    bl = (np.asarray(b).astype(np.float32) + np.asarray(b2).astype(np.float32) * 1.2)
    t = np.array(tint, np.float32) / 255
    bl = bl.mean(axis=2, keepdims=True) * (0.45 + 0.55 * t) * 1.2
    out = rgb + bl * strength
    # chromatic fringe
    r = np.roll(out[..., 0], -fringe, axis=1); bch = np.roll(out[..., 2], fringe, axis=1)
    out = np.stack([r, out[..., 1], bch], axis=2)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def pointer(base, x, y, s=1.0):
    pts = [(0, 0), (0, 58), (15, 45), (26, 70), (36, 66), (25, 42), (44, 42)]
    L = Image.new("RGBA", (80, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(px + 6, py + 6) for px, py in pts], fill=(250, 250, 250, 255), outline=(20, 10, 30, 255))
    d.line([(px + 6, py + 6) for px, py in pts] + [(6, 6)], fill=(20, 10, 30, 255), width=3)
    if s != 1: L = L.resize((int(80 * s), int(100 * s)), Image.LANCZOS)
    base.alpha_composite(L, (int(x), int(y)))


# ---------- chrome stand-in objects (drawn in code; the build swaps in image-tool renders) ----------
def chrome_shape(kind, size=520):
    S = size * 2
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    if kind == "play":
        c = S / 2
        pts = [(c - S * 0.22, c - S * 0.30), (c + S * 0.32, c), (c - S * 0.22, c + S * 0.30)]
        d.polygon(pts, fill=255)
        m = m.filter(ImageFilter.GaussianBlur(S * 0.035)).point(lambda v: 255 if v > 120 else 0)
        m = m.filter(ImageFilter.GaussianBlur(3))
    elif kind == "bubble":
        d.rounded_rectangle([S * 0.14, S * 0.2, S * 0.86, S * 0.7], radius=S * 0.16, fill=255)
        d.polygon([(S * 0.3, S * 0.66), (S * 0.26, S * 0.88), (S * 0.5, S * 0.68)], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(4))
    elif kind == "lens":
        d.ellipse([S * 0.16, S * 0.12, S * 0.72, S * 0.68], outline=255, width=int(S * 0.07))
        d.line([(S * 0.64, S * 0.62), (S * 0.86, S * 0.86)], fill=255, width=int(S * 0.09))
        m = m.filter(ImageFilter.GaussianBlur(4))
    a = np.asarray(m).astype(np.float32) / 255
    # fake chrome: height map from blurred mask -> normals -> banded reflection
    hgt = np.asarray(m.filter(ImageFilter.GaussianBlur(S * 0.03))).astype(np.float32) / 255
    gy, gx = np.gradient(hgt)
    ny = gy * 40; nx = gx * 40
    refl = 0.5 + 0.5 * np.sin((ny * 3.0 - nx * 1.2) * 3 + hgt * 5)
    top = np.clip(-ny * 1.8, 0, 1)
    base = 38 + refl * 70 + top * 150
    col = np.stack([base * 0.92 + top * 40, base * 0.80, base * 1.08 + refl * 30], axis=2)
    rim = np.clip((gx * 40), 0, 1)[..., None] * np.array([180, 40, 230], np.float32)
    col = np.clip(col + rim, 0, 255)
    out = np.dstack([col, a * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA").resize((size, size), Image.LANCZOS)


def obj(base, kind, cx, cy, size, blur=0, rot=0, alpha=1.0, gain=1.0):
    p = os.path.join(HERE, "objects", kind + ".png")
    if os.path.exists(p):
        o = Image.open(p).convert("RGBA"); k = size / max(o.size)
        o = o.resize((int(o.width * k), int(o.height * k)), Image.LANCZOS)
        if gain != 1.0:
            r, g, b, a = o.split(); rgb = Image.merge("RGB", (r, g, b)).point(lambda v: min(255, int(v * gain)))
            o = Image.merge("RGBA", (*rgb.split(), a))
    else:
        o = chrome_shape(kind, size)
    if rot: o = o.rotate(rot, resample=Image.BICUBIC, expand=True)
    put(base, o, cx, cy, blur, alpha)


def scanlines(img, strength=0.06):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a[::4] *= (1 - strength); a[1::4] *= (1 - strength / 2)
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")


def tilt(layer, lift=0.06, side="right"):
    """Fake 3D tilt: one side nearer (taller)."""
    w, h = layer.size
    dy = h * lift
    if side == "right":
        quad = (0, -dy * 0, 0, h, w, h + dy, w, -dy)   # src corners for dst TL, BL, BR, TR
        src = [(0, 0), (0, h), (w, h), (w, 0)]
        dst = [(0, dy), (0, h - dy), (w * 0.94, h), (w * 0.94, 0)]
    else:
        src = [(0, 0), (0, h), (w, h), (w, 0)]
        dst = [(w * 0.06, 0), (w * 0.06, h), (w, h - dy), (w, dy)]
    # solve perspective coeffs mapping dst -> src
    A = []
    B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    co = np.linalg.solve(np.array(A, float), np.array(B, float))
    return layer.transform((w, h), Image.PERSPECTIVE, tuple(co), Image.BICUBIC)
