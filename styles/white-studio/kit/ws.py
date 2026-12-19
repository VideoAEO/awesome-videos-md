"""White Studio preview kit: draws every frame of the original preview over generated stills/footage.

Scenes (16:9, 1920x1080, 30 fps, about 15 s):
  1  wide empty studio; two lines type in BEHIND the person (signature: she stands in front of the words)
  2  over the shoulder: a made-up shop page builds on the laptop screen
  3  the same framing, studio now filled with her ceramics
  4  full-frame glaze macro drifting, closing line
  5  wordmark on the glaze
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FD = "/usr/share/fonts/opentype/inter/"
OBJ = os.environ.get("WS_OBJ", "/mnt/project-files/awesome-videos-md/white-studio-preview/objects")
WHITE = (255, 255, 255)
INK = (34, 30, 27)

LINES = ["Build a shop", "for my ceramics."]
CLOSING = "Your craft, open for business."
BRAND = "Plainwell"          # made-up builder brand
SHOP = "Wren Clay"           # made-up ceramicist

_fc = {}
def font(size, weight="SemiBold"):
    k = (int(size), weight)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + f"Inter-{weight}.otf", int(size))
    return _fc[k]

def clamp(x): return min(max(x, 0.0), 1.0)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3

def fit(img):
    """Scale a 2752x1536 still to cover 1920x1080 (centre crop)."""
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def push(img, t, dur, z0=1.0, z1=1.06, cx=0.5, cy=0.5, dx=0.0):
    """Slow camera push: one smooth affine per frame on a high-res source (no per-frame redraw)."""
    k = t / dur
    z = z0 + (z1 - z0) * k
    sw, sh = img.width / z, img.height / z
    x0 = (img.width - sw) * cx + dx * k * img.width
    y0 = (img.height - sh) * cy
    a = sw / W; e = sh / H
    return img.transform((W, H), Image.AFFINE, (a, 0, x0, 0, e, y0), resample=Image.BICUBIC)

# ---------- type ----------
def type_layer(t, lines=LINES, cps=16, size=130, y=60, x=640, caret=True, right=None, lead=1.14):
    """RGBA layer of the typed lines (white, soft 25% shadow) at time t since typing began."""
    total = sum(len(s) for s in lines); n = int(clamp(t * cps / max(total, 1)) * total) if t > 0 else 0
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fonts = [font(size, "SemiBold"), font(size, "Bold")]
    widest = max(d.textlength(s, font=fonts[i % 2]) for i, s in enumerate(lines))
    cx = cy = None
    x0 = x
    for i, s in enumerate(lines):
        # Layout (Andy 19 Dec: words must be readable from the first frame): line 1 sits above her head,
        # fully visible as it types; line 2 crosses her head and neck so only "my" passes behind her.
        x = right - d.textlength(s, font=fonts[i % 2]) if right is not None else ((W - widest) / 2 if x0 is None else x0)
        if i == 0: xfirst = x
        k = max(0, min(len(s), n)); n -= k
        yy = y + i * size * lead
        if k:
            d.text((x, yy), s[:k], font=fonts[i % 2], fill=WHITE + (255,))
            cx, cy = x + d.textlength(s[:k], font=fonts[i % 2]) + 8, yy
    if caret and cx is None:
        cx, cy = xfirst, y
    if caret and int(t * 3) % 2 == 0:
        d.rectangle([cx, cy + size * 0.14, cx + 5, cy + size * 1.0], fill=WHITE + (255,))
    a = lay.getchannel("A")
    sh = a.filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.25))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.putalpha(sh)
    out.alpha_composite(lay)
    return out

def behind(bg, layer, matte):
    """Words between the studio and the person: studio, then words, then the person on top."""
    img = bg.convert("RGBA"); img.alpha_composite(layer)
    person = bg.convert("RGBA"); person.putalpha(matte)
    img.alpha_composite(person)
    return img.convert("RGB")

def centre_line(img, text, size=92, alpha=1.0, rise=0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W / 2, H / 2 + rise), text, font=font(size, "Medium"), fill=WHITE + (int(255 * alpha),), anchor="mm")
    sh = lay.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.45))
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.putalpha(sh)
    img = img.convert("RGBA"); img.alpha_composite(s); img.alpha_composite(lay)
    return img.convert("RGB")

def wordmark(img, alpha=1.0, size=96):
    """Made-up logo: a ring mark and the word, white."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(size, "SemiBold"); tw = d.textlength(BRAND, font=f)
    r = size * 0.42; gap = size * 0.35; total = 2 * r + gap + tw
    x0 = (W - total) / 2; cy = H / 2
    A = int(255 * alpha)
    d.ellipse([x0, cy - r, x0 + 2 * r, cy + r], outline=WHITE + (A,), width=int(size * 0.13))
    d.ellipse([x0 + r * 0.62, cy - r * 0.38, x0 + r * 1.38, cy + r * 0.38], fill=WHITE + (A,))
    d.text((x0 + 2 * r + gap, cy), BRAND, font=f, fill=WHITE + (A,), anchor="lm")
    sh = lay.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.45))
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.putalpha(sh)
    img = img.convert("RGBA"); img.alpha_composite(s); img.alpha_composite(lay)
    return img.convert("RGB")

