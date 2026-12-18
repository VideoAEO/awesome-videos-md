"""Draw one still per shot and put them on one storyboard sheet.

    python storyboard.py shots.json out_dir [WIDTH HEIGHT]

shots.json is a list of shots, each:
    {"scene": "word", "at": 0.5, "args": {...}, "label": "TYPE",
     "voice": "the spoken line", "on_screen": "the words on screen"}
"scene" is a key of draw.SCENES and "args" are that scene's keyword arguments.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import DARK, INK, PAPER, SCENES, Frame, font, hud  # noqa: E402


def still(shot, i, n, w, h, total):
    fr = Frame(w, h)
    p = shot.get("at", 0.6)
    img = SCENES[shot["scene"]](fr, p, **shot.get("args", {}))
    t = total * (i + p) / n
    return hud(img, fr, t=t, total=total, chapter=i, chapters=n - 1, label=shot.get("label", ""),
               dark=shot["scene"] in DARK)


def sheet(stills, shots, out):
    tw = 360
    th = int(stills[0].height * tw / stills[0].width)
    pad, cap = 30, 150
    W = pad + len(stills) * (tw + pad)
    H = pad + th + cap + pad
    s = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(s)
    f1, f2 = font("mono", 15), font("serif", 24)
    for i, (im, sh) in enumerate(zip(stills, shots)):
        x = pad + i * (tw + pad)
        s.paste(im.resize((tw, th), Image.LANCZOS), (x, pad))
        y = pad + th + 12
        d.text((x, y), f"{i + 1:02d}  {sh.get('on_screen', '')}".upper()[:40], font=f1, fill=INK)
        words, line, yy = sh.get("voice", "").split(), "", y + 28
        for wd in words:
            if d.textlength(line + " " + wd, font=f2) > tw:
                d.text((x, yy), line.strip(), font=f2, fill=INK)
                line, yy = "", yy + 28
            line += " " + wd
        d.text((x, yy), line.strip(), font=f2, fill=INK)
    s.save(out, quality=88)


if __name__ == "__main__":
    shots = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1080, 1920)
    os.makedirs(out, exist_ok=True)
    total = sum(sh.get("seconds", 2.5) for sh in shots)
    ims = []
    for i, sh in enumerate(shots):
        im = still(sh, i, len(shots), w, h, total)
        im.save(os.path.join(out, f"{i + 1:02d}-{sh['scene']}.jpg"), quality=90)
        ims.append(im)
    sheet(ims, shots, os.path.join(out, "storyboard.jpg"))
