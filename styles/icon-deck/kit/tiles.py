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

# ---- Icon Deck ----
PLUM, PLUM_DEEP, BLUSH, YELLOW, WHITE = "#4E273C", "#3C192A", "#F2EDF1", "#F8BB25", "#FFFFFF"

def tile(size=200, face=YELLOW, glyph="$", glyph_fill=None, depth=18):
    """A chunky rounded tile with a visible extruded side and a soft shadow: the style's hero object."""
    g = glyph_fill or (PLUM if face == YELLOW else YELLOW)
    im = Image.new("RGBA", (size + depth + 4, size + depth + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = size // 5
    side = tuple(int(c * 0.72) for c in hexrgb(face)[:3]) + (255,)
    for k in range(depth, 0, -1):  # extrusion, back to front
        d.rounded_rectangle((k, k, size + k, size + k), r, fill=side)
    d.rounded_rectangle((0, 0, size, size), r, fill=hexrgb(face))
    d.rounded_rectangle((6, 6, size - 6, size * 0.45), r - 4, fill=(255, 255, 255, 28))  # top sheen
    gl = text_layer(glyph, font(int(size * 0.5), "Bold"), hexrgb(g))
    im.alpha_composite(gl, ((size - gl.width) // 2, (size - gl.height) // 2 + size // 12))
    return shadow(im, blur=18, opacity=90, offset=(10, 22))

def headline(txt, size=64, fill=WHITE):
    return text_layer(txt, font(size, "Bold"), hexrgb(fill), spacing=10)

def tablet(screen, bezel=PLUM, w=1400):
    """Product screen inside a rounded tablet with a thick plum top bar, on the blush stage."""
    h = int(w * 0.62); im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w + 40, h + 40), 44, fill=hexrgb(bezel))
    sc = screen.resize((w, h - 30)) if screen else Image.new("RGBA", (w, h - 30), (255, 255, 255, 255))
    m = Image.new("L", sc.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *sc.size), 18, fill=255)
    im.paste(sc, (20, 50), m)
    return shadow(im, blur=30, opacity=70, offset=(0, 26))

def demo(out):
    """3 s: tiles fan out from the centre along an arc, flip upright with a spring, headline rises in."""
    glyphs = [("$", YELLOW), ("%", PLUM_DEEP), ("+", YELLOW), ("#", PLUM_DEEP), ("@", YELLOW)]
    tiles = [tile(190, f, g) for g, f in glyphs]
    head = headline("Every dollar, one place")
    for i in range(3 * FPS):
        t = i / FPS
        img = Image.new("RGBA", (W, H), hexrgb(PLUM))
        for k, tl in enumerate(tiles):
            p = spring((t - 0.25 - k * 0.12) / 0.7)
            ang = math.radians(200 + k * 35)          # spread on a low arc
            x = W / 2 + math.cos(ang) * 520 * p; y = H * 0.70 - math.sin(ang) * -160 * p
            place(img, tl, x, y, scale=0.4 + 0.6 * p, alpha=min(1, p * 1.5), angle=(1 - p) * 40 - 8 + k * 4)
        hp = ease((t - 1.0) / 0.6)
        place(img, head, W / 2, H * 0.28 + (1 - hp) * 30, alpha=hp)
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
