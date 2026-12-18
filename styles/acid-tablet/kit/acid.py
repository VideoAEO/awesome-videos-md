"""Acid Tablet drawing kit: lime/black/red pages, a black tablet, a counter that steps on the beat.
python3 acid.py out/  -> 90 PNG frames (3 s at 30 fps), 1080x1920."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
LIME, BLACK, RED, BEZEL = (0xDB, 0xFF, 0x0A), (1, 0, 2), (0xF5, 0x31, 0x2A), (0x2A, 0x2A, 0x2E)
BEAT = 60 / 112 / 2  # half beats at 112 bpm

def font(names, size):
    for n in names:
        try: return ImageFont.truetype(n, size)
        except OSError: pass
    return ImageFont.load_default(size)

MONO = ['SpaceMono-Regular.ttf', 'DejaVuSansMono.ttf']
HEAVY = ['ArchivoBlack-Regular.ttf', 'Inter-Black.ttf', 'DejaVuSans-Bold.ttf']

def tablet(d, cx, cy, w):
    h = int(w * 1.38); r = int(w * 0.04)
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], r, fill=BLACK, outline=BEZEL, width=max(4, w // 60))
    return cx - w // 2, cy - h // 2, w, h

def frame(i, values):
    beat = int(i / FPS / BEAT)
    page = [LIME, LIME, BLACK, LIME, BLACK, LIME][beat % 6]
    im = Image.new('RGB', (W, H), page); d = ImageDraw.Draw(im)
    v = values[min(beat, len(values) - 1)]
    if page == LIME:  # giant numeral bleeding off the edge
        d.text((-180, 1100), str(v)[-1], font=font(HEAVY, 900), fill=BLACK)
    w = int(W * (0.70 + 0.05 * ((beat * 7) % 3 - 1)))  # tablet jumps on the beat, holds still
    x, y, tw, th = tablet(d, W // 2, H // 2 - 60, w)
    if beat % 3 == 2:  # red silhouette tile
        d.rectangle([x + tw * .2, y + th * .3, x + tw * .8, y + th * .6], fill=RED)
        d.ellipse([x + tw * .38, y + th * .33, x + tw * .62, y + th * .58], fill=BLACK)
    else:  # lime counter block
        bx, by = x + tw * .15, y + th * .3
        d.rectangle([bx, by, bx + tw * .55, by + th * .22], fill=LIME)
        f = font(MONO, 120)
        d.text((bx + 10, by + th * .22), f"{v}%", font=f, fill=BLACK, anchor='ls')
    d.text((W // 2, H - 90), str(values[-1]), font=font(HEAVY, 50), fill=(90, 90, 90) if page == BLACK else (150, 170, 30), anchor='mm')
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; os.makedirs(out, exist_ok=True)
    vals = [4, 84, 98, 104, 107, 108, 106, 94, 6, 1, 1, 1]
    for i in range(3 * FPS): frame(i, vals).save(f'{out}/{i:04d}.png')
