"""Sunset Grain kit: a cream page where a grainy warm gradient (orange, hot pink, blue) swells up
from the bottom, and a huge soft-gradient word lands in the middle. Renders a 3 s demo:
    python3 sunset.py out/ [W H]      then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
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

CREAM = np.array(hexrgb("#F6F1EA"), np.float32)
RAMP = [hexrgb(c) for c in ("#FF4A1C", "#FF2E88", "#B45CFF", "#3D6BFF")]  # inside -> outside

def blob(W, H, grow, rng):
    """A big elliptical glow rising from the bottom edge; grow 0..1. Film grain on top."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H * 1.15) / (H * 0.95)) ** 2) / max(grow, 0.01)
    img = np.tile(CREAM, (H, W, 1))
    stops = [0.0, 0.45, 0.75, 1.0]
    for j in range(len(RAMP) - 1, -1, -1):  # paint rings from outside in
        m = np.clip((stops[j] + 0.25 - r) / 0.25, 0, 1)[..., None]
        img = img * (1 - m) + np.array(RAMP[j], np.float32) * m
    img += rng.normal(0, 14, (H, W, 1))  # the grain is the style: keep it visible
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

def main():
    out, W, H = args(); s = H / 1080; fps = 30; rng = np.random.default_rng(3)
    big = font(["InterDisplay-Bold", "Inter-Bold"], int(240 * s))
    for i in range(int(3 * fps)):
        t = i / fps; im = blob(W, H, 0.15 + 0.95 * ease(t / 1.6), rng)
        k = ease((t - 0.6) / 0.5)
        if k > 0:  # word: white with a soft vertical fade, rises 40 px
            w = Image.new("RGBA", (W, H)); text_centre(ImageDraw.Draw(w), (W / 2, H / 2 + 40 * s * (1 - k)), "Faster", big, (255, 255, 255, int(255 * k)))
            im.paste(w, (0, 0), w)
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
