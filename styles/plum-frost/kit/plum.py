"""Plum Frost drawing kit: the plum stage with neon rings and a counter, then a flash to the icy stage.
python3 plum.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
RNG = np.random.default_rng(5)
MAGENTA, VIOLET, INDIGO = np.array([0xE2, 0x18, 0xEB]), np.array([0xB6, 0xAE, 0xF6]), (0x3A, 0x3F, 0xD8)

def font(size):
    for n in ['Poppins-Medium.ttf', 'DejaVuSans-Bold.ttf']:
        try: return ImageFont.truetype(n, size)
        except OSError: pass
    return ImageFont.load_default(size)

def plum_stage():
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)[..., None] * 1.6
    return np.array([0x46, 0x00, 0x94], np.float32) * (1 - np.clip(r, 0, 1)) + np.array([0x1A, 0x07, 0x5B], np.float32) * np.clip(r, 0, 1)

def rings(img, t):
    d = np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2)
    for k in range(5):
        r = 120 + k * 70 + 25 * np.sin(t * 4 - k)  # pulse outward
        col = MAGENTA if k % 2 == 0 else VIOLET * 0.8
        img += np.exp(-((d - r) / 7) ** 2)[..., None] * col * (1 - k * 0.12)

def ice_stage():
    t = (yy / H)[..., None]
    return np.array([0xE1, 0xF5, 0xFE], np.float32) * (1 - t) + np.array([0xD7, 0xEB, 0xF4], np.float32) * t

def frame(t, values):
    if t < 2.2:
        img = plum_stage(); rings(img, t)
        img += RNG.normal(0, 1.5, (H, W))[..., None]
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        v = values[min(int(t / 0.7), len(values) - 1)]
        ImageDraw.Draw(im).text((W // 2, H // 2), str(v), font=font(64), fill=(255, 255, 255), anchor='mm')
        if t > 2.0:  # white flash into the next stage
            a = (t - 2.0) / 0.2; im = Image.blend(im, Image.new('RGB', (W, H), (255, 255, 255)), a)
        return im
    im = Image.fromarray(ice_stage().astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((W // 2 + 30, H // 2), 'Your product', font=font(48), fill=INDIGO, anchor='mm')
    sx, sy, s = W // 2 - 230, H // 2, 26  # blue four-point star mark
    d.polygon([(sx, sy - s), (sx + 6, sy - 6), (sx + s, sy), (sx + 6, sy + 6), (sx, sy + s), (sx - 6, sy + 6), (sx - s, sy), (sx - 6, sy - 6)], fill=INDIGO)
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    for i in range(3 * FPS): frame(i / FPS, [152, 216, 281, 281]).save(f'{out}/{i:04d}.png')
