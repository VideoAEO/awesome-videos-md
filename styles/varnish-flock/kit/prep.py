"""Cut the museum pictures into layers. Run once: python3 prep.py  -> layers/*.npy|png
Every source picture is a National Gallery of Art open-access image (public domain, CC0)."""
import cv2, numpy as np, os
from scipy.interpolate import splprep, splev
os.makedirs('layers', exist_ok=True); rng = np.random.default_rng(4)
rd = lambda n: cv2.imread(f'art/{n}.jpg')
def save(n, rgb, a): cv2.imwrite(f'layers/{n}.png', np.dstack([rgb, np.clip(a, 0, 255).astype(np.uint8)]))
def spline(pts, n=900, s=0):
    p = np.array(pts, float); p = np.vstack([p, p[:1]])
    tck, _ = splprep(p.T, s=s, per=True, k=3); return np.array(splev(np.linspace(0, 1, n), tck)).T
def mask(shape, pts, ss=4):
    m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m

# 1. the hayfield -------------------------------------------------------------
F = rd('field'); H, W = F.shape[:2]; k = 4000 / 1900; yo = 700
P = lambda pts: [(x * k, y * 1262 / 600 + yo) for x, y in pts]
def cut(name, poly, box, feather=1.6):
    x0, y0, x1, y1 = [int(v) for v in (box[0] * k, box[1] * 2.1033 + yo, box[2] * k, box[3] * 2.1033 + yo)]
    m = mask((H, W), P(poly)); gm = np.full((H, W), cv2.GC_BGD, np.uint8)
    e1 = cv2.erode(m, np.ones((25, 25))); d1 = cv2.dilate(m, np.ones((17, 17)))
    gm[d1 > 0] = cv2.GC_PR_FGD; gm[e1 > 0] = cv2.GC_FGD
    c = F[y0:y1, x0:x1]; g = gm[y0:y1, x0:x1].copy(); cv2.grabCut(c, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    a = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(lab == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3))), (0, 0), feather); save(name, c, a)
stack = [(1174, 150), (1205, 172), (1235, 205), (1252, 240), (1268, 278), (1272, 305), (1262, 332), (1180, 333), (1092, 330), (1070, 300), (1074, 270), (1086, 232), (1110, 190), (1140, 165)]
cut('stack', stack, (1055, 130, 1290, 342))
cut('stack2', [(1447, 200), (1468, 213), (1485, 232), (1488, 255), (1480, 264), (1415, 264), (1408, 245), (1415, 222), (1430, 208)], (1398, 190, 1500, 272), 1.0)
# clean plate: cover the stacks with meadow taken from beside them
G = F.copy().astype(np.float32)
def patch(x0, y0, x1, y1, dx, dy=0, f=26):
    X0, X1 = int(x0 * k), int(x1 * k); Y0, Y1 = int(y0 * 2.1033 + yo), int(y1 * 2.1033 + yo); d = int(dx * k); e = int(dy * 2.1)
    m = np.zeros((H, W), np.float32); m[Y0:Y1, X0:X1] = 1; m = cv2.GaussianBlur(m, (0, 0), f)[..., None]
    G[:] = G * (1 - m) + np.roll(F, (-e, -d), (0, 1)).astype(np.float32) * m
