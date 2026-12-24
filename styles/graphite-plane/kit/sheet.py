# python3 sheet.py <framesdir> <out.jpg> i,j,k...   2x2 / 3xN contact sheet at 640x360
import sys
from PIL import Image
d,o,ix=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
c=2 if len(ix)<=4 else 3; r=(len(ix)+c-1)//c
s=Image.new('RGB',(640*c,360*r))
for k,i in enumerate(ix): s.paste(Image.open(f'{d}/{i:04d}.jpg').resize((640,360)),((k%c)*640,(k//c)*360))
s.save(o,quality=88)
