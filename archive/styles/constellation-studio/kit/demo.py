"""A 14 second motion test of the kit: every build moves on its own clock, nothing is a zoom on a still.

    python3 demo.py frames/ [--size 1920x1080] [--start N --end M]
    ffmpeg -framerate 30 -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 demo.mp4

Beats (the same moves a real video uses, with made-up words):
  0.0-3.0   chapter card: the sphere's top rises from the bottom edge, '- 1 -' and the title fade up
  3.0-6.5   the sphere drifts in, an avatar badge pops, a link line draws to the sphere, topic cards slide in
  6.5-10.0  audience grid: title, labels, then a wave of squares lights up
  10.0-14.0 numbered list: heading, rows arrive one by one, two turn into solid lilac blocks; 3% push in
Split the range over several processes with --start/--end to render faster.
"""
import os, sys
from PIL import Image
import constellation as cs

FPS = 30
LEN = 14.0


def frame(t, w, h):
    s = cs.S(w)
    if t < 3.0:
        return cs.chapter_card(cs.stage(w, h, corner="b"), 1, ["Why One Post Takes Off", "And the Next One Stalls"], cs.prog(t, 0.0, 1.6), t)
    if t < 6.5:
        lt = t - 3.0
        im = cs.stage(w, h, drift=lt / 3.5)
        x = w * (0.62 - 0.12 * cs.ease_out(cs.prog(lt, 0, 1.0)))
        im = cs.sphere(im, x, h * 0.5, h * 0.27, t=t, opacity=cs.ease_out(cs.prog(lt, 0, 0.6)))
        cs.avatar_badge(im, (w * 0.16, h * 0.5), 46 * s, cs.prog(lt, 0.6, 0.4))
        cs.link_line(im, (w * 0.16 + 52 * s, h * 0.5), (x - h * 0.27 - 8 * s, h * 0.5), cs.prog(lt, 0.9, 0.6), width=max(1, int(2 * s)))
        for i, (lab, g) in enumerate([("Recipes", "R"), ("Travel", "T"), ("Finance", "$")]):
            x0 = w * 0.72 + i * 0 * s
            y0 = h * (0.16 + i * 0.24)
            cs.topic_card(im, (x0, y0, x0 + 170 * s, y0 + 200 * s), lab, cs.prog(lt, 1.5 + i * 0.35, 0.5), g)
        return cs.camera(im, lt / 3.5, 0.02)
    if t < 10.0:
        lt = t - 6.5
        im = cs.stage(w, h)
        a = cs.ease(cs.prog(lt, 0, 0.4))
        cs.text(im, (w / 2, 190 * s), "First Test Audience", 40 * s, "head", cs.WHITE, "mm", a)
        cs.stat_label(im, (300 * s, 285 * s), "Readers:", "40K", alpha=a)
        cs.stat_label(im, (1390 * s, 285 * s), "Sample size:", "300", alpha=cs.ease(cs.prog(lt, 0.4, 0.4)))
        lit = {(c, r) for c in range(4, 8) for r in range(1, 5)}
        cs.square_grid(im, ((w - (12 * 64 + 11 * 22) * s) / 2, 340 * s), 12, 6, 64 * s, 22 * s, lit, cs.prog(lt, 0.8, 1.8))
        return cs.camera(im, lt / 3.5, 0.03, (0.5, 0.55))
    lt = t - 10.0
    im = cs.stage(w, h)
    items = [("Open on the problem", "Say it in the first line"), ("Promise one useful thing", "Then deliver it fast"),
             ("Say it plainly", "Short words, short lines"), ("Make it easy to act on", "One step they can take today")]
    hi = {0, 1} if lt > 3.0 else None
    cs.block_list(im, ["4 Ways", "to hold", "attention", "longer"], items, cs.prog(lt, 0, 2.8), highlight=hi)
    return cs.camera(im, lt / 4.0, 0.03, (0.6, 0.5))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    w, h = 1920, 1080
    if "--size" in sys.argv:
        w, h = map(int, sys.argv[sys.argv.index("--size") + 1].split("x"))
    n = int(LEN * FPS)
    a = int(sys.argv[sys.argv.index("--start") + 1]) if "--start" in sys.argv else 0
    b = int(sys.argv[sys.argv.index("--end") + 1]) if "--end" in sys.argv else n
    for i in range(a, b):
        frame(i / FPS, w, h).save(os.path.join(out, f"{i + 1:04d}.png"))
    print("frames", a, b)


if __name__ == "__main__":
    main()