patch(1040, 120, 1300, 350, -270); patch(1390, 185, 1510, 275, 130)
patch(1345, 385, 1560, 440, 220, 4); patch(1470, 520, 1740, 600, -520)
hor = int(212 * 2.1033 + yo)                        # the sea line
sky = G[:hor - 6].copy(); sky = cv2.resize(sky, (4000, 1300), interpolation=cv2.INTER_CUBIC)
# paint the trees out of the sky layer
sk = np.clip(sky, 0, 255).astype(np.uint8); L = sk[:, :820][:, ::-1]; src = sk[:, 820:1640]
mm = np.zeros((1300, 4000), np.float32); mm[620:, :760] = 1; mm = cv2.GaussianBlur(mm, (0, 0), 45)[..., None]
rep = sk.copy(); rep[:, :820] = src[:, ::-1]; sk = (sk * (1 - mm) + rep * mm).astype(np.uint8)
up = cv2.GaussianBlur(sk[::-1], (0, 0), 3).astype(np.float32); sk2 = np.vstack([up, sk.astype(np.float32)])     # more sky above, paler and more lilac the higher you go
r_ = np.clip((1500 - np.arange(2600)) / 1500, 0, 1)[:, None, None]; g_ = sk2.mean(2, keepdims=True); sk2 = sk2 * (1 - .8 * r_) + (g_ * .55 + 88) * np.array([1.07, .985, 1.0]) * .8 * r_
cv2.imwrite('layers/sky.png', sk2.clip(0, 255))
g = np.clip(G, 0, 255).astype(np.uint8)
wood = g[int(yo):int(yo + 520), 0:900]
hsv = cv2.cvtColor(wood, cv2.COLOR_BGR2HSV); dark = cv2.GaussianBlur(cv2.cvtColor(wood, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
a = np.clip((118 - dark.astype(np.float32)) * 9, 0, 255); a[452:] = 255; a[:, 690:] *= np.clip((900 - np.arange(690, 900)) / 210, 0, 1) if True else 1
save('trees', wood, a)
def band(name, y0, y1, amp, seed, f=5):          # a strip of ground with a soft wavy top edge
    r = np.random.default_rng(seed); x = np.arange(W); e = sum(r.uniform(.3, 1) * np.sin(x / W * 2 * np.pi * n + r.uniform(0, 6)) for n in (2, 3, 5, 9, 17)) * amp / 2.4
    e += cv2.GaussianBlur(r.normal(0, 1, (1, W)).astype(np.float32), (0, 0), 3)[0] * 9
    Y = np.arange(y0, y1)[:, None]; a = np.clip((Y - (y0 + amp + 14 + e[None])) / f, 0, 1) * 255; save(name, g[y0:y1], a)
band('land0', hor - 14, hor + 330, 0, 1, 3); band('land1', 1262, 1600, 13, 2); band('land2', 1420, 1760, 22, 3); band('land3', 1580, H, 30, 4)

# 2. clouds from the second painting ------------------------------------------
C = rd('clouds'); hsv = cv2.cvtColor(C, cv2.COLOR_BGR2HSV).astype(np.float32)
sat, val = cv2.GaussianBlur(hsv[..., 1], (0, 0), 7), cv2.GaussianBlur(hsv[..., 2], (0, 0), 7)
soft = np.clip((112 - sat) / 45, 0, 1)
def fbm(h, w, base, seed):                       # billowy noise: round puffs with creases between them
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); amp = 1
    for i in range(5):
        c = max(6, int(base / 2 ** i)); g = r.normal(0, 1, (h // c + 4, w // c + 4)).astype(np.float32); n = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); o += (.62 - np.abs(n)) * amp; amp *= .55
    return o
def cloud(name, pts):
    q = np.array([(x * 4000 / 476, y * 2333 / 277) for x, y in pts]); lo_, hi_ = q.min(0), q.max(0); x, y = [int(max(0, v - 90)) for v in lo_]; w, h = [int(v + 180) for v in hi_ - lo_]
    c = C[y:y+h, x:x+w].astype(np.float32); h, w = c.shape[:2]; m = mask((h, w), spline(q - [x, y])); m = cv2.GaussianBlur(m, (0, 0), 62).astype(np.float32) / 255
    n = fbm(h, w, 190, len(pts) * 7 + w); a = np.clip((m + n * .17 - .50) * 4.2, 0, 1); a = cv2.GaussianBlur(a, (0, 0), 2.2) * np.clip((m - .06) * 6, 0, 1)
    gy = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; lo, hi = np.percentile(gy, [6, 97]); t = np.clip((gy - lo) / (hi - lo), 0, 1)
    up = np.linspace(1, 0, h, dtype=np.float32)[:, None]; t = np.clip(t * .74 + .20 * up + .06 + n * .08, 0, 1)
    lut = np.array([[188, 170, 182], [200, 196, 222], [222, 228, 246], [240, 247, 253]], np.float32)     # BGR: lilac shade to cream light
    tt = t * 3; i = np.clip(tt.astype(int), 0, 2); fr = (tt - i)[..., None]; save(name, (lut[i] * (1 - fr) + lut[i + 1] * fr) * .82 + c * .18 + 4, a * 255)
cloud('cloudA', [(60, 85), (95, 72), (140, 50), (175, 38), (205, 55), (208, 85), (180, 110), (140, 118), (100, 122), (65, 110)])
cloud('cloudB', [(300, 100), (340, 78), (370, 68), (400, 80), (440, 85), (470, 110), (460, 140), (400, 150), (340, 140), (305, 125)])
cloud('cloudC', [(120, 160), (160, 145), (200, 150), (250, 135), (290, 125), (310, 145), (280, 165), (210, 175), (150, 180)])

# 3. creatures, white on black ------------------------------------------------
def crop(src, box, name, ref=476, keep=None, tint=None):
    I = rd(src); s = I.shape[1] / ref; x0, y0, x1, y1 = [int(v * s) for v in box]; c = cv2.GaussianBlur(I[y0:y1, x0:x1], (0, 0), .7)
    gy = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32); lo, hi = np.percentile(gy, [3, 88]); ink = np.clip((hi - 14 - gy) / (hi - 14 - lo), 0, 1)
    body = (cv2.GaussianBlur(ink, (0, 0), 5) > .10).astype(np.uint8); body = cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((21, 21)))
    ff = np.pad(1 - body, 1, constant_values=1).astype(np.uint8); cv2.floodFill(ff, None, (0, 0), 2); body = (ff[1:-1, 1:-1] != 2).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(body); body = (lab == 1 + st[1:, 4].argmax()).astype(np.float32); body = cv2.GaussianBlur(cv2.erode(body, np.ones((5, 5))), (0, 0), 1.5)
    if keep: hh, ww = body.shape; body = body * mask((hh, ww), [(x * ww / keep[0], y * hh / keep[1]) for x, y in keep[2]]) / 255
    if tint is None: save(name, np.full(c.shape, (236, 240, 242), np.uint8), ink ** .8 * 255 * body)
    else:
        t = ink[..., None]; save(name, np.array(tint[0]) * (1 - t) + np.array(tint[1]) * t, body * 255)
crop('ins2', (45, 8, 430, 285), 'mothB', keep=(403, 290, [(0,0),(403,0),(403,112),(305,140),(298,205),(288,285),(240,272),(215,215),(192,215),(168,262),(110,290),(95,285),(132,215),(100,138),(0,110)])); crop('ins3', (55, 8, 432, 172), 'mothC', keep=(460, 200, [(0,0),(460,0),(460,120),(355,168),(330,200),(0,200)]))
crop('ins6', (185, 20, 460, 158), 'mothD'); crop('ins6', (18, 110, 192, 245), 'mothE'); crop('ins4', (0, 205, 184, 300), 'mothF'); crop('ins1', (112, 92, 450, 302), 'fly', keep=(460, 290, [(0,0),(460,0),(460,140),(300,160),(256,236),(222,236),(200,160),(10,150)]))
HP = (460, 232, [(0,72),(105,66),(128,14),(170,4),(200,20),(285,78),(345,76),(362,50),(400,46),(412,30),(438,8),(459,12),(459,48),(434,60),(430,118),(426,134),(446,145),(440,186),(434,216),(405,212),(386,188),(386,170),(350,164),(318,178),(312,212),(300,232),(262,232),(262,220),(284,205),(268,165),(230,150),(78,152),(40,168),(0,172)])
crop('ins1', (30, 195, 262, 312), 'hopper', keep=HP, tint=((132, 178, 176), (22, 38, 34)))
# the brass key and the weather vane, cut from their paper
def obj(src, name, thr, floor=.0):
    I = rd(src); s = I.astype(np.int32); bg = np.median(s[20:200].reshape(-1, 3), 0); lab = cv2.cvtColor(I, cv2.COLOR_BGR2LAB).astype(np.float32)
    big = cv2.GaussianBlur(lab, (0, 0), 90); d = np.abs(lab[..., 0] - cv2.medianBlur(I, 5).max(2) * 0 - 0)
    ref = np.array(cv2.cvtColor(np.uint8([[bg]]), cv2.COLOR_BGR2LAB)[0, 0], np.float32); return I, lab, ref, big
I, lab, ref, _ = obj('rooster', 'vane', 0); a = np.clip((ref[0] - 38 - cv2.GaussianBlur(lab[..., 0], (0, 0), 1.2)) * 6, 0, 255)
a[int(I.shape[0] * .9):] = 0; bw = (a > 90).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(bw, cv2.MORPH_CLOSE, np.ones((7, 7)))); keep = (l == 1 + st[1:, 4].argmax()); ff = np.pad(1 - keep.astype(np.uint8), 1, constant_values=1); hole = 1 - keep.astype(np.uint8); n2, l2, s2, _ = cv2.connectedComponentsWithStats(hole)
for q in range(1, n2):
    if s2[q, 4] < 60000 and s2[q, 1] > I.shape[0] * .3: a[l2 == q] = 255; keep[l2 == q] = True
