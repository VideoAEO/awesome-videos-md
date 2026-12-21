"""Sample storyboard for the Neon UI style: four shots of a made-up notes app, 1920x1080."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from neon import *
W, H = 1920, 1080
pal = Palette("#1F6FFF")
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def fake_screen(w=1600, h=1000):
    """A plain, generic app screen drawn in code. In a real video this is the person's own screenshot."""
    s = Image.new("RGB", (w, h), (12, 15, 24)); d = ImageDraw.Draw(s)
    d.rectangle([0, 0, 300, h], fill=(17, 21, 33))
    d.rounded_rectangle([30, 34, 70, 74], 10, fill=pal.accent); d.text((86, 36), "Tidy", font=font(34, "Bold"), fill=pal.white)
    for i, t in enumerate(["Home", "My notes", "Shared", "Projects", "Archive"]):
        y = 130 + i * 62
        if i == 1: d.rounded_rectangle([18, y - 12, 282, y + 40], 12, fill=(28, 40, 72))
        d.ellipse([36, y + 2, 58, y + 24], outline=pal.grey, width=3); d.text((76, y), t, font=font(28, "Medium"), fill=pal.white if i == 1 else pal.grey)
    d.text((360, 40), "My notes", font=font(54, "Bold"), fill=pal.white)
    d.rounded_rectangle([w - 300, 44, w - 40, 104], 16, fill=pal.accent); d.text((w - 270, 56), "+ New page", font=font(30, "SemiBold"), fill=(255, 255, 255))
    titles = ["Launch plan", "Team retro", "Q3 goals", "Hiring notes", "Design review", "Weekly sync"]
    for i, t in enumerate(titles):
        cx = 360 + (i % 3) * 400; cy = 150 + (i // 3) * 400
        d.rounded_rectangle([cx, cy, cx + 370, cy + 360], 22, fill=(20, 25, 40), outline=(40, 48, 72), width=2)
        d.text((cx + 28, cy + 28), t, font=font(34, "SemiBold"), fill=pal.white)
        for j in range(5):
            ww = [290, 250, 300, 200, 260][(i + j) % 5]
            d.rounded_rectangle([cx + 28, cy + 96 + j * 44, cx + 28 + ww, cy + 112 + j * 44], 8, fill=(44, 52, 76))
        d.rounded_rectangle([cx + 28, cy + 310, cx + 130, cy + 338], 14, fill=(28, 40, 72))
    return s

def shot1():  # words build on the dark stage, a light ring behind
    img = stage(W, H, pal, cy=.5, radius=.7, strength=.6)
    img = light_ring(img, pal, (W//2, H//2), 440, arc=(120, 420), amount=1.2)
    img = words(img, [("Your", 0), ("notes", 0), ("are", 0)], pal, 96, (W//2, H//2 - 50))
    img = words(img, [("everywhere.", 1)], pal, 112, (W//2, H//2 + 70))
    return vignette(img)

def shot2():  # the glowing button, cursor clicks it
    img = stage(W, H, pal, cy=.5, radius=.6, strength=1.0)
    b = pill_button("+  New page", pal, size=104)
    _, rim = glow_card(b.size, pal, r=b.size[1]//3, rim=5)
    x, y = (W - b.size[0])//2, (H - b.size[1])//2
    img = place(img, b, (x, y), rim, pal, glow=2.2)
    c = cursor(1.6, press=1)
    base = img.convert("RGBA"); base.alpha_composite(c, (x + b.size[0] - 120, y + b.size[1] - 40)); img = base.convert("RGB")
    return vignette(img)

def shot3():  # the screen square on in a glowing frame, building in from pixel blocks, caption beside
    img = stage(W, H, pal, cx=.66, cy=.45, radius=.75, strength=1.1)
    scr = fake_screen(1600, 1300)
    card, rim = glow_card((1150, 935), pal, r=30, rim=4, content=scr)
    card = pixel_reveal(card, .9, pal, block=46)
    x, y = 700, 200
    img = place(img, card, (x, y), rim, pal, glow=1.2)
    img = light_band(img, pal, (x, y, x + 1150, H + 40))
    bar = Image.new("RGBA", (1150, 44), (0, 0, 0, 0)); ImageDraw.Draw(bar).rounded_rectangle([0, 0, 1149, 43], 22, fill=(8, 10, 16, 255), outline=pal.accent + (255,), width=2)
    ImageDraw.Draw(bar).text((26, 8), "Desktop   1280", font=font(22, "Medium"), fill=pal.grey)
    img = place(img, bar, (x, y - 80), bar, pal, glow=.8)
    img = words(img, [("Everything", 0), ("your", 0)], pal, 64, (360, 420), glow=.6)
    img = words(img, [("team", 0), ("writes,", 0)], pal, 64, (360, 500), glow=.6)
    img = words(img, [("in", 1), ("one", 1), ("place", 1)], pal, 88, (360, 610))
    return vignette(img)

def shot4():  # logo end card, light from below, URL pill
    img = stage(W, H, pal, cy=.55, radius=.55, strength=1.1)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([W//2 - 250, 400, W//2 - 150, 500], 24, fill=pal.accent + (255,))
    d.text((W//2 - 120, 388), "Tidy", font=font(120, "Bold"), fill=pal.white + (255,))
    img = add_glow(img, L, 50, 1.6, pal.accent); base = img.convert("RGBA"); base.alpha_composite(L); img = base.convert("RGB")
    return vignette(img)

for i, f in enumerate([shot1, shot2, shot3, shot4], 1):
    f().save(f"{out}/shot-{i:02d}.png")
print("done")
