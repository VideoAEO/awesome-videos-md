# Compositor for the first 10 shots of "AI Is Rejecting Your Resume" in the premium glass style.
# Usage: python3 comp.py prep            -> retime and upscale clips into ../pre/pNN.mp4
#        python3 comp.py still t1,t2,...  -> write stills/still_<t>.jpg
#        python3 comp.py render           -> ../out/video_noaudio.mp4
import sys, os, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = '/home/claude/v'
W, H, FPS = 1920, 1080, 30
LEAD = 0.5          # voice starts this far into the video
TR = 0.28           # half-length of the push transition
ACC = (46, 242, 139)
FD = '/usr/share/fonts/opentype/inter/'

def V(t): return t + LEAD   # voice time -> video time

# Shot boundaries in video time. Shot i runs SH[i][0]..SH[i+1][0].
B = [0.0, V(4.7), V(11.15), V(17.75), V(24.95), V(38.85), V(51.4), V(61.0), V(66.9), V(71.9), V(81.3) + 0.6]
CLIPLEN = [6.04, 6.04, 6.04, 8.04, 10.04, 10.04, 8.04, 6.04, 6.04, 8.04]
NSHOT = 10
END = B[-1]

def shot_span(i):
    a = max(0.0, B[i] - TR); b = min(END, B[i + 1] + TR)
    return a, b

# ---------- type ----------
_fc = {}
def font(name, size):
    k = (name, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + name, size)
    return _fc[k]

def silver(w, h):
    g = np.linspace(0, 1, h)[:, None]
    top = np.array([255, 255, 255]); bot = np.array([170, 186, 180])
    col = (top * (1 - g)[..., None] + bot * g[..., None]).astype(np.uint8)
    return np.repeat(col, w, axis=1)

_wc = {}
def word_img(text, size, accent, fontname='InterDisplay-SemiBold.otf'):
    k = (text, size, accent, fontname)
    if k in _wc: return _wc[k]
    f = font(fontname, size)
    l, t, r, b = f.getbbox(text)
    pad = int(size * 0.5)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).text((pad - l, pad - t), text, font=f, fill=255)
    ma = np.asarray(m).astype(np.float32) / 255
    if accent:
        rgb = np.zeros((h, w, 3), np.uint8); rgb[:] = ACC
        glow = np.asarray(m.filter(ImageFilter.GaussianBlur(size * 0.22))).astype(np.float32) / 255 * 0.55
        a = np.clip(ma + glow, 0, 1)
        rgbf = rgb.astype(np.float32) * (ma[..., None] + glow[..., None] * 0.9) / np.maximum(a[..., None], 1e-4)
        rgb = np.clip(rgbf, 0, 255).astype(np.uint8)
    else:
        rgb = silver(w, h); a = ma
    im = Image.fromarray(np.dstack([rgb, (a * 255).astype(np.uint8)]), 'RGBA')
    res = (im, pad, f.getlength(text))
    _wc[k] = res
    return res

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3

