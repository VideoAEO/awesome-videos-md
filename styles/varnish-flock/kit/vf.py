"""Varnish Flock drawing kit: painted layers, cut paper, word pictures, flocks. 1920x1080, 12 drawings a second."""
import cv2, numpy as np, functools, os
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 12
cv2.setNumThreads(1)          # threads and worker processes do not mix
D = os.path.dirname(os.path.abspath(__file__))
INK, NIGHT, PAGE, WHITE = (30, 26, 28), (20, 13, 17), (221, 226, 229), (240, 243, 243)          # all colours are BGR
YELLOW, RED = (70, 214, 246), (62, 48, 196)
clamp = lambda x, a=0., b=1.: np.minimum(np.maximum(x, a), b)
def ss(a, b, t): x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)                      # soft start, soft stop
def eo(a, b, t, p=3): return 1 - (1 - clamp((t - a) / (b - a))) ** p                           # fast start
def eio(a, b, t, p=3): x = clamp((t - a) / (b - a)); return np.where(x < .5, (2 * x) ** p / 2, 1 - (2 - 2 * x) ** p / 2)
def lerp(a, b, k): return a + (b - a) * k

@functools.lru_cache(None)
def layer(n):
    im = cv2.imread(f'{D}/layers/{n}.png', -1).astype(np.float32); a = im[..., 3:] / 255 if im.shape[2] == 4 else np.ones(im.shape[:2] + (1,), np.float32); return np.dstack([im[..., :3] * a, a])
@functools.lru_cache(None)
def tex(n): return np.load(f'{D}/layers/{n}.npy')[..., None]
def solid(c, t='soft', k=1.): return np.ones((H, W, 3), np.float32) * np.array(c, np.float32) * (1 + (tex(t) - 1) * k)

class Cam:
    def __init__(s, x=960, y=540, z=1.): s.x, s.y, s.z = x, y, z
    def at(s, x, y, d=1.):  z = s.z ** d; return 960 + (x - 960 - (s.x - 960) * d) * z, 540 + (y - 540 - (s.y - 540) * d) * z, z
