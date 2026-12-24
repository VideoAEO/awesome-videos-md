import sys,glob
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); fs=sorted(glob.glob(d+'/*.jpg')); w=int(1920/c);h=w*9//16
s=Image.new('RGB',(w*c,h*(-(-len(fs)//c))))
for i,f in enumerate(fs):
    s.paste(Image.open(f).resize((w,h)),((i%c)*w,i//c*h)); ImageDraw.Draw(s).text(((i%c)*w+4,i//c*h+3),f.split('/')[-1][:-4],fill=(255,0,200))
s.save(o,quality=85)
