"""Clean the person mattes: keep the largest blob, and add the laptop lid (pale grey, close to the studio grey,
which the matting model only half finds) as a solid convex shape found by brightness near her hands."""
import os, sys, numpy as np, cv2
from PIL import Image
src, mdir, dst = sys.argv[1:4]; os.makedirs(dst, exist_ok=True)
for f in sorted(os.listdir(mdir)):
    im = cv2.GaussianBlur(np.array(Image.open(os.path.join(src, f)).convert('L')).astype(np.float32), (7, 7), 0)
    m = np.array(Image.open(os.path.join(mdir, f))).astype(np.float32) / 255
    m = np.clip((m - 70 / 255) / (110 / 255), 0, 1); m = m * m * (3 - 2 * m)
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.5).astype(np.uint8))
    if n > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((15, 15), np.uint8))
        m *= keep
    x0, x1, y0, y1 = 980, 1260, 330, 520
    bg = np.median(im[y0:y1, 1300:1400])
    lid = ((im[y0:y1, x0:x1] > bg + 7) & (im[y0:y1, x0:x1] < 250)).astype(np.uint8)
    lid = cv2.morphologyEx(lid, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(lid)
    if n > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        sel = (lab == big)
        bx = st[big]; sel |= (m[y0:y1, x0:x1] > 0.2) & (np.arange(x1 - x0)[None, :] >= bx[0]) \
            & (np.arange(y1 - y0)[:, None] <= bx[1] + bx[3])
        pts = np.column_stack(np.nonzero(sel)[::-1]).astype(np.int32)
        hull = cv2.convexHull(pts)
        L = np.zeros_like(lid); cv2.fillConvexPoly(L, hull, 1)
        L = cv2.GaussianBlur(L.astype(np.float32), (5, 5), 0)
        m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], L)
    Image.fromarray((m * 255).astype(np.uint8)).save(os.path.join(dst, f))
print('ok')
