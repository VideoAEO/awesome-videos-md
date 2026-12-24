"""Small helpers shared by every scene: easing, captions, prompt bar."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
INT='/usr/share/fonts/opentype/inter/Inter-%s.otf'
@lru_cache(None)
def font(sz,w='Medium'): return ImageFont.truetype(INT%w,sz)
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def eio(x): x=np.clip(x,0,1); return x**3*(x*(6*x-15)+10)
def eo(x,p=3): return 1-(1-np.clip(x,0,1))**p
def fade(t,a,b,i=.7,o=.4): return float(ss(a,a+i,t)*(1-ss(b-o,b,t)))
def over(im,lay):
    """im uint8 rgb, lay RGBA PIL"""
    a=np.asarray(lay).astype(np.float32); k=a[...,3:]/255; return (im*(1-k)+a[...,:3]*k+.5).astype(np.uint8)
S=2
@lru_cache(None)
def _cap(txt,size,x,y,col,w,W,H,anchor,shadow):
    L=Image.new('RGBA',(W*S,H*S),(*col,0)); d=ImageDraw.Draw(L)
    for i,l in enumerate(txt.split('\n')): d.text((x*S,(y+i*size*1.32)*S),l,font=font(size*S,w),fill=(*col,255),anchor=anchor)
    L=L.resize((W,H),Image.LANCZOS); a=np.asarray(L)[...,3].astype(np.float32)/255; sh=cv2.GaussianBlur(a,(0,0),10)*shadow; return a,sh
def caption(im,txt,alpha,size=30,x=110,y=330,col=(255,255,255),w='Medium',anchor='ls',shadow=.0):
    if alpha<=.003: return im
    H,W=im.shape[:2]; a,sh=_cap(txt,size,x,y,col,w,W,H,anchor,shadow); o=im*(1-(sh*alpha)[...,None]) if shadow else im.astype(np.float32); a=(a*alpha)[...,None]; return (o*(1-a)+np.array(col,np.float32)*a+.5).astype(np.uint8)
def bar(im,text,t0,t,cps=13.,hold=.45,y=634,out=.3,w=600):
    """White prompt bar: drops in, types, the send button fills, then it fades. Returns the image and the send time."""
    n=len(text); ts=t0+.25+n/cps; te=ts+hold; a=min(eo((t-t0)/.18),1-ss(te,te+out,t))
    if t<t0 or a<=0: return im,ts
    H,W=im.shape[:2]; h=58; pad=60; L=Image.new('RGBA',((w+pad*2)*S,(h+pad*2)*S),(0,0,0,0)); d=ImageDraw.Draw(L); p=pad*S
    d.rounded_rectangle((p,p+8*S,p+w*S,p+(h+8)*S),h*S//2,fill=(0,0,0,70)); L=L.filter(ImageFilter.GaussianBlur(14*S)); d=ImageDraw.Draw(L); d.rounded_rectangle((p,p,p+w*S,p+h*S),h*S//2,fill=(255,255,255,255))
    k=max(0,min(n,int((t-t0-.25)*cps))); cy=p+h*S//2; d.text((p+28*S,cy),text[:k],font=font(20*S,'Regular'),fill=(18,20,26,255),anchor='lm'); xw=d.textlength(text[:k],font=font(20*S,'Regular'))
    if k<n or int(t*2.2)%2==0: d.rectangle((p+30*S+xw,cy-12*S,p+32*S+xw,cy+12*S),fill=(18,20,26,255))
    on=float(ss(ts-.02,ts+.12,t)); r=19*S*(1-.14*np.sin(np.pi*np.clip((t-ts-.12)/.22,0,1))); cx=p+(w-29)*S; c=tuple(int(v) for v in (214-on*196,217-on*197,223-on*197)); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*c,255)); q=6.5*S
    d.line([(cx,cy+q),(cx,cy-q)],fill='white',width=int(2.4*S)); d.line([(cx-q*.85,cy-q*.15),(cx,cy-q),(cx+q*.85,cy-q*.15)],fill='white',width=int(2.4*S),joint='curve')
    L=L.resize((w+pad*2,h+pad*2),Image.LANCZOS); al=np.asarray(L).astype(np.float32).copy(); al[...,3]*=a; x0=(W-w)//2-pad; y0=int(round(y-pad-(1-eo((t-t0)/.22))*16)); o=im.copy(); hh=min(al.shape[0],H-y0); al=al[:hh]; k_=al[...,3:]/255; o[y0:y0+hh,x0:x0+al.shape[1]]=(o[y0:y0+hh,x0:x0+al.shape[1]]*(1-k_)+al[...,:3]*k_+.5).astype(np.uint8); return o,ts