# ---------- the shop page on the laptop ----------
PW, PH = 1600, 1000
def shop_page(k, tiles):
    """The made-up shop page building: k from 0 (blank) to 1 (done). Drawn once per state at full size."""
    p = Image.new("RGB", (PW, PH), (250, 248, 244)); d = ImageDraw.Draw(p)
    def a(i, n=7):  # appear progress for element i of n
        return ease_out((k * (n + 1.5) - i) / 1.5)
    # nav
    if a(0) > 0:
        o = int(255 * a(0))
        nav = Image.new("RGBA", (PW, 110), (0, 0, 0, 0)); nd = ImageDraw.Draw(nav)
        nd.text((70, 55), SHOP, font=font(46, "Bold"), fill=INK + (o,), anchor="lm")
        for j, s in enumerate(["Shop", "Studio", "Visit"]):
            nd.text((PW - 420 + j * 130, 55), s, font=font(30, "Medium"), fill=INK + (o,), anchor="lm")
        p.paste(nav, (0, 0), nav)
    # headline
    if a(1) > 0:
        o = a(1); lay = Image.new("RGBA", (PW, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.text((70, 40), "Handmade stoneware,", font=font(64, "SemiBold"), fill=INK + (int(255 * o),))
        ld.text((70, 112), "glazed in small batches.", font=font(64, "SemiBold"), fill=(150, 72, 40, int(255 * o)))
        p.paste(lay, (0, 140 + int(30 * (1 - o))), lay)
    # tiles 3 x 2
    tw, th, gx = 470, 300, 25
    for i, tile in enumerate(tiles[:6]):
        v = a(2 + i * 0.8, 7)
        if v <= 0: continue
        col, row = i % 3, i // 3
        x = 70 + col * (tw + gx); y = 360 + row * (th + 45) + int(40 * (1 - v))
        t = tile.resize((tw, th - 50), Image.LANCZOS).convert("RGBA")
        t.putalpha(int(255 * v))
        p.paste(t, (x, y), t)
        lay = Image.new("RGBA", (tw, 44), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        names = ["Moss vase", "Rust jug", "Cream bowls", "Sage mugs", "Tall bottle", "Plate set"]
        prices = ["$68", "$54", "$42", "$36", "$72", "$88"]
        ld.text((0, 22), names[i], font=font(26, "Medium"), fill=INK + (int(255 * v),), anchor="lm")
        ld.text((tw, 22), prices[i], font=font(26, "Medium"), fill=(110, 104, 98, int(255 * v)), anchor="rm")
        p.paste(lay, (x, y + th - 46), lay)
    return p

def screen_quad():
    """Laptop screen corners in the 1920x1080 over-the-shoulder frame (found from the pure white area)."""
    src = Image.open(os.path.join(OBJ, "over-shoulder-raw.png")).convert("RGB")
    s = max(W / src.width, H / src.height); ox = (src.width * s - W) / 2; oy = (src.height * s - H) / 2
    pts = {"tl": (1191, 281), "tr": (2156, 444), "br": (2041, 1124), "bl": (1090, 923)}
    return [((x * s - ox), (y * s - oy)) for x, y in (pts["tl"], pts["tr"], pts["br"], pts["bl"])]

def _coeffs(dst, src):
    m = []
    for (x, y), (u, v) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); m.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    b = np.array(src).reshape(8)
    return np.linalg.solve(np.array(m, float), b)

def map_screen(base, page, quad, inset=3):
    """Warp the page onto the screen quad (supersampled 2x for clean edges) and lay it over the white screen."""
    S = 2
    q = [(x * S, y * S) for x, y in quad]
    c = _coeffs(q, [(0, 0), (PW, 0), (PW, PH), (0, PH)])
    big = page.transform((W * S, H * S), Image.PERSPECTIVE, tuple(c), resample=Image.BICUBIC)
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).polygon(q, fill=255)
    mask = mask.filter(ImageFilter.MinFilter(inset * 2 + 1))
    big = big.resize((W, H), Image.LANCZOS); mask = mask.resize((W, H), Image.LANCZOS)
    out = base.copy(); out.paste(big, (0, 0), mask)
    return out

def dim(img, k=0.82):
    """Texture shots sit a little darker so white words read."""
    return Image.eval(img, lambda v: int(v * k))
