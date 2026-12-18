"""Sky Hero drawing kit.

A bright, near-white stage with a faint sky-blue wash, one thin line of type where one
or two words carry a soft blue gradient, and a hero product image that floats in from
below with a long soft shadow. Run it for a 3 second demo:

    python3 sky.py demo_out/ [product.png]
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4

Without a product picture the demo floats a plain rounded slab in its place.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
PAPER = (247, 247, 247)     # #F7F7F7
SKY = (232, 242, 250)       # #E8F2FA, the wash in the top corner
INK = (29, 29, 31)          # #1D1D1F
BLUE_A = (76, 108, 157)     # #4C6C9D, gradient start
BLUE_B = (143, 180, 216)    # #8FB4D8, gradient end
def font(size, weight="SemiBold", family="Inter"):
    """Find a free font on this machine. Install Inter from Google Fonts if missing."""
    names = [f"{family}-{weight}.otf", f"{family}-{weight}.ttf", f"{family}{weight}.ttf", f"{family}.ttf",
             "Inter-SemiBold.otf", "DejaVuSans.ttf"]
    for d in ["", "/usr/share/fonts/opentype/inter/", "/usr/share/fonts/truetype/inter/",
              "/Library/Fonts/", os.path.expanduser("~/Library/Fonts/"), "/usr/share/fonts/truetype/dejavu/"]:
        for n in names:
            try:
                return ImageFont.truetype(d + n, int(size))
            except OSError:
                pass
    return ImageFont.load_default()

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3

def demo(make_frame, seconds, out, fps=30):
    os.makedirs(out, exist_ok=True)
    for i in range(int(seconds * fps)):
        make_frame(i / fps).convert("RGB").save(os.path.join(out, f"{i:04d}.png"))
    print(f"wrote {int(seconds*fps)} frames to {out}/; join with: "
          f"ffmpeg -framerate {fps} -i {out}/%04d.png -pix_fmt yuv420p demo.mp4")

def stage(wash=1.0):
    """Paper white with a sky-blue wash rising from one corner."""
    y, x = np.mgrid[0:H, 0:W]
    d = np.clip(1 - np.hypot(x / W, y / H * 1.2) * 0.9, 0, 1) * wash
    a = np.array(PAPER, np.float32) * (1 - d[..., None]) + np.array(SKY, np.float32) * d[..., None]
    return Image.fromarray(a.astype(np.uint8))

def gradient_word(word, f):
    """A word filled with the soft blue gradient, as an RGBA layer."""
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(d.textlength(word, font=f)) + 8; h = int(f.size * 1.4)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((0, h / 2), word, font=f, fill=255, anchor="lm")
    g = np.linspace(0, 1, w)[None, :, None]
    col = (np.array(BLUE_A) * (1 - g) + np.array(BLUE_B) * g).repeat(h, 0)
    lay = Image.fromarray(col.astype(np.uint8)).convert("RGBA"); lay.putalpha(mask)
    return lay

def headline(img, parts, t, size=64, y=None):
    """parts: [("Two", False), ("perfect", True), ("sizes", False)]. Words fade and rise
    0.2 s apart; gradient words arrive last. Light weight, generous spacing."""
    f = font(size, "Regular"); d = ImageDraw.Draw(img)
    space = d.textlength(" ", font=f)
    widths = [d.textlength(w, font=f) for w, _ in parts]
    x = (W - sum(widths) - space * (len(parts) - 1)) / 2; y = y or H / 2
    xs = []
    for wd in widths:
        xs.append(x); x += wd + space
    order = sorted(range(len(parts)), key=lambda i: parts[i][1])
    for rank, i in enumerate(order):
        word, blue = parts[i]
        k = ease_out((t - rank * 0.2) / 0.5)
        lay = gradient_word(word, f) if blue else None
        if lay is None:
            lay = Image.new("RGBA", (int(widths[i]) + 8, int(size * 1.4)), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((0, lay.height / 2), word, font=f, fill=INK + (255,), anchor="lm")
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * k)))
        img.paste(lay, (int(xs[i]), int(y - lay.height / 2 + 18 * (1 - k))), lay)
    return img

def float_in(img, obj, t, cx=W / 2, cy=H / 2 + 60, rise=220, dur=1.2):
    """The hero object glides up into place with a soft drop shadow under it."""
    k = ease_out(t / dur)
    sh = Image.new("RGBA", (obj.width + 200, 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([100, 20, obj.width + 100, 100], fill=(40, 60, 90, int(60 * k)))
    sh = sh.filter(ImageFilter.GaussianBlur(30))
    img.paste(sh, (int(cx - sh.width / 2), int(cy + obj.height / 2 - 40)), sh)
    img.paste(obj, (int(cx - obj.width / 2), int(cy - obj.height / 2 + rise * (1 - k))), obj)
    return img

def placeholder(w=900, h=90):
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(196, 206, 216, 255))
    return s

def frame(t, obj=None):
    img = stage()
    if t < 1.5:
        return headline(img, [("Speed", True), ("of", False), ("lightness", True)], t)
    return float_in(img, obj or placeholder(), t - 1.5)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "demo_out"
    obj = Image.open(sys.argv[2]).convert("RGBA") if len(sys.argv) > 2 else None
    demo(lambda t: frame(t, obj), 3, out)
