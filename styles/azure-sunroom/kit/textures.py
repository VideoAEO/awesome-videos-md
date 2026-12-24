"""Garden seen through the windows, and warm floor boards. Drawn from numbers, no photos."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(7)
W,H=1600,800
im=Image.new('RGB',(W,H))
px=np.zeros((H,W,3),np.uint8)
g=np.linspace(0,1,H)[:,None]
px[:]=(np.array([[[236,240,232]]])*(1-g[...,None])+np.array([[[150,176,92]]])*g[...,None]).astype(np.uint8)
im=Image.fromarray(px); d=ImageDraw.Draw(im)
for i in range(900):
    t=rng.random(); y=H*(.22+.8*t)+rng.normal(0,40); x=rng.random()*W; r=rng.uniform(14,70)*(1.1-.4*t)
    if y<H*.35 and np.sin(x/140)+np.sin(x/61)<.4: continue
    c=np.array([[70,104,38],[104,138,52],[146,172,74],[52,82,34],[176,190,98]][rng.integers(5)])*rng.uniform(.8,1.15)
    d.ellipse([x-r,y-r*.8,x+r,y+r*.8],fill=tuple(int(min(255,v)) for v in c))
for i in range(130):
    x=rng.random()*W; y=rng.random()*H*.75; r=rng.uniform(4,16); d.ellipse([x-r,y-r,x+r,y+r],fill=(252,250,226))
from PIL import ImageEnhance
im=ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(9))).enhance(.72); im.save('garden.png')
# boards: long grain along x
W,H=2048,2048; rows=9; a=np.zeros((H,W,3),np.float32)
def smooth(n,k): 
    v=rng.random(n+k); return np.convolve(v,np.ones(k)/k,'valid')[:n]
for r in range(rows):
    y0,y1=r*H//rows,(r+1)*H//rows; h=y1-y0
    base=np.array([196,134,78])*rng.uniform(.84,1.1)
    gr=np.repeat(smooth(h,3)[:,None],W,1)
    warp=(smooth(W,300)-.5)*60
    yy=(np.arange(h)[:,None]+warp[None]).astype(int)%h
    gr=np.take_along_axis(gr,yy,0); lo=np.take_along_axis(np.repeat(smooth(h,25)[:,None],W,1),yy,0)
    a[y0:y1]=base*(0.82+.22*gr+.5*(lo-.4))[...,None]
    a[y0:y0+3]*=.45
Image.fromarray(a.clip(0,255).astype(np.uint8)).save('boards.png')
