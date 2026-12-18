"""Spectrum Edge kit: light on a near-black stage, all drawn in code.

Pieces (import them, or run the demo):
  stage()            near-black stage with a little noise, so glows never band
  band()             a travelling band of prism light round a rounded field, with a soft halo
  field()            the black rounded field itself (search or prompt box)
  neon_text()        outline letters with a gradient and a glow, lit letter by letter
  reveal_text()      words that fade in left to right with a coloured leading edge
  tilt()             puts any layer on a plane turned in 3D (the swoops past close-ups)
  streaks()          long thin prism streaks sweeping diagonally
  orb()              a small glowing dot (the pill collapses into it, it opens into the logo)
  composite helpers  add() for light, over() for layers with alpha

Demo (about 10 s, the style's signature moves in the default Prism palette):
  python3 spectrum.py demo out/ [W H] [answer_frames_dir]
  ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p -crf 16 demo.mp4
answer_frames_dir is optional: PNG frames from render_answer.py (the HTML answer page). Without it the
demo draws a simpler answer page in Python.
Needs: pip install pillow numpy, and the Inter font."""
import os, sys, glob, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

# ---------------------------------------------------------------- palette
# The style's own palette ("Prism"). Replace PRISM with the brand's colours (2 to 4, in order) when
# the person said yes to their brand. Keep the order the same everywhere in one video.
PRISM = ["#19E3C2", "#B6F24A", "#FFB238", "#FF5C6C"]   # teal, lime, amber, coral
STAGE = "#0A0A0A"      # the stage
PAGE = "#101116"       # the answer page
INK = "#EDEDF0"        # light text
MUTED = "#8A8C96"      # grey status lines
EDGE = "#26282C"       # a field's resting outline


def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def spec(u, stops=None):
    """Colour at u (0..1, wraps) along the palette, looping back to the first colour."""
    st = [hexrgb(c) for c in (stops or PRISM)]; st = st + [st[0]]
    u = (u % 1) * (len(st) - 1); i = int(u); f = u - i; a, b = st[i], st[i + 1]
    return tuple(int(a[q] + (b[q] - a[q]) * f) for q in range(3))


def ramp(w, h, stops=None, loop=False):
    """Horizontal gradient image through the palette (no loop: first colour to last)."""
    st = [np.array(hexrgb(c), float) for c in (stops or PRISM)]
    if loop: st.append(st[0])
    x = np.linspace(0, len(st) - 1, w); i = np.minimum(x.astype(int), len(st) - 2); f = (x - i)[:, None]
    row = np.array(st)[i] * (1 - f) + np.array(st)[i + 1] * f
    return Image.fromarray(np.repeat(row[None], h, 0).astype(np.uint8))


# ---------------------------------------------------------------- helpers
def font(names, size):
    """First installed font whose file name contains one of names (e.g. 'InterDisplay-Medium')."""
    dirs = ["/usr/share/fonts", "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "C:/Windows/Fonts",
            os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts")]
    for n in names:
        for d in dirs:
            hits = [p for p in glob.glob(f"{d}/**/*{n}*.[ot]tf", recursive=True) if "Italic" not in p]
            hits.sort(key=lambda p: (os.path.splitext(os.path.basename(p))[0] != n, len(p)))
            if hits:
                return ImageFont.truetype(hits[0], size)
    return ImageFont.load_default(size)


def clamp(t): return min(max(t, 0.0), 1.0)
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3                      # ease out
def ease_io(t): t = clamp(t); return t * t * (3 - 2 * t)                 # ease in-out
def seg(t, a, b): return clamp((t - a) / (b - a))                       # 0..1 progress of t through a..b


def stage(W, H, seed=0):
    """Near-black stage with fine noise (dither) so the glows do not band after compression."""
    rng = np.random.default_rng(seed)
    a = np.full((H, W, 3), hexrgb(STAGE), np.float32) + rng.normal(0, 1.2, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def add(base, light, gain=1.0):
    """Add light onto an RGB image (screen-like, clipped)."""
    a = np.asarray(base, np.float32) + np.asarray(light, np.float32) * gain
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def over(base, layer, xy=(0, 0), alpha=1.0):
    """Paste an RGBA layer over an RGB base with an extra opacity."""
    if alpha <= 0: return base
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha)); layer = layer.copy(); layer.putalpha(a)
    out = base.convert("RGBA"); out.alpha_composite(layer, dest=(int(xy[0]), int(xy[1]))); return out.convert("RGB")


