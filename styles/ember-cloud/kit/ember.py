"""Ember Cloud drawing kit.

A drifting watercolour sky in warm orange and red, a crisp white prompt card that
pops onto it and types, and the light grey working canvas the film cuts to. Run it for
a 3 second demo:

    python3 ember.py demo_out/
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4

For the best clouds, generate a still with an image tool (see VIDEO.md) and pass it
to clouds(..., still=...) to drift it instead of the code-made noise.
"""
import functools, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
EMBERS = [(191, 51, 45), (220, 80, 47), (216, 112, 72), (224, 142, 96), (243, 236, 231)]
# #BF332D, #DC502F, #D87048, #E08E60, #F3ECE7 (deep red to cream)
CANVAS = (238, 238, 238)    # #EEEEEE, the working canvas
INK = (34, 34, 34)          # #222222
MUTED = (150, 150, 150)     # #969696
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

@functools.lru_cache(maxsize=2)
def _noise(seed=7, w=W // 4, h=H // 4):
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32)
    for o in range(4):
        s = 2 ** (o + 3)
        n = rng.random((h // s + 2, w // s + 2)).astype(np.float32)
        n = np.array(Image.fromarray((n * 255).astype(np.uint8)).resize((w + s * 4, h + s * 4), Image.BICUBIC), np.float32) / 255
        acc += n[:h, :w] * (o + 1)
    acc = (acc - acc.min()) / (acc.max() - acc.min())
    return acc

def clouds(t, still=None):
    """Watercolour clouds that drift slowly to the left (about 2 percent of the width a second)."""
    if still is not None:
        s = still.resize((int(W * 1.15), int(H * 1.15)))
        x = int((s.width - W) * (0.5 + 0.5 * np.sin(t * 0.15)))
        return s.crop((x, 40, x + W, 40 + H))
    n = np.roll(_noise(), int(-t * 10), axis=1)
    stops = np.linspace(0, 1, len(EMBERS))
    rgb = np.stack([np.interp(n, stops, [c[i] for c in EMBERS]) for i in range(3)], -1)
    return Image.fromarray(rgb.astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))

def prompt_card(img, t, text, w=760, h=170, label="Agent"):
    """White card, 16 px corners, soft shadow. Springs in, then the request types."""
    k = ease_out(t / 0.35); sc = 0.9 + 0.1 * k
    cw, ch = int(w * sc), int(h * sc); x, y = (W - cw) // 2, (H - ch) // 2
    sh = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 50, cw + 40, ch + 40], 20, fill=(90, 20, 10, int(70 * k)))
    img.paste(sh.filter(ImageFilter.GaussianBlur(20)), (x - 40, y - 40), sh.filter(ImageFilter.GaussianBlur(20)))
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 16, fill=(255, 255, 255, int(255 * k)))
    d.text((28, 34), label + "  \u203a", font=font(22, "Medium"), fill=INK)
    d.rounded_rectangle([24, 70, cw - 24, 118], 12, fill=(244, 244, 244, 255))
    n = int(len(text) * ease((t - 0.4) / 1.2))
    d.text((40, 94), text[:n], font=font(22, "Regular"), fill=INK, anchor="lm")
    d.ellipse([cw - 62, ch - 44, cw - 34, ch - 16], fill=(235, 235, 235, 255))
    img.paste(card, (x, y), card)
    return img

def frame(t):
    img = clouds(t)
    return prompt_card(img, t - 0.3, "Make a 10 second ad for these running shoes")

if __name__ == "__main__":
    demo(frame, 3, sys.argv[1] if len(sys.argv) > 1 else "demo_out")
