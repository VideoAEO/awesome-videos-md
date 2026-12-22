"""Sit a cut-out vehicle IN the clouds and save the still that a video clip starts from.
python3 place.py <sky.jpg> <vehicle.png> <out.png> <x,y,width> [<x,y,width> ...]
x = centre of the vehicle, y = its lowest point, in pixels of a 1920x1080 frame. List the far ones first."""
import sys
import cv2
import numpy as np

sky, vehicle, out, places = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
bg = cv2.imread(sky)
k = max(1920 / bg.shape[1], 1080 / bg.shape[0])
bg = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
y0, x0 = (bg.shape[0] - 1080) // 2, (bg.shape[1] - 1920) // 2
bg = bg[y0:y0 + 1080, x0:x0 + 1920].astype(np.float32)
cut = cv2.imread(vehicle, cv2.IMREAD_UNCHANGED).astype(np.float32)
SINK = .035        # how much of its height is under the cloud
LIGHT = (.92, .91, 1.05)  # blue, green, red: match the sky's light

for p in places:
    cx, base, w = (int(v) for v in p.split(','))
    h = int(w * cut.shape[0] / cut.shape[1])
    v = cv2.resize(cut, (w, h), interpolation=cv2.INTER_AREA)
    x, y = cx - w // 2, base - h
    alpha, col = v[..., 3:] / 255, np.clip(v[..., :3] * np.array(LIGHT), 0, 255)
    patch = bg[y:y + h, x:x + w]
    # a ragged waterline that follows the cloud's own light and dark
    g = cv2.GaussianBlur(cv2.cvtColor(patch.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), max(1, w * .012))
    g = (g - g.mean()) / (g.std() + 1)
    keep = np.clip((1 - SINK + g * .007 - np.arange(h)[:, None] / h) / .03, 0, 1)[..., None]
    # a soft shadow on the cloud
    s = np.zeros(bg.shape[:2], np.float32)
    cv2.ellipse(s, (cx, int(base - h * SINK * .6)), (int(w * .5), int(w * .055)), 0, 0, 360, 1, -1)
    bg *= 1 - .3 * cv2.GaussianBlur(s, (0, 0), w * .035)[..., None]
    patch = bg[y:y + h, x:x + w]
    bg[y:y + h, x:x + w] = patch * (1 - alpha * keep) + col * alpha * keep
cv2.imwrite(out, bg.clip(0, 255).astype(np.uint8))
