"""Haze Canvas drawing kit.

A pale lilac and mint haze, a design-editor selection box (thin blue frame, square
handles, a small blue tag) that wraps whatever is being edited, a floating prompt chip,
and the black dot cursor that moves like a person working. Run it for a 3 second demo:

    python3 haze.py demo_out/
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
HAZE = [(183, 211, 242), (216, 223, 249), (236, 255, 241), (243, 246, 251)]
# #B7D3F2 sky, #D8DFF9 lilac, #ECFFF1 mint, #F3F6FB near white
SELECT = (59, 108, 246)    # #3B6CF6, selection frame and tag
INK = (17, 17, 17)         # #111111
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

def stage(t=0.0, seed=4):
    """Three or four huge blurred colour blobs that drift a few pixels a second."""
    rng = np.random.default_rng(seed)
    img = Image.new("RGB", (W // 8, H // 8), HAZE[3]); d = ImageDraw.Draw(img)
    for i, c in enumerate(HAZE[:3]):
        cx = rng.uniform(0.1, 0.9) * W / 8 + 3 * np.sin(t * 0.3 + i); cy = rng.uniform(0.1, 0.9) * H / 8
        r = rng.uniform(0.25, 0.45) * W / 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return img.filter(ImageFilter.GaussianBlur(28)).resize((W, H), Image.BICUBIC)

def selection(img, box, label="Text", k=1.0):
    """Blue 2 px frame drawn on clockwise as k goes 0 to 1, then 8 handles and a tag."""
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img)
    per = 2 * ((x1 - x0) + (y1 - y0)); L = per * ease(k)
    segs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    for (a, b) in segs:
        ln = abs(b[0] - a[0]) + abs(b[1] - a[1])
        if L <= 0: break
        f = min(1, L / ln); d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=SELECT, width=2); L -= ln
    if k >= 1:
        for hx in (x0, (x0 + x1) / 2, x1):
            for hy in (y0, (y0 + y1) / 2, y1):
                if hx == (x0 + x1) / 2 and hy == (y0 + y1) / 2: continue
                d.rectangle([hx - 6, hy - 6, hx + 6, hy + 6], fill=(255, 255, 255), outline=SELECT, width=2)
        f = font(18, "Medium"); tw = d.textlength(label, font=f)
        d.rounded_rectangle([x0, y0 - 34, x0 + tw + 20, y0 - 8], 5, fill=SELECT)
        d.text((x0 + 10, y0 - 21), label, font=f, fill=(255, 255, 255), anchor="lm")
    return img

def chip(img, t, text, x, y, w=560):
    """Floating white prompt chip with a soft shadow; the request types in."""
    sh = Image.new("RGBA", (w + 80, 150), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 50, w + 40, 120], 14, fill=(60, 70, 120, 45))
    sh = sh.filter(ImageFilter.GaussianBlur(18)); img.paste(sh, (int(x - 40), int(y - 40)), sh)
    d = ImageDraw.Draw(img); d.rounded_rectangle([x, y, x + w, y + 64], 12, fill=(255, 255, 255))
    n = int(len(text) * ease(t / 1.0))
    d.text((x + 22, y + 32), text[:n], font=font(22, "Regular"), fill=INK, anchor="lm")
    d.rounded_rectangle([x + w - 46, y + 16, x + w - 14, y + 48], 8, fill=SELECT)
    d.text((x + w - 30, y + 32), "\u2191", font=font(20, "SemiBold"), fill=(255, 255, 255), anchor="mm")
    return img

def dot(img, x, y, r=13):
    """The cursor: a plain black dot with a faint shadow."""
    d = ImageDraw.Draw(img); d.ellipse([x - r, y - r + 3, x + r, y + r + 3], fill=(150, 150, 170)); d.ellipse([x - r, y - r, x + r, y + r], fill=INK)
    return img

def frame(t):
    img = stage(t); d = ImageDraw.Draw(img)
    f = font(150, "Bold"); word = "BY DESIGN."
    tw = d.textlength(word, font=f); x0, y0 = (W - tw) / 2, 380
    d.text((x0, y0), word, font=f, fill=INK)
    selection(img, (x0 - 20, y0 + 10, x0 + tw + 20, y0 + 190), "Heading", k=(t - 0.3) / 0.6)
    if t > 1.2: chip(img, t - 1.2, "Make this more eye catching", W / 2 - 280, 680)
    k = ease_out(t / 1.0); dot(img, 1500 - 400 * k, 900 - 200 * k)
    return img

if __name__ == "__main__":
    demo(frame, 3, sys.argv[1] if len(sys.argv) > 1 else "demo_out")
