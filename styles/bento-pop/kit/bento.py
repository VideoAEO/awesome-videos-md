"""Bento Pop kit: an electric violet gradient stage where rounded UI tiles spring in one after
another into a bento grid, the biggest tile holding one bold verb. Renders a 3 s demo:
    python3 bento.py out/ [W H]   then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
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

V1, V2 = np.array(hexrgb("#4411B8"), np.float32), np.array(hexrgb("#8A56E8"), np.float32)
LILAC = hexrgb("#D9CCFA"); WHITE = (255, 255, 255); LIME = hexrgb("#D7F96B"); INK = hexrgb("#2A0F7A")

def stage(W, H):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); m = np.clip((x / W * 0.6 + y / H * 0.4), 0, 1)[..., None]
    return Image.fromarray((V1 * (1 - m) + V2 * m).astype(np.uint8))

def main():
    out, W, H = args(); s = H / 1080; fps = 30; bg = stage(W, H)
    big = font(["InterDisplay-Bold", "Inter-Bold"], int(150 * s)); sm = font(["Inter-Medium"], int(30 * s))
    g = 24 * s; cw, ch = (W - 5 * g) / 4, (H - 4 * g) / 3
    tiles = [((1, 0, 2, 2), WHITE, "Edit"), ((0, 0, 1, 1), LILAC, ""), ((0, 1, 1, 1), LIME, "Share"), ((3, 0, 1, 1), LILAC, ""),
             ((3, 1, 1, 1), WHITE, "+98%"), ((0, 2, 2, 1), LILAC, ""), ((2, 2, 1, 1), LIME, ""), ((3, 2, 1, 1), WHITE, "Live")]
    for i in range(int(3 * fps)):
        t = i / fps; im = bg.copy(); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
        for n, ((c, r, w, h), col, label) in enumerate(tiles):
            k = spring((t - n * 0.12) / 0.45)
            if t < n * 0.12: continue
            x0, y0 = g + c * (cw + g), g + r * (ch + g); x1, y1 = x0 + w * cw + (w - 1) * g, y0 + h * ch + (h - 1) * g
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; sc = max(k, 0.01)
            box = (cx - (cx - x0) * sc, cy - (cy - y0) * sc, cx + (x1 - cx) * sc, cy + (y1 - cy) * sc)
            d.rounded_rectangle(box, 28 * s * sc, fill=col)
            if label and k > 0.6:
                text_centre(d, (cx, cy), label, big if n == 0 else sm, INK)
        im.paste(lay, (0, 0), lay); im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