a = a * keep
x, y, w, h = cv2.boundingRect(keep.astype(np.uint8)); save('vane', (I[y:y+h, x:x+w] * .62 + np.array([20, 14, 10])).clip(0, 255), cv2.GaussianBlur(a.astype(np.float32), (0, 0), .8)[y:y+h, x:x+w])
I = rd('key'); s = I.shape[1] / 476; c = I[int(105*s):int(222*s), int(100*s):int(382*s)]; gy = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY)
gc = np.zeros(gy.shape, np.uint8); cv2.grabCut(c, gc, (4, 4, c.shape[1]-8, c.shape[0]-8), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT); a = np.where((gc == 1) | (gc == 3), 255, 0).astype(np.uint8)
a[mask(a.shape, spline([(48/440*a.shape[1]+dx*28/440*a.shape[1], 68/165*a.shape[0]+dy*46/165*a.shape[0]) for dx, dy in [(0,-1),(.7,-.7),(1,0),(.7,.7),(0,1),(-.7,.7),(-1,0),(-.7,-.7)]])) > 90] = 0
save('key', np.repeat((cv2.createCLAHE(3, (6, 6)).apply(gy) * .55)[..., None], 3, 2), cv2.GaussianBlur(a, (0, 0), 1.2))

# 4. the elephant: outline traced from the 1480s engraving, castle left out -----
E = [(38,304),(52,314),(60,342),(92,374),(150,394),(215,384),(260,352),(276,320),(318,295),(330,255),(362,214),(420,188),(520,177),(600,204),(655,226),(720,236),(780,228),(828,212),(880,216),(940,262),(990,330),(1016,400),(1022,470),(1014,515),(1022,600),(1030,668),(1015,688),(1002,668),(1012,615),(1000,560),(968,600),(960,645),(968,745),(992,775),(985,810),(940,825),(892,812),(886,780),(905,745),(893,680),(880,622),(864,606),(850,650),(838,710),(820,745),(826,780),(800,800),(750,795),(730,765),(745,742),(770,730),(785,680),(764,610),(762,570),(700,581),(637,590),(630,680),(634,760),(646,795),(625,822),(570,825),(550,800),(568,770),(576,730),(562,680),(554,652),(546,690),(528,735),(533,775),(505,792),(460,785),(443,755),(470,738),(492,700),(505,650),(500,560),(486,505),(464,490),(466,465),(430,450),(400,412),(372,384),(330,374),(290,374),(240,405),(180,417),(120,410),(75,378),(46,356),(26,346),(28,316)]
T = [(352,374),(346,408),(330,440),(304,452),(318,424),(334,384)]
np.save('layers/elephant.npy', spline(E, 1600, 60)); np.save('layers/tusk.npy', spline(T, 200, 6))

