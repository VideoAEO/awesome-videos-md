"""Storyboard sheet: one still per scene with its words and transition."""
import sys, textwrap
from PIL import Image, ImageDraw, ImageFont
import mf
SC = [
 (2.0, "1  Collage", '"Ideas pile up everywhere."', "Illustrated stickers slap onto a navy speech bubble, one by one. Slow push in."),
 (4.0, "2  Push in", '"Notes, chats, half-done drafts."', "Sticky note, chat bubble and draft pages spring forward, one per word."),
 (6.45, "3  Condense and flick", '"Give each one a path,"', "The collage spins into the sun. Marbles pop onto a white ledge; a photo hand flicks them."),
 (8.6, "4  Land (signature)", '"and watch it land."', "Camera tilts down the white arcs; each marble lands as an avatar and its row ticks done."),
 (10.95, "5  The week", '"Then see the whole week, at a glance."', "The plan widens into a week; marbles roll out coloured bars; Today flag drops; the hand taps the last bar."),
 (14.0, "6  End card", '"Tidelark. Ideas, in motion."', "The plan fades; marbles hop into the logo ring; wordmark, then the pill."),
]
FW, FH = 720, 405
out = sys.argv[1]
f_t = ImageFont.truetype(mf.FONT_DIR + "Inter-SemiBold.otf", 26)
f_q = ImageFont.truetype(mf.FONT_DIR + "Inter-Medium.otf", 22)
f_b = ImageFont.truetype(mf.FONT_DIR + "Inter-Regular.otf", 19)
cols, pad, cap = 3, 30, 150
rows = 2
sheet = Image.new("RGB", (cols * FW + (cols + 1) * pad, 90 + rows * (FH + cap + pad)), (250, 250, 251))
d = ImageDraw.Draw(sheet)
d.text((pad, 28), "Marble Flow preview  ·  storyboard v2  ·  16:9, 16.4 s, one continuous camera (no cuts)", font=f_t, fill=(30, 31, 33))
for i, (t, title, words, move) in enumerate(SC):
    r, c = divmod(i, cols)
    x, y = pad + c * (FW + pad), 90 + r * (FH + cap + pad)
    im = mf.frame(t).resize((FW, FH), Image.LANCZOS)
    mf.frame(t).save(f"{out}/frame-{i+1:02d}.png")
    sheet.paste(im, (x, y))
    d.text((x, y + FH + 12), title, font=f_t, fill=(30, 31, 33))
    d.text((x, y + FH + 48), words, font=f_q, fill=(106, 90, 224))
    for j, line in enumerate(textwrap.wrap(move, 70)):
        d.text((x, y + FH + 82 + j * 26), line, font=f_b, fill=(80, 84, 90))
sheet.save(f"{out}/storyboard-v2.jpg", quality=90)
