"""Marble Flow drawing kit.

Draws the pieces every Marble Flow shot is made of, in Python with Pillow and NumPy:
the pale grey stage, grain-textured marbles, the soft white paths they ride on,
plain task rows and cards, and the big white sun disc. Run it to render a 3 second
demo (three marbles rolling along arcs and dropping into task rows):

    python3 marble.py demo_out/        # writes frames, then:
    ffmpeg -framerate 30 -i demo_out/%04d.png -pix_fmt yuv420p demo.mp4

Adapt it per video: build each shot as a function of time t (seconds) that returns
a frame, keep the camera moving, and never hard-cut (see VIDEO.md, "Motion and pacing").
"""
import functools, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
STAGE = (235, 236, 240)       # #EBECF0
STAGE_DEEP = (224, 228, 232)  # #E0E4E8, haze and far shapes
WHITE = (255, 255, 255)
INK = (30, 31, 33)            # #1E1F21
NAVY = (11, 22, 40)           # #0B1628
MARBLES = {
    "yellow": (241, 197, 31),  # #F1C51F
    "coral": (232, 68, 95),    # #E8445F
    "teal": (62, 211, 169),    # #3ED3A9
    "violet": (106, 90, 224),  # #6A5AE0
    "blue": (45, 156, 219),    # #2D9CDB
}

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

@functools.lru_cache(maxsize=4)
def _stage(w, h, seed):
    """Pale grey stage, a lighter floor band, very fine grain."""
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w, 3), np.float32) + STAGE
    floor = int(h * 0.78)
    a[floor:] = a[floor:] * 0.985 + 255 * 0.015
    a += rng.normal(0, 2.2, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def stage(w=W, h=H, seed=0):
    """Pale grey stage, a lighter floor band, very fine grain (cached)."""
    return _stage(w, h, seed).copy()

@functools.lru_cache(maxsize=64)
def marble(color, r, seed=1, light=(-0.35, -0.4)):
    """A flat-coloured ball with a painted grain texture and a soft shading edge.
    Never a glossy 3D sphere: it reads like a paper or gouache dot."""
    rng = np.random.default_rng(seed)
    s = r * 2
    y, x = np.mgrid[-r:r, -r:r] / r
    d = np.sqrt(x * x + y * y)
    shade = 1 - 0.18 * np.clip((x - light[0]) * 0.5 + (y - light[1]) * 0.5, 0, 1.4)
    grain = rng.normal(0, 1, (s, s))
    grain = np.array(Image.fromarray((grain * 40 + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r / 18)), np.float32)
    streak = np.sin((x * 3 + y * 7) * 4 + grain / 30) * 6
    rgb = np.array(tuple(color), np.float32)[None, None] * shade[..., None] + (grain[..., None] - 128) * 0.35 + streak[..., None]
    alpha = np.clip((1 - d) * r * 1.5, 0, 1) * 255
    out = np.dstack([np.clip(rgb, 0, 255), alpha]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def bezier(p0, p1, p2, p3, n=120):
    t = np.linspace(0, 1, n)[:, None]
    pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3
    return [tuple(p) for p in pts]

def path(img, pts, upto=1.0, width=26):
    """A soft white path (the track a marble rides), drawn up to a fraction of its length,
    with a faint grey shadow under it so it lifts off the stage."""
    k = max(2, int(len(pts) * upto))
    pts = pts[:k]
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).line([(x + 4, y + 6) for x, y in pts], fill=(150, 156, 165, 60), width=width, joint="curve")
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).line(pts, fill=WHITE + (255,), width=width, joint="curve")

def place(img, sprite, cx, cy, shadow=True):
    if shadow:
        sh = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((4, 8, sprite.width - 4, sprite.height), fill=(60, 70, 90, 55))
        sh = sh.filter(ImageFilter.GaussianBlur(sprite.width / 10))
        img.alpha_composite(sh, (int(cx - sprite.width / 2 + 3), int(cy - sprite.height / 2 + 6)))
    img.alpha_composite(sprite, (int(cx - sprite.width / 2), int(cy - sprite.height / 2)))

def font(size, bold=False):
    for f in (["Inter-SemiBold.ttf", "Inter-Medium.ttf"] if bold else ["Inter-Regular.ttf"]) + ["DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default()

def task_row(img, x, y, w, label, done=0.0, bar=None, bar_w=0.0):
    """A plain task row: white rounded card, a check circle, a label. done 0..1 fills the
    check in teal; bar is a marble colour that grows from the left (bar_w 0..1), as when a
    marble lands and the task turns into a timeline bar."""
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x, y, x + w, y + 64), 10, fill=(255, 255, 255, 235))
    if bar and bar_w > 0:
        d.rounded_rectangle((x, y, x + int(w * bar_w), y + 64), 10, fill=bar + (255,))
    c = MARBLES["teal"] if done > 0.5 else (190, 196, 204)
    d.ellipse((x + 20, y + 18, x + 48, y + 46), outline=c + (255,), width=3)
    if done > 0.5:
        d.line([(x + 27, y + 32), (x + 33, y + 38), (x + 42, y + 26)], fill=c + (255,), width=3)
    d.text((x + 66, y + 18), label, font=font(26), fill=(c if done > 0.5 else (70, 74, 80)) + (255,))

def sun(img, cx, cy, r):
    ImageDraw.Draw(img).ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE + (255,))

def demo_frame(t):
    """3 s demo: camera drifts right, three marbles roll down arcs and land in task rows."""
    cam = ease(t / 3) * 120
    img = stage().convert("RGBA")
    sun(img, int(1350 - cam * 0.3), 330, 210)
    rows = [("Write the brief", "yellow"), ("Pull references", "coral"), ("Book the shoot", "teal")]
    for i, (label, col) in enumerate(rows):
        y = 640 + i * 96
        p = bezier(np.array([220 + i * 160 - cam, 120.0]), np.array([520 - cam, 80.0 + i * 40]),
                   np.array([760 - cam, y - 220.0]), np.array([900 - cam, y + 32.0]))
        start = 0.25 * i
        k = ease((t - start) / 1.4)
        path(img, p, upto=max(k, 0.02))
        land = ease((t - start - 1.4) / 0.4)
        task_row(img, int(900 - cam), y, 640, label, done=land, bar=MARBLES[col], bar_w=land * 0.0)
        if k > 0 and land < 1:
            x, yy = p[min(len(p) - 1, int(k * (len(p) - 1)))]
            place(img, marble(MARBLES[col], 26, seed=i + 3), x, yy)
        elif land >= 1:
            place(img, marble(MARBLES[col], 26, seed=i + 3), 900 - cam + 600, y + 32, shadow=False)
    return img.convert("RGB")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "demo_out"
    os.makedirs(out, exist_ok=True)
    for f in range(90):
        demo_frame(f / 30).save(os.path.join(out, f"{f:04d}.png"))
