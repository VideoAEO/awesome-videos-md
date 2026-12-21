"""Neon UI style: draws one frame in code (Pillow + NumPy).

Every element of the style is here: the dark stage lit by one accent colour,
glow cards with a bright rim, a screenshot tilted in 3D inside a glowing frame,
a glowing pill button, a cursor, words with one accent word, a light ring and a
logo end card. The agent adapts these functions per shot and calls them once per
frame (30 fps), animating the numbers (t from 0 to 1) for each move.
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
    def __init__(self, accent="#1F6FFF"):
        self.accent = hex2rgb(accent)                    # the one brand colour
        self.glow = mix(self.accent, (255, 255, 255), .25)
        self.deep = mix(self.accent, (0, 0, 0), .78)     # lit floor of the stage
        self.black = (2, 3, 6)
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

def light_ring(img, pal, center, r, width=6, arc=(200, 520), amount=1.6):
    """A thin ring of light (open arc) with a wide glow, behind the words."""
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    box = [center[0]-r, center[1]-r, center[0]+r, center[1]+r]
    d.arc(box, arc[0], arc[1], fill=pal.glow + (255,), width=width)
    img = add_glow(img, L, 40, amount, pal.accent)
    img = add_glow(img, L, 10, 1.0, pal.glow)
    img.paste(L, (0, 0), L)
    return img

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

def pixel_reveal(layer, t, pal, block=40, seed=1):
    """Build a layer in from glowing accent squares. t 0..1: at 0 all hidden,
    squares flicker on over the area, then clear in random order to show the layer."""
    w, h = layer.size; rng = np.random.default_rng(seed)
    cols, rows = (w + block - 1) // block, (h + block - 1) // block
    order = rng.random((rows, cols))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    shown = Image.new("L", (w, h), 0); ds = ImageDraw.Draw(shown)
    for r in range(rows):
        for c in range(cols):
            o = order[r, c]; box = [c*block, r*block, (c+1)*block - 1, (r+1)*block - 1]
            if t > .35 + o * .65: ds.rectangle(box, fill=255)            # cleared: layer shows
            elif t > o * .5: d.rectangle(box, fill=pal.accent + (235,))   # lit square
    res = Image.new("RGBA", (w, h), (0, 0, 0, 0)); res.paste(layer, (0, 0), shown)
    return Image.alpha_composite(res, out)

def light_band(img, pal, box, amount=1.8):
    """The band of light along a screen frame's top edge that spills down its sides."""
    x0, y0, x1, y1 = box
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line([(x0 + 30, y0), (x1 - 30, y0)], fill=pal.white + (255,), width=4)
    d.line([(x0, y0 + 30), (x0, y1)], fill=pal.accent + (200,), width=4)
    d.line([(x1, y0 + 30), (x1, y1)], fill=pal.accent + (200,), width=4)
    img = add_glow(img, L, 50, amount, pal.accent); img = add_glow(img, L, 10, 1.0, pal.glow)
    base = img.convert("RGBA"); base.alpha_composite(L); return base.convert("RGB")

# ---------- pill button ----------
def pill_button(text, pal, size=90, pad=(64, 30), filled=True):
    f = font(size, "SemiBold"); tw = f.getbbox(text)[2]; th = f.getbbox("Hg")[3]
    w, h = tw + 2*pad[0], th + 2*pad[1]
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if filled:
        top = mix(pal.accent, (255, 255, 255), .35); bot = mix(pal.accent, (0, 0, 0), .2)
        g = Image.linear_gradient("L").resize((w, h))
        body = Image.composite(Image.new("RGB", (w, h), bot), Image.new("RGB", (w, h), top), g).convert("RGBA")
        body.putalpha(rounded_mask((w, h), h // 3)); L = body; d = ImageDraw.Draw(L)
        d.text((pad[0], pad[1] - f.getbbox("Hg")[1] // 2), text, font=f, fill=mix(pal.accent, (255, 255, 255), .85))
    else:
        d.rounded_rectangle([2, 2, w-3, h-3], h // 3, outline=pal.accent + (255,), width=5)
        d.text((pad[0], pad[1] - f.getbbox("Hg")[1] // 2), text, font=f, fill=pal.white)
    return L

# ---------- cursor ----------
def cursor(scale=1.0, press=0.0):
    """White arrow pointer with a dark edge. press 0..1 shrinks it 10% for a click."""
    s = 64 * scale * (1 - .1 * press)
    pts = [(0, 0), (0, 1), (.28, .74), (.45, 1.1), (.58, 1.04), (.42, .69), (.78, .69)]
    L = Image.new("RGBA", (int(s*1.0)+8, int(s*1.2)+8), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    P = [(4 + x*s, 4 + y*s) for x, y in pts]
    d.polygon(P, fill=(255, 255, 255, 255), outline=(20, 24, 40, 255), width=max(2, int(s/20)))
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
