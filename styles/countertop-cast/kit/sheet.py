import sys,glob
from PIL import Image,ImageDraw
d,out,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); W=int(sys.argv[4]) if len(sys.argv)>4 else 480
fs=sorted(f for f in glob.glob(d+'/*.png') if '.tmp' not in f)
if len(sys.argv)>5: a,b,s=map(int,sys.argv[5].split(':')); fs=[f for f in fs if a<=int(f[-8:-4])<b and (int(f[-8:-4])-a)%s==0]
H=int(W*9/16); S=Image.new('RGB',(W*c,H*((len(fs)+c-1)//c)))
for i,f in enumerate(fs): im=Image.open(f).convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((5,5),f[-8:-4],fill='yellow'); S.paste(im,(i%c*W,i//c*H))
S.save(out,quality=88)
