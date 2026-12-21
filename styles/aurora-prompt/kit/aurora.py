"""Aurora Prompt kit: the black stage with aurora light at the edges, a huge white verb that
lands from a blur, then a dark prompt box that types a line. Renders a 3 s demo:
    python3 aurora.py out/ [W H]      then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4
Adapt the words, colours and timings per video."""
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

COLS = [hexrgb(c) for c in ("#E086CC", "#6470EE", "#483E87", "#FF5FA2")]  # pink, periwinkle, indigo, hot pink

def aurora(W, H, t):
    """Four soft light blobs that drift around the frame edges; the middle stays black."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    for i, c in enumerate(COLS):
        a = t * 0.35 + i * 1.7
        cx = W * (0.5 + 0.62 * math.cos(a)); cy = H * (0.5 + 0.75 * math.sin(a * 1.3))
        r = 0.42 * max(W, H)
        g = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * (r * 0.45) ** 2)))
        img += g[..., None] * np.array(c, np.float32)
    # keep a black hole in the middle, like a lens
    hole = np.exp(-(((x - W / 2) / (W * 0.33)) ** 2 + ((y - H / 2) / (H * 0.30)) ** 2))
    img *= (1 - 0.92 * hole)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

def main():
    out, W, H = args(); s = H / 1080; fps = 30
    big = font(["InterDisplay-ExtraBold", "Inter-ExtraBold", "Inter-Bold"], int(300 * s))
    ui = font(["Inter-Regular"], int(30 * s))
    line = "I'm thinking about running ads to bring more customers"
    for i in range(int(3 * fps)):
        t = i / fps; im = aurora(W, H, t); d = ImageDraw.Draw(im)
        if t < 1.4:  # the verb lands: 112% -> 100%, blur 18 px -> 0
            k = ease(t / 0.45); w = Image.new("RGBA", (W, H)); wd = ImageDraw.Draw(w)
            text_centre(wd, (W / 2, H / 2), "Launch", big, (255, 255, 255, int(255 * k)))
            sc = 1.12 - 0.12 * k; w = w.resize((int(W * sc), int(H * sc)), Image.LANCZOS)
            w = w.crop(((w.width - W) // 2, (w.height - H) // 2, (w.width - W) // 2 + W, (w.height - H) // 2 + H))
            if k < 1: w = w.filter(ImageFilter.GaussianBlur(18 * (1 - k) * s))
            im.paste(w, (0, 0), w)
        else:  # the dark prompt box rises and types
            k = ease((t - 1.4) / 0.4); bw, bh = int(1000 * s), int(170 * s)
            x0 = (W - bw) // 2; y0 = int(H / 2 - bh / 2 + 60 * s * (1 - k))
            d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), int(36 * s), fill=(28, 28, 30), outline=(60, 60, 66), width=max(1, int(2 * s)))
            n = int(max(0, t - 1.7) * 32); txt = line[:n] + ("|" if int(t * 2) % 2 == 0 else "")
            d.text((x0 + 40 * s, y0 + 36 * s), txt if n else "Ask anything...", font=ui, fill=(235, 235, 240) if n else (130, 130, 140))
            cx, cy = x0 + bw - 60 * s, y0 + bh - 52 * s; d.ellipse((cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s), fill=(255, 255, 255))
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
