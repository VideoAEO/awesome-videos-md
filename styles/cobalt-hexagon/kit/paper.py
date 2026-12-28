# Four sheets of warm paper with a soft pressed grain, plus the blurred warehouse behind the quote.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
W,H=1920,1080
for k in range(4):
    r=np.random.default_rng(11+k)
    n=r.standard_normal((H,W)).astype(np.float32)
    s=[(5,1.4),(1.4,5),(3.5,2.2),(2,4)][k]
    a=gaussian_filter(n,s); a/=a.std()
    b=gaussian_filter(r.standard_normal((H//4,W//4)).astype(np.float32),9); b/=b.std()
    b=np.array(Image.fromarray(b).resize((W,H),Image.BICUBIC))
    e=np.gradient(a,axis=k%2); e/=e.std()          # light from one side
    v=e*1.5+a*.7+b*.55
    im=np.clip(np.array([226,222,212],np.float32)+v[...,None]*np.array([1,1,1.05],np.float32),0,255).astype(np.uint8)
    Image.fromarray(im).save(f'paper{k}.jpg',quality=94)
im=Image.new('RGB',(W,H),(9,10,12)); d=ImageDraw.Draw(im); r=np.random.default_rng(5)
for i,y in enumerate(range(60,900,170)):            # racks of boxes
    d.rectangle([0,y+128,W,y+140],fill=(38,40,46))
    x=0
    while x<W:
        w=int(r.integers(70,150)); h=int(r.integers(60,118)); g=int(r.integers(26,60))
        d.rectangle([x,y+128-h,x+w-8,y+128],fill=(int(g*1.12),g,int(g*.8))); x+=w
for x in range(0,W,480): d.rectangle([x,0,x+16,900],fill=(52,55,64))
d.rectangle([0,905,W,H],fill=(20,21,24))
for x in (260,760,1290,1700): d.ellipse([x-60,10,x+60,46],fill=(190,180,150))
d.rounded_rectangle([1230,850,1400,935],20,fill=(66,72,84)); d.rounded_rectangle([1270,770,1370,850],10,outline=(60,66,76),width=12); d.rectangle([1195,740,1209,940],fill=(74,74,80)); d.rectangle([1120,925,1200,935],fill=(74,74,80)); d.ellipse([1240,910,1290,960],fill=(8,8,9)); d.ellipse([1345,910,1395,960],fill=(8,8,9))
im=im.filter(ImageFilter.GaussianBlur(11)); Image.fromarray((np.array(im)*.85).astype(np.uint8)).save('store.jpg',quality=92)
