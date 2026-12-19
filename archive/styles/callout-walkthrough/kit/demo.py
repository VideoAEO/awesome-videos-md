"""A 14 second kit demo of Callout Walkthrough, made only from code.

No real product, person or footage: the app is a made-up, unbranded file
app drawn here, and the presenter is a flat stand-in figure where a real
video puts the user's HeyGen face (see "Presenter" in ../VIDEO.md).
It shows every move of the style in order, with sound cues for mix.py.

  python3 demo.py still 6.2 out.png       one frame
  python3 demo.py range 0 420 frames/     frames 0..419 at 30 fps
  python3 demo.py cues                    print sound cue times (json)
"""
import json
import sys

from PIL import Image, ImageDraw

import callout as cw

W, H, FPS = 1920, 1080, 30


def generic_app(W, H, state=0):
    """Light, unbranded file app at full frame size (sidebar, list, prompt)."""
    img = Image.new("RGB", (W, H), (248, 247, 244))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H * .06], fill=(238, 236, 232))
    for i, c in enumerate([(236, 106, 94), (245, 191, 79), (98, 197, 84)]):
        d.ellipse([24 + i * 30, H * .03 - 9, 42 + i * 30, H * .03 + 9], fill=c)
    d.rectangle([0, H * .06, W * .18, H], fill=(240, 238, 234))
    f = cw.inter(H * .022, "Medium")
    fs = cw.inter(H * .02, "Regular")
    for i, t in enumerate(["Home", "Projects", "Shared", "Archive", "Settings"]):
        d.text((W * .03, H * (.12 + .055 * i)), t, font=f, fill=(70, 70, 70), anchor="lm")
    d.text((W * .22, H * .12), "Projects", font=cw.inter(H * .04, "SemiBold"), fill=(25, 25, 25), anchor="lm")
    rows = ["Invoices", "Contracts", "Brand assets", "Q3 reports", "Onboarding"]
    for i, t in enumerate(rows):
        y = H * (.22 + .06 * i)
        d.rounded_rectangle([W * .22, y - H * .022, W * .22 + H * .04, y + H * .022], 6, fill=(220, 196, 120))
        d.text((W * .22 + H * .06, y), t, font=f, fill=(30, 30, 30), anchor="lm")
        d.text((W * .62, y), f"{12 + 7 * i} files", font=fs, fill=(130, 130, 130), anchor="lm")
        d.line([W * .22, y + H * .03, W * .95, y + H * .03], fill=(228, 226, 222), width=2)
    box = [W * .22, H * .62, W * .95, H * .8]
    d.rounded_rectangle(box, 18, fill=(255, 255, 255), outline=(222, 220, 216), width=2)
    prompt = "Total every invoice in this folder by month"
    n = int(len(prompt) * min(1, state))
    d.text((box[0] + 30, box[1] + 40), prompt[:n] or "Ask for anything...", font=f,
           fill=(30, 30, 30) if n else (160, 160, 160), anchor="lm")
    d.rounded_rectangle([box[2] - 160, box[3] - 70, box[2] - 24, box[3] - 22], 12, fill=(60, 110, 200))
    d.text((box[2] - 92, box[3] - 46), "Run", font=f, fill=(255, 255, 255), anchor="mm")
    return img


def stand_in_presenter(w, h):
    """Flat stand-in for the presenter: warm set with slats, simple figure."""
    img = Image.new("RGB", (w, h), (214, 200, 184))
    d = ImageDraw.Draw(img)
    for i in range(0, w, int(w * .06)):
        d.rectangle([w * .62 + i, 0, w * .62 + i + w * .025, h], fill=(150, 112, 80))
    d.rectangle([0, h * .5, w * .4, h * .52], fill=(120, 96, 76))
    d.ellipse([w * .36, h * .22, w * .64, h * .52], fill=(196, 160, 132))
    d.rounded_rectangle([w * .2, h * .55, w * .8, h * 1.1], int(w * .12), fill=(34, 34, 38))
    d.rectangle([w * .7, h * .45, w * .74, h * .8], fill=(30, 30, 30))
    d.ellipse([w * .66, h * .36, w * .78, h * .5], fill=(40, 40, 40))
    return img


