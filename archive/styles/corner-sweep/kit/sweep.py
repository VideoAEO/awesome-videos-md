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

# ---- Corner Sweep ----
WHITE, INK, BLUE, BLUE_DEEP, SKY, HILITE, RED = "#FFFFFF", "#121417", "#2F6FEA", "#1A3FB8", "#8FC1FF", "#F4F06A", "#E5322D"

def sweep_bg(w=W, h=H):
    """White stage with a soft blue gradient sweeping up from the bottom-left corner: the style's signature backdrop."""
    small = Image.new("RGBA", (192, 108), hexrgb(WHITE)); px = small.load(); b, s = hexrgb(BLUE_DEEP), hexrgb(SKY)
    for y in range(108):
        for x in range(192):
            d = (x / 192) * 0.9 + (1 - y / 108) * 0.8          # distance from the bottom-left corner
            f = max(0, min(1, (d - 0.55) / 0.5))                # 0 = blue, 1 = white
            c = tuple(int(b[i] + (s[i] - b[i]) * min(1, f * 2)) for i in range(3)) if f < 0.5 else \
                tuple(int(s[i] + (255 - s[i]) * (f - 0.5) * 2) for i in range(3))
            px[x, y] = c + (255,)
    return small.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))

def bullet_card(lines, face=None, w=1340, h=560, shown=99):
    """White card on the sweep: the presenter in a rounded inset on the left, bullets on the right.
    Mark key words with *stars*: they turn blue."""
    im = Image.new("RGBA", (w, h), hexrgb(WHITE)); d = ImageDraw.Draw(im)
    fc = face.resize((300, 400)) if face else Image.new("RGBA", (300, 400), (40, 40, 44, 255))
    m = Image.new("L", (300, 400), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 300, 400), 28, fill=255); im.paste(fc, (60, 80), m)
    y = 120; fb, fi = font(46, "SemiBold"), font(34, "Medium")
    for k, ln in enumerate(lines[:shown]):
        if k == 0: d.text((420, 80), ln, font=fi, fill=hexrgb(INK)); y = 150; continue
        x = 420; d.text((x, y), "•", font=fb, fill=hexrgb(INK)); x += 34
        for n, part in enumerate(ln.split("*")):
            d.text((x, y), part, font=fb, fill=hexrgb(BLUE if n % 2 else INK)); x += d.textlength(part, font=fb)
        y += 70
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), 26, fill=255); im.putalpha(m)
    return shadow(im, blur=26, opacity=45, offset=(0, 16))

def section_card(num, title):
    """Big blue numeral plus a two-line title, for each chapter of the tutorial."""
    im = Image.new("RGBA", (1500, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((0, 0), f"{num:02d}.", font=font(260, "Bold"), fill=hexrgb(BLUE))
    d.multiline_text((440, 60), title, font=font(96, "SemiBold"), fill=hexrgb(INK), spacing=6); return im

def pill(txt="LATER IN THE VIDEO"):
    tl = text_layer(txt, font(30, "Bold"), hexrgb(WHITE)); im = Image.new("RGBA", (tl.width + 60, tl.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=hexrgb(BLUE), outline=hexrgb(SKY), width=3)
    im.alpha_composite(tl, (30, 12)); return im

def demo(out):
    """3 s: a numbered section card slides in on the sweep, then cuts to a bullet card whose lines land one by one."""
    bg = sweep_bg(); lines = ["Typical playbook:", "Send *10,000 emails* a month", "Throw in *some personalisation*", "Hope for *replies*"]
    for i in range(3 * FPS):
        t = i / FPS; img = bg.copy()
        if t < 1.2:
            place(img, section_card(2, "Small, targeted\nsends"), W / 2 + 120 * (1 - ease(t / 0.4)), H / 2, alpha=ease(t / 0.3))
        else:
            n = 1 + int((t - 1.2) / 0.35)
            place(img, bullet_card(lines, shown=n), W / 2, H / 2, scale=0.97 + 0.03 * ease((t - 1.2) / 0.3))
            place(img, pill(), W / 2, H - 90)
        save(img, out, i)

if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else "out")
