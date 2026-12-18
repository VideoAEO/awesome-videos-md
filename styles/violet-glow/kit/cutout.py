import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32)
m = Image.fromarray(((a.max(axis=2) < 26) * 255).astype(np.uint8)); f = m.copy()
w, h = f.size
for xy in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,2),(2,h//2),(w-3,h//2),(w//2,h-3)]:
    if f.getpixel(xy) == 255: ImageDraw.floodfill(f, xy, 128)
bg = (np.asarray(f) == 128)
alpha = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.5))
out = im.convert('RGBA'); out.putalpha(alpha)
out.crop(alpha.point(lambda v: 255 if v > 20 else 0).getbbox()).save(dst)
