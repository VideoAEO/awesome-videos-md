"""White Studio drawing kit.

The type layer for a live-action film shot in a seamless pale grey studio: big white
lines that type over the footage (the second line a touch heavier), a thin caret, and
the closing line over a full-frame paint texture. Footage comes from you or a video
tool; this kit only draws the words. Run it for a 3 second demo on a plain studio grey:

    python3 studio.py demo_out/ [background.jpg]
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
STUDIO = (213, 213, 209)   # #D5D5D1, seamless paper grey
WHITE = (255, 255, 255)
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

def studio_bg():
    """Stand-in for footage: a seamless grey sweep with a soft floor shadow."""
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(STUDIO, np.float32) * (1.02 - 0.08 * np.abs(y - 0.55)) * np.ones((1, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def typed_lines(img, t, lines, cps=16, size=96, y=170):
    """Lines type in at about 16 letters a second, left aligned to the centre column,
    a 3 px white caret blinking after the last letter. A soft shadow keeps them readable
    over a light background."""
    total = sum(len(s) for s in lines); n = int(min(t * cps, total))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fonts = [font(size, "SemiBold"), font(size, "Bold")]
    widest = max(d.textlength(s, font=fonts[i % 2]) for i, s in enumerate(lines)); x = (W - widest) / 2
    cx = cy = None
    for i, s in enumerate(lines):
        k = max(0, min(len(s), n)); n -= k
        d.text((x, y + i * size * 1.02), s[:k], font=fonts[i % 2], fill=WHITE + (255,))
        if k: cx, cy = x + d.textlength(s[:k], font=fonts[i % 2]) + 6, y + i * size * 1.02
    if cx is not None and int(t * 3) % 2 == 0:
        d.rectangle([cx, cy + 10, cx + 4, cy + size * 0.95], fill=WHITE + (255,))
    sh = lay.filter(ImageFilter.GaussianBlur(10)); sh.putalpha(sh.getchannel("A").point(lambda v: int(v * 0.25)))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 0)); black.putalpha(sh.getchannel("A"))
    img.paste(black, (0, 0), black); img.paste(lay, (0, 0), lay)
    return img

def end_line(img, text, size=64):
    """Closing line, centred, regular weight, over a full-frame texture."""
    d = ImageDraw.Draw(img); d.text((W / 2, H / 2), text, font=font(size, "Medium"), fill=WHITE, anchor="mm")
    return img

def frame(t, bg=None):
    img = (bg.copy() if bg else studio_bg())
    return typed_lines(img, t, ["Open a shop", "for my ceramics."])

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "demo_out"
    bg = Image.open(sys.argv[2]).convert("RGB").resize((W, H)) if len(sys.argv) > 2 else None
    demo(lambda t: frame(t, bg), 3, out)
