import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import preview as pv
shots = [
 (1.40, "1  Type card  0.0-1.7 s", "\"Forty tasks. One launch date.\"", "Words land one at a time. No sound; music only."),
 (2.90, "2a  Desktop: typing  1.7-5.0 s", "New page, title types \"Spring launch\"", "Page slides away (whoosh). Camera eases in on the title; typing sound. Page builds."),
 (6.80, "2b  Desktop: new task  5.0-6.9 s", "Cursor clicks + New task, types \"Book the venue\"", "Click, typing sound; camera eases in on the row."),
 (8.40, "2c  SIGNATURE: push in to white  6.9-9.8 s", "Book the venue / Draft the press note", "Camera pushes 3x until the row fills the frame. Two ticks (click, click)."),
 (10.20, "3  Status pill  9.8-11.2 s", "\"Shifting 3 dates...\" then \"On track\"", "Pill pops in (pop), swirl spins, hard cut to done (pop)."),
 (12.30, "4  Desktop  11.2-12.9 s", "Board view on the warm wallpaper", "Cursor drags \"Send invites\" into Done (click on grab and drop). Slow push in."),
 (13.80, "5  Type card  12.9-14.3 s", "\"Plans that keep up.\"", "Words land one at a time. No sound."),
 (15.50, "6  End card  14.3-15.8 s", "Logo mark, \"Taskmoss\" slides out", "Mark pops in (pop), name slides out, hold, cut."),
]
TW, TH = 760, 428
cols = 2
rows = (len(shots) + cols - 1) // cols
pad, cap = 40, 130
sheet = Image.new("RGB", (pad + cols * (TW + pad), 120 + rows * (TH + cap + pad)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
F = lambda s, w="Regular": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
d.text((pad, 40), "Daylight Desktop preview  -  storyboard v2  -  15.8 s, 16:9, no voice", font=F(34, "SemiBold"), fill=(17, 17, 17))
for i, (t, head, words, move) in enumerate(shots):
    x = pad + (i % cols) * (TW + pad); y = 120 + (i // cols) * (TH + cap + pad)
    im = pv.frame(t).resize((TW, TH), Image.LANCZOS); im.save(f"frame-{i+1:02d}.png") if False else None
    pv.frame(t).save(f"frame-{i+1:02d}.png")
    sheet.paste(im, (x, y)); d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(220, 220, 216))
    d.text((x, y + TH + 14), head, font=F(22, "SemiBold"), fill=(17, 17, 17))
    d.text((x, y + TH + 48), words, font=F(20, "Medium"), fill=(60, 60, 56))
    d.text((x, y + TH + 80), move, font=F(18), fill=(120, 120, 116))
sheet.save("storyboard-v2.jpg", quality=88)
print(sheet.size)
