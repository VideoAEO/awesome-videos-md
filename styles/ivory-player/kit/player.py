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

# ---- Ivory Player ----
IVORY, PAPER, MAUVE, SAGE, PEACH, CORAL, INK, MUTED = "#F4F3EE", "#FBFAF6", "#D4BFCC", "#B7CDBF", "#EDC9B2", "#D97757", "#1F1E1C", "#8B877F"

def player(content=None, w=1180, h=664, progress=0.3, filename="Launch-Announcement.mov"):
    """The style's frame: a file name in mono above, a rounded video card, a scrub bar with coloured segments."""
    im = Image.new("RGBA", (w, h + 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4, 0), filename, font=font(22, "Medium"), fill=hexrgb(MUTED))
    card = content.resize((w, h)) if content else Image.new("RGBA", (w, h), hexrgb(MAUVE))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), 16, fill=255)
    im.paste(card, (0, 36), m)
    by = h + 62; d.rounded_rectangle((0, by, w, by + 40), 10, fill=hexrgb(PAPER), outline=(0, 0, 0, 40))
    x0, x1 = 110, w - 260
    for k in range(6):  # segments: each chapter its own soft colour
        a = x0 + (x1 - x0) * k / 6; b = x0 + (x1 - x0) * (k + 1) / 6 - 6
        d.rounded_rectangle((a, by + 17, b, by + 23), 3, fill=hexrgb(CORAL if a < x0 + (x1 - x0) * progress else "#D9D4CB"))
    px = x0 + (x1 - x0) * progress; d.ellipse((px - 9, by + 11, px + 9, by + 29), fill=hexrgb(CORAL))
    return shadow(im, blur=20, opacity=35, offset=(0, 12))

def side_card(label, value, fill=SAGE, w=230, h=150):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=hexrgb(fill), outline=(0, 0, 0, 70), width=2)
    d.text((16, 12), label.upper(), font=font(16, "Medium"), fill=hexrgb(MUTED))
    d.text((16, 52), value, font=font(54, serif=True), fill=hexrgb(INK)); return im

def title_card(txt, w=1180, h=664):
    im = Image.new("RGBA", (w, h), hexrgb(MAUVE)); d = ImageDraw.Draw(im)
    d.line((90, 300, w - 120, 300), fill=hexrgb(INK), width=2)
    d.multiline_text((90, 380), txt, font=font(62, serif=True), fill=hexrgb(INK), spacing=8); return im

def demo(out):
    """3 s: the player sits on ivory, the playhead runs, three side cards spring in one by one from the left."""
    tc = title_card("Introducing\nthe weekly report")
    cards = [side_card("Name", "Riley", SAGE), side_card("Team", "Ops", PEACH), side_card("Reports", "17", MAUVE)]
    for i in range(3 * FPS):
        t = i / FPS; img = Image.new("RGBA", (W, H), hexrgb(IVORY))
        place(img, player(tc, progress=0.15 + 0.25 * t / 3), W / 2 + 140, H / 2)
        for k, c in enumerate(cards):
            p = spring((t - 0.4 - k * 0.35) / 0.45)
            if p > 0: place(img, c, 330, 330 + k * 180, scale=p)
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
