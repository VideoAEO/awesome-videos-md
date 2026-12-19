"""A 10 second motion test of the Wallpaper Split moves, frame by frame, at 30 fps.

It shows how to drive wallsplit.py over time; copy its timeline pattern for a real video.

    0.0-1.2 s  face full frame inside the wallpaper border
    1.2-1.6 s  layout move: face slides right, the white card grows in (split)
    1.6-2.8 s  four icons pop into the card, 0.28 s apart
    2.8-3.4 s  they fly together into a stack; the title fades in beside it
    4.2-4.6 s  layout move: card fills the frame, face shrinks to the corner card
    4.6-6.6 s  the comparison table builds, column by column
    6.6-7.6 s  hard cut: a hub icon pops, thin lines grow from it to three icons
    7.6-8.0 s  layout move: white slide -> screen recording inside the border
    8.0-10 s   the screen with the corner card

    python3 demo.py frames /tmp/ws-frames      # writes 0000.png ... 0299.png
    python3 demo.py still 3.1 /tmp/ws.png      # one frame at 3.1 s
    python3 demo.py frames /tmp/ws-frames 960  # half size, for a quick look

Pass a HeyGen face clip as a folder of frames with --face DIR (same fps) to see the real face;
without it a neutral stand-in is drawn. Then encode:

    ffmpeg -framerate 30 -i /tmp/ws-frames/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 demo.mp4
"""
import os
import sys

from PIL import Image, ImageDraw

import wallsplit as ws

FPS = 30
DUR = 10.0
GLYPHS = ["ring", "orb", "cube", "spark"]


def frame_at(t, W=1920, H=1080, wall=None, face_dir=None):
    k = H / 1080
    wall = wall or ws.wallpaper(W, H)
    face = None
    if face_dir:
        p = os.path.join(face_dir, f"{int(t * FPS):04d}.png")
        if os.path.exists(p):
            face = Image.open(p).convert("RGB")
    L = lambda name: ws.layout_boxes(name, W, H)

    # which layout, or which move between two
    if t < 1.2:
        boxes = L("face")
    elif t < 1.6:
        boxes = ws.lerp_boxes(L("face"), L("split"), (t - 1.2) / 0.4)
    elif t < 4.2:
        boxes = L("split")
    elif t < 4.6:
        boxes = ws.lerp_boxes(L("split"), L("white"), (t - 4.2) / 0.4)
    elif t < 7.6:
        boxes = L("white")
    elif t < 8.0:
        boxes = ws.lerp_boxes(L("white"), L("screen"), (t - 7.6) / 0.4)
    else:
        boxes = L("screen")

    card = None
    if "card" in boxes:
        b = boxes["card"]
        cw, ch = max(2, int(b[2] - b[0])), max(2, int(b[3] - b[1]))
        if t < 4.2:
            # build in the split card; drawn at the card's final size, then scaled during the move
            sw, sh = [int(v) for v in (L("split")["card"][2] - L("split")["card"][0], L("split")["card"][3] - L("split")["card"][1])]
            fly = (t - 2.8) if t >= 2.8 else None
            card = ws.icon_row_card((sw, sh), GLYPHS, t - 1.6, fly=fly, k=k,
                                    label="One plan, four tools", label_t=(t - 3.2))
        elif t < 6.6:
            card = Image.new("RGB", (W, H), ws.WHITE)
            ws.table(card, (220 * k, 190 * k, 1500 * k, 760 * k), ["Starter", "Plus", "Pro", "Team"],
                     [("ring", "Chat"), ("orb", "Search"), ("cube", "Build"), ("spark", "Agents"), ("doc", "Usage")],
                     [[True, True, False, False, "1x"], [True, True, True, False, "4x"],
                      [True, True, True, True, "15x"], [True, True, True, True, "50x"]], t - 4.7, col_gap=0.3, k=k)
        else:
            card = Image.new("RGB", (W, H), ws.WHITE)
            tops = [(560 * k, 280 * k), (960 * k, 280 * k), (1360 * k, 280 * k)]
            # the hub pops first, lines grow up from it, each icon pops as its line arrives
            ws.paste_scaled(card, ws.icon_tile("orb", int(110 * k)), (960 * k, 710 * k), int(110 * k),
                            ws.pop_scale(t - 6.6))
            ws.branches(card, (960 * k, 655 * k), [(x, y + 44 * k) for x, y in tops], (t - 6.8) / 0.5,
                        width=max(2, int(3 * k)), horizontal=False)
            for i, ((x, y), g) in enumerate(zip(tops, ["chat", "spark", "plus"])):
                ws.paste_scaled(card, ws.icon_tile(g, int(84 * k)), (x, y), int(84 * k), ws.pop_scale(t - 7.2 - i * 0.06))

    screen = None
    if "screen" in boxes:
        screen = Image.new("RGB", (W, H), (22, 22, 24))
        d = ImageDraw.Draw(screen)
        d.rounded_rectangle([W * 0.3, H * 0.42, W * 0.7, H * 0.56], int(18 * k), fill=(40, 40, 44))
        ws.title(d, "Your screen recording goes here", (W // 2, int(H * 0.49)), int(34 * k), fill=(200, 200, 200))
    return ws.compose(W, H, boxes, card=card, face=face, screen=screen, wall=wall)


def main():
    args = sys.argv[1:]
    face_dir = None
    if "--face" in args:
        i = args.index("--face")
        face_dir = args[i + 1]
        del args[i:i + 2]
    if not args or args[0] not in ("frames", "still"):
        print(__doc__)
        return
    if args[0] == "still":
        t, out = float(args[1]), args[2]
        W = int(args[3]) if len(args) > 3 else 1920
        frame_at(t, W, W * 9 // 16, face_dir=face_dir).save(out)
        return
    out = args[1]
    W = int(args[2]) if len(args) > 2 else 1920
    H = W * 9 // 16
    os.makedirs(out, exist_ok=True)
    wall = ws.wallpaper(W, H)
    for n in range(int(DUR * FPS)):
        frame_at(n / FPS, W, H, wall=wall, face_dir=face_dir).save(os.path.join(out, f"{n:04d}.png"))


if __name__ == "__main__":
    main()
