"""Eclipse Orbit drawing kit: additive hot-pink glows on pure black, an orbit ring and planets.
python3 eclipse.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080: planets fly in and settle on their orbits."""
import os, sys
import numpy as np
from PIL import Image
W, H, FPS = 1920, 1080, 30
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
CORE, MID, EDGE = np.array([0xED, 0xAB, 0xAA]), np.array([0xC5, 0x5B, 0x79]), np.array([0x64, 0x05, 0x2C])
PLANETS = [np.array(c) for c in [(0xF0, 0x6A, 0x8E), (0x3F, 0xB3, 0xF0), (0x9A, 0x7B, 0xF0), (0xF2, 0x90, 0x7A)]]
RNG = np.random.default_rng(3)

def ring_glow(img, cx, cy, r, width):
    d = np.abs(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) - r)
    for col, w, a in [(EDGE, width * 2.2, 0.9), (MID, width, 1.0), (CORE, width * 0.35, 0.8)]:
        img += a * np.exp(-(d / w) ** 2)[..., None] * col

def orbit_line(img, cx, cy, r):
    d = np.abs(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) - r)
    img += (np.exp(-(d / 0.8) ** 2) * 150)[..., None]

def planet(img, x, y, r, col):
    d2 = ((xx - x) ** 2 + (yy - y) ** 2) / r ** 2
    m = np.clip(1 - d2, 0, 1) ** 0.15
    shade = np.clip(1.1 - (yy - (y - r)) / (2 * r) * 0.6, 0.4, 1.1)[..., None]
    img[:] = img * (1 - m[..., None]) + (col * shade) * m[..., None]

def frame(t):
    img = np.zeros((H, W, 3), np.float32); cx, cy = W * 0.42, H * 0.5
    ring_glow(img, cx, cy, 190, 55)
    radii = [330, 400, 470, 540]
    for r in radii: orbit_line(img, cx, cy, r)
    for k, (r, col) in enumerate(zip(radii, PLANETS)):
        p = np.clip((t - 0.25 * k) / 1.2, 0, 1); e = 1 - (1 - p) ** 3
        ang = -0.05 + 0.25 * (1 - e) + 0.06 * t
        x = cx + r * np.cos(ang) + (1 - e) * 900; y = cy + r * np.sin(ang) - (1 - e) * 200
        if p > 0: planet(img, x, y, 26, col)
    img += RNG.normal(0, 1.5, (H, W))[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    for i in range(3 * FPS): frame(i / FPS).save(f'{out}/{i:04d}.png')
