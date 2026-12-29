"""Varnish Flock example film. frame(t) draws the picture at time t. python3 film.py out.mp4 | python3 film.py still 3.5 out.png"""
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
from vf import *
END = 59.2
# when each scene starts
BELOW, CUT, WIN, WORD, SPLIT, OLD, FLOCK, VANE, LAND = 6.0, 11.6, 17.0, 22.5, 28.6, 38.4, 43.2, 51.8, 53.6

# ---- the painted world -------------------------------------------------------
HOR = 566
SKYL = {'cloudA': [(260, 150, .50, .30, 9), (2250, 60, .62, .34, 7), (900, -560, .62, .36, 9)], 'cloudB': [(1310, 120, .46, .27, 7), (300, -980, .72, .38, 8), (1900, -1000, .62, .36, 8)], 'cloudC': [(820, 260, .50, .24, 5), (1750, 330, .36, .20, 5), (960, -1330, .8, .40, 9), (100, -420, .6, .33, 7)]}
_s = layer('sky')[:-16].copy(); _w = clamp((1750 - np.arange(len(_s))) / 350)[:, None, None]; _s[..., :3] = _s[..., :3] * (1 - _w) + cv2.GaussianBlur(cv2.resize(cv2.GaussianBlur(cv2.resize(_s[..., :3], None, fx=.1, fy=.1, interpolation=cv2.INTER_AREA), (0, 0), 9), (_s.shape[1], _s.shape[0])), (0, 0), 3) * _w; SKY = np.vstack([_s, _s[-520:][::-1]]); SKYAT = len(_s) / len(SKY)      # mirrored below, so the horizon never shows a gap
def world(t, cam, vane=False, turn=0., hop=None, wind=1.):
    z = np.zeros((H, W, 3), np.float32); put(z, SKY, 960, HOR + 8, .92, cam=cam, d=.30, anchor=(.5, SKYAT))
    for n, L in SKYL.items():
        for x, y, s, d, v in L: put(z, layer(n), x + v * t, y, s, cam=cam, d=d, op=.93)
    sway = lambda i, f=1.5: (7 * wind * np.sin(t * f + i * 1.9), 3.5 * wind * np.sin(t * f * 1.3 + i * 2.4))
    def stack(x, y, s, d, i, n='stack', m=1.):
        w = 1.1 * np.sin(t * 1.7 + i * 2.1) * wind; o = layer(n).shape; put(z, SHADOW, x + 70 * s, y + 6 * s, s * 1.9, cam=cam, d=d, op=.55, anchor=(.5, .55)); put(z, layer(n), x, y + 16 * s, s, rot=w, cam=cam, d=d, mul=m, anchor=(.5, 1))
    put(z, layer('trees'), 130, HOR + 34, .62, cam=cam, d=.42, anchor=(.5, 1)); dx, dy = sway(0)
    put(z, layer('land0'), 960, HOR - 8, .62, cam=cam, d=.45, anchor=(.5, 0))
    for x, s, d in ((1330, .17, .47), (640, .13, .46), (1610, .22, .48), (880, .19, .47), (420, .16, .46)): stack(x, HOR + 52 + 180 * (s - .13), s, d, x, m=np.array((1.05, 1.0, .95), np.float32) * .96)
    dx, dy = sway(1); put(z, layer('land1'), 960 + dx, HOR + 78 + dy, .66, cam=cam, d=.60, anchor=(.5, 0)); stack(1240, HOR + 178, .40, .62, 3); stack(470, HOR + 170, .33, .62, 4)
    dx, dy = sway(2); put(z, layer('land2'), 960 + dx, HOR + 190 + dy, .74, cam=cam, d=.78, anchor=(.5, 0))
    if hop: put(z, layer('hopper'), hop[0], hop[1], .42, rot=hop[2], cam=cam, d=.80)
    stack(1700, HOR + 330, .66, .80, 5)
    dx, dy = sway(3); put(z, layer('land3'), 960 + dx, HOR + 322 + dy, .86, cam=cam, d=.92, anchor=(.5, 0))
    if vane:
        put(z, POLE, 960 + 12 * np.cos(turn), HOR - 280, 1., cam=cam, d=1., anchor=(.5, 0))
        put(z, layer('vane'), 960, HOR - 240, .20, sx=np.cos(turn), cam=cam, d=1., anchor=(.65, 1)); stack(960, HOR + 420, 1.25, 1., 7)
        dx, dy = sway(4); put(z, layer('land3'), 760 + dx, HOR + 395 + dy, .95, cam=cam, d=1., anchor=(.5, 0))
    # everything under the grass is dark earth
    _, y, _ = cam.at(0, HOR + 410 + (90 if vane else 0), .92); Y = np.arange(H)[:, None, None]; e = ss(y, y + 210 * cam.z, Y).astype(np.float32); z = z * (1 - e) + np.array(NIGHT, np.float32) * e
    g = np.array((.90, .965, 1.045), np.float32); z = z * g * 1.05 + np.array((8, 7, 6)); return z * (1 + (tex('canvas') - 1) * (1 - e * .7))
