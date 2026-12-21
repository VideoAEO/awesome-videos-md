"""Render the White Studio preview frames (24 fps, 1920x1080) into OUT/%04d.png.

Inputs (frames already extracted): /tmp/ws/wide/ (+ mattes /tmp/ws/widem/), /tmp/ws/over/, /tmp/ws/filled/.
Run: python3 render.py OUT [start end]   (frame range, for parallel renders)
"""
import os, sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ws import *

FPS = 24
T = dict(s1=0.0, s2=4.8, s3=8.8, s4=11.2, s5=13.7, end=15.4)
TYPE_START = 0.25          # typing begins
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N = int(T["end"] * FPS)
a0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
a1 = int(sys.argv[3]) if len(sys.argv) > 3 else N

def clipframe(d, i):
    fs = sorted(os.listdir(d)); return Image.open(os.path.join(d, fs[min(i, len(fs) - 1)])).convert("RGB")

def matte(i):
    """Person matte, averaged with its neighbours so the letter edges don't flicker."""
    fs = sorted(os.listdir("/tmp/ws/widem2")); ms = []
    for j in (i - 1, i, i + 1):
        j = min(max(j, 0), len(fs) - 1); ms.append(np.asarray(Image.open(os.path.join("/tmp/ws/widem2", fs[j])), np.float32))
    m = sum(ms) / 3
    return Image.fromarray(np.clip(m, 0, 255).astype(np.uint8))

QUADS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "quads.json")))
raw = Image.open(os.path.join(OBJ, "person-filled-raw.png")).convert("RGB")
boxes = [(0, 72, 459, 316), (516, 215, 917, 428), (1864, 215, 2294, 444),
         (2322, 415, 2724, 629), (918, 1003, 1261, 1185), (1878, 674, 2294, 895)]
tiles = [raw.crop(b) for b in boxes]
glaze_src = dim(Image.open(os.path.join(OBJ, "glaze-raw.png")).convert("RGB"))
_page = {}

def frame(n):
    t = n / FPS
    if t < T["s2"]:                                   # 1+2: words type in behind her
        i = n + 12                                    # skip the first 0.5 s of the clip
        # (Veo clips carry 4 px black bars top and bottom: every push starts at 1.02 to crop them)
        bg = clipframe("/tmp/ws/wide", i)
        img = behind(bg, type_layer(t - TYPE_START), matte(i))
        return push(img, t, T["s2"], 1.02, 1.045, 0.5, 0.5)
    if t < T["s3"]:                                   # 3: over the shoulder, page builds
        lt = t - T["s2"]; i = int(lt * FPS)
        bg = clipframe("/tmp/ws/over", i)
        k = round(ease(min(lt / 3.0, 1.0)) * 60) / 60       # 60 page states, each drawn once
        if k not in _page: _page[k] = shop_page(k, tiles)
        img = map_screen(bg, _page[k], QUADS[min(i, len(QUADS) - 1)])
        return push(img, lt, T["s3"] - T["s2"], 1.02, 1.065, 0.62, 0.45)
    if t < T["s4"]:                                   # 4: filled studio
        lt = t - T["s3"]; i = int(lt * FPS) + 38
        return push(clipframe("/tmp/ws/filled", i), lt, T["s4"] - T["s3"], 1.02, 1.05, 0.5, 0.45)
    # 5+6: glaze drifting sideways under the closing line, then the wordmark
    lt = t - T["s4"]
    g = push(glaze_src, lt, T["end"] - T["s4"], 1.12, 1.12, 0.5, 0.5, dx=-0.045)
    if t < T["s5"]:
        a = ease((lt - 0.15) / 0.35)
        return centre_line(g, CLOSING, alpha=a, rise=int(14 * (1 - a)))
    a = ease((t - T["s5"]) / 0.3)
    return wordmark(g, alpha=a)

for n in range(a0, a1):
    frame(n).save(os.path.join(OUT, f"{n:04d}.png"))
print("frames", a0, a1)
