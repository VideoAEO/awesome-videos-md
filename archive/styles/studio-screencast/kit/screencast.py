"""Studio Screencast drawing kit (Pillow + NumPy).

Every part of the style that is added in the edit, drawn per frame:

  full_bleed(screen, size)          the recording filling the frame, square on, no zoom
  cursor_spot(img, x, y, press_age) the soft yellow spot under the cursor, with a click pulse
  flyin(base, card, t, t_in, t_out) a file window swinging in from the right in 3D, out down-left
  montage(screen, label, size)      a cold-open preview clip inset on the grey name mat
  wordmark(img, name, t, t_in)      the product's mark and name, big and white, over the presenter
  lower_third(img, handle, t, t_in) the closing "FOLLOW @HANDLE" strip with the red slash

General-vibe stand-ins (an explainer with no real screens):

  generic_app(size, typed, heading) a clean light-mode app with a prompt box on a pale blue glow
  generic_doc(size, title)          a document window to use as a fly-in card
  studio_plate(size)                a dark warm studio plate, only for tests; real videos use HeyGen

Run on its own for a smoke test:
  python3 screencast.py demo /tmp/ss-demo      (10 s of frames + demo.mp4 if ffmpeg is installed)
  python3 screencast.py still 6.6 /tmp/ss.png   (one frame of the demo)
"""
import math
import os
import subprocess
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FPS = 30

# Colours measured from the style's source (see VIDEO.md "Look")
MAT = (97, 97, 97)            # cold-open mat behind inset previews
MAT_TEXT = (138, 138, 138)    # the repeated name strip on the mat
SPOT = (246, 245, 138)        # cursor spot
GLOW = (196, 220, 248)        # pale blue glow behind a prompt box
APP_BG = (249, 249, 250)      # light-mode app background
SLASH = (227, 38, 43)         # lower-third red slash
INK = (31, 31, 31)

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/Library/Fonts", os.path.expanduser("~/Library/Fonts"),
             "/usr/share/fonts/truetype/inter", os.path.dirname(os.path.abspath(__file__))]


def font(weight="Medium", size=40):
    for d in FONT_DIRS:
        for ext in ("otf", "ttf"):
            p = os.path.join(d, f"Inter-{weight}.{ext}")
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if weight in ("Bold", "SemiBold") else "DejaVuSans.ttf", size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def full_bleed(screen, size=(W, H)):
    """The recording fills the frame exactly. This style never zooms or pans the screen:
    record at the output size (or larger, same shape) and the frame is the recording."""
    if screen.size == size:
        return screen.convert("RGB").copy()
    return screen.convert("RGB").resize(size, Image.LANCZOS)


def _cursor_arrow(scale=1.0):
    s = 3  # draw at 3x, scale down for clean edges
    pts = [(0, 0), (0, 34), (9, 26), (15, 40), (21, 37), (15, 24), (27, 24)]
    pts = [(x * s * scale + 4, y * s * scale + 4) for x, y in pts]
    im = Image.new("RGBA", (int(40 * s * scale), int(50 * s * scale)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon(pts, fill=(0, 0, 0, 255), outline=(255, 255, 255, 255))
    d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=int(3 * scale))
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)


_ARROW = None


def cursor_spot(img, x, y, press_age=None, scale=1.0):
    """Soft yellow spot (about 40 px across at 1080p, 75% opacity) centred on the cursor tip,
    and the arrow on top. press_age = seconds since the last click (None = no click):
    the spot swells to 1.4x and eases back over 0.35 s."""
    global _ARROW
    if _ARROW is None:
        _ARROW = _cursor_arrow(scale)
    r = 20 * scale
    if press_age is not None and 0 <= press_age < 0.35:
        r *= 1 + 0.4 * math.sin(math.pi * press_age / 0.35)
    pad = int(r * 2 + 8)
    spot = Image.new("L", (pad * 2, pad * 2), 0)
    ImageDraw.Draw(spot).ellipse((pad - r, pad - r, pad + r, pad + r), fill=int(255 * 0.75))
    spot = spot.filter(ImageFilter.GaussianBlur(r * 0.25))
    layer = Image.new("RGB", spot.size, SPOT)
    img.paste(layer, (int(x - pad), int(y - pad)), spot)
    img.paste(_ARROW, (int(x - 4), int(y - 4)), _ARROW)
    return img


