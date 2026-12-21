import os, sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1920, 1080, 30

def font(size, weight="SemiBold", serif=False):
    """Inter for sans, a free serif for titles. Falls back to DejaVu."""
    names = ([f"Inter-{weight}.otf", f"Inter-{weight}.ttf", "Inter.ttf"] if not serif else
             ["Fraunces.ttf", "LiberationSerif-Regular.ttf", "DejaVuSerif.ttf"])
    dirs = ["", "/usr/share/fonts/opentype/inter/", "/usr/share/fonts/truetype/liberation/",
            "/usr/share/fonts/truetype/dejavu/", os.path.expanduser("~/Library/Fonts/"), "/Library/Fonts/"]
    for n in names:
        for d in dirs:
            try:
                return ImageFont.truetype(d + n, size)
            except OSError:
                pass
    return ImageFont.truetype("DejaVuSans.ttf", size)

def ease(t):  # smooth in-out, 0..1
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def spring(t):  # 0 -> 1.05 -> 1, for things that pop in
    t = max(0.0, min(1.0, t))
    return 1 - math.exp(-6 * t) * math.cos(9 * t) if t < 1 else 1.0

def hexrgb(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def place(base, layer, cx, cy, scale=1.0, alpha=1.0, angle=0.0):
    """Paste an RGBA layer centred on (cx, cy) with sub-pixel accuracy, so slow moves never jitter."""
    if alpha <= 0 or scale <= 0: return
    lw, lh = layer.size
    a = math.radians(angle); ca, sa = math.cos(a) / scale, math.sin(a) / scale
    # inverse affine: output pixel -> layer pixel
    m = (ca, sa, lw / 2 - ca * cx - sa * cy, -sa, ca, lh / 2 + sa * cx - ca * cy)
    t = layer.transform(base.size, Image.AFFINE, m, resample=Image.BICUBIC)
    if alpha < 1:
        t.putalpha(t.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(t)

def text_layer(txt, f, fill, pad=8, spacing=6, align="center"):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    b = d.multiline_textbbox((0, 0), txt, font=f, spacing=spacing, align=align)
    im = Image.new("RGBA", (b[2] - b[0] + pad * 2, b[3] - b[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).multiline_text((pad - b[0], pad - b[1]), txt, font=f, fill=fill, spacing=spacing, align=align)
    return im

def shadow(layer, blur=24, opacity=60, offset=(0, 14)):
    a = layer.getchannel("A").point(lambda v: v * opacity // 255)
    s = Image.new("RGBA", (layer.width + blur * 4, layer.height + blur * 4), (0, 0, 0, 0))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 255)); sh.putalpha(a)
    s.paste(sh, (blur * 2 + offset[0], blur * 2 + offset[1]), sh)
    s = s.filter(ImageFilter.GaussianBlur(blur))
    s.alpha_composite(layer, (blur * 2, blur * 2))
    return s

def save(img, out, i):
    os.makedirs(out, exist_ok=True)
    img.convert("RGB").save(os.path.join(out, f"{i:04d}.png"))

# ---- Wireframe Line ----
PAPER, INK_LIGHT, CHAR, INK_DARK, CYAN, BLUE, VIOLET, MINT = "#F6F6F6", "#A9C6D3", "#1F1F1F", "#4A5560", "#3EC6E8", "#4A7BF2", "#7B5CF0", "#4FD9A6"

def draw_on(d, pts, p, fill, width=3):
    """Draw a polyline only p (0..1) of its length: lines are always drawn on, never popped in."""
    segs = list(zip(pts[:-1], pts[1:])); L = [math.dist(a, b) for a, b in segs]; total = sum(L) * p
    for (a, b), l in zip(segs, L):
        if total <= 0: break
        f = min(1, total / l); d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=fill, width=width)
        total -= l

def rect_pts(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]

def gradient_tile(w, h, c1=CYAN, c2=VIOLET, r=10):
    g = Image.new("RGBA", (w, h)); px = g.load(); a, b = hexrgb(c1), hexrgb(c2)
    for y in range(h):
        for x in range(w):
            f = (x / w + y / h) / 2; px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3)) + (255,)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), r, fill=255); g.putalpha(m)
    return shadow(g, blur=16, opacity=50, offset=(0, 10))

def demo(out, dark=False):
    """3 s: a browser wireframe and three shapes draw on in thin line, then one card fills with the gradient and lifts."""
    bg, ink = (CHAR, INK_DARK) if dark else (PAPER, INK_LIGHT)
    tileL = gradient_tile(220, 160)
    for i in range(3 * FPS):
        t = i / FPS; img = Image.new("RGBA", (W, H), hexrgb(bg)); d = ImageDraw.Draw(img)
        p1 = ease(t / 1.2)
        draw_on(d, rect_pts(360, 200, 1200, 680), p1, hexrgb(ink), 3)
        draw_on(d, [(360, 260), (1560, 260)], ease((t - 0.3) / 0.8), hexrgb(ink), 2)
        draw_on(d, rect_pts(430, 290, 180, 28), ease((t - 0.5) / 0.6), hexrgb(MINT), 2)
        for k, cx in enumerate((680, 960, 1240)):
            q = ease((t - 0.8 - k * 0.15) / 0.7)
            if k == 0: draw_on(d, [(cx, 450), (cx + 90, 610), (cx - 90, 610), (cx, 450)], q, hexrgb(ink), 3)
            if k == 1: draw_on(d, rect_pts(cx - 80, 450, 160, 160), q, hexrgb(ink), 3)
            if k == 2 and q > 0: d.arc((cx - 82, 448, cx + 82, 612), -90, -90 + 360 * q, fill=hexrgb(ink), width=3)
            draw_on(d, [(cx - 70, 660), (cx + 70, 660)], q, hexrgb(ink), 2)
        g = ease((t - 2.0) / 0.5)
        if g > 0: place(img, tileL, 960, 530 - 14 * g, scale=0.9 + 0.1 * g, alpha=g)
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out", dark="--dark" in sys.argv)
