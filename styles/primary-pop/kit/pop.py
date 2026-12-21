import os, sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1920, 1080, 30

def font(size, weight="SemiBold", serif=False):
    """Outfit (free, Google Fonts) for sans, then Inter; a free serif for titles. Falls back to DejaVu."""
    names = ([f"Outfit-{weight}.ttf", "Outfit.ttf", f"Inter-{weight}.otf", f"Inter-{weight}.ttf", "Inter.ttf"] if not serif else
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

# ---- Primary Pop ----
PURPLE, NAVY, BLUE, YELLOW, WHITE, INK, LILAC = "#7E11DE", "#173476", "#336FE9", "#F2C127", "#FFFFFF", "#141B3A", "#C9B8F5"

def label(txt, fill=YELLOW, ink=INK, size=54, outline=4):
    """A flat sticker label: solid fill, thick dark outline, hard offset shadow. No gradients, no blur."""
    tl = text_layer(txt, font(size, "Bold"), hexrgb(ink))
    w, h = tl.width + 50, tl.height + 30
    im = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((8, 8, w + 8, h + 8), fill=hexrgb(INK))
    d.rectangle((0, 0, w, h), fill=hexrgb(fill), outline=hexrgb(INK), width=outline)
    im.alpha_composite(tl, (25, 15)); return im

def bubble(txt="?", fill=WHITE, d=120):
    im = Image.new("RGBA", (d + 12, d + 12), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.ellipse((8, 8, d + 8, d + 8), fill=hexrgb(INK)); g.ellipse((0, 0, d, d), fill=hexrgb(fill), outline=hexrgb(INK), width=4)
    tl = text_layer(txt, font(int(d * 0.55), "Bold"), hexrgb(INK)); im.alpha_composite(tl, ((d - tl.width) // 2, (d - tl.height) // 2))
    return im

def demo(out):
    """3 s: 'is broken' types in word by word on purple, the last letters drop and tip over,
    then a hard cut to navy where a yellow label and two bubbles spring in on the beat."""
    f = font(110, "Bold")
    for i in range(3 * FPS):
        t = i / FPS
        if t < 1.6:
            img = Image.new("RGBA", (W, H), hexrgb(PURPLE)); x = 240
            for k, ch in enumerate("is broken"):
                show = ease((t - 0.1 - k * 0.05) / 0.12)
                if show <= 0: continue
                cl = text_layer(ch, f, hexrgb(WHITE)); fall = max(0, t - 0.9 - (k - 5) * 0.08) if k >= 6 else 0
                place(img, cl, x + cl.width / 2, H / 2 + 900 * fall * fall, alpha=show, angle=-200 * fall * fall * (1 if k % 2 else -1))
                x += cl.width - 14
        else:
            u = t - 1.6; img = Image.new("RGBA", (W, H), hexrgb(NAVY))
            place(img, label("duplicate processes"), W / 2, H / 2, scale=spring(u / 0.4))
            for k, (bx, by, s) in enumerate(((560, 300, "?"), (1380, 760, "!"))):
                place(img, bubble(s), bx, by, scale=spring((u - 0.25 - k * 0.15) / 0.4))
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