def _shadowed(card, blur=42, alpha=0.38, offset=(0, 18)):
    pad = blur * 3
    sh = Image.new("L", (card.width + pad * 2, card.height + pad * 2), 0)
    if card.mode == "RGBA":
        sh.paste(card.split()[3].point(lambda v: int(v * alpha)), (pad, pad))
    else:
        ImageDraw.Draw(sh).rectangle((pad, pad, pad + card.width, pad + card.height), fill=int(255 * alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    return sh, pad, offset


def _persp_coeffs(dst, src):
    """Coefficients for Image.transform(PERSPECTIVE) mapping output quad dst to input quad src."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def _swing(card, angle, lean):
    """Card turned in 3D: rotated by angle (degrees, in the picture plane) and leaned back by
    lean (0..1: the far edge shrinks, like a door swinging toward you). Returns RGBA.
    Drawn at 2x and scaled down so the turned edges stay smooth."""
    card = card.resize((card.width * 2, card.height * 2), Image.LANCZOS)
    w, h = card.size
    sh = lean * 0.18 * h
    quad = [(0, sh), (w * (1 - lean * 0.06), 0), (w, h), (0, h - sh * 0.4)]
    th = math.radians(angle)
    cx, cy = w / 2, h / 2
    rot = [(cx + (x - cx) * math.cos(th) - (y - cy) * math.sin(th),
            cy + (x - cx) * math.sin(th) + (y - cy) * math.cos(th)) for x, y in quad]
    minx, miny = min(p[0] for p in rot), min(p[1] for p in rot)
    rot = [(x - minx, y - miny) for x, y in rot]
    ow, oh = int(max(p[0] for p in rot)) + 2, int(max(p[1] for p in rot)) + 2
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    rgba = card.convert("RGBA")
    out = rgba.transform((ow, oh), Image.PERSPECTIVE, _persp_coeffs(rot, src), Image.BICUBIC)
    mask = Image.new("L", (ow, oh), 0)
    ImageDraw.Draw(mask).polygon(rot, fill=255)
    out.putalpha(mask)
    out = out.resize((max(1, ow // 2), max(1, oh // 2)), Image.LANCZOS)
    return out, int(minx / 2), int(miny / 2)


def flyin(base, card, t, t_in, t_out, width_frac=0.66, centre=(0.60, 0.48)):
    """A file window swings in from the right edge: it starts turned about 9 degrees and leaned
    back in 3D, travels in and settles flat over 0.5 s (ease out), holds perfectly still, then
    swings out to the bottom left (0.4 s, ease in) at t_out. A big soft shadow sits under it;
    the screen behind is not dimmed. card: an RGB image of the window (a screenshot of the file
    the voice names, or generic_doc())."""
    if t < t_in or t > t_out + 0.4:
        return base
    cw = int(base.width * width_frac)
    ch = int(card.height * cw / card.width)
    c = card.convert("RGB").resize((cw, ch), Image.LANCZOS)
    cx, cy = int(base.width * centre[0] - cw / 2), int(base.height * centre[1] - ch / 2)
    if t < t_in + 0.5:
        k = ease_out((t - t_in) / 0.5)
        x, y = base.width * 0.35 * (1 - k) + cx, cy + 40 * (1 - k)
        angle, lean = -9 * (1 - k), 1 - k
    elif t <= t_out:
        x, y, angle, lean = cx, cy, 0, 0
    else:
        k = ease((t - t_out) / 0.4) ** 1.6
        x, y = cx + (-cw * 1.1 - cx) * k, cy + base.height * 0.45 * k
        angle, lean = 10 * k, k
    if angle == 0 and lean == 0:
        im, ox, oy = c.convert("RGBA"), 0, 0
    else:
        im, ox, oy = _swing(c, angle, lean)
    x, y = int(x) + ox, int(y) + oy
    sh, pad, off = _shadowed(im)
    base.paste((0, 0, 0), (x - pad + off[0], y - pad + off[1]), sh)
    base.paste(im, (x, y), im)
    return base


def montage(screen, label, size=(W, H), inset=0.90):
    """Cold-open preview clip: the screen at 90% on a flat grey mat, a strip of the channel or
    product name repeated in small bold capitals along the top margin. Hard cut to the next
    clip every 1.2 to 1.6 s; nothing moves inside the mat except the recording itself."""
    img = Image.new("RGB", size, MAT)
    d = ImageDraw.Draw(img)
    f = font("Bold", int(size[1] * 0.024))
    word = label.upper() + "   "
    step = d.textlength(word, font=f)
    x = -step * 0.4
    while x < size[0]:
        d.text((x, size[1] * 0.006), word, font=f, fill=MAT_TEXT)
        x += step
    sw, sh = int(size[0] * inset), int(size[1] * inset)
    img.paste(screen.convert("RGB").resize((sw, sh), Image.LANCZOS), ((size[0] - sw) // 2, int(size[1] * 0.05)))
    return img


def placeholder_mark(size, letter="B", colour=(64, 120, 245)):
    """A plain stand-in mark for tests: a rounded square in one accent colour with a white letter.
    In a real video always use the brand's own logo file."""
    s = size * 3
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, s - 1, s - 1), int(s * 0.26), fill=colour + (255,))
    d.text((s / 2, s / 2), letter, font=font("Bold", int(s * 0.62)), fill=(255, 255, 255, 255), anchor="mm")
    return im.resize((size, size), Image.LANCZOS)