# shot list: (start, end, kind)
SHOTS = [(0, 3.2, "hook"), (3.2, 5.0, "cards"), (5.0, 6.6, "opener"),
         (6.6, 10.6, "screen"), (10.6, 10.8, "glitch"), (10.8, 12.8, "ff"), (12.8, 14.0, "counter")]
CUES = {
    "card": [3.2, 5.0, 10.6],
    "tick": [3.2 + .33 * i for i in range(6)] + [12.8 + .4 + .25 * i for i in range(4)],
    "click": [0.6, 1.5],
    "pill": [6.75, 6.83, 8.0 + .55],
    "highlight": [8.0 + .2],
}

FACE = stand_in_presenter(W // 2, H)
APP0 = generic_app(W, H, 0)


def frame(t):
    for s, e, kind in SHOTS:
        if s <= t < e:
            lt = t - s
            break
    else:
        kind, lt = "counter", t - 12.8
    if kind == "hook":
        return cw.hook_split(W, H, FACE, ["Draft", "Review", "Publish"], lt,
                             [(.3, 0, "focus"), (.6, 0, "tick"), (1.2, 2, "focus"), (1.5, 2, "cross"),
                              (2.1, 1, "focus"), (2.35, 1, "question")])
    if kind == "cards":
        return cw.numbered_cards(W, H, "What it can do", 6, lt)
    if kind == "opener":
        return cw.chapter_opener(W, H, "Shared folders", "Chapter #1", lt)
    if kind == "screen":
        scr = generic_app(W, H, max(0, (lt - 2.6) / 1.2))
        img = cw.screen_window(W, H, scr)
        # gentle push toward the list while the callout is up
        z = 1 + .12 * cw.ease((lt - 1.0) / 1.0) - .12 * cw.ease((lt - 2.8) / .8)
        img = cw.push_in(img, W * .4, H * .4, z)
        if 1.4 <= lt < 3.2:
            # the callout box is placed in the zoomed frame's pixels
            k = z
            def m(x, y):
                vw, vh = W / k, H / k
                x0 = min(max(W * .4 - vw / 2, 0), W - vw); y0 = min(max(H * .4 - vh / 2, 0), H - vh)
                return (x - x0) * k, (y - y0) * k
            # first row ("Invoices") inside the window
            win_x0, win_y0 = W * .07, H * .5 - (W * .86 * H / W) / 2
            sx = W * .86 / W
            ax, ay = m(win_x0 + W * .215 * sx, win_y0 + H * .195 * sx)
            bx, by = m(win_x0 + W * .45 * sx, win_y0 + H * .245 * sx)
            img = cw.callout(img, (ax, ay, bx, by), "40 invoices from three suppliers", lt - 1.4,
                             caption_at=(ax, by + H * .1), hold_out=1.55)
        img = cw.pills(img, "Example 1", "Monthly invoices", lt - .15)
        return cw.face_card(img, FACE, lt - 2.9)
    if kind == "glitch":
        a = cw.screen_window(W, H, generic_app(W, H, 1))
        b = cw.screen_window(W, H, generic_app(W, H, 1), bulge=.04)
        return cw.rgb_glitch(a, b, lt)
    if kind == "ff":
        img = cw.screen_window(W, H, generic_app(W, H, 1), bulge=.04 * (1 - cw.ease(lt / .3)))
        img = cw.pills(img, "Example 1", "Monthly invoices", 9)
        return cw.fast_forward(img, lt - .1)
    return cw.counter_circles(W, H, "Steps", 8, [.4 + .25 * i for i in range(4)], lt, label="Done")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "still":
        frame(float(sys.argv[2])).save(sys.argv[3])
    elif cmd == "range":
        import os
        os.makedirs(sys.argv[4], exist_ok=True)
        for i in range(int(sys.argv[2]), int(sys.argv[3])):
            frame(i / FPS).save(os.path.join(sys.argv[4], f"{i:04d}.png"))
    elif cmd == "cues":
        print(json.dumps(CUES))
