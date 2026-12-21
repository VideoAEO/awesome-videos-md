"""Ripple Pill drawing kit: a blue pill counter wrapped in concentric ripples on white.
python3 ripple.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080: the ripples push out and the number counts up."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
WHITE, BLUE, LIGHT = (0xFE, 0xFE, 0xFE), np.array([0x18, 0x71, 0xE5]), np.array([0x54, 0xA0, 0xEB])

def font(size):
    for n in ['Inter-SemiBold.ttf', 'Inter-Medium.ttf', 'DejaVuSans-Bold.ttf']:
        try: return ImageFont.truetype(n, size)
        except OSError: pass
    return ImageFont.load_default(size)

def pill(d, cx, cy, w, h, col):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], h / 2, fill=tuple(int(c) for c in col))

def frame(t, values):
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    cx, cy = W // 2, H // 2; grow = 1 - np.exp(-t * 4)
    for k in range(6, 0, -1):  # rings from outside in, palest outside
        p = k / 6; s = 1 + p * 1.1 * grow
        col = LIGHT * (1 - p) + np.array([0xE9, 0xF2, 0xFC]) * p
        pill(d, cx, cy, 560 * s + 120 * p, 140 * s + 120 * p, col)
    pill(d, cx, cy, 560, 140, BLUE)
    v = values[min(int(t / 0.8), len(values) - 1)]
    d.text((cx, cy), f"{v:,}+", font=font(72), fill=WHITE, anchor='mm')
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    for i in range(3 * FPS): frame(i / FPS, [15267, 16267, 17000, 17000]).save(f'{out}/{i:04d}.png')
