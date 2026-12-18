"""Orb Showcase style: draws one frame in code (Pillow + NumPy).

Every element of the style is here: the deep tinted stage, the giant glowing orb
(a sphere of light cut by the frame edge, or a dome over a screen), light-mode
screens tilted in 3D in a glowing frame, round app-icon bubbles, words with one
accent word, and the URL pill that types in. The agent adapts these functions
per shot and calls them once per frame (30 fps), animating the numbers over time.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np

FONT = "/usr/share/fonts/opentype/inter/Inter-{}.otf"   # Inter, free (Google Fonts)

def font(size, weight="SemiBold"):
    return ImageFont.truetype(FONT.format(weight), int(size))

def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

class Palette:
    def __init__(self, accent="#13F9AF"):
        self.accent = hex2rgb(accent)                    # the one brand colour
        self.glow = mix(self.accent, (255, 255, 255), .25)
        self.deep = mix(self.accent, (0, 0, 0), .62)     # lit centre of the stage
        self.black = mix(self.accent, (0, 0, 0), .93)    # edges: near-black, tinted
        self.white = (245, 247, 250)
        self.grey = (150, 156, 170)

# ---------- stage ----------
def stage(W, H, pal, cx=.5, cy=.55, radius=.75, strength=1.0, seed=0):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x / W - cx) * W / H) ** 2 + (y / H - cy) ** 2) / radius
    k = np.clip(1 - d, 0, 1) ** 2.2 * strength
    base = np.array(pal.black, np.float32); lit = np.array(pal.deep, np.float32)
    img = base + (lit - base) * k[..., None]
    rng = np.random.default_rng(seed)
    img += rng.normal(0, 2.2, (H, W, 1))                 # faint grain
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

def add_glow(img, layer, radius, amount, tint=None):
    """Bloom: blur a copy of a bright RGBA layer and add it on top (screen)."""
    g = layer.filter(ImageFilter.GaussianBlur(radius))
    if tint is not None:
        a = g.split()[3]
        g = Image.new("RGBA", g.size, tint + (0,)); g.putalpha(a)
    g = Image.eval(g, lambda v: v)
    rgb = Image.new("RGB", img.size, (0, 0, 0)); rgb.paste(g, (0, 0), g)
    rgb = Image.eval(rgb, lambda v: int(min(255, v * amount)))
    return ImageChops.add(img, rgb)

# ---------- glow card (prompt box, frame around a screen) ----------
def rounded_mask(size, r):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0]-1, size[1]-1], r, fill=255)
    return m

def glow_card(size, pal, r=36, rim=4, fill=(10, 12, 20), content=None):
    """A dark rounded card with a bright accent rim, brightest on the top edge."""
    w, h = size
    card = Image.new("RGBA", size, fill + (255,))
    if content is not None:
        c = content.resize((w - 2*rim, h - 2*rim)); card.paste(c, (rim, rim))
    card.putalpha(rounded_mask(size, r))
    edge = Image.new("RGBA", size, (0, 0, 0, 0)); d = ImageDraw.Draw(edge)
    d.rounded_rectangle([1, 1, w-2, h-2], r, outline=pal.accent + (255,), width=rim)
    # top highlight: rim fades from white at the top to accent at the bottom
    grad = Image.linear_gradient("L").resize(size).point(lambda v: 255 - v)
    hi = Image.new("RGBA", size, pal.white + (0,)); hi.putalpha(ImageChops.multiply(edge.split()[3], grad))
    edge = Image.alpha_composite(edge, hi)
    return Image.alpha_composite(card, edge), edge

def place(img, layer, xy, glow_layer=None, pal=None, glow=1.4):
    """Paste an RGBA layer at xy, with its rim glowing onto the stage."""
    full = Image.new("RGBA", img.size, (0, 0, 0, 0)); full.paste(layer, xy, layer)
    if glow_layer is not None:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); g.paste(glow_layer, xy, glow_layer)
        img = add_glow(img, g, 60, glow, pal.accent)
        img = add_glow(img, g, 14, 1.0, pal.glow)
    base = img.convert("RGBA"); base.alpha_composite(full)
    return base.convert("RGB")

# ---------- pill button ----------
# ---------- cursor ----------
def perspective(layer, tilt_y=0.0):
    """Tilt a flat layer in 3D around its vertical axis.
    tilt_y > 0: the right edge turns away (shorter); tilt_y < 0: the left edge does."""
    w, h = layer.size
    dy = h * abs(tilt_y) * .5
    if tilt_y >= 0: dst = [(0, 0), (w, dy), (w, h - dy), (0, h)]
    else:           dst = [(0, dy), (w, 0), (w, h), (0, h - dy)]
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A = []; B = []
    for (X, Y), (x, y) in zip(dst, src):
        A += [[X, Y, 1, 0, 0, 0, -x*X, -x*Y], [0, 0, 0, X, Y, 1, -y*X, -y*Y]]; B += [x, y]
    coef = np.linalg.solve(np.array(A, float), np.array(B, float))
    return layer.transform((w, h), Image.PERSPECTIVE, coef, Image.BICUBIC)


# ---------- orb ----------
def orb(img, pal, center, r, fill=0.55, rim=1.0):
    """A giant sphere of light: bright rim, soft gradient inside, wide bloom outside.
    Usually cut by the frame edge (center near or past an edge)."""
    W, H = img.size
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((x - center[0]) ** 2 + (y - center[1]) ** 2) / r
    inside = np.clip(1 - d, 0, 1)
    body = (d < 1) * (0.35 + 0.65 * (1 - inside) ** 1.6) * fill      # brighter toward the rim
    edge = np.exp(-((d - 1) * r / 6) ** 2) * rim                       # thin bright rim
    halo = np.clip(1 - (d - 1) * 2.2, 0, 1) * (d >= 1) * 0.35          # soft light outside
    k = np.clip(body + edge + halo, 0, 1.4)[..., None]
    acc = np.array(pal.accent, np.float32); wht = np.array(pal.white, np.float32)
    col = acc + (wht - acc) * np.clip(edge, 0, 1)[..., None] * .6
    a = np.asarray(img).astype(np.float32)
    out = a + (col - a) * np.clip(k, 0, 1) + col * np.clip(k - 1, 0, .4)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def icon_bubble(size, bg=(255, 255, 255), symbol=None, fg=(20, 24, 30)):
    """A round app-icon bubble (white or coloured disc) with a simple symbol drawn in code."""
    L = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([0, 0, size - 1, size - 1], fill=bg + (255,))
    if symbol: d.text((size * .5, size * .5), symbol, font=font(size * .45, "Bold"), fill=fg, anchor="mm")
    return L

def screen_frame(screen, pal, r=26, rim=6):
    """A light-mode screenshot in a glowing accent frame (thick soft rim)."""
    card, edge = glow_card((screen.width + 2*rim, screen.height + 2*rim), pal, r=r, rim=rim, fill=(240, 244, 242), content=screen)
    return card, edge

def url_pill(text, pal, width, size=48, typed=1.0, caret=True):
    """The closing web address typing into a long glowing pill."""
    f = font(size, "Medium"); h = int(size * 1.9)
    L = Image.new("RGBA", (width, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([2, 2, width - 3, h - 3], h // 2, fill=mix(pal.accent, (0, 0, 0), .8) + (255,), outline=pal.accent + (255,), width=4)
    t = text[:int(round(typed * len(text)))]
    d.text((h * .55, h / 2), t + ("|" if caret else ""), font=f, fill=pal.white, anchor="lm")
    return L

# ---------- words ----------
def words(img, parts, pal, size, center, glow=0.9, weight="SemiBold", reveal=1.0):
    """Draw one line of words centred on `center`. parts = [(text, accent?), ...].
    reveal 0..1 shows that share of the words (word-by-word build)."""
    f = font(size, weight); space = f.getlength(" ")
    widths = [f.getlength(t) for t, _ in parts]; total = sum(widths) + space * (len(parts) - 1)
    x = center[0] - total / 2; y = center[1] - size * .6
    n = int(round(reveal * len(parts)))
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, ((t, acc), w) in enumerate(zip(parts, widths)):
        if i < n:
            d.text((x, y), t, font=f, fill=(pal.glow if acc else pal.white) + (255,))
        x += w + space
    img = add_glow(img, L, 18, glow, pal.accent)
    base = img.convert("RGBA"); base.alpha_composite(L); return base.convert("RGB")

def vignette(img, amount=.55):
    W, H = img.size; y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x/W - .5) * 1.6) ** 2 + ((y/H - .5) * 1.6) ** 2)
    k = 1 - np.clip(d - .45, 0, 1) * amount
    a = np.asarray(img).astype(np.float32) * k[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
