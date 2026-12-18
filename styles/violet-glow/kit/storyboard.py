import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vg import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)


def bar_word(base, txt, cx, cy, size, bar=VIOLET, sel=1.0, italic=False):
    f = font(size, "ExtraBold", italic)
    L = text_layer(txt, f, WHITE)
    w = L.width - 80; asc, desc = f.getmetrics()
    x0 = cx - w / 2 - 14; top = cy - L.height / 2 + 20 + asc - size * 0.80
    bot = cy - L.height / 2 + 20 + asc - size * 0.17
    d = ImageDraw.Draw(base)
    d.rectangle([x0, top, x0 + (w + 28) * sel, bot], fill=bar + (255,))
    put(base, L, cx, cy)
    return x0, top, w + 28, bot


# 1 ---- the selected word
def f1():
    im = stage(sphere=(250, 1650, 760))
    x0, top, w, bot = bar_word(im, "ideas", 540, 780, 190)
    word(im, "your best", 540 - w / 2 + 150, 655, 54, "Bold")
    word(im, "are stuck in a blog", 560, 905, 46, "Medium", italic=True, alpha=0.9)
    pointer(im, x0 + w + 6, bot - 30)
    return bloom_fringe(im)


# 2 ---- lockup beside the chrome mouse
def lockup(im, x_right, y_big, big, big_size, above, below):
    f = font(big_size, "ExtraBold"); L = text_layer(big, f, WHITE); bw = L.width - 80
    cx = x_right - bw / 2
    asc = f.getmetrics()[0]
    top = y_big - L.height / 2 + 20 + asc - big_size * 0.80; bot = y_big - L.height / 2 + 20 + asc - big_size * 0.17
    ImageDraw.Draw(im).rectangle([cx - bw / 2 - 12, top, cx + bw / 2 + 12, bot], fill=(200, 40, 230, 255))
    put(im, L, cx, y_big)
    y = y_big - big_size * 0.62 - 52 * (len(above) - 1)
    for t in above:
        word(im, t, cx - bw / 2 + font(56, "Bold").getlength(t) / 2 + 20, y, 56, "Bold"); y += 52
    word(im, below, x_right - font(52, "Bold").getlength(below) / 2, y_big + big_size * 0.48, 52, "Bold")
    return cx - bw / 2


def f2():
    im = stage(glow_at=(0.55, 0.45), seed=2)
    obj(im, "bubble", 980, 1500, 260, blur=26, rot=10, alpha=0.6, gain=0.9)
    left = lockup(im, 1000, 900, "scroll", 170, ["buyers", "don't"], "anymore")
    obj(im, "scroll", left - 200, 890, 320, gain=0.95, rot=-8)
    return bloom_fringe(im, strength=0.45)


# 3 ---- the glowing verb with floating objects
def f3():
    im = stage(sphere=(820, 1900, 820), seed=3, glow_at=(0.5, 0.42))
    obj(im, "bubble", 170, 420, 380, blur=12, rot=12, alpha=0.95, gain=0.95)
    obj(im, "magnifier", 930, 1230, 420, blur=22, rot=-14, alpha=0.85, gain=0.9)
    obj(im, "play", 100, 1420, 220, blur=30, rot=20, alpha=0.6, gain=0.9)
    word(im, "they", 540, 690, 64, "Bold")
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    word(halo, "ask", 560, 830, 260, "ExtraBold", italic=True, fill=MAGENTA)
    halo = halo.filter(ImageFilter.GaussianBlur(28)); halo.putalpha(halo.getchannel("A").point(lambda v: int(v * 0.8)))
    im.alpha_composite(halo); word(im, "ask", 560, 830, 260, "ExtraBold", italic=True, fill=(190, 60, 245))
    return bloom_fringe(im, strength=0.5)


# 4 ---- object hero: the play button with the word "video"
def f4():
    im = stage(sphere=(-150, 1950, 720), seed=4, glow_at=(0.5, 0.40))
    obj(im, "magnifier", 960, 330, 300, blur=26, rot=24, alpha=0.6, gain=0.9)
    obj(im, "play", 540, 640, 430, gain=0.95)
    word(im, "pulled from a", 540, 935, 54, "Bold")
    word(im, "video", 540, 1060, 200, "ExtraBold")
    return bloom_fringe(im, strength=0.45)


# 5 ---- the final stack
def f5():
    im = stage(sphere=(820, 1950, 760), seed=5, glow_at=(0.5, 0.48))
    obj(im, "play", 830, 520, 340, blur=12, rot=-10, alpha=0.9, gain=0.9)
    obj(im, "scroll", 180, 1350, 300, blur=26, rot=14, alpha=0.6, gain=0.9)
    word(im, "move", 540, 990, 260, "ExtraBold", fill=(120, 40, 190), blur=7)
    word(im, "it", 540, 830, 175, "ExtraBold")
    word(im, "make", 540, 710, 112, "ExtraBold")
    return bloom_fringe(im, strength=0.55, fringe=5)


frames = [f1(), f2(), f3(), f4(), f5()]
for i, f in enumerate(frames, 1):
    f.convert("RGB").save(f"{OUT}/frame-{i:02d}.png")

# sheet
lines = [("0.0 – 2.0 s", "“Your best ideas are stuck in a blog.”", "Pointer drags the violet bar across the key word. Click sounds."),
         ("2.0 – 4.2 s", "“But buyers don't scroll anymore.”", "Light-bar wipe. Lockup builds word by word beside a chrome scroll-down badge; “scroll” snaps white on its magenta bar."),
         ("4.2 – 6.0 s", "“They ask.”", "Hard cut. The verb builds letter by letter; chrome speech bubble and magnifier drift past out of focus."),
         ("6.0 – 8.6 s", "“And the answer gets pulled from a video.”", "Push in: the chrome play button rises into focus, then “video” builds under it."),
         ("8.6 – 10.5 s", "“So make it move.”", "Final stack builds as the play button drifts out of focus. Deep hit on “move”.")]
tw, th = 432, 768; pad = 36; capH = 250
S = Image.new("RGB", (pad + 5 * (tw + pad), 150 + th + capH + pad), (14, 12, 18)); d = ImageDraw.Draw(S)
d.text((pad, 40), "Violet Glow preview  ·  storyboard v3  ·  10.5 s, 9:16", font=font(44, "Bold", tight=False), fill=(240, 236, 246))
def wrap(t, f, w):
    out, cur = [], ""
    for wd in t.split():
        if f.getlength((cur + " " + wd).strip()) <= w: cur = (cur + " " + wd).strip()
        else: out.append(cur); cur = wd
    return out + [cur]
for i, (f, (tm, vo, note)) in enumerate(zip(frames, lines)):
    x = pad + i * (tw + pad)
    S.paste(f.convert("RGB").resize((tw, th), Image.LANCZOS), (x, 130))
    d.text((x, 130 + th + 16), f"{i + 1}   {tm}", font=font(26, "SemiBold", tight=False), fill=(190, 120, 240))
    y = 130 + th + 58
    for l in wrap(vo, font(28, "SemiBold", tight=False), tw): d.text((x, y), l, font=font(28, "SemiBold", tight=False), fill=(240, 236, 246)); y += 36
    y += 6
    for l in wrap(note, font(22, "Regular", tight=False), tw): d.text((x, y), l, font=font(22, "Regular", tight=False), fill=(160, 156, 172)); y += 29
S.save(f"{OUT}/storyboard-v3.jpg", quality=92)
print("ok")