def ease_io(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def spring(t):
    if t <= 0: return 0.0
    return 1 - math.exp(-7 * t) * math.cos(11 * t)

_blur = {}
def blurred(im, r):
    r = round(r * 2) / 2
    if r <= 0.25: return im
    k = (id(im), r)
    if k not in _blur:
        if len(_blur) > 600: _blur.clear()
        _blur[k] = im.filter(ImageFilter.GaussianBlur(r))
    return _blur[k]

def draw_head(canvas, t, ev):
    """ev: dict(t0, t1, lines=[[(word, accent), ...], ...], y, size)"""
    t0, t1 = ev['t0'], ev['t1']
    if t < t0 - 0.01 or t > t1 + 0.4: return
    size = ev.get('size', 84); lh = size * 1.18; y0 = ev['y']; CX = ev.get('cx', W / 2)
    out = ease((t - t1) / 0.35) if t > t1 else 0.0
    # soft dark backing so type reads over the 3D objects
    sa = ease((t - t0) / 0.5) * (1 - out) * ev.get('scrim', 0.62)
    if sa > 0.01:
        key = ('scrim', id(ev))
        if key not in _blur:
            m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
            for li, line in enumerate(ev['lines']):
                imgs = [word_img(w, size, a) for w, a in line]
                total = sum(g[2] for g in imgs) + size * 0.26 * (len(imgs) - 1)
                cy = y0 + li * lh + size * 0.62
                d.rounded_rectangle((CX - total / 2 - size * 0.7, cy - size * 0.75, CX + total / 2 + size * 0.7, cy + size * 0.75), size * 0.6, fill=255)
            sm = m.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(size * 0.12)).resize((W, H), Image.BILINEAR)
            _blur[key] = sm
        sm = _blur[key]
        dark = Image.new('RGBA', (W, H), (2, 8, 6, 0)); dark.putalpha(sm.point(lambda v: int(v * sa)))
        canvas.alpha_composite(dark)
    idx = 0
    for li, line in enumerate(ev['lines']):
        imgs = [word_img(w, size, a) for w, a in line]
        sp = size * 0.26
        total = sum(g[2] for g in imgs) + sp * (len(imgs) - 1)
        x = CX - total / 2
        for (im, pad, adv), (w, a) in zip(imgs, line):
            ts = t0 + idx * ev.get('stagger', 0.07)
            p = ease((t - ts) / 0.55)
            idx += 1
            if p <= 0: x += adv + sp; continue
            alpha = p * (1 - out)
            r = (1 - p) * 14 + out * 10
            dy = (1 - p) * 34 - out * 18
            src = blurred(im, r)
            if alpha < 1:
                a_ = src.getchannel('A').point(lambda v, al=alpha: int(v * al))
                src = src.copy(); src.putalpha(a_)
            canvas.alpha_composite(src, (int(x - pad), int(y0 + li * lh - pad + dy)))
            x += adv + sp

