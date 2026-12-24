# python3 sheet.py <dir> <out.jpg> f1,f2,...   2-col contact sheet of chosen frames (half size)
import sys
from PIL import Image,ImageDraw
d,o,fs=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
r=(len(fs)+1)//2;W=Image.new('RGB',(1920,540*r),'black');D=ImageDraw.Draw(W)
for i,f in enumerate(fs):
    W.paste(Image.open(f'{d}/{f:04d}.jpg').resize((960,540)),((i%2)*960,(i//2)*540));D.text(((i%2)*960+6,(i//2)*540+4),f'{f/30:.2f}s',fill=(255,0,0))
W.save(o,quality=85)
