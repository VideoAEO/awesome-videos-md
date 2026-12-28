# Turn a render into torn-edge paper stickers (3 outlines each, so the edge can boil) and an orange duotone where asked
import numpy as np,random,math,sys
from PIL import Image,ImageDraw,ImageFilter
def crumple(w,h,seed):
    r=np.random.default_rng(seed); a=np.zeros((h//2,w//2),np.float32); yy,xx=np.mgrid[0:h//2,0:w//2]
    for i in range(26):   # random creases: each one tilts one side of the sheet a little
        th=r.uniform(0,math.pi*2); c=r.uniform(-.1,1.1); d=(xx/(w/2)*math.cos(th)+yy/(h/2)*math.sin(th))-c*.8+.2
        a+=r.uniform(-1,1)*np.exp(-np.abs(d)*r.uniform(8,30))*np.sign(d)
    a=a/np.abs(a).max(); im=Image.fromarray(((a*13)+241).clip(200,255).astype(np.uint8)).resize((w,h),Image.BICUBIC); return im
def duo(im,dark=False):
    a=np.asarray(im).astype(np.float32); l=(a[...,:3]@[.3,.59,.11])/255; l=np.clip((l-.08)/.8,0,1)
    st=[0,.35,.7,1]; c=[(96,30,4),(214,84,20),(255,166,92),(255,240,222)]
    if dark: c=[(60,20,4),(120,48,14),(176,84,34),(206,112,56)]; st=[0,.5,.85,1]
    out=np.dstack([np.interp(l,st,[k[i] for k in c]) for i in range(3)]); return Image.fromarray(np.dstack([out,a[...,3]]).clip(0,255).astype(np.uint8))
def make(n,size,edge=26,tint=False,pts=15,seed=1,out=None):
    im=Image.open(f'r3/{n}.png').convert('RGBA'); im=im.crop(im.getchannel('A').point(lambda v:255*(v>20)).getbbox()); im.thumbnail((size,size),Image.LANCZOS)
    if tint: im=duo(im,out is not None)
    P=edge*3; W,H=im.width+2*P,im.height+2*P; A=Image.new('L',(W,H),0); A.paste(im.getchannel('A'),(P,P))
    ap=np.asarray(A)>30; ys,xs=np.nonzero(ap); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
    for v in range(3):
        r=random.Random(seed*10+v); q=random.Random(seed); N=pts*2 if out is None else pts; poly=[]
        big=np.asarray(A.filter(ImageFilter.GaussianBlur(1)).resize((W//4,H//4)).filter(ImageFilter.MaxFilter(2*(edge//4)+1)))>40
        for k in range(pts):   # support polygon: keeps it straight-cut and roughly convex
            an=2*math.pi*(k+q.uniform(-.25,.25))/pts; dx,dy=math.cos(an),math.sin(an); yb,xb=np.nonzero(big); s=(xb*4-cx)*dx+(yb*4-cy)*dy; i=s.argmax(); poly.append((an,s.max()+r.uniform(0,edge*.5)))
        V=[]
        for k in range(pts):
            a1,d1=poly[k]; a2,d2=poly[(k+1)%pts]; D=math.sin(a2-a1)
            if abs(D)<.3: continue
            V.append((cx+(d1*math.sin(a2)-d2*math.sin(a1))/D+r.uniform(-5,5),cy+(d2*math.cos(a1)-d1*math.cos(a2))/D+r.uniform(-5,5)))
        m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in V],fill=255); m=m.resize((W,H),Image.LANCZOS)
        t=crumple(W,H,seed*7+v); S=Image.merge('RGBA',(t,t,t.point(lambda x:max(0,x-4)),m)); S.alpha_composite(im,(P,P)); S.save(f'st/{out or n}{v}.webp',quality=93)
    print(n,W,H)
if __name__=='__main__':
    import os; os.makedirs('st',exist_ok=True)
    make('phone',820,26,seed=3); make('clip',470,22,seed=4); make('curl',430,20,seed=5,pts=11); make('envs',460,22,seed=6); make('torch',640,22,True,seed=7,pts=13); make('stamp',560,24,True,seed=8,pts=13)
    make('envs',560,22,True,seed=9,out='envt')
    for n in('clock','clockL','clockR','cal'):
        i=Image.open(f'r3/{n}.png'); 
        if n=='cal': i=i.crop(i.getbbox())
        i.save(f'st/{n}.webp',quality=94)
    e=Image.open('tex/env1.png').convert('RGBA'); p=Image.new('RGBA',(980,640),(255,255,255,255)); p.paste(e,(40,40)); p.resize((147,96),Image.LANCZOS).save('st/pin.png')