def wordmark(img, name, t, t_in, logo=None, t_out=None):
    """The product's mark and name, about 130 px at 1080p, white with a soft shadow, sitting in
    the lower middle over the presenter's chest. Rises 14 px and fades in over 0.45 s; stays
    3 to 6 s; fades out over 0.3 s at t_out. logo: RGBA image of the brand's mark (or None)."""
    if t < t_in or (t_out is not None and t > t_out + 0.3):
        return img
    a = ease_out((t - t_in) / 0.45)
    if t_out is not None and t > t_out:
        a *= 1 - ease((t - t_out) / 0.3)
    sc = img.height / 1080
    f = font("Medium", int(130 * sc))
    lw = int(118 * sc)
    mark = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS) if logo else placeholder_mark(lw, name[:1])
    d = ImageDraw.Draw(img)
    tw = d.textlength(name, font=f)
    gap = int(28 * sc)
    total = mark.width + gap + tw
    x0 = int((img.width - total) / 2)
    y0 = int(img.height * 0.70 + (1 - a) * 14 * sc)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((x0 + mark.width + gap, y0), name, font=f, fill=(0, 0, 0, 150))
    shadow = layer.filter(ImageFilter.GaussianBlur(14 * sc))
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    layer.paste(mark, (x0, y0 + int(18 * sc)), mark)
    ImageDraw.Draw(layer).text((x0 + mark.width + gap, y0), name, font=f, fill=(255, 255, 255, 255))
    out = Image.alpha_composite(Image.alpha_composite(img.convert("RGBA"), _fade(shadow, a)), _fade(layer, a))
    return out.convert("RGB")


def _fade(layer, a):
    if a >= 1:
        return layer
    r, g, b, al = layer.split()
    al = al.point(lambda v: int(v * a))
    return Image.merge("RGBA", (r, g, b, al))


def lower_third(img, handle, t, t_in):
    """The closing follow strip, bottom left over the presenter: a dark see-through bar, a red
    slash at each end, a row of small white round icons, "FOLLOW @HANDLE" in bold white capitals.
    Wipes in from the left over 0.5 s. Icons here are plain circles: use the real platform icons
    the user is allowed to show, or none."""
    if t < t_in:
        return img
    sc = img.height / 1080
    k = ease_out((t - t_in) / 0.5)
    f = font("Bold", int(44 * sc))
    text = f"FOLLOW @{handle.upper()}"
    d0 = ImageDraw.Draw(img)
    icons = 6
    ir = int(15 * sc)
    bar_w = int(40 * sc + icons * (ir * 2 + 12 * sc) + 24 * sc + d0.textlength(text, font=f) + 50 * sc)
    bar_h = int(74 * sc)
    x0, y0 = int(34 * sc), int(img.height - 150 * sc)
    vis = int(bar_w * k)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle((x0, y0, x0 + vis, y0 + bar_h), fill=(10, 10, 12, 120))
    d.polygon([(x0, y0 + bar_h), (x0 + 14 * sc, y0), (x0 + 24 * sc, y0), (x0 + 10 * sc, y0 + bar_h)], fill=SLASH)
    if k > 0.6:
        a = int(255 * ease((k - 0.6) / 0.4))
        cx = x0 + 40 * sc + ir
        for _ in range(icons):
            d.ellipse((cx - ir, y0 + bar_h / 2 - ir, cx + ir, y0 + bar_h / 2 + ir), fill=(255, 255, 255, a))
            cx += ir * 2 + 12 * sc
        d.text((cx + 12 * sc, y0 + bar_h / 2), text, font=f, fill=(255, 255, 255, a), anchor="lm")
    ex = x0 + vis
    d.polygon([(ex - 10 * sc, y0 + bar_h), (ex + 4 * sc, y0), (ex + 12 * sc, y0), (ex - 2 * sc, y0 + bar_h)], fill=SLASH)
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


