"""Daylight Desktop style: draws one frame in code (Pillow + NumPy).

The style has two kinds of shot that alternate all the way through:
  1. Type card: an off-white page with one short line in near-black,
     revealed word by word (the last word may type in letter by letter).
  2. Desktop shot: the person's light-mode screen floating on a soft painted
     wallpaper, with a cursor that clicks things, and a camera that pushes in
     until the screen's white fills the frame.
Small extras sit on either: a status pill ("Working...", "Done"), a row of
app tiles on a frosted dock, a chat box that types a request.

The agent adapts these functions per shot and calls them once per frame
(30 fps), animating the numbers (t from 0 to 1) for each move.
Wallpaper: best from an image tool (see ../tools.md); wallpaper_code() is the
free fallback.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

FONT = "/usr/share/fonts/opentype/inter/Inter-{}.otf"   # Inter, free (Google Fonts)

PAPER = (247, 247, 245)      # type-card page  #F7F7F5
INK = (17, 17, 17)           # headline words  #111111
GREY = (120, 120, 120)       # pill and label words #787878
LINE = (214, 214, 210)       # pill outline    #D6D6D2
WHITE = (255, 255, 255)


def font(size, weight="SemiBold"):
    return ImageFont.truetype(FONT.format(weight), int(size))


def ease(t):
    """Ease in-out (cubic). Every move in this style uses it."""
    t = min(max(t, 0.0), 1.0)
    return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


# ---------- 1. type card ----------
def type_card(W, H, lines, shown_words, accent_word=None, accent="#111111",
              size=None, letters_of_last=None):
    """Off-white page, centred block of 1 to 2 lines.

    lines: list of strings (max two lines, max ~8 words in all).
    shown_words: how many words are visible so far (reveal one at a time).
    letters_of_last: if set, the newest word shows only this many letters,
    with a thin caret after it (the 'typing' finish).
    """
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    size = size or int(H * 0.085)                # about 92 px at 1080 high
    f = font(size, "SemiBold")
    words = [w for ln in lines for w in ln.split()]
    count = 0
    lh = int(size * 1.12)
    top = H / 2 - lh * len(lines) / 2
    for li, ln in enumerate(lines):
        full_w = d.textlength(ln, font=f)
        x = W / 2 - full_w / 2                   # layout as if the line were full
        y = top + li * lh
        for w in ln.split():
            if count >= shown_words:
                return img
            txt = w
            last = count == shown_words - 1
            if last and letters_of_last is not None:
                txt = w[:letters_of_last]
            col = accent if (accent_word and w.strip(".,") == accent_word) else INK
            if isinstance(col, str):
                col = tuple(int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
            d.text((x, y), txt, font=f, fill=col)
            if last and letters_of_last is not None:
                cx = x + d.textlength(txt, font=f) + 4
                d.line([cx, y + size * .1, cx, y + size * 1.05], fill=INK, width=3)
            x += d.textlength(w + " ", font=f)
            count += 1
    return img


# ---------- 2. wallpaper (free fallback) ----------
def wallpaper_code(W, H, colours=("#E86D2A", "#F2B43C", "#6FA58E", "#D9C7AE"), seed=1,
                   blur=0.08):
    """Soft painted-looking gradient: big blurred blobs of 3 to 4 warm colours
    plus fine grain. Use only when no image tool is connected."""
    rng = np.random.default_rng(seed)
    small = Image.new("RGB", (W // 8, H // 8), tuple(int(colours[-1].lstrip('#')[i:i+2], 16) for i in (0, 2, 4)))
    d = ImageDraw.Draw(small)
    for _ in range(14):
        c = colours[rng.integers(len(colours))]
        rgb = tuple(int(c.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
        cx, cy = rng.uniform(0, W // 8), rng.uniform(0, H // 8)
        r = rng.uniform(.15, .35) * W // 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb)
    small = small.filter(ImageFilter.GaussianBlur(W // 8 * blur))
    img = np.asarray(small.resize((W, H), Image.BICUBIC)).astype(np.float32)
    img += rng.normal(0, 4.0, (H, W, 1))         # grain, like the painted wallpapers
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def soft_shadow(size, radius, blur=40, opacity=60):
    w, h = size
    pad = blur * 3
    sh = Image.new("L", (w + pad * 2, h + pad * 2), 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + blur // 2, pad + w, pad + h + blur // 2],
                                         radius, fill=opacity)
    return sh.filter(ImageFilter.GaussianBlur(blur)), pad


def rounded(img, radius):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(m)
    return out


# ---------- 2. desktop shot ----------
def desktop(W, H, wall, screen, scale=.78, offset=(0, 0), radius=14):
    """The person's screenshot as a window on the wallpaper, square on, no tilt,
    with a soft grey shadow. scale = window width / frame width (0.72 to 0.82)."""
    img = wall.resize((W, H)).convert("RGB")
    sw = int(W * scale)
    sh = int(screen.size[1] * sw / screen.size[0])
    win = rounded(screen.convert("RGB").resize((sw, sh), Image.LANCZOS), radius)
    x = (W - sw) // 2 + offset[0]
    y = (H - sh) // 2 + offset[1]
    shadow, pad = soft_shadow((sw, sh), radius)
    img.paste((40, 40, 40), (x - pad, y - pad), shadow)
    img.paste(win, (x, y), win)
    return img, (x, y, sw, sh)


def camera(img, zoom=1.0, focus=(.5, .5)):
    """Push in on a point. zoom 1.0 = whole frame; 2.5 to 3.5 = a single button
    or line fills the frame (the screen's white then fills it). Ease zoom with
    ease() over 0.5 to 0.8 s."""
    W, H = img.size
    cw, ch = W / zoom, H / zoom
    cx = min(max(focus[0] * W, cw / 2), W - cw / 2)
    cy = min(max(focus[1] * H, ch / 2), H - ch / 2)
    box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
    return img.crop(box).resize((W, H), Image.LANCZOS)


# ---------- extras ----------
ARROW = [(0, 0), (0, 16.2), (3.9, 12.4), (6.6, 18.6), (9.2, 17.5), (6.6, 11.5), (12, 11.5)]


def cursor(img, pos, size=34, pressed=False):
    """Black macOS-style arrow with a white rim, tip at pos. Drawn 8x and scaled
    down; the rim is the arrow's shape grown outwards (not a stroked outline,
    which leaves spikes and stray lines at the corners). pressed=True draws it
    8% smaller."""
    size = size * (.92 if pressed else 1)
    k = 8
    s = size * k / 18.6
    pad = int(size * k * .15) + 8
    wpx, hpx = int(12 * s) + pad * 2, int(18.6 * s) + pad * 2
    m = Image.new("L", (wpx, hpx), 0)
    ImageDraw.Draw(m).polygon([(pad + x * s, pad + y * s) for x, y in ARROW], fill=255)
    rim, outer = max(2, int(round(size * k * .065))), m
    while rim > 0:
        step = min(rim, 4)
        outer = outer.filter(ImageFilter.MaxFilter(step * 2 + 1))
        rim -= step
    spr = Image.new("RGBA", (wpx, hpx), (255, 255, 255, 0))
    spr.putalpha(outer)
    spr.paste(Image.new("RGBA", (wpx, hpx), (12, 12, 12, 255)), (0, 0), m)
    spr = spr.resize((max(1, wpx // k), max(1, hpx // k)), Image.LANCZOS)
    img.paste(spr, (int(round(pos[0] - pad / k)), int(round(pos[1] - pad / k))), spr)
    return img


def status_pill(W, H, text, icon="spin", t=0.0, bg=PAPER):
    """A big outlined pill alone on the page: 'Working...' with a spinning
    swirl, or 'Done' with a tick. Sized to fill about 70% of the width."""
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    size = int(H * .085)
    f = font(size, "Medium")
    tw = d.textlength(text, font=f)
    pw, ph = tw + size * 2.6, size * 2.1
    x0, y0 = (W - pw) / 2, (H - ph) / 2
    d.rounded_rectangle([x0 + 4, y0 + 8, x0 + pw + 4, y0 + ph + 8], ph / 2, fill=(236, 236, 233))
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph / 2, fill=WHITE, outline=LINE, width=4)
    ix, iy, r = x0 + size * 1.0, y0 + ph / 2, size * .42
    if icon == "spin":
        a = (t * 360 * 1.5) % 360
        d.arc([ix - r, iy - r, ix + r, iy + r], a, a + 290, fill=GREY, width=max(3, size // 12))
    else:
        d.line([ix - r * .7, iy, ix - r * .15, iy + r * .6, ix + r * .8, iy - r * .7],
               fill=GREY, width=max(3, size // 12), joint="curve")
    d.text((x0 + size * 2.0, iy), text, font=f, fill=GREY, anchor="lm")
    return img


def dock(img, tiles, center, tile=120, gap=28, remove=None, remove_t=0.0):
    """A frosted rounded tray with app tiles (PIL images, square). remove = index
    of a tile that lifts out and the tray closes up, remove_t 0..1."""
    n = len(tiles)
    widths = []
    for i in range(n):
        k = 1 - ease(remove_t) if i == remove else 1
        widths.append((tile + gap) * k)
    tw = sum(widths) + gap
    th = tile + gap * 2
    cx, cy = center
    x0, y0 = int(cx - tw / 2), int(cy - th / 2)
    region = img.crop((x0, y0, x0 + int(tw), y0 + th)).filter(ImageFilter.GaussianBlur(18))
    frost = Image.blend(region, Image.new("RGB", region.size, WHITE), .35)
    img.paste(rounded(frost, th // 2), (x0, y0), rounded(frost, th // 2))
    ImageDraw.Draw(img).rounded_rectangle([x0, y0, x0 + tw, y0 + th], th // 2, outline=(255, 255, 255), width=2)
    x = x0 + gap
    for i, tl in enumerate(tiles):
        t = rounded(tl.convert("RGB").resize((tile, tile)), tile // 5)
        yy = y0 + gap
        if i == remove:
            yy -= int(ease(remove_t) * tile * 1.3)
        img.paste(t, (int(x), yy), t)
        x += widths[i]
    return img


if __name__ == "__main__":
    # Smoke test: one frame of each kind at 1920x1080 into /tmp.
    W, H = 1920, 1080
    type_card(W, H, ["Every note,", "in one place."], 5, letters_of_last=3).save("/tmp/dd-card.png")
    wall = wallpaper_code(W, H)
    shot = Image.new("RGB", (1600, 1000), WHITE)
    ImageDraw.Draw(shot).text((120, 120), "Weekly planning", font=font(64, "Bold"), fill=INK)
    frame, box = desktop(W, H, wall, shot)
    cursor(frame, (box[0] + 900, box[1] + 500))
    frame.save("/tmp/dd-desktop.png")
    camera(frame, 2.4, (.42, .3)).save("/tmp/dd-push.png")
    status_pill(W, H, "Working...", t=.3).save("/tmp/dd-pill.png")
    tiles = [Image.new("RGB", (100, 100), c) for c in ((40, 110, 240), (250, 250, 250), (230, 60, 60), (60, 180, 90))]
    dock(wall.copy(), tiles, (W // 2, H // 2), remove=2, remove_t=.5).save("/tmp/dd-dock.png")
    print("ok")
