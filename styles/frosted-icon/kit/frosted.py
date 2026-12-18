"""Frosted Icon drawing kit: lavender-white page, words that blur up one at a time, a code-drawn glass card.
python3 frosted.py out/  -> 90 PNG frames (3 s at 30 fps), 1920x1080."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 30
PAGE, GREY = (0xF8, 0xF7, 0xFD), (0x2B, 0x2D, 0x33)
BLUE_A, BLUE_B = np.array([0x3B, 0x8B, 0xEB]), np.array([0x8E, 0xC0, 0xFB])

def font(size):
    for n in ['Inter-Medium.ttf', 'Inter-Regular.ttf', 'DejaVuSans.ttf']:
        try: return ImageFont.truetype(n, size)
        except OSError: pass
    return ImageFont.load_default(size)

def word_layer(text, size, blue):
    f = font(size); box = f.getbbox(text); w, h = box[2] + 20, box[3] + 20
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).text((10, 10), text, font=f, fill=255)
    if blue:
        t = np.linspace(0, 1, w)[None, :, None]; rgb = (BLUE_A * (1 - t) + BLUE_B * t).repeat(h, 0).astype(np.uint8)
        col = Image.fromarray(rgb)
    else:
        col = Image.new('RGB', (w, h), GREY)
    layer = col.convert('RGBA'); layer.putalpha(mask); return layer

def blur_in(layer, p):
    """p 0..1: blur 12 px -> 0, opacity 40% -> 100%, rise 6 px."""
    p = min(max(p, 0), 1); e = 1 - (1 - p) ** 3
    l = layer.filter(ImageFilter.GaussianBlur(12 * (1 - e))) if e < 1 else layer
    a = np.array(l); a[..., 3] = (a[..., 3] * (0.4 + 0.6 * e)).astype(np.uint8)
    return Image.fromarray(a), int(6 * (1 - e))

def glass_card(size=180):
    im = Image.new('RGBA', (size + 60, size + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 40, 30 + size, 40 + size], 36, fill=(0x6E, 0x9E, 0xE6, 70))
    im = im.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, 30 + size, 30 + size], 36, fill=(0xAA, 0xCA, 0xF5, 210), outline=(255, 255, 255, 230), width=4)
    d.rounded_rectangle([60, 50, 30 + size - 30, 110], 10, fill=(255, 255, 255, 235))
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    words = [('Any', True, 0.0), ('language', False, 0.6), ('Instantly', True, 1.4)]
    layers = [(word_layer(t, 64, b), s) for t, b, s in words]; card = glass_card()
    for i in range(3 * FPS):
        t = i / FPS; im = Image.new('RGBA', (W, H), PAGE + (255,))
        x = 420
        for k, (l, s) in enumerate(layers):
            if k == 2:
                if t > 1.0:
                    c = card.resize((int(card.width * min(1, (t - 1) * 3)),) * 2) if t < 1.33 else card
                    im.alpha_composite(c, (x + 120 - c.width // 2, H // 2 - c.height // 2 - 10 + int(6 * np.sin(t * 2))))
                x += 260
            if t >= s:
                lw, dy = blur_in(l, (t - s) / 0.33)
                im.alpha_composite(lw, (x, H // 2 - l.height // 2 + dy))
            x += l.width + 30
        im.convert('RGB').save(f'{out}/{i:04d}.png')