# ---------- general-vibe stand-ins ----------

@lru_cache(maxsize=64)
def generic_app(size=(W, H), typed="", heading="Let's get ahead of the week", caret=True):
    """A clean light-mode assistant app: thin left rail of grey icons, a centred heading, a prompt
    box with a soft pale-blue glow behind it, three suggestion rows. Unbranded."""
    s = 2
    w, h = size[0] * s, size[1] * s
    img = Image.new("RGB", (w, h), APP_BG)
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w * 0.5, h * 0.42
    g = np.exp(-(((xx - cx) / (w * 0.34)) ** 2 + ((yy - cy) / (h * 0.30)) ** 2)) ** 0.8
    arr = np.array(img).astype(float)
    for k in range(3):
        arr[..., k] = arr[..., k] * (1 - g * 0.9) + GLOW[k] * g * 0.9
    img = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(img)
    for i in range(6):
        y = 60 * s + i * 52 * s
        d.rounded_rectangle((24 * s, y, 44 * s, y + 20 * s), 6 * s, outline=(120, 120, 128), width=2 * s)
    d.ellipse((22 * s, h - 70 * s, 50 * s, h - 42 * s), fill=(26, 115, 232))
    fh = font("Regular", 46 * s)
    d.text((w / 2, h * 0.27), heading, font=fh, fill=INK, anchor="mm")
    bx0, by0, bx1, by1 = w * 0.30, h * 0.33, w * 0.70, h * 0.50
    d.rounded_rectangle((bx0, by0, bx1, by1), 28 * s, fill=(255, 255, 255), outline=(225, 228, 233), width=2 * s)
    fb = font("Regular", 24 * s)
    txt = typed if typed else "Ask anything"
    col = INK if typed else (140, 140, 150)
    lines, line = [], ""
    for word in txt.split(" "):
        if d.textlength(line + word, font=fb) > (bx1 - bx0 - 60 * s):
            lines.append(line)
            line = ""
        line += word + " "
    lines.append(line)
    for i, ln in enumerate(lines[:4]):
        d.text((bx0 + 30 * s, by0 + 28 * s + i * 36 * s), ln.rstrip(), font=fb, fill=col)
    if caret and typed:
        lx = bx0 + 30 * s + d.textlength(lines[min(len(lines), 4) - 1].rstrip(), font=fb) + 4 * s
        ly = by0 + 28 * s + (min(len(lines), 4) - 1) * 36 * s
        d.rectangle((lx, ly, lx + 2 * s, ly + 30 * s), fill=INK)
    d.ellipse((bx1 - 60 * s, by1 - 60 * s, bx1 - 24 * s, by1 - 24 * s), fill=(26, 115, 232))
    fs = font("Medium", 20 * s)
    fsm = font("Regular", 17 * s)
    d.text((bx0, by1 + 50 * s), "Suggestions", font=fs, fill=INK)
    for i, (a, b) in enumerate([("Sort my inbox", "Pull out what needs a reply today"),
                                ("Prep my next call", "Notes and links from past meetings"),
                                ("List my open tasks", "Across mail, chat and docs")]):
        y = by1 + 92 * s + i * 58 * s
        d.text((bx0, y), a, font=fsm, fill=INK)
        d.text((bx0, y + 24 * s), b, font=fsm, fill=(130, 130, 140))
    return img.resize(size, Image.LANCZOS)


