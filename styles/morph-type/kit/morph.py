"""Morph Type drawing kit.

One short line at a time, white on a near-black stage, and the verb in each line acts
out what it means: "Type it." types, "Glitch it." tears, "Sharpen it." resolves from
pixels, "Scatter it." flies in letter by letter. Run it for a 4 second demo:

    python3 morph.py demo_out/
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4

Adapt it per video: one function per verb effect, each a function of time t.
"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
STAGE = (2, 0, 3)          # #020003, near black with a hint of violet
WHITE = (245, 245, 247)    # #F5F5F7
GREY = (110, 110, 115)     # #6E6E73, a word before it is chosen
ACCENT = (125, 220, 60)    # #7DDC3C, one glow per effect, swap for the brand colour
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

F = None

def stage():
    return Image.new("RGB", (W, H), STAGE)

def text_layer(s, size=120, fill=WHITE):
    """The line as a transparent layer, centred."""
    f = font(size)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, H / 2), s, font=f, fill=fill, anchor="lm")
    return layer

def fx_type(s, t, dur=0.8):
    """Letters appear one by one with a thin caret; the caret blinks twice then goes."""
    n = int(len(s) * ease_out(t / dur))
    f = font(120)
    img = stage(); d = ImageDraw.Draw(img)
    full = d.textlength(s, font=f); x0 = (W - full) / 2
    d.text((x0, H / 2), s[:n], font=f, fill=WHITE, anchor="lm")
    if t < dur + 0.6 and int(t * 4) % 2 == 0:
        cx = x0 + d.textlength(s[:n], font=f) + 6
        d.rectangle([cx, H / 2 - 62, cx + 5, H / 2 + 62], fill=ACCENT)
    return img

def fx_glitch(s, t, dur=0.6):
    """Horizontal slices jump sideways with a red and cyan split, then lock in place."""
    base = text_layer(s)
    a = np.array(base)
    k = 1 - ease(t / dur)
    rng = np.random.default_rng(int(t * 30))
    out = a.copy()
    if k > 0:
        for _ in range(14):
            y = rng.integers(H // 2 - 80, H // 2 + 80); h = rng.integers(4, 22)
            out[y:y + h] = np.roll(a[y:y + h], int(rng.integers(-90, 90) * k), axis=1)
        r = np.roll(out, int(10 * k), axis=1); b = np.roll(out, -int(10 * k), axis=1)
        out = out.copy(); out[..., 0] = np.maximum(out[..., 0], r[..., 0]); out[..., 2] = np.maximum(out[..., 2], b[..., 2])
    img = stage(); img.paste(Image.fromarray(out), (0, 0), Image.fromarray(out))
    return img

def fx_pixel(s, t, dur=0.7):
    """The word starts as big blocks and sharpens; a short glow in the accent colour."""
    k = ease(t / dur)
    block = max(1, int(48 * (1 - k)))
    lay = text_layer(s, fill=WHITE)
    if block > 1:
        small = lay.resize((W // block, H // block), Image.NEAREST)
        lay = small.resize((W, H), Image.NEAREST)
    img = stage()
    glow_a = max(0.0, 1 - abs(t - dur) / 0.4)
    if glow_a > 0:
        g = text_layer(s, fill=ACCENT).filter(ImageFilter.GaussianBlur(18))
        g.putalpha(g.getchannel("A").point(lambda v: int(v * glow_a)))
        img.paste(g, (0, 0), g)
    img.paste(lay, (0, 0), lay)
    return img

def fx_scatter(s, t, dur=0.7, seed=3):
    """Letters start spread and turned, then fly to their places with a small overshoot."""
    f = font(120); rnd = random.Random(seed)
    img = stage(); d = ImageDraw.Draw(img)
    full = d.textlength(s, font=f); x = (W - full) / 2
    k = t / dur
    for ch in s:
        w = d.textlength(ch, font=f)
        dx, dy, rot = rnd.uniform(-260, 260), rnd.uniform(-200, 200), rnd.uniform(-60, 60)
        p = ease_out(k) * (1 + 0.06 * math.sin(min(k, 1) * math.pi))
        p = min(p, 1.0) if k >= 1 else p
        cl = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
        ImageDraw.Draw(cl).text((110, 110), ch, font=f, fill=WHITE, anchor="mm")
        cl = cl.rotate(rot * (1 - min(p, 1)), resample=Image.BICUBIC)
        px = x + w / 2 + dx * (1 - p) - 110; py = H / 2 + dy * (1 - p) - 110
        img.paste(cl, (int(px), int(py)), cl)
        x += w
    return img

def frame(t):
    """Demo: four verbs, about one second each, hard cuts on the beat."""
    seq = [("Type it.", fx_type), ("Glitch it.", fx_glitch), ("Sharpen it.", fx_pixel), ("Scatter it.", fx_scatter)]
    i = min(int(t), 3)
    return seq[i][1](seq[i][0], t - i)

if __name__ == "__main__":
    demo(frame, 4, sys.argv[1] if len(sys.argv) > 1 else "demo_out")
