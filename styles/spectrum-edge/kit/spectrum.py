"""Spectrum Edge kit: a near-black stage and one rounded search field whose outline is traced by
a travelling band of spectrum light (blue, green, yellow, red) with a soft glow, while a question
types inside. Renders a 3 s demo:  python3 spectrum.py out/ [W H]   then  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4"""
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

BG = hexrgb("#0A0A0A"); FIELD = hexrgb("#000000"); STOPS = [hexrgb(c) for c in ("#3B82F6", "#22C55E", "#FACC15", "#EF4444", "#3B82F6")]

def spec(u):  # u 0..1 around the spectrum
    u = (u % 1) * (len(STOPS) - 1); i = int(u); f = u - i; a, b = STOPS[i], STOPS[i + 1]
    return tuple(int(a[q] + (b[q] - a[q]) * f) for q in range(3))

def pill_points(x0, y0, x1, y1, r, n=600):
    """Points evenly round a rounded rectangle, clockwise from the top middle."""
    pts = []; w, h = x1 - x0 - 2 * r, y1 - y0 - 2 * r; per = 2 * w + 2 * h + 2 * math.pi * r
    for k in range(n):
        L = k / n * per; segs = [w / 2, math.pi * r / 2, h, math.pi * r / 2, w, math.pi * r / 2, h, math.pi * r / 2, w / 2]
        j = 0
        while L > segs[j]: L -= segs[j]; j += 1
        if j == 0: p = (x0 + r + w / 2 + L, y0)
        elif j == 8: p = (x0 + r + L, y0)
        elif j in (2, 6): p = ((x1 if j == 2 else x0), (y0 + r + L if j == 2 else y1 - r - L))
        elif j == 4: p = (x1 - r - L, y1)
        else:
            c = {1: (x1 - r, y0 + r, -90), 3: (x1 - r, y1 - r, 0), 5: (x0 + r, y1 - r, 90), 7: (x0 + r, y0 + r, 180)}[j]
            a = math.radians(c[2] + L / r * 180 / math.pi); p = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
        pts.append(p)
    return pts

def main():
    out, W, H = args(); s = H / 1080; fps = 30; f = font(["Inter-Regular"], int(30 * s))
    bw, bh = 900 * s, 150 * s; x0, y0 = (W - bw) / 2, (H - bh) / 2; pts = pill_points(x0, y0, x0 + bw, y0 + bh, 40 * s)
    q = "things to do this weekend with friends who love music"
    for i in range(int(3 * fps)):
        t = i / fps; glow = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(glow)
        head = (t / 1.8) % 1; n = len(pts)
        for k in range(n):  # a band about 45% of the outline long, brightest at its head
            u = (k / n - head) % 1
            if u > 0.45: continue
            a = 1 - u / 0.45; c = tuple(int(v * a) for v in spec(k / n + t * 0.2)); x, y = pts[k]
            gd.ellipse((x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s), fill=c)
        halo = glow.filter(ImageFilter.GaussianBlur(28 * s))
        im = Image.fromarray(np.clip(np.array(halo, np.int16) * 2 + np.array(Image.new("RGB", (W, H), BG), np.int16), 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 40 * s, fill=FIELD)
        im = Image.fromarray(np.maximum(np.array(im), np.array(glow.filter(ImageFilter.GaussianBlur(1.5 * s))))); d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0 + 3 * s, y0 + 3 * s, x0 + bw - 3 * s, y0 + bh - 3 * s), 37 * s, fill=FIELD)
        n_ch = int(max(0, t - 0.4) * 26)
        d.text((x0 + 40 * s, y0 + 34 * s), (q[:n_ch] + "|") if n_ch else "Ask anything", font=f, fill=(236, 236, 240) if n_ch else (120, 120, 128))
        im.save(f"{out}/{i:04d}.png")

if __name__ == "__main__":
    main()