SHADOW = np.zeros((90, 330, 4), np.float32); SHADOW[..., 3] = cv2.GaussianBlur(cv2.ellipse(np.zeros((90, 330), np.float32), (165, 45), (110, 14), 0, 0, 360, 1, -1), (0, 0), 11)
POLE = np.zeros((420, 12, 4), np.float32); POLE[:, 3:9] = (26, 22, 24, 1); POLE[:, 4] = (60, 54, 54, 1)

# ---- under the ground ----------------------------------------------------------
_r = np.random.default_rng(8); DU = _r.random((2600, 5)).astype(np.float32)
def dot(s, h=9): g = np.mgrid[0:h, 0:h] - h // 2; return np.exp(-(g ** 2).sum(0) / 2 / s ** 2).astype(np.float32)
MOTHS = [('mothD', 1150, 420, .34, 0, .5, -8), ('mothB', 520, 900, .30, 1, .5, 12), ('mothF', 1520, 1010, .26, 2, .7, -14), ('fly', 900, 1330, .30, 3, 1.1, 6), ('mothC', 1440, 1500, .36, 4, .55, 10), ('mothE', 380, 1530, .27, 5, .6, -10), ('mothF', 560, 1800, .20, 6, .8, 18), ('mothF', 1700, 2060, .20, 7, .7, -8), ('mothD', 640, 2010, .28, 8, .6, 8), ('mothE', 1230, 2230, .32, 9, .6, -6), ('mothC', 240, 2330, .22, 10, .7, 14), ('fly', 1640, 2420, .2, 11, 1., -12)]
def below(t):
    z = solid(NIGHT, 'soft', .6); u = t - BELOW; fall = 330 * u + 140 * ss(0, 2, u)
    x = (DU[:, 0] * 2300 - 190 + 30 * np.sin(u * .6 + DU[:, 3] * 20)); dep = .25 + DU[:, 2] ** 2 * 1.1; col = .5 + .5 * np.sin(DU[:, 0] * 17); y = (DU[:, 1] * 1500 - fall * dep * .8) % 1500 - 200
    a = (.10 + .75 * DU[:, 4] ** 5) * (.25 + col * .75); k = DU[:, 2] > .85
    d = splat((H, W), x[~k], y[~k], a[~k], dot(.85, 5)) + splat((H, W), x[k], y[k], a[k] * .5, dot(2.6, 15)); z = z + d[..., None] * np.array((196, 206, 210), np.float32) * ss(0, 1.2, u)
    for n, mx, my, s, i, f, r in MOTHS:
        yy = my + 330 - fall * (.72 + .05 * (i % 4)); xx = mx + 60 * np.sin(u * .8 + i * 2)
        if -300 < yy < 1400: put(z, layer(n), xx, yy + 10 * np.sin(u * 5 + i), s, rot=r + 6 * np.sin(u * 1.1 + i), sx=.42 + .58 * abs(np.cos(u * 5.2 * f + i)), op=.92)
    return z
def sink(t):
    k = eio(BELOW - .7, BELOW + 1.5, t, 2.4); c = Cam(960 + 34 * t, 540 + 1500 * k, 1.0 + .06 * k); z = world(t, c, hop=leap(t)); kk = ss(BELOW + .25, BELOW + 1.3, t); return z * (1 - kk) + below(t) * kk if kk > 0 else z
def leap(t): u = (t - 3.35) / 1.5; return None if not 0 < u < 1 else (-330 + 2620 * u, 930 - 4 * 420 * u * (1 - u), -30 + 64 * u)

