"""Grid Noir: draw one finished frame from a still and a few words.

python3 draw.py STILL.png OUT.jpg --page light|dark --script "He forces your brain" \
    --bold "to process two signals" --key "two signals" --keystyle highlight|glow \
    [--size 1080x1920] [--t 0.0]

Everything that is not the photo is drawn here: the page, the graph grid, the vignette,
the corner band, the words, the red/teal split on edges, and the grain. --t (0..1) moves
the slow push-in so the same call can render every frame of a shot.
"""
import argparse, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("GRID_NOIR_FONTS", os.path.join(HERE, "fonts"))
RED, GLOW, TEAL = (189, 0, 6), (224, 16, 26), (46, 196, 196)

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)

def page(w, h, kind):
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x - w / 2) / (w * .62)) ** 2 + ((y - h * .45) / (h * .62)) ** 2)
    if kind == "light":
        c, e = 225, 112                       # #E1E1E1 centre, about #707070 at the edges
    else:
        c, e = 34, 0                          # soft grey spotlight on black
    v = c - (c - e) * np.clip(d, 0, 1) ** 1.6
    return Image.fromarray(np.dstack([v] * 3).astype(np.uint8))

def grid(img, box, step, alpha):
    d = ImageDraw.Draw(img, "RGBA"); x0, y0, x1, y1 = box
    for x in range(x0, x1 + 1, step): d.line([(x, y0), (x, y1)], fill=(70, 70, 70, alpha), width=2)
    for y in range(y0, y1 + 1, step): d.line([(x0, y), (x1, y)], fill=(70, 70, 70, alpha), width=2)

def streaks(img):
    w, h = img.size; layer = Image.new("L", img.size, 0); d = ImageDraw.Draw(layer)
    d.line([(-50, h * .18), (w + 50, h * .42)], fill=200, width=3)
    d.line([(-50, h * .55), (w + 50, h * .30)], fill=160, width=3)
    layer = layer.filter(ImageFilter.GaussianBlur(2))
    return Image.composite(Image.new("RGB", img.size, (235, 235, 235)), img, layer)

def corner_band(img):
    w, h = img.size; d = ImageDraw.Draw(img); r = int(w * .9)
    box = (int(w * .35), int(h - r * .35), int(w * .35) + 2 * r, int(h - r * .35) + 2 * r)
    d.ellipse(box, outline=(10, 10, 10), width=int(w * .05))

def subject_mask(still):
    """The subject's alpha: from a transparent PNG if the still has one, else from rembg
    (pip install rembg) if it is installed, else None (the still is used whole)."""
    if still.mode in ("RGBA", "LA"):
        return still.getchannel("A")
    try:
        from rembg import remove
        return remove(still.convert("RGB")).getchannel("A")
    except Exception:
        return None

def cutout(still, w, h, kind, t):
    m = subject_mask(still)
    s = still.convert("L")
    scale = max(w / s.width, h / s.height) * (1.0 + 0.05 * t)   # slow push-in, about 5 percent a shot
    sw, sh = int(s.width * scale), int(s.height * scale)
    rgb = Image.merge("RGB", [s] * 3).resize((sw, sh), Image.LANCZOS)
    m = m.resize((sw, sh), Image.LANCZOS) if m is not None else None
    return rgb, m, ((w - sw) // 2, (h - sh) // 2)

def rgb_split(img, px):
    r, g, b = img.split()
    r = ImageChops.offset(r, px, 0); b = ImageChops.offset(b, -px, 0); g = ImageChops.offset(g, -px // 2, 0)
    return Image.merge("RGB", (r, Image.blend(g, img.split()[1], .5), b))

def words(img, kind, script, bold, key, keystyle, w):
    d = ImageDraw.Draw(img, "RGBA"); ink = (20, 20, 20) if kind == "light" else (235, 235, 235)
    fs, fb = font("GreatVibes-Regular.ttf", int(w * .085)), font("Poppins-Bold.ttf", int(w * .064))
    y = int(img.height * .14)
    if script:
        tw = d.textlength(script, font=fs); d.text(((w - tw) / 2, y), script, font=fs, fill=ink); y += int(w * .1)
    if bold:
        tw = d.textlength(bold, font=fb); x = (w - tw) / 2
        if key and key in bold:
            pre, post = bold.split(key, 1)
            xk = x + d.textlength(pre, font=fb); kw = d.textlength(key, font=fb)
            if keystyle == "highlight":
                d.rectangle([xk - 8, y + w * .012, xk + kw + 8, y + w * .082], fill=RED + (255,))
                d.text((x, y), pre, font=fb, fill=ink); d.text((xk, y), key, font=fb, fill=(15, 15, 15))
                d.text((xk + kw, y), post, font=fb, fill=ink)
            else:                             # glow: red words with a soft red bloom
                glow = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
                gd.text((xk, y), key, font=fb, fill=GLOW + (255,))
                img.paste(glow.filter(ImageFilter.GaussianBlur(14)), (0, 0), glow.filter(ImageFilter.GaussianBlur(14)))
                d = ImageDraw.Draw(img, "RGBA")
                d.text((x, y), pre, font=fb, fill=ink); d.text((xk, y), key, font=fb, fill=GLOW)
                d.text((xk + kw, y), post, font=fb, fill=ink)
        else:
            d.text((x, y), bold, font=fb, fill=ink)

def frame(still, kind, script, bold, key, keystyle, w=1080, h=1920, t=0.0, seed=0):
    rgb, m, pos = cutout(still, w, h, kind, t)
    gbox = (int(w * .14), int(h * .36), int(w * .86), int(h * .80))
    if m is not None:                          # a clean cut-out: our page, grid behind the subject
        img = page(w, h, kind)
        if kind == "light": grid(img, gbox, int(w * .06), 70)
        else: img = streaks(img)
        img.paste(rgb, pos, m)
    else:                                      # no cut-out: the still is the page, grid drawn faintly over it
        img = Image.new("RGB", (w, h)); img.paste(rgb, pos)
        img = Image.blend(img, ImageChops.multiply(img, page(w, h, "light")), .35)
        if kind == "light": grid(img, gbox, int(w * .06), 40)
    if kind == "light": corner_band(img)
    words(img, kind, script, bold, key, keystyle, w)
    img = rgb_split(img, max(3, w // 270))
    n = np.random.default_rng(seed).normal(0, 7, (h, w, 1))
    return Image.fromarray(np.clip(np.asarray(img).astype(float) + n, 0, 255).astype(np.uint8))

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("still"); p.add_argument("out")
    p.add_argument("--page", default="light"); p.add_argument("--script", default="")
    p.add_argument("--bold", default=""); p.add_argument("--key", default="")
    p.add_argument("--keystyle", default="highlight"); p.add_argument("--size", default="1080x1920")
    p.add_argument("--t", type=float, default=0.0); a = p.parse_args()
    w, h = map(int, a.size.split("x"))
    frame(Image.open(a.still), a.page, a.script, a.bold, a.key, a.keystyle, w, h, a.t).save(a.out, quality=90)