@lru_cache(maxsize=64)
def generic_doc(size=(1400, 860), title="Quarterly plan"):
    """A document window for a fly-in: title bar, a toolbar row, a blue title, grey text lines."""
    w, h = size
    img = Image.new("RGB", size, (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, w, 64), fill=(246, 248, 252))
    d.rounded_rectangle((18, 16, 50, 48), 6, fill=(66, 133, 244))
    d.text((66, 32), title, font=font("Medium", 26), fill=INK, anchor="lm")
    d.rectangle((0, 64, w, 112), fill=(237, 242, 250))
    for i in range(18):
        d.rounded_rectangle((24 + i * 40, 78, 48 + i * 40, 98), 4, fill=(190, 196, 206))
    d.text((140, 170), title, font=font("Regular", 54), fill=(26, 86, 196))
    y = 260
    for i in range(14):
        ln = int((0.55 + 0.4 * ((i * 37) % 11) / 10) * (w - 280))
        d.rounded_rectangle((140, y, 140 + ln, y + 14), 7, fill=(205, 208, 214))
        y += 40 if i % 5 != 4 else 70
    return img


@lru_cache(maxsize=64)
def studio_plate(size=(W, H)):
    """Dark warm studio stand-in for tests only (shelves, one warm lamp top left). A real video
    puts the HeyGen presenter here, rendered on a background like this."""
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    arr = np.zeros((h, w, 3))
    base = np.array([28, 22, 19], float)
    arr[:] = base
    lamp = np.exp(-(((xx - w * 0.12) / (w * 0.18)) ** 2 + ((yy - h * 0.16) / (h * 0.25)) ** 2))
    arr += lamp[..., None] * np.array([120, 90, 55])
    for row in (0.22, 0.42, 0.62):
        band = np.exp(-((yy - h * row) / (h * 0.006)) ** 2)
        arr += band[..., None] * np.array([30, 24, 20])
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr)
    d = ImageDraw.Draw(img)
    d.ellipse((w * 0.08, h * 0.10, w * 0.16, h * 0.24), fill=(255, 232, 170))
    d.ellipse((w * 0.38, h * 0.20, w * 0.62, h * 0.62), fill=(48, 40, 36))   # head/shoulders stand-in
    d.rounded_rectangle((w * 0.28, h * 0.55, w * 0.72, h * 1.05), int(w * 0.08), fill=(24, 30, 44))
    return img


# ---------- demo ----------

TYPED = "Compare five local bakeries on price, delivery and offers, and put it in a table"


def demo_frame(t):
    if t < 2.4:  # presenter + wordmark
        img = studio_plate().copy()
        return wordmark(img, "Brightdesk", t, 0.5, t_out=2.1)
    if t < 4.2:  # cold-open montage, hard cut every 0.6 s here (1.2-1.6 s in a real video)
        i = int((t - 2.4) / 0.6)
        screens = [generic_app(typed=TYPED[:40], caret=False), generic_doc((W, H), "Bakery prices"),
                   generic_app(heading="Your results are ready", typed=TYPED, caret=False)]
        return montage(screens[i % 3], "Your Name")
    if t < 8.6:  # full-bleed screen take with cursor, typing, click, file fly-in
        n = int(min(1, (t - 4.2) / 1.6) * len(TYPED))
        img = full_bleed(generic_app(typed=TYPED[:n]))
        img = flyin(img, generic_doc(title="Bakery prices"), t, 6.3, 7.9)
        k = ease((t - 5.3) / 0.6)
        x, y = 1000 + (1302 - 1000) * k, 700 + (498 - 700) * k
        press = t - 6.0 if t >= 6.0 else None
        return cursor_spot(img, x, y, press)
    img = studio_plate().copy()  # close: presenter + follow strip
    return lower_third(img, "yourname", t, 8.8)


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "still":
        demo_frame(float(sys.argv[2])).save(sys.argv[3])
        return
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/ss-demo"
    os.makedirs(out, exist_ok=True)
    n = int(10 * FPS)
    for i in range(n):
        demo_frame(i / FPS).save(os.path.join(out, f"{i:04d}.png"))
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(out, "%04d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", os.path.join(out, "demo.mp4")], check=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("frames written; install ffmpeg to encode demo.mp4")
    print("done:", out)


if __name__ == "__main__":
    main()
