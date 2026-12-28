# Draws the maple butcher-block table top. python3 wood.py out.jpg   (4096x2304 = 24 x 13.5 units)
import numpy as np,sys
from scipy.ndimage import gaussian_filter as G, zoom, map_coordinates as mc
from PIL import Image
W,H=4096,2304; r=np.random.default_rng(11)
def nz(sx,sy,s):                       # long soft noise, unit variance
    f=4 if sx>12 else 1; g=2 if sy>5 else 1
    a=G(np.random.default_rng(s).standard_normal((H//g+2,W//f+2)).astype('f4'),(sy/g,sx/f),mode='wrap')
    a=zoom(a,(H/a.shape[0],W/a.shape[1]),order=1); return a/a.std()
big=nz(500,26,1);mid=nz(170,6,2);fine=nz(60,1.6,3);hair=nz(26,.7,4);tone=nz(260,60,5);warp=nz(320,40,6)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
A,B,C=[np.array(c,'f4') for c in((236,176,112),(214,146,82),(186,116,60))]   # light, mid, dark
out=np.zeros((H,W,3),'f4'); y=0
while y<H:
    h=int(r.choice([124,136,146,150])); x=-int(r.integers(0,900))
    while x<W:
        w=int(r.integers(700,2100)); a,b=max(x,0),min(x+w,W)
        if b>a:
            s=(slice(y,min(y+h,H)),slice(a,b)); oy,ox=int(r.integers(0,H-h)),int(r.integers(0,W-(b-a)+1)); hh=s[0].stop-y
            q=(slice(oy,oy+hh),slice(ox,ox+b-a)); fl=slice(None,None,int(r.choice([-1,1])))
            k=.36+r.normal(0,.11)
            per=r.uniform(16,46); rings=np.sin((yy[s]-y+warp[q]*26*r.uniform(.6,1.5)+big[q]*5)/per*2*np.pi/1.6)
            v=k+.05*big[q]+.055*mid[q]+.07*fine[q]+.04*hair[q]+.05*tone[q]+.045*rings*r.uniform(.6,1.9)
            v=np.clip(v[:,fl],-.25,1.3)[...,None]
            col=np.where(v<.5,A+(B-A)*(v/.5),B+(C-B)*((v-.5)/.5))
            col=col*(1+np.array([.0,r.normal(0,.012),r.normal(0,.03)],'f4'))
            pores=np.clip(nz_p[q]-1.75,0,1)[:,fl,None] if 'nz_p' in globals() else 0
            col=col*(1-.26*pores); out[s]=col
            if b<W: out[y:y+hh,b-2:b]*=.86
        x+=w
        if 'nz_p' not in globals(): nz_p=nz(11,1.0,9)
    if y: out[y-1:y+1]*=.90
    y+=h
out=np.clip(out*(1+.02*nz(1,1,12)[...,None]),0,255)
Image.fromarray(out.astype('u1')).save(sys.argv[1],quality=95)