# 5. papers -------------------------------------------------------------------
def paper(name, seed, fib, spec, mott):
    r = np.random.default_rng(seed); n = r.normal(0, 1, (1180, 2060)).astype(np.float32)
    f = cv2.GaussianBlur(n, (0, 0), sigmaX=9, sigmaY=.8) * 5 + cv2.GaussianBlur(np.roll(n, 77), (0, 0), sigmaX=.9, sigmaY=6) * 2.6
    s = cv2.GaussianBlur(n, (0, 0), 1.1); s = s - np.roll(s, (2, 2), (0, 1)); m = cv2.resize(r.normal(0, 1, (12, 20)).astype(np.float32), (2060, 1180), interpolation=cv2.INTER_CUBIC)
    np.save(f'layers/{name}.npy', (1 + f * fib + s * spec + m * mott)[40:1120, 60:1980].astype(np.float32))
paper('paper', 1, .011, .030, .004); paper('canvas', 2, .020, .022, .018); paper('soft', 3, .008, .012, .005)

# paint out two dark marks on the haystack, so the copies don't all show the same scribble
v = cv2.imread('layers/stack.png', -1); m = np.zeros(v.shape[:2], np.uint8); m[276:318, 300:352] = 1; m[262:302, 362:390] = 1
g = cv2.cvtColor(v[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32); k = cv2.dilate(((cv2.GaussianBlur(g, (0, 0), 9) - g) > 6).astype(np.uint8) * m, np.ones((5, 5), np.uint8)); v[..., :3] = cv2.inpaint(v[..., :3], k, 5, cv2.INPAINT_TELEA); cv2.imwrite('layers/stack.png', v)
