import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ws import *
from rembg import remove, new_session

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
wide = fit(Image.open(os.path.join(OBJ, "person-wide-raw.png")).convert("RGB"))
filled = fit(Image.open(os.path.join(OBJ, "person-filled-raw.png")).convert("RGB"))
over = fit(Image.open(os.path.join(OBJ, "over-shoulder-raw.png")).convert("RGB"))
glaze = dim(fit(Image.open(os.path.join(OBJ, "glaze-raw.png")).convert("RGB")))

mp = os.path.join(OBJ, "person-wide-matte.png")
if not os.path.exists(mp):
    m = remove(wide, session=new_session("u2net_human_seg"), only_mask=True)
    m.save(mp)
matte = Image.open(mp).convert("L")

raw = Image.open(os.path.join(OBJ, "person-filled-raw.png")).convert("RGB")
boxes = [(0, 72, 459, 316), (516, 215, 917, 428), (1864, 215, 2294, 444),
         (2322, 415, 2724, 629), (918, 1003, 1261, 1185), (1878, 674, 2294, 895)]
tiles = [raw.crop(b) for b in boxes]

frames = []
f = behind(wide, type_layer(0.9), matte); frames.append(f)                        # 1 typing behind her
f = behind(wide, type_layer(3.0), matte); frames.append(f)                        # 2 both lines
quad = screen_quad()
frames.append(map_screen(over, shop_page(0.62, tiles), quad))                     # 3 page building
frames.append(filled)                                                             # 4 filled studio
frames.append(centre_line(glaze, CLOSING))                                        # 5 closing line
frames.append(wordmark(glaze))                                                    # 6 logo
for i, f in enumerate(frames, 1):
    f.save(os.path.join(OUT, f"frame-{i:02d}.png"))

caps = [("1  0-2.4 s", "Wide, empty studio. \"Build a shop\" types above her head, readable from the first letter."),
        ("2  2.4-4.8 s", "\"for my ceramics.\" types behind her head (she stands in front of the words), holds. Key click."),
        ("3  4.8-8.8 s", "Over the shoulder: the made-up Wren Clay shop builds on her laptop. Drift in."),
        ("4  8.8-11.2 s", "Whoosh. Same framing, the studio is now full of her ceramics."),
        ("5  11.2-13.7 s", "Glaze macro drifts sideways. \"Your craft, open for business.\" Brush sound."),
        ("6  13.7-15.4 s", "Made-up Plainwell wordmark on the glaze. Music ends.")]
TW, TH = 600, 338; pad = 30; capH = 110
sheet = Image.new("RGB", (pad + 3 * (TW + pad), pad + 70 + 2 * (TH + capH + pad)), (245, 244, 241))
d = ImageDraw.Draw(sheet)
d.text((pad, pad), "White Studio example, storyboard  (16:9, about 15 s)", font=font(34, "Bold"), fill=INK)
for i, (f, (h, c)) in enumerate(zip(frames, caps)):
    x = pad + (i % 3) * (TW + pad); y = pad + 70 + (i // 3) * (TH + capH + pad)
    sheet.paste(f.resize((TW, TH), Image.LANCZOS), (x, y))
    d.text((x, y + TH + 10), h, font=font(22, "Bold"), fill=INK)
    # wrap caption
    words, line, yy = c.split(), "", y + TH + 40
    for w_ in words:
        if d.textlength(line + " " + w_, font=font(20, "Regular")) > TW:
            d.text((x, yy), line.strip(), font=font(20, "Regular"), fill=(80, 76, 72)); yy += 26; line = ""
        line += " " + w_
    d.text((x, yy), line.strip(), font=font(20, "Regular"), fill=(80, 76, 72))
sheet.save(os.path.join(OUT, "storyboard-final.jpg"), quality=90)
print("ok")
