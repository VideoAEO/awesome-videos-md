"""Cut OpenArt sheets on a white background into separate transparent PNGs.
usage: cutout.py sheet.png outdir prefix [pad]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src, out, pre = sys.argv[1], sys.argv[2], sys.argv[3]
pad = int(sys.argv[4]) if len(sys.argv) > 4 else 10
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
ink = (255 - a.min(axis=2)) > 18
ink = nd.binary_opening(ink, iterations=2)
ink = nd.binary_fill_holes(nd.binary_closing(ink, iterations=6))
mask = nd.binary_dilation(ink, iterations=pad) if pad else ink
mask = nd.binary_fill_holes(mask)
lab, n = nd.label(mask)
sizes = nd.sum(mask, lab, range(1, n + 1))
os.makedirs(out, exist_ok=True)
objs = [(i + 1, s) for i, s in enumerate(sizes) if s > 0.002 * mask.size]
sl = nd.find_objects(lab)
objs.sort(key=lambda o: (sl[o[0]-1][0].start // 400, sl[o[0]-1][1].start))
for k, (i, s) in enumerate(objs, 1):
    m = (lab == i).astype(np.uint8) * 255
    alpha = Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2))
    o = im.convert('RGBA'); o.putalpha(alpha)
    ys, xs = sl[i - 1]
    o.crop((xs.start, ys.start, xs.stop, ys.stop)).save(f"{out}/{pre}-{k:02d}.png")
    print(pre, k, xs.stop - xs.start, ys.stop - ys.start)
