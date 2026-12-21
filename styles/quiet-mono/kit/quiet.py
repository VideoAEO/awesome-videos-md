"""Quiet Mono kit: a near-white page with a faint grid, one small line typing in the centre, then a
black circle grows from the middle until the frame is black with a dot grid and the next line.
Renders a 3 s demo:  python3 quiet.py out/ [W H]   then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
# --- shared helpers (copied into each kit so a style folder works on its own) ---
import os, sys, glob, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

def font(names, size):
    """First installed font whose file name contains one of names (e.g. 'Inter-Bold')."""
    dirs = ["/usr/share/fonts", "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "C:/Windows/Fonts", os.path.expanduser("~/.fonts")]
    for n in names:
        for d in dirs:
            hits = [p for p in glob.glob(f"{d}/**/*{n}*.[ot]tf", recursive=True) if "Italic" not in p]
            hits.sort(key=lambda p: (os.path.splitext(os.path.basename(p))[0] != n, len(p)))
            if hits:
                return ImageFont.truetype(hits[0], size)
    return ImageFont.load_default(size)

def ease(t):  # ease out cubic, t in 0..1
    t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** 3

def spring(t):  # 0 -> 1.06 -> 1, about 0.35 s when t runs 0..1
    t = min(max(t, 0.0), 1.0); return 1 - math.exp(-6 * t) * math.cos(9 * t)

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def text_centre(draw, xy, s, f, fill):
    b = draw.textbbox((0, 0), s, font=f); draw.text((xy[0] - (b[2] - b[0]) / 2 - b[0], xy[1] - (b[3] - b[1]) / 2 - b[1]), s, font=f, fill=fill)

def args():
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    W, H = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1920, 1080)
    os.makedirs(out, exist_ok=True); return out, W, H
# --- end of shared helpers ---

PAPER = hexrgb("#FBFBFB"); GRID = hexrgb("#E6E6E9"); INK = hexrgb("#111214"); NIGHT = hexrgb("#0F1013"); DOT = hexrgb("#3A3C42")

def main():
    out, W, H = args(); s = H / 1080; fps = 30
    f = font(["Inter-Medium"], int(72 * s)); step = int(88 * s); dots = int(90 * s)
    for i in range(int(3 * fps)):
        t = i / fps; im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
        for x in range(0, W, step): d.line((x, 0, x, H), fill=GRID, width=1)
        for y in range(0, H, step): d.line((0, y, W, y), fill=GRID, width=1)
        line = "Every customer"; n = int(t * 14)
        text_centre(d, (W / 2, H / 2), line[:n] + ("|" if n < len(line) else ""), f, INK)
        k = max(0.0, min(1.0, (t - 1.6) / 0.45)) ** 3  # ease in: the circle speeds up as it grows
        if k > 0:  # the circle wipe
            r = k * math.hypot(W, H) / 2
            d.ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=NIGHT)
            for x in range(dots // 3, W, dots):
                for y in range(dots // 2, H, dots):
                    if math.hypot(x - W / 2, y - H / 2) < r - 4: d.ellipse((x - 1.5 * s, y - 1.5 * s, x + 1.5 * s, y + 1.5 * s), fill=DOT)
            if k >= 1: text_centre(d, (W / 2, H / 2), "says something.", f, (240, 240, 242))
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