HOME = Cam()
def put(dst, im, x, y, s=1., rot=0., sx=1., op=1., cam=HOME, d=1., mul=1., anchor=(.5, .5)):
    """Lay a cut-out on the picture. x, y = where its anchor point lands; d = how far away it is (0 far, 1 near)."""
    if op <= 0 or abs(sx) < .01: return dst
    X, Y, z = cam.at(x, y, d); s = s * z; h, w = im.shape[:2]; c, n = np.cos(np.radians(rot)) * s, np.sin(np.radians(rot)) * s
    A = np.array([[c * sx, -n, 0], [n * sx, c, 0]], np.float64); ax, ay = w * anchor[0], h * anchor[1]; A[:, 2] = [X - A[0, 0] * ax - A[0, 1] * ay, Y - A[1, 0] * ax - A[1, 1] * ay]
    q = A @ np.array([[0, w, 0, w], [0, 0, h, h], [1, 1, 1, 1.]]); x0, y0 = np.floor(np.maximum(q.min(1), 0)).astype(int); x1, y1 = np.ceil(np.minimum(q.max(1), [W, H])).astype(int)
    if x1 - x0 < 1 or y1 - y0 < 1: return dst
    src = im
    while s < .5 and min(src.shape[:2]) > 8:                                                     # shrink in halves so small copies stay clean
        src = half(im, src); s *= 2; A[:, :2] *= 2
    A[:, 2] -= [x0, y0]; o = cv2.warpAffine(src, A, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); a = o[..., 3:] * op
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - a) + o[..., :3] * op * mul; return dst
_h = {}
def half(root, im):
    k = (id(root), im.shape[1]);
    if k not in _h: _h[k] = (root, cv2.resize(im, (max(1, im.shape[1] // 2), max(1, im.shape[0] // 2)), interpolation=cv2.INTER_AREA))
    return _h[k][1]

# type ------------------------------------------------------------------------
@functools.lru_cache(None)
def font(n, size, wt):
    f = ImageFont.truetype(f'{D}/fonts/{n}.ttf', size); ax = f.get_variation_axes(); f.set_variation_by_axes([min(max(size, a['minimum']), a['maximum']) if a['name'] in (b'Optical Size', 'Optical Size') else wt for a in ax]); return f
@functools.lru_cache(4000)
def text(s, n='Sans', size=48, wt=500, track=0.):
    f = font(n, size, wt); x = 6.; im = Image.new('L', (int(f.getlength(s) + abs(track) * size * len(s)) + 24, int(size * 1.5)), 0); d = ImageDraw.Draw(im)
    for i, ch in enumerate(s): d.text((x, size * .12), ch, 255, font=f); x += f.getlength(s[:i + 1]) - f.getlength(s[:i]) + track * size
    return np.array(im, np.float32) / 255
def ink(dst, a, x, y, c, op=1.):
    """Print an alpha picture in one colour, top left at x, y (whole pixels, so type never shakes)."""
    x, y = int(round(x)), int(round(y)); h, w = a.shape; x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return dst
    m = (a[y0 - y:y1 - y, x0 - x:x1 - x] * op)[..., None]; dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - m) + np.array(c, np.float32) * m; return dst

# torn paper ------------------------------------------------------------------
def rag(n, seed, a=3., b=1.4):
    r = np.random.default_rng(seed); q = r.normal(0, 1, n + 60).astype(np.float32); f = lambda s: cv2.GaussianBlur(q[None], (0, 0), s)[0][30:30 + n]
    u, v = f(11), f(2.6); return u / u.std() * a * .8 + v / v.std() * b * .62
@functools.lru_cache(None)
def torn(s, dark=False, size=46, n='Sans', wt=500, seed=1, sub=None, pad=(1.15, .62)):
    """A torn paper label with its words printed on it."""
    t = text(s, n, size, wt, .06 if n == 'Mono' else .025); t = t[:, :int(np.where(t.max(0) > 0)[0].max()) + 6]; u = text(sub, 'Sans', int(size * .42), 500, .01) if sub else None
    if u is not None: u = u[:, :int(np.where(u.max(0) > 0)[0].max()) + 6]
    tw = max(t.shape[1], u.shape[1] if sub else 0); w, h = int(tw + size * pad[0] * 2), int(size * (1.15 + pad[1] * 2) + (size * .72 if sub else 0)); M = 40; Y, X = np.mgrid[0:h + 2 * M, 0:w + 2 * M].astype(np.float32)
    top, bot, le, ri = rag(w + 2 * M, seed), rag(w + 2 * M, seed + 1, 4, 2.2), rag(h + 2 * M, seed + 2), rag(h + 2 * M, seed + 3)
    e = np.minimum(np.minimum(Y - M - top, M + h - bot - Y), np.minimum(X - M - le[:, None], M + w - ri[:, None] - X)); a = clamp(e / 1.3 + .5)
    g = np.random.default_rng(seed).normal(0, 1, e.shape).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), 1.0) * 9; base = np.array(NIGHT if dark else WHITE, np.float32) + (g * (.5 if dark else 1))[..., None]
    core = clamp((e - 5 - cv2.GaussianBlur(np.abs(g), (0, 0), 3)) / 5); base = base * (.90 + .10 * core[..., None]) if not dark else base + (1 - core[..., None]) * 34 * (g[..., None] > 1)
    ty = (h - (size * 1.15 + (size * .72 if sub else 0))) / 2 + M - size * .04; fg = np.array(WHITE if dark else INK, np.float32)
    for q, yy in ((t, ty),) + (((u, ty + size * 1.22),) if sub else ()):
        x0 = int(M + (w - q.shape[1]) / 2); y0 = int(yy); m = q[..., None]; base[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] = base[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] * (1 - m) + fg * m
    sh = cv2.GaussianBlur(np.roll(a, (9, 5), (0, 1)), (0, 0), 9) * .42; al = a + sh * (1 - a); return np.dstack([base * a[..., None], al])
def stick(dst, im, x, y, t, t0, rot=0., cam=HOME, d=1., t1=1e9, s=1.):
    """Drop a label on in three drawings; lift it off the same way."""
    if t < t0 or t > t1 + .25: return dst
    k = min(int((t - t0) * FPS + .01), 3); S = (1.22, 1.08, .985, 1.)[k]; R = (5, 2, -.6, 0)[k]; o = (.55, 1, 1, 1)[k]
    if t > t1: o *= 1 - (t - t1) / .25; y -= (t - t1) * 90
    return put(dst, im, x, y, S * s, rot + R, op=o, cam=cam, d=d)
def page(dst, new, pos, seed=5, side='x'):
    """A torn sheet slides over the picture. side x: comes from the right, pos = its left edge. side y: comes from the top, pos = its lower edge."""
    n = H if side == 'x' else W; e = rag(n, seed, 7, 3); f = rag(n, seed + 9, 5, 5)
    q = (np.arange(W)[None] - (pos + e)[:, None]) if side == 'x' else ((pos + e)[None] - np.arange(H)[:, None]); lip = (q - 16 - f[:, None]) if side == 'x' else (q - 16 - f[None])
    q = q.astype(np.float32); a = clamp(q / 1.6 + .5)[..., None]; sh = np.exp(-clamp(-q, 0, 400) / 26) * .38; dst = dst * (1 - (sh * (q < 0))[..., None]); l = clamp(lip / 3)[..., None].astype(np.float32)
    edge = np.array((246, 249, 250), np.float32) * (tex('paper') ** 2.2); return dst * (1 - a) + (new * l + edge * (1 - l)) * a

# word pictures ----------------------------------------------------------------
CH = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!?#%&*.,-+/'
@functools.lru_cache(None)
def atlas(cw, ch, wt=600):
    size = int(cw / .6); f = font('Mono', size, wt); o = np.zeros((len(CH), ch, cw), np.float32); asc = f.getbbox('H'); y = (ch - (asc[3] - asc[1])) / 2 - asc[1]
    for i, c in enumerate(CH): im = Image.new('L', (cw, ch), 0); ImageDraw.Draw(im).text(((cw - f.getlength(c)) / 2, y), c, 255, font=f); o[i] = np.array(im, np.float32) / 255
    return o
def codes(rows, cols, words, shift=7, jump=0):
    s = np.array([CH.index(c) for c in ' '.join(words) + ' ']); i = np.arange(rows)[:, None] * shift + np.arange(cols)[None] + jump; return s[i % len(s)]
@functools.lru_cache(None)
def cellnoise(rows, cols, seed): return np.random.default_rng(seed).random((rows, cols)).astype(np.float32)
def shade(mask, t, seed=1, edge=.55, tick=3):
    """Turn a soft mask (one number per letter) into letter strength: solid inside, broken and faint at the edge, always changing a little."""
    r, c = mask.shape; n = cellnoise(r, c, seed); m = cellnoise(r, c, seed + 100 + int(t * tick) % 7); return clamp((mask - .5 + (n - .5) * edge * .6 + (m - .5) * edge * .5) / .16)
def words(dst, code, alpha, cw, ch, colour, x=0, y=0, wt=600):
    """Type a grid of letters. colour = one BGR colour or one per letter."""
    A = atlas(cw, ch, wt); r, c = code.shape; g = (A[code] * alpha[..., None, None]).transpose(0, 2, 1, 3).reshape(r * ch, c * cw)
    col = np.array(colour, np.float32); col = col if col.ndim == 1 else col.repeat(ch, 0).repeat(cw, 1); h, w = min(dst.shape[0] - y, r * ch), min(dst.shape[1] - x, c * cw); m = g[:h, :w, None]
    dst[y:y + h, x:x + w] = dst[y:y + h, x:x + w] * (1 - m) + (col if col.ndim == 1 else col[:h, :w]) * m; return dst
def marker(dst, x, y, w, h, k=1., c=YELLOW, seed=1, solid_=False):
    """Highlighter stroke, drawn before the type so the words stay dark. k = how much of it is drawn."""
    if k <= 0: return dst
    x0, y0, x1, y1 = int(x - 8), int(y - 6), int(x + w + 8), int(y + h + 6); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if X1 <= X0 or Y1 <= Y0: return dst
    n = x1 - x0; to, bo = rag(n, seed, 1.6, .7), rag(n, seed + 1, 1.6, .7); yy = np.arange(Y0, Y1)[:, None]; e = np.minimum(yy - (y - 1 + to)[None], (y + h + 1 + bo)[None] - yy)[:, X0 - x0:X1 - x0]
    xx = np.arange(X0, X1)[None]; e = np.minimum(e, np.minimum(xx - x + 5, x - 5 + (w + 10) * k - xx)); a = (clamp(e / 1.6 + .5) * .9)[..., None]; r = dst[Y0:Y1, X0:X1]; dst[Y0:Y1, X0:X1] = r * (1 - a) + (1. if solid_ else r / 255 * 1.04) * np.array(c, np.float32) * a; return dst

# many small marks ---------------------------------------------------------------
def splat(shape, x, y, a, stamp):
    """Add thousands of tiny pictures at once. stamp: (kinds, h, w); a: strength per mark."""
    h, w = shape; o = np.zeros(h * w, np.float32); sh, sw = stamp.shape[-2:]; xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64); ok = (xi > 1) & (yi > 1) & (xi < w - sw - 1) & (yi < h - sh - 1) & (a > .01)
    base = yi[ok] * w + xi[ok]; aa = a[ok]; per = stamp.ndim == 3 and stamp.shape[0] == len(x); st = stamp[ok] if per else None
    for j in range(sh):
        for i in range(sw):
            v = (st[:, j, i] if per else stamp[j, i]) * aa
            if per and not v.any(): continue
            o += np.bincount(base + j * w + i, weights=v, minlength=h * w).astype(np.float32)
    return 1 - np.exp(-o.reshape(h, w) * 1.5)
