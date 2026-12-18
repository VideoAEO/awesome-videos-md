"""Glyph Trail kit: a deep plum stage, one small serif line in the middle with one word in red,
and a trail of tiny glyphs (dots, squares, sparkles) flowing along a curve around it.
Renders a 3 s demo:  python3 glyph.py out/ [W H]   then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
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

PLUM = hexrgb("#33001E"); RED = hexrgb("#FF3A14"); BLUE = hexrgb("#4C7DFF"); PINK = hexrgb("#F49AC1"); WHITE = (248, 238, 242)

def glyph(d, kind, x, y, r, c):
    if kind == 0: d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=max(1, int(r / 2.5)))
    elif kind == 1: d.rounded_rectangle((x - r, y - r, x + r, y + r), r / 3, fill=c)
    elif kind == 2: d.polygon([(x, y - r * 1.4), (x + r * .35, y - r * .35), (x + r * 1.4, y), (x + r * .35, y + r * .35), (x, y + r * 1.4), (x - r * .35, y + r * .35), (x - r * 1.4, y), (x - r * .35, y - r * .35)], fill=c)
    else: d.ellipse((x - r, y - r, x + r, y + r), fill=c)

def main():
    out, W, H = args(); s = H / 1080; fps = 30
    serif = font(["Newsreader", "Fraunces", "LibreBaskerville", "LiberationSerif-Regular", "DejaVuSerif"], int(46 * s))
    cols = [RED, BLUE, PINK, WHITE]; N = 70
    for i in range(int(3 * fps)):
        t = i / fps; im = Image.new("RGB", (W, H), PLUM); d = ImageDraw.Draw(im)
        head = ease(t / 2.4)  # the trail's head runs along a loop, glyphs follow
        for g in range(N):
            u = head - g * 0.012
            if u < 0: continue
            a = -math.pi / 2 + u * 2 * math.pi * 0.9  # an orbit round the line, never across it
            x = W / 2 + W * 0.34 * math.cos(a)
            y = H / 2 + H * 0.30 * math.sin(a) + math.sin(u * 40) * 6 * s
            r = (6 + 5 * (1 - g / N)) * s
            glyph(d, g % 4, x, y, r, cols[(g * 7) % 4])
        k = ease((t - 0.5) / 0.6)
        if k > 0:
            a1, a2 = "And every decision ", "drives results."
            w1 = d.textlength(a1, font=serif); w2 = d.textlength(a2, font=serif); x0 = (W - w1 - w2) / 2
            c = tuple(int(PLUM[j] + (WHITE[j] - PLUM[j]) * k) for j in range(3)); cr = tuple(int(PLUM[j] + (RED[j] - PLUM[j]) * k) for j in range(3))
            d.text((x0, H / 2 - 28 * s), a1, font=serif, fill=c); d.text((x0 + w1, H / 2 - 28 * s), a2, font=serif, fill=cr)
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
