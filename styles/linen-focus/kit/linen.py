"""Linen Focus kit: a warm linen page where a sentence arrives word by word, each word dropping in
on its own slightly offset baseline and then settling into one straight line, one word in terracotta.
Renders a 3 s demo:  python3 linen.py out/ [W H]   then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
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

LINEN = hexrgb("#F8F3EE"); INK = hexrgb("#1F1E1C"); ACCENT = hexrgb("#D9482F")

def main():
    out, W, H = args(); s = H / 1080; fps = 30
    f = font(["Lexend-Regular", "Lexend"], int(60 * s))  # Lexend (Google Fonts, free)
    words = ["Your", "team", "is", "the", "first", "to", "know"]; hot = 4
    offs = [(-14, -26), (10, 18), (-6, -34), (16, 10), (0, -45), (22, 30), (-10, 14)]  # where each word first lands
    d0 = ImageDraw.Draw(Image.new("RGB", (8, 8))); sp = d0.textlength(" ", font=f)
    ws = [d0.textlength(w, font=f) for w in words]; x0 = (W - sum(ws) - sp * (len(words) - 1)) / 2
    for i in range(int(3 * fps)):
        t = i / fps; im = Image.new("RGB", (W, H), LINEN); d = ImageDraw.Draw(im); x = x0
        settle = ease((t - 0.9) / 0.3)  # all words slide onto one baseline together
        for j, w in enumerate(words):
            k = ease((t - 0.1 - j * 0.067) / 0.24)
            if k > 0:
                dy = (offs[j][1] * s + 26 * s * (1 - k)) * (1 - settle); dx = offs[j][0] * s * (1 - settle)
                c = ACCENT if j == hot else INK
                c = tuple(int(LINEN[q] + (c[q] - LINEN[q]) * k) for q in range(3))
                d.text((x + dx, H / 2 - 40 * s + dy), w, font=f, fill=c)
            x += ws[j] + sp
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
