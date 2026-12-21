"""Black Silk drawing kit.

Black satin folds that slowly shift, a large dark glass command bar with a thin light
rim and a typing caret, and the closing run of tiny monospace capitals on pure black.
Run it for a 3 second demo (a slow macro push in on the bar while it types):

    python3 silk.py demo_out/
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4

For the richest folds, generate a black satin still or clip with an image tool (see
VIDEO.md) and pass it in place of satin().
"""
import functools, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
BLACK = (0, 0, 0)
GLASS = (22, 22, 24)        # #161618, the bar's body
RIM = (90, 90, 94)          # #5A5A5E, its 1.5 px edge
TEXT = (200, 200, 204)      # #C8C8CC
HINT = (120, 120, 124)      # #78787C, placeholder text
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

def satin(t, w=W, h=H):
    """Black satin: a few long diagonal folds, highlights no brighter than mid grey."""
    y, x = np.mgrid[0:h:4, 0:w:4].astype(np.float32)
    u = (x * 0.8 + y * 0.6) / w; v = (x * -0.6 + y * 0.8) / h
    f = (np.sin(u * 7 + 0.6 * np.sin(v * 3 + t * 0.25)) + 0.6 * np.sin(u * 13 + v * 4 - t * 0.2)) / 1.6
    lum = np.clip(f, 0, 1) ** 3 * 150
    img = Image.fromarray(lum.astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10))
    return img.convert("RGB")

def glass_bar(img, box, text, caret=True, scale=1.0):
    """Dark glass bar: darkened blur of the folds behind, a light rim, a soft inner glow
    along the top edge. Text in a light weight with a white caret."""
    x0, y0, x1, y1 = [int(v) for v in box]; r = (y1 - y0) // 2
    behind = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(30))
    body = Image.blend(behind, Image.new("RGB", behind.size, GLASS), 0.82)
    m = Image.new("L", body.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, body.width - 1, body.height - 1], r, fill=255)
    img.paste(body, (x0, y0), m)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=RIM, width=max(1, int(2 * scale)))
    f = font(int(64 * scale), "Regular")
    tx = x0 + int(150 * scale)
    d.text((tx, (y0 + y1) / 2), text or "Search for apps and commands", font=f, fill=TEXT if text else HINT, anchor="lm")
    d.rectangle([x0 + int(52 * scale), (y0 + y1) / 2 - 26 * scale, x0 + int(104 * scale), (y0 + y1) / 2 + 26 * scale], outline=TEXT, width=max(2, int(4 * scale)))
    if caret:
        cx = tx + d.textlength(text, font=f) + 6
        d.rectangle([cx, (y0 + y1) / 2 - 40 * scale, cx + 3 * scale, (y0 + y1) / 2 + 40 * scale], fill=(255, 255, 255))
    return img

def mono_labels(labels, t):
    """End run: small monospace capitals (about 38 px) on pure black, two words far apart,
    switching on every beat of the music (0.41 s at 145 BPM), then closing in on one line."""
    img = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(img)
    f = font(38, "Regular", "JetBrainsMono") if os.path.exists("JetBrainsMono-Regular.ttf") else font(38, "", "DejaVuSansMono")
    a, b = labels[min(int(t / (60 / 145)), len(labels) - 1)]
    d.text((W * 0.42, H / 2), a, font=f, fill=(235, 235, 235), anchor="mm")
    d.text((W * 0.58, H / 2), b, font=f, fill=(235, 235, 235), anchor="mm")
    return img

def frame(t):
    s = 1.0 + 0.25 * ease(t / 3)               # slow macro push in
    img = satin(t)
    word = "clip"[: int(4 * ease((t - 0.8) / 0.8))]
    w = 1500 * s; h = 170 * s
    glass_bar(img, (W / 2 - w / 2 + 120 * s, H / 2 - h / 2, W / 2 + w / 2 + 120 * s, H / 2 + h / 2), word, scale=s)
    return img

if __name__ == "__main__":
    demo(frame, 3, sys.argv[1] if len(sys.argv) > 1 else "demo_out")
