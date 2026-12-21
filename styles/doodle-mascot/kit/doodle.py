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

# ---- Doodle Mascot ----
PAPER, INK, COBALT, WHITE, SELECT, RED, TAN = "#F8F8F6", "#111111", "#2383E2", "#FFFFFF", "#3B82F6", "#E5483B", "#B08968"

def mascot(d=220, prop=None):
    """A one-line ink face in a white circle: two short brows, a nose hook, a dot mouth. Clean, never wobbling.
    prop: 'hat' | 'helmet' | 'headset' | None. Each agent in a video gets one prop and keeps it."""
    im = Image.new("RGBA", (d + 40, d + 80), (0, 0, 0, 0)); g = ImageDraw.Draw(im); o = 60; s = d / 220
    g.ellipse((20, o, 20 + d, o + d), fill=hexrgb(WHITE), outline=hexrgb(INK), width=max(3, int(5 * s)))
    lw = max(3, int(5 * s)); cx = 20 + d / 2
    g.line((cx - 50 * s, o + 70 * s, cx - 15 * s, o + 62 * s), fill=hexrgb(INK), width=lw)
    g.line((cx + 15 * s, o + 62 * s, cx + 50 * s, o + 70 * s), fill=hexrgb(INK), width=lw)
    g.line((cx, o + 80 * s, cx - 12 * s, o + 140 * s, cx + 8 * s, o + 142 * s), fill=hexrgb(INK), width=lw, joint="curve")
    g.ellipse((cx - 6 * s, o + 168 * s, cx + 6 * s, o + 180 * s), fill=hexrgb(INK))
    if prop == "hat":
        g.ellipse((cx - 110 * s, o + 2 * s, cx + 110 * s, o + 40 * s), fill=hexrgb(TAN), outline=hexrgb(INK), width=lw)
        g.rounded_rectangle((cx - 60 * s, o - 50 * s, cx + 60 * s, o + 20 * s), int(24 * s), fill=hexrgb(TAN), outline=hexrgb(INK), width=lw)
    if prop == "headset":
        g.arc((10, o - 10, 30 + d, o + d - 20), 200, 340, fill=hexrgb(INK), width=lw)
        g.ellipse((20 + d - 30 * s, o + 90 * s, 20 + d + 20 * s, o + 140 * s), fill=hexrgb(COBALT), outline=hexrgb(INK), width=lw)
    return im

def prop_tile(txt, selected=False, w=150):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((2, 2, w - 3, w - 3), 18, fill=hexrgb(WHITE), outline=hexrgb(SELECT) if selected else (0, 0, 0, 25), width=4 if selected else 2)
    tl = text_layer(txt, font(64, "Bold"), hexrgb(INK)); im.alpha_composite(tl, ((w - tl.width) // 2, (w - tl.height) // 2)); return im

def demo(out):
    """3 s: a row of prop tiles slides left one step and the blue selection lands on the next tile,
    then a hard cut to a giant word typing in with a black caret."""
    items = ["A", "B", "C", "D", "E", "F"]; f = font(260, "SemiBold")
    for i in range(3 * FPS):
        t = i / FPS; img = Image.new("RGBA", (W, H), hexrgb(PAPER))
        if t < 1.5:
            place(img, mascot(200, "hat"), W / 2, 300)
            shift = ease((t - 0.5) / 0.5)
            for k, s in enumerate(items):
                x = W / 2 + (k - 2 - shift) * 190
                sel = (k == 2 and shift < 0.5) or (k == 3 and shift >= 0.5)
                place(img, prop_tile(s, sel), x, 680, scale=1.15 if sel else 0.85)
        else:
            word = "Create"[: int((t - 1.5) / 0.12) + 1]
            tl = text_layer(word, f, hexrgb(INK)); x = 200 + tl.width
            img.alpha_composite(tl, (200, H // 2 - tl.height // 2))
            if int(t * 2) % 2 == 0: ImageDraw.Draw(img).rectangle((x + 10, H // 2 - 130, x + 18, H // 2 + 130), fill=hexrgb(INK))
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
