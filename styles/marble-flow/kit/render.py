"""Render the preview frames in parallel, with a little motion blur (4 sub-frames).
usage: render.py outdir [fps] [workers]"""
import os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import mf
OUT = sys.argv[1]; FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 30
WORK = int(sys.argv[3]) if len(sys.argv) > 3 else 4
N = int(round(mf.T["end"] * FPS))
SUB = [k / (6 * FPS) for k in (-1.5, -0.5, 0.5, 1.5)]
def one(n):
    t = n / FPS
    acc = None
    for d in SUB:
        a = np.asarray(mf.frame(max(0.0, t + d)), np.float32)
        acc = a if acc is None else acc + a
    Image.fromarray((acc / len(SUB)).astype(np.uint8)).save(f"{OUT}/{n:04d}.png", compress_level=1)
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(WORK) as p:
        for i, _ in enumerate(p.imap_unordered(one, range(N), chunksize=4)):
            pass
    print("frames", N)
