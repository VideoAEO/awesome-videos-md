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

# ---- Candy Gradient ----
# Stage palettes: each scene sits on one saturated two-colour gradient.
STAGES = {"mint": ("#22F7EC", "#DDFCF8"), "lime": ("#EAFF83", "#FBFCF1"),
          "violet": ("#A1B2EB", "#9D55DE"), "ice": ("#FBFCFF", "#D3E2F9"), "night": ("#2B3F7E", "#1B6B6A")}
SERIF_INK, GREEN = "#2A2F36", "#15A37F"

def stage(name, shift=0.0, w=W, h=H):
    a, b = (hexrgb(c) for c in STAGES[name])
    col = Image.new("RGBA", (1, 256))
    for y in range(256):
        f = min(1, max(0, y / 255 + shift)); col.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3)) + (255,))
    return col.resize((w, h), Image.BICUBIC)

def frosted_card(bg, box, title, radius=28):
    """A frosted glass window: the stage blurred behind it, a white veil, a bright 1 px rim, a serif title."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    glass = bg.crop(box).filter(ImageFilter.GaussianBlur(30))
    glass.alpha_composite(Image.new("RGBA", (w, h), (255, 255, 255, 150)))
    d = ImageDraw.Draw(glass)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, outline=(255, 255, 255, 230), width=2)
    tl = text_layer(title, font(64, serif=True), hexrgb(SERIF_INK), align="left"); glass.alpha_composite(tl, (90, 70))
    for k in range(7):  # placeholder text lines
        d.rounded_rectangle((96, 200 + k * 34, 96 + (w - 360) * (0.95 if k % 3 else 0.7), 212 + k * 34), 6, fill=(120, 130, 140, 90))
    for k in range(5):  # the side rail of round tool icons
        d.ellipse((w - 90, 90 + k * 64, w - 56, 124 + k * 64), outline=hexrgb(GREEN), width=3)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), radius, fill=255); glass.putalpha(m)
    return shadow(glass, blur=30, opacity=50, offset=(0, 24))

def blob(d=140, c1="#7DF5E5", c2="#1BB38E"):
    """A soft glossy 3D-looking icon stand-in (use OpenArt for the real floating icons)."""
    im = Image.new("RGBA", (d, d), (0, 0, 0, 0)); a, b = hexrgb(c1), hexrgb(c2)
    for r in range(d // 2, 0, -1):
        f = r / (d / 2); ImageDraw.Draw(im).ellipse((d / 2 - r - (1 - f) * 12, d / 2 - r - (1 - f) * 12, d / 2 + r - (1 - f) * 12, d / 2 + r - (1 - f) * 12),
                                                     fill=tuple(int(b[i] + (a[i] - b[i]) * (1 - f)) for i in range(3)) + (255,))
    return im.filter(ImageFilter.GaussianBlur(1))

def demo(out):
    """3 s: the stage shifts from mint to lime, a frosted card floats up and pushes in, two blobs drift past."""
    for i in range(3 * FPS):
        t = i / FPS
        bg = Image.blend(stage("mint", 0.1 * math.sin(t)), stage("lime"), ease((t - 1.2) / 1.0))
        card = frosted_card(bg, (360, 180, 1560, 900), "Field notes")
        img = bg.copy(); p = ease(t / 3)
        place(img, card, W / 2, H / 2 + 40 * (1 - ease(t / 0.8)), scale=0.94 + 0.08 * p, alpha=ease(t / 0.5))
        place(img, blob(), 300 + 80 * t, 820 - 30 * t, scale=1.0)
        place(img, blob(90, "#FFF1A8", "#F2B705"), 1650 - 60 * t, 220 + 20 * t)
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
