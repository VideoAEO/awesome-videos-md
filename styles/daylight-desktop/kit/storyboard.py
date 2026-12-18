import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import preview as pv
shots = [
 (1.40, "1  Type card  0.0-1.7 s", "\"Forty tasks. One launch date.\"", "Words land one at a time. No sound; music only."),
 (1.95, "2a  Desktop  1.7-2.4 s", "Taskmoss list on the blossom wallpaper", "Page slides away (whoosh). Cursor heads for task 1."),
 (3.30, "2b  SIGNATURE: push in to white  2.4-4.8 s", "Book the venue / Draft the press note", "Camera pushes 3x until the row fills the frame. Two ticks (click, click)."),
 (5.90, "3  Status pill  4.8-6.2 s", "\"Shifting 3 dates...\" then \"On track\"", "Pill pops in (pop), swirl spins, hard cut to done (pop)."),
 (7.30, "4  Desktop  6.2-7.9 s", "Board view on the warm wallpaper", "Cursor drags \"Send invites\" into Done (click on grab and drop). Slow push in."),
 (8.80, "5  Type card  7.9-9.3 s", "\"Plans that keep up.\"", "Words land one at a time. No sound."),
 (10.50, "6  End card  9.3-10.8 s", "Logo mark, \"Taskmoss\" slides out", "Mark pops in (pop), name slides out, hold, cut."),
]
TW, TH = 760, 428
cols = 2
rows = (len(shots) + cols - 1) // cols
pad, cap = 40, 130
sheet = Image.new("RGB", (pad + cols * (TW + pad), 120 + rows * (TH + cap + pad)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
F = lambda s, w="Regular": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
d.text((pad, 40), "Daylight Desktop preview  -  storyboard v1  -  10.8 s, 16:9, no voice", font=F(34, "SemiBold"), fill=(17, 17, 17))
for i, (t, head, words, move) in enumerate(shots):
    x = pad + (i % cols) * (TW + pad); y = 120 + (i // cols) * (TH + cap + pad)
    im = pv.frame(t).resize((TW, TH), Image.LANCZOS); im.save(f"frame-{i+1:02d}.png") if False else None
    pv.frame(t).save(f"frame-{i+1:02d}.png")
    sheet.paste(im, (x, y)); d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(220, 220, 216))
    d.text((x, y + TH + 14), head, font=F(22, "SemiBold"), fill=(17, 17, 17))
    d.text((x, y + TH + 48), words, font=F(20, "Medium"), fill=(60, 60, 56))
    d.text((x, y + TH + 80), move, font=F(18), fill=(120, 120, 116))
sheet.save("storyboard-v1.jpg", quality=88)
print(sheet.size)
