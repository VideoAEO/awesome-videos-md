"""Bounce Tiles drawing kit (2.5D fallback for Blender): a ball bounces across an isometric tile floor,
every tile it lands on lifts and glows, then cools.
python3 tiles.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = 1920, 1080, 30
REST, IND, VIO, PINK, HOT = map(np.array, [(0x1C, 0x16, 0x40), (0x40, 0x3D, 0xC2), (0x6A, 0x53, 0xD7), (0xB8, 0x4A, 0xE1), (0xFF, 0x72, 0xFF)])
N, TW, TH = 9, 120, 60  # grid size, tile width and depth on screen
BOUNCE = 0.5            # seconds per bounce (land these on the beat)

def iso(gx, gy, z=0):
    return W / 2 + (gx - gy) * TW / 2, H * 0.42 + (gx + gy) * TH / 2 - z

def heat_col(h):
    stops = [REST, IND, VIO, PINK, HOT]; h = np.clip(h, 0, 0.999) * 4; k = int(h)
    return tuple(int(c) for c in stops[k] * (1 - (h - k)) + stops[k + 1] * (h - k))

def frame(t):
    im = Image.new('RGB', (W, H), (0x14, 0x08, 0x1F)); d = ImageDraw.Draw(im)
    path = [(k % N, (k * 2) % N) for k in range(12)]  # the cells the ball lands on
    n = int(t / BOUNCE); f = (t % BOUNCE) / BOUNCE
    heat = np.zeros((N, N))
    for k in range(n + 1):
        age = t - k * BOUNCE
        if age >= 0: heat[path[k]] = max(heat[path[k]], np.exp(-age * 1.5))
    for s in range(2 * N - 1):  # back to front
        for gx in range(N):
            gy = s - gx
            if not 0 <= gy < N: continue
            h = heat[gx, gy]; z = 18 * h
            top = [iso(gx, gy, z), iso(gx + 1, gy, z), iso(gx + 1, gy + 1, z), iso(gx, gy + 1, z)]
            side = [iso(gx, gy + 1, z), iso(gx + 1, gy + 1, z), iso(gx + 1, gy + 1, -14), iso(gx, gy + 1, -14)]
            d.polygon(side, fill=tuple(int(c * 0.45) for c in heat_col(h)))
            d.polygon(top, fill=heat_col(h), outline=(0x2C, 0x26, 0x5A))
    a, b = path[n], path[n + 1]
    gx = a[0] + (b[0] - a[0]) * f + 0.5; gy = a[1] + (b[1] - a[1]) * f + 0.5
    x, y = iso(gx, gy, 18 + 160 * 4 * f * (1 - f))
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([x - 40, y - 40, x + 40, y + 40], fill=160)
    im.paste((0xE8, 0xE0, 0xFF), (0, 0), glow.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im); d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=(0xF6, 0xF2, 0xFF))
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    for i in range(3 * FPS): frame(i / FPS).save(f'{out}/{i:04d}.png')