def glow(light, s, radii=(2, 10, 34), gains=(1.0, 0.9, 0.7)):
    """Bloom: the sharp light plus wider soft copies. Radii are for 1080 p and scale with s."""
    acc = np.zeros(np.asarray(light).shape, np.float32)
    for r, g in zip(radii, gains):
        acc += np.asarray(light.filter(ImageFilter.GaussianBlur(r * s)), np.float32) * g
    return Image.fromarray(np.clip(acc, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- the field and its band
def outline_points(box, r, n=900):
    """Points evenly round a rounded rectangle, clockwise from the top middle."""
    x0, y0, x1, y1 = box; r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    w, h = x1 - x0 - 2 * r, y1 - y0 - 2 * r; q = math.pi * r / 2
    segs = [w / 2, q, h, q, w, q, h, q, w / 2]; per = sum(segs); pts = []
    for k in range(n):
        L = k / n * per; j = 0
        while j < 8 and L > segs[j]: L -= segs[j]; j += 1
        if j == 0: p = (x0 + r + w / 2 + L, y0)
        elif j == 8: p = (x0 + r + L, y0)
        elif j == 2: p = (x1, y0 + r + L)
        elif j == 6: p = (x0, y1 - r - L)
        elif j == 4: p = (x1 - r - L, y1)
        else:
            cx, cy, a0 = {1: (x1 - r, y0 + r, -90), 3: (x1 - r, y1 - r, 0), 5: (x0 + r, y1 - r, 90), 7: (x0 + r, y0 + r, 180)}[j]
            a = math.radians(a0 + L / r * 180 / math.pi) if r else 0; p = (cx + r * math.cos(a), cy + r * math.sin(a))
        pts.append(p)
    return pts


def band(W, H, box, r, t, s, length=0.55, lap=1.8, drift=0.12, width=2.2, level=1.0, stops=None):
    """Light layer: a band of palette colour running round the field outline, brightest at its head.
    length = share of the outline lit (1.0 = the whole edge), lap = seconds per lap,
    drift = how fast the colours slide along the band, level 0..1 fades it."""
    light = Image.new("RGB", (W, H)); d = ImageDraw.Draw(light)
    pts = outline_points(box, r); n = len(pts); head = (t / lap) % 1 if lap else 0; w = width * s
    for k in range(n):
        u = (head - k / n) % 1                                # 0 at the head, growing backwards
        if u > length: continue
        a = level * (1 - u / length) ** 0.8 if length < 1 else level * (0.75 + 0.25 * math.cos(2 * math.pi * u))
        c = tuple(int(v * a) for v in spec(k / n + t * drift, stops)); x, y = pts[k]
        d.ellipse((x - w, y - w, x + w, y + w), fill=c)
    return glow(light, s, radii=(1.2, 8, 30, 70), gains=(1.5, 1.2, 1.3, 1.1))


def field(img, box, r, s, edge=True):
    """Black rounded field on top of the light (the halo shows only outside it)."""
    d = ImageDraw.Draw(img); d.rounded_rectangle(box, r, fill=(0, 0, 0), outline=hexrgb(EDGE) if edge else None, width=max(1, int(1.5 * s)))
    return img


# ---------------------------------------------------------------- type
def neon_text(text, size, s, lit=1.0, stroke=3, stops=None, fnt=None):
    """RGBA layer: outline letters with a palette gradient and a glow.
    lit 0..1 lights the letters left to right (each letter fades up over a short overlap)."""
    f = fnt or font(["InterDisplay-Medium", "Inter-Medium", "Inter"], size)
    pad = int(60 * s); bb = f.getbbox(text); w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    sw = max(1, int(stroke * s))
    full = Image.new("L", (w, h)); ImageDraw.Draw(full).text((pad - bb[0], pad - bb[1]), text, font=f, fill=255, stroke_width=sw, stroke_fill=255)
    inner = Image.new("L", (w, h)); ImageDraw.Draw(inner).text((pad - bb[0], pad - bb[1]), text, font=f, fill=255)
    ring = ImageChops.subtract(full, inner.filter(ImageFilter.MinFilter(3)))
    # per-letter reveal mask
    mask = Image.new("L", (w, h)); md = ImageDraw.Draw(mask); x = pad - bb[0]; N = max(1, len(text))
    for i, ch in enumerate(text):
        a = clamp(lit * (N + 2) - i) if lit < 1 else 1.0
        cw = f.getlength(ch); md.rectangle((x - 2, 0, x + cw + 2, h), fill=int(255 * a)); x += cw
    ring = ImageChops.multiply(ring, mask)
    col = ramp(w, h, stops); light = Image.merge("RGB", [ImageChops.multiply(c, ring) for c in col.split()])
    lightg = glow(light, s, radii=(1, 6, 22), gains=(1.0, 0.9, 0.6))
    a = np.asarray(lightg, np.float32); alpha = np.clip(a.max(2) * 1.4, 0, 255).astype(np.uint8)
    out = lightg.convert("RGBA"); out.putalpha(Image.fromarray(alpha)); return out


def reveal_text(img, xy, text, f, p, ink=INK, stops=None, edge_px=180):
    """Draw text that fades in left to right. p 0..1 is the reveal; the leading edge is tinted with the
    palette's first colour and fades to ink behind it (how typed words arrive in this style)."""
    bb = f.getbbox(text); w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 8
    m = Image.new("L", (w, h)); ImageDraw.Draw(m).text((-bb[0] + 2, -bb[1] + 4), text, font=f, fill=255)
    front = p * (w + edge_px); x = np.arange(w)
    a = np.clip((front - x) / edge_px, 0, 1)                           # 0 ahead of the edge, 1 well behind
    tint = np.clip(1 - (front - x) / (edge_px * 1.4), 0, 1)            # colour near the edge only
    c0 = np.array(hexrgb((stops or PRISM)[0]), float); c1 = np.array(hexrgb(ink), float)
    col = (c1[None] * (1 - tint[:, None]) + c0[None] * tint[:, None])
    rgb = np.repeat(col[None], h, 0).astype(np.uint8)
    lay = Image.fromarray(rgb).convert("RGBA")
    lay.putalpha(ImageChops.multiply(m, Image.fromarray(np.repeat((a * 255).astype(np.uint8)[None], h, 0))))
    return over(img, lay, (xy[0] + bb[0] - 2, xy[1] + bb[1] - 4))


# ---------------------------------------------------------------- 3D planes
def _coeffs(src, dst):
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def tilt(layer, W, H, centre, scale=1.0, yaw=0.0, pitch=0.0, roll=0.0, fov=900, blur=0.0, s=1.0):
    """Place an RGBA layer on a plane turned in 3D and project it onto a W x H canvas.
    yaw/pitch/roll in degrees; centre = where the plane's centre lands; blur = depth-of-field blur (px at 1080 p)."""
    w, h = layer.size; cx, cy = centre
    ry, rx, rz = (math.radians(a) for a in (yaw, pitch, roll))
    def proj(x, y):
        x, y, z = x * scale, y * scale, 0.0
        x, z = x * math.cos(ry) + z * math.sin(ry), -x * math.sin(ry) + z * math.cos(ry)
        y, z = y * math.cos(rx) - z * math.sin(rx), y * math.sin(rx) + z * math.cos(rx)
        x, y = x * math.cos(rz) - y * math.sin(rz), x * math.sin(rz) + y * math.cos(rz)
        k = fov * s / (fov * s + z); return (cx + x * k, cy + y * k)
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    dst = [proj(-w / 2, -h / 2), proj(w / 2, -h / 2), proj(w / 2, h / 2), proj(-w / 2, h / 2)]
    out = layer.transform((W, H), Image.PERSPECTIVE, _coeffs(src, dst), Image.BICUBIC)
    return out.filter(ImageFilter.GaussianBlur(blur * s)) if blur > 0 else out


def motion_blur(img, dx, dy, taps=7):
    """Directional blur along (dx, dy) pixels: use on the fast part of a swoop (6 to 10 px)."""
    if abs(dx) + abs(dy) < 1: return img
    a = np.asarray(img, np.float32); acc = np.zeros_like(a)
    for i in range(taps):
        f = i / (taps - 1) - 0.5; acc += np.roll(a, (int(round(dy * f)), int(round(dx * f))), (0, 1))
    return Image.fromarray((acc / taps).astype(np.uint8), img.mode)


# ---------------------------------------------------------------- streaks and orb
def streaks(W, H, t, s, n=5, seed=3, angle=-18, stops=None):
    """Light layer: n long thin streaks sweeping across the stage. t 0..1 is the sweep."""
    rng = np.random.default_rng(seed); light = Image.new("RGB", (W, H)); d = ImageDraw.Draw(light)
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for i in range(n):
        y0 = H * (0.15 + 0.7 * rng.random()); L = W * (0.35 + 0.35 * rng.random()); delay = 0.25 * rng.random()
        p = ease_io((t - delay) / 0.75); head = -L + p * (W + 2 * L); u0 = rng.random()
        for k in range(120):
            f = k / 119; x = head - f * L; a = (1 - f) ** 1.5 * math.sin(math.pi * clamp(p)) ** 0.5
            c = tuple(int(v * a) for v in spec(u0 + f * 0.5, stops)); w = (2.5 - 1.5 * f) * s
            px, py = W / 2 + (x - W / 2) * ca, y0 + (x - W / 2) * sa
            d.ellipse((px - w * 6, py - w, px + w * 6, py + w), fill=c)
    return glow(light, s, radii=(1.5, 9, 28), gains=(1.2, 0.9, 0.6))


def orb(W, H, centre, radius, t, s, stops=None):
    """Light layer: a small glowing dot whose colour turns slowly through the palette."""
    light = Image.new("RGB", (W, H)); d = ImageDraw.Draw(light); x, y = centre; r = radius * s
    d.ellipse((x - r, y - r, x + r, y + r), fill=spec(t * 0.6, stops))
    return glow(light, s, radii=(1, 6, 18), gains=(1.0, 0.8, 0.6))


# ---------------------------------------------------------------- answer page fallback (HTML is better)
def answer_page_py(w, h, s, q, lines, p):
    """Simple dark answer page drawn in Python (RGBA). render_answer.py + answer.html give a better one."""
    im = Image.new("RGBA", (w, h), hexrgb(PAGE) + (255,)); d = ImageDraw.Draw(im)
    ramp_line = ramp(w, max(1, int(3 * s))).convert("RGBA"); im.alpha_composite(ramp_line, (0, 0))
    fq = font(["Inter-Regular"], int(40 * s)); fs = font(["Inter-Regular"], int(24 * s))
    d.text((60 * s, 60 * s), q, font=fq, fill=hexrgb(INK)); y = 150 * s
    for i, L in enumerate(lines):
        a = clamp(p * len(lines) * 1.2 - i)
        if a <= 0: break
        im = reveal_text(im.convert("RGB"), (int(60 * s), int(y)), L, fs, a, ink=INK if i else MUTED).convert("RGBA"); y += 46 * s
    return im


# ---------------------------------------------------------------- demo
def demo(out, W, H, answer_dir=None):
    s = H / 1080; fps = 30; os.makedirs(out, exist_ok=True); vert = H > W
    big = font(["InterDisplay-Medium", "Inter-Medium"], int((150 if not vert else 120) * s))
    f30 = font(["Inter-Regular"], int(30 * s)); f40 = font(["Inter-Medium"], int(40 * s))
    name = neon_text("Feature One", int((170 if not vert else 120) * s), s, lit=1)
    q = "plan a calm weekend away with good food and no long drives"
    afr = sorted(glob.glob(os.path.join(answer_dir, "*.png"))) if answer_dir else []
    # pill button for the close-up
    btn = Image.new("RGBA", (int(760 * s), int(240 * s)), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
    bd.rounded_rectangle((40 * s, 40 * s, 720 * s, 200 * s), 80 * s, fill=(28, 30, 33, 255))
    bd.text((150 * s, 78 * s), "Feature", font=font(["Inter-Medium"], int(70 * s)), fill=hexrgb(INK))
    bd.ellipse((70 * s, 95 * s, 120 * s, 145 * s), outline=hexrgb(INK), width=int(6 * s))
    T = 10.0
    for i in range(int(T * fps)):
        t = i / fps; im = stage(W, H, seed=i)
        if t < 0.8:                                               # 1. one white word
            im = reveal_text(im, (int(W / 2 - big.getlength("Meet") / 2), int(H / 2 - 90 * s)), "Meet", big, ease(t / 0.45), edge_px=int(260 * s))
        elif t < 1.8:                                             # 2. neon name, lit letter by letter
            lay = neon_text("Feature One", int((170 if not vert else 120) * s), s, lit=ease((t - 0.8) / 0.6))
            im = over(im, lay, ((W - lay.width) / 2, (H - lay.height) / 2))
        elif t < 2.8:                                             # 3. swoop past a tilted close-up of the button
            p = ease_io((t - 1.8) / 1.0)
            lit = band(btn.width, btn.height, (40 * s, 40 * s, 720 * s, 200 * s), 80 * s, t, s, length=0.6, lap=1.2)
            b2 = add(lit, Image.new("RGB", btn.size)).convert("RGBA"); b2.alpha_composite(btn)
            b2.putalpha(ImageChops.lighter(btn.getchannel("A"), lit.convert("L").point(lambda v: min(255, v * 3))))
            lay = tilt(b2, W, H, (W * (0.75 - 0.45 * p), H * (0.6 - 0.15 * p)), scale=2.4 - 0.9 * p, yaw=-28 + 10 * p, pitch=18, roll=-14, blur=6 * (1 - p) + 1.5, s=s)
            lay = motion_blur(lay, -10 * s * math.sin(math.pi * p), 0)
            im = over(im, lay)
        elif t < 7.4:                                             # 4. the field: band laps, question reveals
            p = ease((t - 2.8) / 0.9)
            fw, fh = (980 * s if not vert else W * 0.9) * (0.55 + 0.45 * p), (150 * s) * (0.55 + 0.45 * p) + 60 * s * ease((t - 4.4) / 0.4)
            box = (W / 2 - fw / 2, H / 2 - fh / 2, W / 2 + fw / 2, H / 2 + fh / 2)
            lvl = 1 - seg(t, 6.9, 7.4)
            im = add(im, band(W, H, box, 40 * s, t, s, length=0.55 if t < 4.4 else 1.0, level=lvl))
            im = field(im, box, 40 * s, s)
            if t < 4.4:
                ImageDraw.Draw(im).text((box[0] + 40 * s, box[1] + 30 * s), "Ask anything", font=f30, fill=hexrgb(MUTED))
            else:
                words = q.split(); k = len(words) * ease((t - 4.4) / 1.1)
                L1, L2 = " ".join(words[:7]), " ".join(words[7:])
                im = reveal_text(im, (int(box[0] + 40 * s), int(box[1] + 32 * s)), L1, f30, clamp(k / 7), edge_px=int(120 * s))
                im = reveal_text(im, (int(box[0] + 40 * s), int(box[1] + 76 * s)), L2, f30, clamp((k - 7) / max(1, len(words) - 7)), edge_px=int(120 * s))
            if t > 6.9: im = Image.blend(im, stage(W, H, i), seg(t, 6.9, 7.4))
        elif t < 8.6:                                             # 5. answer page tilts in and streams
            p = ease((t - 7.4) / 0.6)
            if afr:
                lay = Image.open(afr[min(len(afr) - 1, int((t - 7.4) * fps))]).convert("RGBA")
                lay = lay.resize((W, int(lay.height * W / lay.width)))
                im = over(im, lay, (0, (H - lay.height) / 2), alpha=p)
            else:
                pg = answer_page_py(int(1500 * s), int(860 * s), s, q[:40] + "...", ["Searching 6 sources", "Here is a calm weekend plan,", "two hours away at most.", "Day one: the coast road."], (t - 7.4) / 1.1)
                lay = tilt(pg, W, H, (W / 2, H * (0.58 - 0.06 * p)), scale=0.95, yaw=-10, pitch=14 - 6 * p, blur=0, s=s)
                im = over(im, lay, alpha=p)
        elif t < 9.1:                                             # 6. streaks sweep across
            im = add(im, streaks(W, H, (t - 8.6) / 0.5, s))
        else:                                                     # 7. pill with the last line, collapses to the orb
            p = (t - 9.1) / 0.9; pw = (760 * s if not vert else W * 0.86); ph = 90 * s
            k = 1 - ease_io(seg(p, 0.7, 1.0)); bw = max(ph * 0.2, pw * k)
            box = (W / 2 - bw / 2, H / 2 - ph / 2 * max(0.2, k), W / 2 + bw / 2, H / 2 + ph / 2 * max(0.2, k))
            im = add(im, band(W, H, box, ph / 2, t, s, length=1.0, lap=1.0, level=1.0))
            im = field(im, box, ph / 2 * max(0.2, k), s, edge=False)
            if k > 0.9:
                txt = "Try it free today"; im = reveal_text(im, (int(W / 2 - f40.getlength(txt) / 2), int(H / 2 - 26 * s)), txt, f40, ease(p / 0.4), edge_px=int(150 * s))
            if k < 0.25: im = add(im, orb(W, H, (W / 2, H / 2), 10, t, s))
        im.save(f"{out}/{i:04d}.png")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "demo":
        print(__doc__); sys.exit(0)
    out = sys.argv[2]; W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1920, 1080)
    demo(out, W, H, sys.argv[5] if len(sys.argv) > 5 else None)
