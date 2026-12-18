"""Blush Glass drawing kit.

A soft blush-pink gradient stage, a frosted white prompt pill that grows from a small
capsule and types a request, an orange-red round send button, a big pointer cursor,
and the italic serif caption used over the generated footage. Run it for a 3 second demo:

    python3 blush.py demo_out/
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
BLUSH = (216, 181, 173)    # #D8B5AD, the warm corners
MIST = (237, 235, 237)     # #EDEBED, the pale middle
INK = (34, 30, 30)         # #221E1E
SEND = (210, 85, 58)       # #D2553A, the send button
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

def stage(t=0.0):
    """Blush in the corners, misty white in the middle, slowly breathing."""
    y, x = np.mgrid[0:H:4, 0:W:4] / np.array([H, W])[:, None, None]
    cx, cy = 0.5 + 0.05 * np.sin(t * 0.4), 0.45
    d = np.clip(np.hypot((x - cx) * 1.2, (y - cy)) * 1.6, 0, 1) ** 1.4
    a = np.array(MIST, np.float32) * (1 - d[..., None]) + np.array(BLUSH, np.float32) * d[..., None]
    return Image.fromarray(a.astype(np.uint8)).resize((W, H), Image.BICUBIC)

def glass_pill(img, box, alpha=0.86, r=None):
    """Frosted white glass: blur what is behind, tint it white, thin light rim, soft shadow."""
    x0, y0, x1, y1 = [int(v) for v in box]; r = r or (y1 - y0) // 2
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y1 + 18], r, fill=(120, 70, 60, 50))
    img.paste(sh.filter(ImageFilter.GaussianBlur(28)), (0, 0), sh.filter(ImageFilter.GaussianBlur(28)))
    behind = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(24))
    tint = Image.blend(behind, Image.new("RGB", behind.size, (255, 255, 255)), alpha)
    m = Image.new("L", tint.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, tint.width - 1, tint.height - 1], r, fill=255)
    img.paste(tint, (x0, y0), m)
    ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], r, outline=(255, 255, 255), width=2)
    return img

def prompt(img, t, text, w=1300, h=110):
    """The pill widens from a capsule (0.5 s), then types at about 30 letters a second."""
    k = ease_out(t / 0.5); pw = 160 + (w - 160) * k
    x0, y0 = (W - pw) / 2, (H - h) / 2
    glass_pill(img, (x0, y0, x0 + pw, y0 + h))
    d = ImageDraw.Draw(img)
    d.text((x0 + 44, H / 2), "+", font=font(40, "Regular"), fill=(120, 110, 110), anchor="mm")
    n = int(len(text) * min(max((t - 0.5) * 30 / len(text), 0), 1))
    if k > 0.95:
        d.text((x0 + 90, H / 2), text[:n], font=font(30, "Regular"), fill=INK, anchor="lm")
        d.ellipse([x0 + pw - 92, y0 + 19, x0 + pw - 20, y0 + h - 19], fill=SEND)
        d.text((x0 + pw - 56, H / 2), "\u2192", font=font(34, "SemiBold"), fill=(255, 255, 255), anchor="mm")
    return img

def cursor(img, x, y, s=1.0):
    """A big white pointer with a dark outline, about 64 px tall."""
    pts = [(0, 0), (0, 52), (14, 40), (24, 62), (33, 58), (23, 37), (42, 37)]
    pts = [(x + px * s * 1.1, y + py * s * 1.1) for px, py in pts]
    ImageDraw.Draw(img).polygon(pts, fill=(255, 255, 255), outline=(30, 30, 30), width=3)
    return img

def caption(img, line1, line2="", x=120, y=860):
    """Italic serif caption over footage, two short lines, white, slight shadow."""
    f = font(54, "Italic", "InstrumentSerif") if os.path.exists("InstrumentSerif-Italic.ttf") else font(54, "Italic", "DejaVuSerif")
    d = ImageDraw.Draw(img)
    for i, s in enumerate([line1, line2]):
        d.text((x + 2, y + i * 64 + 2), s, font=f, fill=(0, 0, 0))
        d.text((x, y + i * 64), s, font=f, fill=(250, 248, 245))
    return img

def frame(t):
    img = prompt(stage(t), t, "Build a marketing kit from this listing")
    k = ease_out((t - 2.2) / 0.5)
    return cursor(img, W / 2 + 700 - 120 * k, H / 2 + 160 - 130 * k)

if __name__ == "__main__":
    demo(frame, 3, sys.argv[1] if len(sys.argv) > 1 else "demo_out")