def frosted(canvas, box, radius, alpha, edge=1.0, tint=0.10):
    x0, y0, x1, y1 = [int(v) for v in box]
    x0 = max(x0, 0); y0 = max(y0, 0); x1 = min(x1, W); y1 = min(y1, H)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    crop = canvas.crop((x0, y0, x1, y1)).convert('RGB')
    small = crop.resize((max(1, (x1 - x0) // 6), max(1, (y1 - y0) // 6)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
    fr = np.asarray(small.resize(crop.size, Image.BILINEAR)).astype(np.float32)
    fr = fr * 0.55 + np.array([200, 255, 225]) * tint + 8
    panel = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert('RGBA')
    mask = Image.new('L', crop.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, crop.size[0] - 1, crop.size[1] - 1), radius, fill=int(255 * alpha))
    panel.putalpha(mask)
    canvas.alpha_composite(panel, (x0, y0))
    ed = Image.new('RGBA', crop.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ed)
    d.rounded_rectangle((0, 0, crop.size[0] - 1, crop.size[1] - 1), radius, outline=(190, 255, 220, int(150 * alpha * edge)), width=2)
    d.line((radius, 2, crop.size[0] - radius, 2), fill=(255, 255, 255, int(110 * alpha * edge)), width=1)
    canvas.alpha_composite(ed, (x0, y0))

def draw_chip(canvas, t, ev):
    """ev: dict(t0, t1, text, x, y, size, accent_dot, dim)"""
    t0, t1 = ev['t0'], ev['t1']
    if t < t0 or t > t1 + 0.35: return
    s = spring(t - t0); a = ease((t - t0) / 0.18)
    if t > t1: a *= 1 - ease((t - t1) / 0.3)
    if a <= 0.01: return
    size = ev.get('size', 34)
    f = font(ev.get('font', 'Inter-Medium.otf'), size)
    tw = f.getlength(ev['text'])
    dot = ev.get('dot', True)
    pw = tw + size * 1.4 + (size * 0.9 if dot else 0); ph = size * 2.1
    sc = 0.82 + 0.18 * s
    fy = 3 * math.sin((t - t0) * 1.6)
    cx, cy = ev['x'], ev['y'] + fy
    bw, bh = pw * sc, ph * sc
    box = (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)
    frosted(canvas, box, bh / 2, a, tint=0.06 if ev.get('dim') else 0.10)
    lay = Image.new('RGBA', (int(pw) + 4, int(ph) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tx = size * 0.7
    if dot:
        r = size * 0.2; cxd = size * 0.7 + r; cyd = ph / 2
        d.ellipse((cxd - r, cyd - r, cxd + r, cyd + r), fill=ACC + (255,))
        tx = cxd + r + size * 0.45
    col = (190, 205, 200, 255) if ev.get('dim') else (240, 248, 244, 255)
    l, tt, rr, bb = f.getbbox(ev['text'])
    d.text((tx, ph / 2 - (tt + bb) / 2), ev['text'], font=f, fill=col)
    if sc != 1: lay = lay.resize((max(1, int(lay.size[0] * sc)), max(1, int(lay.size[1] * sc))), Image.BILINEAR)
    if a < 1:
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    canvas.alpha_composite(lay, (int(cx - lay.size[0] / 2), int(cy - lay.size[1] / 2)))

def draw_count(canvas, t, ev):
    """Big number counting up, with a line under it."""
    t0, t1 = ev['t0'], ev['t1']
    if t < t0 or t > t1 + 0.4: return
    p = ease_io((t - t0) / ev.get('dur', 1.1))
    n = int(round(ev['to'] * p))
    txt = ev['fmt'].format(n)
    out = ease((t - t1) / 0.35) if t > t1 else 0
    a = ease((t - t0) / 0.3) * (1 - out)
    im, pad, adv = word_img(txt, ev.get('size', 150), True, 'InterDisplay-Bold.otf')
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    canvas.alpha_composite(im, (int(ev['x'] - adv / 2 - pad), int(ev['y'] - pad)))

# ---------- the edit ----------
def L(*ws):
    return [(w.lstrip('*'), w.startswith('*')) for w in ws]

EV = [
    # shot 2: nothing happens
    dict(k='head', t0=V(5.15), t1=V(10.9), y=885, size=72, lines=[L('Then', '*nothing.')]),
    dict(k='chip', t0=V(6.9), t1=V(10.9), text='No interview', x=680, y=1025, size=28, dim=True),
    dict(k='chip', t0=V(7.7), t1=V(10.9), text='No call', x=960, y=1025, size=28, dim=True),
    dict(k='chip', t0=V(9.6), t1=V(10.9), text='Not even a no', x=1250, y=1025, size=28, dim=True),
    # shot 3: 58%
    dict(k='count', t0=V(12.8), t1=V(17.5), to=58, fmt='{}%', x=960, y=20, size=140),
    dict(k='head', t0=V(13.6), t1=V(17.5), y=215, size=46, stagger=0.05,
         lines=[L('of', 'US', 'hiring', 'managers', 'screen', 'resumes', 'with', '*AI')]),
    dict(k='chip', t0=V(14.6), t1=V(17.5), text='Resume Genius, 2026', x=960, y=1010, size=24, dot=False, dim=True),
    # shot 4: 4 in 5
    dict(k='head', t0=V(18.1), t1=V(24.7), y=40, size=110, lines=[L('*4', '*in', '*5')]),
    dict(k='head', t0=V(21.8), t1=V(24.7), y=195, size=46, stagger=0.05,
         lines=[L('rejected', 'without', 'one', '*conversation')]),
    dict(k='chip', t0=V(22.6), t1=V(24.7), text='Greenhouse, 2026', x=960, y=975, size=24, dot=False, dim=True),
    # shot 5: career changers
    dict(k='head', t0=V(25.2), t1=V(32.9), y=110, lines=[L('Changing', '*careers?')]),
    dict(k='chip', t0=V(29.6), t1=V(32.9), text='Done this exact job', x=700, y=930),
    dict(k='chip', t0=V(31.3), t1=V(32.9), text='Ideally at a competitor', x=1230, y=930),
    dict(k='head', t0=V(33.25), t1=V(38.6), y=110, lines=[L('Cut', '*early.')]),
    # shot 6: the way in
    dict(k='head', t0=V(40.0), t1=V(44.9), y=110, lines=[L('A', 'way', 'around', 'the', '*pile.')]),
    dict(k='head', t0=V(45.3), t1=V(51.2), y=95, size=76, stagger=0.08,
         lines=[L('The', 'way', 'in', 'is', 'a'), L('*conversation.')]),
    # shot 7: the sales executive
    dict(k='chip', t0=V(52.2), t1=V(60.8), text='Senior sales executive', x=960, y=140),
    dict(k='head', t0=V(54.9), t1=V(60.8), y=240, size=70, stagger=0.12, lines=[L('Months.', '*Nothing.')]),
    dict(k='chip', t0=V(57.4), t1=V(60.8), text='Industry shrinking', x=1500, y=880, dim=True),
    # shot 8: boxed in
    dict(k='chip', t0=V(64.2), t1=V(66.7), text='Overqualified', x=500, y=470, size=40),
    dict(k='chip', t0=V(65.5), t1=V(66.7), text='Under-experienced', x=1470, y=470, size=40),
    # shot 9: three moves
    dict(k='head', t0=V(69.1), t1=V(71.7), y=110, lines=[L('Three', '*moves.')]),
    dict(k='chip', t0=V(69.6), t1=V(71.7), text='Pick the people', x=330, y=930, dot=False),
    dict(k='chip', t0=V(69.9), t1=V(71.7), text='Thirty seconds', x=940, y=930, dot=False),
    dict(k='chip', t0=V(70.2), t1=V(71.7), text='Trade it', x=1570, y=930, dot=False),
    # shot 10: move one
    dict(k='chip', t0=V(72.2), t1=V(81.3), text='Move 1  ·  Pick the people', x=960, y=95, size=28, dot=True),
    dict(k='head', t0=V(77.5), t1=V(81.3) + 0.5, y=900, size=62,
         lines=[L('Same', 'customers.', '*New', '*employers.')]),
]

def overlays(canvas, t):
    for e in EV:
        if e['k'] == 'head': draw_head(canvas, t, e)
        elif e['k'] == 'chip': draw_chip(canvas, t, e)
        elif e['k'] == 'count': draw_count(canvas, t, e)

# ---------- frames ----------
def vignette():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    return np.clip(1 - 0.38 * np.clip(d - 0.55, 0, 1) ** 1.4, 0, 1)[..., None].astype(np.float32)
VIG = vignette()

def push(img, z, blur):
    if z != 1:
        w2, h2 = int(W * z), int(H * z)
        im = img.resize((w2, h2), Image.BILINEAR)
        if z > 1: img = im.crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
        else:
            c = Image.new('RGB', (W, H), (4, 10, 8)); c.paste(im, ((W - w2) // 2, (H - h2) // 2)); img = c
    if blur > 0.5:
        sm = img.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(blur / 4))
        img = sm.resize((W, H), Image.BILINEAR)
    return img

class Reader:
    def __init__(self, path):
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer('RGB', (W, H), b, 'raw', 'RGB', 0, 1)
        return self.last
    def close(self):
        self.p.kill()

def base_frame(t, readers, still=False):
    """Mix the shots active at time t with the push-forward transition."""
    layers = []
    for i in range(NSHOT):
        a, b = shot_span(i)
        if a <= t < b: layers.append(i)
    out = None
    for i in layers:
        img = readers(i, t)
        if img is None: continue
        z, bl, al = 1.0, 0.0, 1.0
        e = B[i + 1]; s = B[i]
        if i < NSHOT - 1 and t > e - TR:            # outgoing: push in with blur
            p = ease_io((t - (e - TR)) / (2 * TR)); z = 1 + 0.16 * p; bl = 26 * p; al = 1 - p
        if i > 0 and t < s + TR:                     # incoming: resolve out of blur
            p = ease_io((t - (s - TR)) / (2 * TR)); z = 0.93 + 0.07 * p; bl = 22 * (1 - p); al = p
        img = push(img, z, bl)
        out = img if out is None else Image.blend(out, img, al)
    return out

def finish(img, t, rng):
    canvas = img.convert('RGBA')
    overlays(canvas, t)
    arr = np.asarray(canvas.convert('RGB')).astype(np.float32)
    arr *= VIG
    arr += rng.normal(0, 2.2, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    # fade in from black at the start, out at the end
    fi = ease((t - 0.0) / 0.6); fo = 1 - ease((t - (END - 0.9)) / 0.9)
    arr *= min(fi, fo)
    return np.clip(arr, 0, 255).astype(np.uint8)

def prep():
    os.makedirs(f'{ROOT}/pre', exist_ok=True)
    jobs = []
    for i in range(NSHOT):
        a, b = shot_span(i)
        need = b - a + 0.1
        L_ = CLIPLEN[i]
        f = max(1.0, need / (L_ - 0.1))
        src = f'{ROOT}/clips/c{i + 1:02d}.mp4'
        out = f'{ROOT}/pre/p{i + 1:02d}.mp4'
        if os.path.exists(out) or not os.path.exists(src): continue
        vf = (f'setpts=PTS*{f:.4f},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,'
              f'scale={W}:{H}:flags=lanczos,eq=saturation=1.05')
        jobs.append(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf', vf, '-t', f'{need:.2f}', '-an',
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out])
        print(f'shot {i + 1}: span {need:.2f}s from {L_}s clip, slow x{f:.2f}')
    for j in jobs: subprocess.run(j, check=True)

def make_reader_fn():
    rs = {}
    def get(i, t):
        a, _ = shot_span(i)
        if i not in rs:
            p = f'{ROOT}/pre/p{i + 1:02d}.mp4'
            rs[i] = [Reader(p), -1]
        r = rs[i]
        want = int(round((t - a) * FPS))
        img = r[0].last
        while r[1] < want:
            img = r[0].next(); r[1] += 1
        return img
    return get, rs

def still_frame(t):
    def get(i, tt):
        a, _ = shot_span(i)
        p = f'{ROOT}/pre/p{i + 1:02d}.mp4'
        b = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{max(0, tt - a):.3f}', '-i', p, '-frames:v', '1',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE).stdout
        if len(b) < W * H * 3: return None
        return Image.frombuffer('RGB', (W, H), b, 'raw', 'RGB', 0, 1)
    return finish(base_frame(t, get), t, np.random.default_rng(1))

def render(t_from=0.0, t_to=None, out=None):
    t_to = END if t_to is None else t_to
    out = out or f'{ROOT}/out/video_noaudio.mp4'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                            '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    get, rs = make_reader_fn()
    rng = np.random.default_rng(7)
    n0, n1 = int(round(t_from * FPS)), int(round(t_to * FPS))
    for n in range(n0, n1):
        t = n / FPS
        enc.stdin.write(finish(base_frame(t, get), t, rng).tobytes())
        if n % 150 == 0: print(f'{t:.1f}s', flush=True)
    enc.stdin.close(); enc.wait()
    for r in rs.values(): r[0].close()
    print('DONE', out)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'prep': prep()
    elif cmd == 'still':
        os.makedirs(f'{ROOT}/stills', exist_ok=True)
        for s in sys.argv[2].split(','):
            Image.fromarray(still_frame(float(s))).save(f'{ROOT}/stills/still_{float(s):06.2f}.jpg', quality=88)
    elif cmd == 'render':
        a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
        b = float(sys.argv[3]) if len(sys.argv) > 3 else None
        o = sys.argv[4] if len(sys.argv) > 4 else None
        render(a, b, o)
