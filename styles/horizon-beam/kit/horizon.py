"""Horizon Beam drawing kit: night-blue stage, top beam, planet horizon arc, four-point star.
python3 horizon.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080: the star grows, settles, the horizon rises."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = 1920, 1080, 30
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
RNG = np.random.default_rng(1)

def stage(beam=1.0, horizon=1.0):
    base = np.array([0x09, 0x0B, 0x18], np.float32); edge = np.array([0x0F, 0x17, 0x34], np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)[..., None]
    img = base * (1 - r) + edge * r
    b = np.exp(-((xx - W / 2) / (W * 0.16)) ** 2) * np.clip(1 - yy / H, 0, 1) ** 1.5
    img += beam * b[..., None] * np.array([0x35, 0x75, 0xB3], np.float32) * 1.2
    cy = H + 2.4 * W - (H * 0.15) * horizon; R = 2.4 * W   # huge planet, top edge near the bottom of the frame
    dist = np.sqrt((xx - W / 2) ** 2 + (yy - cy) ** 2) - R
    rim = np.exp(-(dist / 3) ** 2) + 0.5 * np.exp(-np.clip(-dist, 0, None) / 60) * (dist < 0)
    img += horizon * rim[..., None] * np.array([0x4B, 0x93, 0xE1], np.float32)
    img *= np.where(dist > 0, 0.25, 1.0)[..., None] * horizon + (1 - horizon)
    img += RNG.normal(0, 1.5, img.shape[:2])[..., None]  # 1% grain against banding
    return img

def star(size):
    im = Image.new('L', (size * 4, size * 4), 0); d = ImageDraw.Draw(im); c = size * 2
    pts = []
    for k in range(4):  # concave four-point star
        a = np.pi / 2 * k
        pts += [(c + size * np.cos(a), c + size * np.sin(a)), (c + size * 0.22 * np.cos(a + np.pi / 4), c + size * 0.22 * np.sin(a + np.pi / 4))]
    d.polygon(pts, fill=255)
    return im

def frame(t):
    img = stage(beam=0.8 + 0.2 * min(t, 1), horizon=min(1, max(0, (t - 1.2) / 1.2)))
    size = int(80 * min(1, t / 0.5) ** 0.5) + 1
    s = star(size); glow = np.array(s.filter(ImageFilter.GaussianBlur(size * 0.5)), np.float32) / 255
    core = np.array(s, np.float32) / 255
    x0, y0 = W // 2 - 2 * size, int(H * 0.45) - 2 * size
    sl = (slice(y0, y0 + 4 * size), slice(x0, x0 + 4 * size))
    img[sl] += glow[..., None] * np.array([0x79, 0xA1, 0xE3]) * 1.2
    img[sl] = img[sl] * (1 - core[..., None]) + 255 * core[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    for i in range(3 * FPS): frame(i / FPS).save(f'{out}/{i:04d}.png')