# ---- the cut-out ----------------------------------------------------------------
EL, TK = np.load(f'{D}/layers/elephant.npy'), np.load(f'{D}/layers/tusk.npy'); _q = rag(1600, 3, 1.1, .8); _n = np.gradient(EL, axis=0); _n = np.stack([_n[:, 1], -_n[:, 0]], 1); _n /= np.linalg.norm(_n, axis=1, keepdims=True) + 1e-6
def beast(t, cx, cy, s, fx=560, fy=470, rot=0.):
    """Elephant outline on screen. The trunk and tail bend; fx, fy is the point of the drawing that sits at cx, cy."""
    def tf(p):
        p = p.copy(); k = clamp((340 - p[:, 0]) / 300) ** 1.7; a = k * (.30 * np.sin(t * 1.5) - .06); dx, dy = p[:, 0] - 340, p[:, 1] - 330; p = np.stack([340 + dx * np.cos(a) - dy * np.sin(a), 330 + dx * np.sin(a) + dy * np.cos(a)], 1)
        m = clamp((p[:, 0] - 1000) / 25) * clamp((p[:, 1] - 520) / 150); p[:, 0] += m * 16 * np.sin(t * 2.3); c, n = np.cos(np.radians(rot)), np.sin(np.radians(rot)); q = (p - [fx, fy]) * s; return np.stack([cx + q[:, 0] * c - q[:, 1] * n, cy + q[:, 0] * n + q[:, 1] * c], 1)
    m = np.zeros((H, W), np.uint8)
    for p in (EL + _n * _q[:, None] * .9 / max(s, .6), TK): cv2.fillPoly(m, [np.round(np.clip(tf(p), -9e3, 9e3) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return m.astype(np.float32) / 255
def cutout(t):
    u = t - CUT; s = lerp(.015, 1.16, eo(0, 2.3, u, 2.6)) - .20 * ss(2.4, 5.4, u); cam = Cam(960 - 50 * u, 560, lerp(1.5, .86, eo(0, 3.4, u, 2))); m = beast(t, 960, 555, s, rot=lerp(-10, 0, eo(0, 2, u)))[..., None]
    z = below(t) * (1 - ss(.2, 1.5, u)) + solid(NIGHT, 'paper', .9) * ss(.2, 1.5, u); w = world(t, cam)
    sh = cv2.GaussianBlur(m[..., 0], (0, 0), 13); sh = np.roll(sh, (12, 7), (0, 1)); w = w * (.50 + .50 * clamp(sh * 1.9 - .75))[..., None]; rim = clamp(m[..., 0] - np.roll(m[..., 0], (-2, -2), (0, 1)))[..., None]
    z = z * (1 - m) + w * m + rim * np.array((78, 74, 76), np.float32) * .8
    c = Cam(960, 540, s / 1.0)
    for i, (n, x, y, r, a) in enumerate((('Chats', 1090, 330, -2, 2.5), ('Decks', 1175, 560, 2, 2.95), ('Emails', 905, 665, -1.5, 3.4))): stick(z, torn(n, size=40, seed=30 + i), x, y, u, a, r, cam=Cam(960, 555, s / .98))
    return z

# ---- word pictures -----------------------------------------------------------------
_sa = layer('stack')
def stackmask(rows, cols, cw, ch, cx, base, w, flip=False):
    """The haystack from the painting, read as one number per letter."""
    h0, w0 = _sa.shape[:2]; s = w / w0; X = (np.arange(cols)[None] * cw + cw / 2 - (cx - w / 2)) / s; Y = (np.arange(rows)[:, None] * ch + ch / 2 - (base - h0 * s)) / s
    X, Y = np.broadcast_to(X, (rows, cols)).astype(np.float32), np.broadcast_to(Y, (rows, cols)).astype(np.float32); X = w0 - X if flip else X
    q = cv2.remap(cv2.GaussianBlur(_sa, (0, 0), 7), X, Y, cv2.INTER_LINEAR, borderValue=0); a = q[..., 3]; lum = q[..., :3].mean(2) / (a + 1e-3); return a, clamp(1.25 - lum / 150, .5, 1)
def wordscene(t):
    u = t - WORD; cw, ch, WW, HH = 21, 33, 2880, 1620; r, c = HH // ch + 1, WW // cw + 1; big = np.ones((r * ch, c * cw, 3), np.float32) * np.array(PAGE, np.float32); X = np.arange(c)[None] * cw; Y = np.arange(r)[:, None] * ch
    sx, sy = X - 2050, Y - 400; rr = np.hypot(sx, sy); th = np.arctan2(sy, sx); up = eo(1.2, 2.6, u, 2)      # a low sun, with short rays
    m = np.maximum(clamp((250 - rr) / 60 + .5), clamp((np.cos(12 * th + u * .25) - .35) * 1.6) * clamp((rr - 300) / 20) * clamp((420 - rr) / 40 + .4)) * clamp((rr < 60 + 420 * up) * 1.)
    words(big, codes(r, c, ['CHATS'], 2), shade(m, t, 3, .3) * .9, cw, ch, (52, 104, 178))
    yh = 1080; f = clamp(.30 + (Y - yh) / 330) + .10 * np.sin(X / 170. + u * 1.1 + Y / 90.); n = cellnoise(r, c, 41 + int(t * 4) % 5); gone = np.zeros((r, c), np.float32); S = []
    for i, (cx, base, w, a0, dk) in enumerate(((2640, 1165, 270, 1.9, .62), (330, 1180, 290, 1.5, .66), (1560, 1200, 350, .9, .74), (2250, 1340, 500, 1.3, .95), (820, 1400, 640, 0, 1.), (1500, 1500, 430, 2.3, 1.))):
        grow = eo(a0, a0 + .9, u); q, l = stackmask(r, c, cw, ch, cx, base, w); q = q * (Y > base - w * .92 * grow); S.append((q, l, dk, i)); gone = np.maximum(gone, q)
    gone = (cv2.dilate((gone > .3).astype(np.uint8), np.ones((1, 3), np.uint8)) > 0) * 1.
    words(big, codes(r, c, ['EMAILS'], 3), clamp(f * 1.1 - .10 * n, 0, 1) * (Y >= yh) * .66 * (1 - gone) * ss(.1, .9, u), cw, ch, (84, 92, 104))
    for j, (q, l, dk, i) in enumerate(S):
        for q2, *_ in S[j + 1:]: q = q * (1 - clamp(cv2.dilate(q2, np.ones((3, 3), np.uint8)) * 3))
        words(big, codes(r, c, ['DECKS'], 3 + i % 2, i * 2), shade(q, t, 5 + i) * clamp(l * 1.25) * dk, cw, ch, (26, 28, 38))
    e = eio(.5, 4.7, u, 2); z = lerp(1.25, .69, e); px, py = lerp(1010, 1440, e), lerp(1130, 835, e); A = np.array([[z, 0, 960 - px * z], [0, z, 540 - py * z]]); o = cv2.warpAffine(cv2.GaussianBlur(big, (0, 0), max(.01, .42 / z - .1)) if z < 1 else big, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * tex('soft')
    return stick(o, torn('One big haystack.', size=50, seed=60), 470, 170, u, 2.9, -1)

# ---- the paper beast with a window -----------------------------------------------------
def clockface(t):
    a = np.zeros((420, 420), np.uint8); c = lambda r, th: (int(210 * 16 + r * 16 * np.sin(th)), int(210 * 16 - r * 16 * np.cos(th))); cv2.circle(a, (210 * 16, 210 * 16), 170 * 16, 255, 7, cv2.LINE_AA, 4)
    for i in range(12): cv2.line(a, c(150, i * np.pi / 6), c(134 if i % 3 else 122, i * np.pi / 6), 255, 5, cv2.LINE_AA, 4)
    k = int(t * FPS) / FPS; cv2.line(a, c(0, 0), c(112, k * 5.2), 255, 6, cv2.LINE_AA, 4); cv2.line(a, c(0, 0), c(76, k * .43 + 1), 255, 10, cv2.LINE_AA, 4); return a.astype(np.float32) / 255
def window(t):
    """Black paper elephant with a torn hole. The camera goes in through the hole until its paper fills the screen."""
    u = t - WIN; k = eio(1.7, 4.4, u, 2.2); q = eio(4.65, 5.95, u, 2.6); s = lerp(1.02, 2.0, k) + .02 * u; cx, cy = lerp(1010, 985, k), lerp(585, 560, k); fx, fy = lerp(575, 832, k), lerp(490, 402, k)
    if q > 0: cx, cy, s = lerp(cx, 960, q), lerp(cy, 540, q), s * 8.5 ** q
    z = solid(WHITE, 'paper', 1.5); m = beast(t, cx, cy, s, fx, fy)[:, ::-1]; bx, by = W - (cx + (832 - fx) * s), cy + (402 - fy) * s; R = 124 * s * eo(.75, 1.25, u, 2)
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); th = np.arctan2(Y - by, X - bx); rr = np.hypot(X - bx, Y - by); j = int(t * 6) % 3 * .25
    wob = lambda a, b: 1 + .085 * np.sin(2 * th + .5) + .06 * np.sin(3 * th + 2.1) + a * np.sin(7 * th + 1.3 + j) + b * np.sin(19 * th + j) + b * .8 * np.sin(31 * th - 2 + j)
    d = R * wob(.022, .008) - rr; o = R * (wob(.030, .014) + .055) - rr; hole = clamp(d / 1.6 + .5); rim = clamp(o / 1.6 + .5); blk = np.array(NIGHT, np.float32) * (1 + (tex('paper') - 1) * 6) + 3
    z = z * (1 - m[..., None]) + blk * m[..., None]; z = z * (1 - rim[..., None]) + np.array((214, 220, 222), np.float32) * tex('paper') ** 3 * rim[..., None]
    ins = solid([lerp(a, b, ss(4.9, 5.5, u)) for a, b in zip(WHITE, PAGE)], 'soft', 1.) * (1 - .30 * np.exp(-clamp(d, 0, 1e5) / (11 * s)) * (1 - q))[..., None]; z = z * (1 - hole[..., None]) + ins * hole[..., None]
    cue = [('l', 'key', 1.2), ('c', '', 2.15), ('t', 'Who agreed to this?', 3.1), ('t', 'final_v7_FINAL', 4.1), ('', '', 5.1)]
    for i, (kd, w, a) in enumerate(cue[:-1]):
        o = eo(a, a + .2, u) * (1 - ss(cue[i + 1][2] - .16, cue[i + 1][2], u))
        if o <= 0: continue
        if kd == 't': al = text(w, 'Sans', int(R * 1.60 / (len(w) * .50)), 500); ink(z, al, bx - al.shape[1] / 2, by - al.shape[0] / 2, INK, o)
        elif kd == 'l': im = layer(w); put(z, im, bx, by, R * 1.45 / im.shape[1], rot=-14, op=o)
        else: al = cv2.resize(clockface(u), (int(R * 1.3),) * 2, interpolation=cv2.INTER_AREA); ink(z, al, bx - al.shape[1] / 2, by - al.shape[0] / 2, INK, o)
    return z

# ---- question on one side, word picture on the other -----------------------------------------
BLUE, NAVY = (226, 200, 164), (74, 38, 24); Q1, Q2 = 'Who approved the', 'Harlow discount?'
def split(t):
    u = t - SPLIT; ed = lerp(W, 960, eio(3.3, 4.3, u, 3)); cx = ed / 2; z = solid(BLUE, 'soft', 1.5)
    n = int(clamp((u - .62) * 22, 0, len(Q1 + Q2))); ln = [Q1[:n], Q2[:max(0, n - len(Q1))]]; L = int(cx - 268); T = 372
    if u > 2.35: marker(z, L, T + 80, 372, 50, ss(2.7, 3.15, u), seed=8, solid_=True)
    for i, s in enumerate(ln):
        if s: ink(z, text(s, 'Sans', 52, 500, .005), L - 6, T + i * 72, NAVY)
    k = eo(2.15, 2.55, u)
    if k > 0:
        b = np.zeros((H, W), np.uint8); x0, y0, x1, y1, r = L - 58, T - 40, L + 530, T + 184, 34
        p = [(x0 + r, y0), (x1 - r, y0)] + [(x1 - r + r * np.sin(a), y0 + r - r * np.cos(a)) for a in np.linspace(0, np.pi / 2, 9)] + [(x1, y1 - r)] + [(x1 - r + r * np.cos(a), y1 - r + r * np.sin(a)) for a in np.linspace(0, np.pi / 2, 9)] + [(x0 + r, y1)] + [(x0 + r - r * np.sin(a), y1 - r + r * np.cos(a)) for a in np.linspace(0, np.pi / 2, 9)] + [(x0, y0 + r)] + [(x0 + r - r * np.cos(a), y0 + r - r * np.sin(a)) for a in np.linspace(0, np.pi / 2, 9)]
        p = np.array(p, float); g = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.linspace(0, g[-1] * k, 300); p = np.stack([np.interp(q, g, p[:, 0]), np.interp(q, g, p[:, 1])], 1); cv2.polylines(b, [np.round(p * 16).astype(np.int32)], False, 255, 4, cv2.LINE_AA, 4); ink(z, b.astype(np.float32) / 255 * clamp(1.0 + (cellnoise(H, W, 2) - .75) * .5), 0, 0, NAVY)
    A0 = 8.15; ans = ['Nina did,', 'on 12 May.']
    if 2.9 < u < A0:
        for i in range(1 + int(u * 4) % 3): cv2.circle(z, (L - 40 + i * 20, T + 262), 6, NAVY, -1, cv2.LINE_AA)
    m = int(clamp((u - A0) * 19, 0, 19))
    for i, s in enumerate((ans[0][:m], ans[1][:max(0, m - 9)])):
        if s: ink(z, text(s, 'Serif', 66, 700, -.004), L - 62, T + 228 + i * 80, NAVY)
    if ed >= W: return z
    # the haystack is typed up from the ground, then thinned until one line is left
    v = u - 3.7; cw, ch = 16, 25; r, c = H // ch + 1, 960 // cw + 1; g = np.ones((H, 960, 3), np.float32) * np.array((226, 228, 230), np.float32); q, l = stackmask(r, c, cw, ch, 470, 960, 800); Y = np.arange(r)[:, None] * ch; q = q * (Y > 960 - 780 * eo(0, 1.5, v, 1.6))
    cd = codes(r, c, ['QUOTE', 'MEMO', 'INVOICE', 'REPLY', 'DRAFT', 'NOTES', 'V2', 'AGENDA'], 11).copy(); a = shade(q, t, 9) * l; nr, nc, W2 = 23, 24, 'NINA 12 MAY'; cell = cellnoise(r, c, 77); th = eio(2.5, 4.3, v, 1.8)
    keep = clamp((cell - th * 1.06) / .05 + (1 if th <= 0 else 0)); a = a * lerp(.075, 1, keep); on = v > 1.9
    if on:
        for i, ch_ in enumerate(' ' + W2 + ' '): cd[nr, nc - 1 + i] = CH.index(ch_); a[nr, nc - 1 + i] = 1
    if 1.5 < v < 3.5:                                                  # looking: a yellow stroke tries wrong lines first
        j = int((v - 1.5) * 3); rr, cc, nn = ((27, 14, 8), (15, 25, 7), (31, 33, 9), (19, 20, 6), (25, 8, 8), (29, 24, 7))[j % 6]; marker(g, cc * cw, rr * ch, nn * cw, ch, 1, (150, 226, 244), j)
    if v > 3.5: marker(g, nc * cw, nr * ch, len(W2) * cw, ch, eo(3.5, 3.9, v), seed=4)
    words(g, cd, a, cw, ch, (28, 26, 30), wt=640)
    grow = eio(3.9, 4.9, v, 2)
    if grow > 0: Z = lerp(1, 2.2, grow); px, py = (nc + len(W2) / 2) * cw, (nr + .5) * ch; A = np.array([[Z, 0, lerp(px, 480, grow) - px * Z], [0, Z, lerp(py, 520, grow) - py * Z]]); g = cv2.warpAffine(needle(g, cd, a, v) if grow else g, A, (960, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    g = g * tex('paper')[:, 960:] ; x = int(round(ed)); sh = np.exp(-np.arange(W - x) / 16.)[None, :, None] * .16; z[:, x:] = (g * 1.0)[:, :W - x] * (1 - sh); return z
def needle(g, cd, a, v): return g

# ---- what is out of date --------------------------------------------------------------------
LONG = 'BRIEF PRICE SCOPE MARGIN TERMS OWNER BUDGET LAUNCH REVIEW SUPPLIER RENEWAL PILOT HIRING TARGET REFUND DESIGN LEGAL SURVEY PARTNER INVOICE'.split()
def field(X, Y, t): return .55 * np.sin(X / 210. + .5 * t + 1.7 * np.sin(Y / 260. - .22 * t)) + .5 * np.sin(Y / 150. - .35 * t + 1.3 * np.sin(X / 330. + .3 * t)) + .22 * np.sin((X + Y) / 90. + .6 * t)
def mound(x, y): return clamp((1 - ((x - 960) / 640.) ** 2 - ((y - 545) / 372.) ** 2 - .10 * np.sin(x / 65.) * np.sin(y / 80.)) * 5 + .5)
def stale(t):
    u = t - OLD; cw, ch = 17, 26; r, c = H // ch + 1, W // cw + 1; z = solid((226, 229, 231), 'soft', 1.5); X = np.arange(c)[None] * cw + cw / 2; Y = np.arange(r)[:, None] * ch + ch / 2; f = field(X + 60 * u, Y + 26 * u, u * 1.5)
    # the old words gather into a price tag, off to the right, filling from the string end
    a0 = np.radians(-9 + 1.5 * np.sin(u * 1.3)); qx, qy = X - 1230, Y - 470; tx, ty = qx * np.cos(a0) + qy * np.sin(a0), -qx * np.sin(a0) + qy * np.cos(a0); edge = np.minimum(np.minimum(400 - tx, 205 - abs(ty)), (tx + 430 - np.maximum(abs(ty) - 45, 0) * 1.05) * .7)
    hole = np.hypot(tx + 318, ty) - 36; run = lerp(-460, 480, eio(.45, 1.35, u, 2)); blob = clamp(np.minimum(np.minimum(edge, hole), run - tx) / 26 + .5); free = clamp(np.maximum(-edge - 34, tx - run) / 50)
    e = ss(3.95, 4.75, u); a = shade(lerp(clamp(f * .8 + .62) * free, mound(X - cw / 2, Y - ch / 2), e), t, 12, .55 * (1 - e) + .02); dk = lerp(1, 1, e) if e >= 1 else e + (1 - e) * clamp(.28 + .72 * ss(-.2, .7, field(X * .7 - 40 * u, Y * .7, u + 9))); words(z, codes(r, c, LONG, 13), a * dk, cw, ch, (36, 32, 40))
    cd = codes(r, c, ['OLD', 'PRICE', 'EXPIRED', 'LAST', 'YEAR'], 9).copy(); rw = 17; put_ = 'OLD PRICE'; row = ''.join(CH[k] for k in cd[rw]); c0 = row.index(put_, 66)
    marker(z, c0 * cw, rw * ch, len(put_) * cw, ch, ss(1.6, 2.0, u) if u < 4 else 0, seed=6); words(z, cd, shade(blob, t, 14, .16) * (1 - ss(3.95, 4.5, u)), cw, ch, RED, wt=650)
    hx, hy = 1230 - 318 * np.cos(a0), 470 - 318 * np.sin(a0); s_ = np.linspace(0, 1, 40)[:, None]; st = np.zeros((H, W), np.uint8)      # its string
    for ex, bx in ((800, 700), (850, 800)): p = (1 - s_) ** 2 * [hx, hy] + 2 * s_ * (1 - s_) * [bx, 330] + s_ ** 2 * [ex, -30]; cv2.polylines(st, [np.round(p[:2 + int(38 * eo(.45, 1.2, u))] * 16).astype(np.int32)], False, 255, 4, cv2.LINE_AA, 4)
    ink(z, st.astype(np.float32) / 255 * (1 - ss(3.95, 4.5, u)), 0, 0, INK, .85)
    return stick(z, torn('Old answers get flagged.', size=50, seed=72), 470, 905, u, 1.3, -.8, t1=4.15)

# ---- the words take off ------------------------------------------------------------------------
_g = np.random.default_rng(21); GC, GR = 17, 26; _x, _y = np.meshgrid(np.arange(W // GC), np.arange(H // GR)); _k = mound(_x * GC, _y * GR) > .5; HX, HY = _x[_k] * GC, _y[_k] * GR; HC = codes(H // GR, W // GC, LONG, 13)[_k]; NH = len(HX)
KIDS = 19; N = NH * KIDS; PX, PY = np.repeat(HX, KIDS).astype(np.float32), np.repeat(HY, KIDS).astype(np.float32); LEAD = np.tile(np.arange(KIDS) == 0, NH); JX, JY, JV, JW, JT = _g.normal(0, 1, (5, N)).astype(np.float32); UU = np.clip((PX - 960) / 640 + JX * .05, -1.1, 1.1); VV = np.clip((PY - 545) / 372 + JY * .08, -1.2, 1.2)
def _birds():
    o = np.zeros((8, 6, 7), np.float32)
    for i in range(8):
        im = np.zeros((48, 56), np.uint8); a = i * np.pi / 8; c, s = np.cos(a) * 20, np.sin(a) * 20; cv2.line(im, (int(28 - c), int(24 - s)), (int(28 + c), int(24 + s)), 255, 7, cv2.LINE_AA); cv2.line(im, (28, 24), (int(28 - s * .5), int(24 + c * .5)), 255, 6, cv2.LINE_AA); o[i] = cv2.resize(im, (7, 6), interpolation=cv2.INTER_AREA) / 255.
    return o * 1.25
BIRDS = _birds()
def flockpos(u):
    """A folded sheet of birds seen from the side: where the sheet turns over, it goes dark."""
    a = UU * 1.9 + .75 * np.sin(1.4 * VV + .8 * u) + .3 * np.sin(2.3 * UU - 1.1 * u); b = VV + .45 * np.sin(1.7 * UU + .9 * u)
    x = 470 * np.sin(a * .95 + .25 * np.sin(.7 * u)) + 210 * b * np.cos(.8 * u + 1.2 * UU) + 90 * np.sin(2.1 * b + u); y = 175 * np.sin(1.55 * a + 1.0 * u + .8 * b) + 150 * b * (.62 + .38 * np.sin(.9 * u + .9)) + 60 * np.cos(2.4 * b - .8 * u)
    sp = 15 + 40 * clamp(np.abs(JV) - 1.55, 0, 2); return x + JX * sp, y + JY * sp
SKYCAM = lambda t: Cam(960 + 14 * (t - FLOCK), -1520, 1.)
def flock(t):
    u = t - FLOCK; k = ss(1.0, 3.2, u); z = solid((226, 229, 231), 'soft', 1.5)
    if k > 0: cool = np.array((.14, -.02, -.06), np.float32) * (1 - ss(5.0, 7.4, u)); z = z * (1 - k) + world(t, SKYCAM(t)) * (.97 + cool) * (1 + .03 * ss(5.0, 7.4, u)) * k
    d = .20 + 1.0 * (1 - (UU + 1.1) / 2.2) + .16 * JT; go = np.asarray(eio(0, 1, (u - d) / 2.2, 2.2), np.float32); fx, fy = flockpos(u * 1.0); out = eio(5.0, 6.9, u, 2); C = (960 + 60 * np.sin(u * .5) - 2100 * out - 120 * out * np.sin(u), 520 + 30 * np.sin(u * .9) - 120 * out)
    x = lerp(PX + GC / 2, C[0] + fx, go) + np.sin(go * np.pi) * (JX * 70 + 50); y = lerp(PY + GR / 2, C[1] + fy, go) + np.sin(go * np.pi) * (JY * 60 - 60)
    # letters first
    A = atlas(GC, GR, 600); L = LEAD & (go < .42)
    if L.any(): q = np.repeat(HC, KIDS)[L]; m = splat((H, W), x[L] - GC / 2, y[L] - GR / 2, (1 - ss(.2, .42, go[L])) * 1.6, A[q]); z = z * (1 - m[..., None]) + np.array((36, 32, 40), np.float32) * m[..., None]
    B = go > .04
    if B.any(): an = ((np.arange(N) * 3 + int(t * FPS) * (1 + np.arange(N) % 2)) % 8)[B]; m = splat((H, W), x[B] - 3, y[B] - 3, (ss(.05, .3, go[B]) * .85).astype(np.float32), BIRDS[an]); hz = cv2.GaussianBlur(m, (0, 0), 16); z = z * (1 - hz[..., None] * .55 * k) + np.array((150, 104, 104), np.float32) * (hz[..., None] * .55 * k); z = z * (1 - m[..., None] * .92) + np.array((52, 30, 32), np.float32) * m[..., None] * .92
    if u > 5.6: bird(z, *birdpath(t), t)
    return z

# ---- one bird, the weather vane, home ---------------------------------------------------------------
WING = [[(-.05, -.02), (-.30, -.80), (-.62, -1.10), (-.26, -.30), (.22, -.06)], [(-.02, -.02), (-.34, -.42), (-.86, -.56), (-.36, -.12), (.22, -.04)], [(-.02, .0), (-.42, .10), (-.92, .30), (-.34, .20), (.22, .06)], [(-.02, .02), (-.34, .56), (-.66, .86), (-.22, .32), (.22, .08)]]
BODY = [(.62, -.05), (.74, .01), (.60, .05), (.40, .13), (.05, .17), (-.36, .10), (-.70, .10), (-.92, .02), (-.70, .0), (-.34, -.04), (.10, -.12), (.42, -.14)]; REST = [(.40, -.42), (.55, -.36), (.40, -.30), (.34, -.12), (.16, .10), (-.12, .20), (-.60, .42), (-.74, .40), (-.30, .02), (-.06, -.22), (.16, -.44), (.30, -.48)]
def bird(z, x, y, s, rot, t, rest=False):
    m = np.zeros((H, W), np.uint8); c, n = np.cos(np.radians(rot)), np.sin(np.radians(rot)); f = lambda p: np.round(np.array([(x + (a * c - b * n) * s, y + (a * n + b * c) * s) for a, b in p]) * 16).astype(np.int32)
    if rest: cv2.fillPoly(m, [f(REST)], 255, cv2.LINE_AA, 4)
    else:
        i = (0, 1, 2, 3, 2, 1)[int(t * FPS / 1) % 6]
        for p in ([(a + .10, b * .92) for a, b in WING[i]], BODY, WING[i]): cv2.fillPoly(m, [f(p)], 255, cv2.LINE_AA, 4)
    return ink(z, m.astype(np.float32) / 255, 0, 0, (40, 28, 30))
def birdpath(t):
    u = t - (FLOCK + 5.6); s = lerp(5, 62, ss(0, 3.0, u)); return 1000 - 60 * np.sin(u * .8) + 10 * np.sin(u * 3), 520 + 18 * np.sin(u * 2.1), s, -6 + 8 * np.sin(u * 2.1)
PERCH = (870, HOR - 514)
def home(t):
    """The camera drops from the clouds to the vane, the bird lands, then we pull back to the field."""
    a = eio(VANE - .9, VANE + .9, t, 2.4); b = eio(LAND + .1, LAND + 2.9, t, 2.4); z_ = lerp(lerp(1., 3.0, a), .98, b); yv = PERCH[1] + 60; cam = Cam(lerp(lerp(960 + 14 * (t - FLOCK) * (1 - a), 960, a), 1190, b), lerp(lerp(-1520, yv, a), 500, b) - 62 * np.sin(np.pi * b) ** 1.5, z_)
    turn = .75 * np.sin((LAND - t) * 2.6) * ss(LAND, LAND - 1.6, t) if t < LAND else .30 * np.sin((t - LAND) * 6) * np.exp(-(t - LAND) * 1.6)
    z = world(t, cam, vane=True, turn=turn, wind=.8); px, py, zz = cam.at(960 + (PERCH[0] - 960) * np.cos(turn), PERCH[1], 1.); k = eio(VANE + .3, LAND, t, 2)
    if k < 1: x, y, s, r = birdpath(t); bird(z, lerp(x, px, k), lerp(y, py - 14 * zz, k) - 90 * np.sin(k * np.pi), lerp(s, 26 * zz, k), r - 14 * np.sin(k * np.pi), t)
    else: bird(z, px, py - 3 * zz, 26 * zz, 0, t, True)
    return stick(z, torn('Needlemere', size=92, wt=600, seed=90, sub='Finds the one note that matters.', pad=(.8, .42)), 1330, 250, t, LAND + 3.1, -.8, s=1.)

# ---- the order of the film ------------------------------------------------------------------------------
def frame(t):
    t = int(t * FPS + 1e-6) / FPS
    if t < CUT:
        z = sink(t) * (ss(-.2, 1.1, t) if t < 1.1 else 1); stick(z, torn('Eleven years of company notes.', size=50, seed=11), 960, 190, t, 1.6, -1, t1=5.0); stick(z, torn('Most of it, nobody opens again.', size=50, seed=17), 960, 200, t, BELOW + 2.0, 1, t1=CUT - .7)
    elif t < WIN: z = cutout(t)
    elif t < WIN + .9: z = page(cutout(t), window(t), lerp(-60, H + 60, eio(WIN, WIN + .9, t, 2.4)), side='y')
    elif t < WORD: z = window(t)
    elif t < SPLIT: z = wordscene(t)
    elif t < SPLIT + .9: z = page(wordscene(t)[::-1], split(t)[::-1], lerp(-60, H + 60, eio(SPLIT, SPLIT + .9, t, 2.4)), 23, 'y')[::-1]
    elif t < OLD: z = split(t)
    elif t < OLD + .8: z = page(split(t)[:, ::-1], stale(t)[:, ::-1], lerp(W + 60, -90, eio(OLD, OLD + .8, t, 2.4)), 31)[:, ::-1]
    elif t < FLOCK: z = stale(t)
    if t >= FLOCK: z = flock(t) if t < VANE - .9 else home(t)
    return clamp(z, 0, 255).astype(np.uint8)
def _one(i): cv2.setNumThreads(1); return frame(i / FPS).tobytes()
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for t in sys.argv[3:]: cv2.imwrite(sys.argv[2] % float(t), frame(float(t)))
    else:
        a, b = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (0, END)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
        with Pool() as q:
            for f in q.imap(_one, range(round(a * FPS), round(b * FPS)), 2): p.stdin.write(f)
        p.stdin.close(); p.wait()
