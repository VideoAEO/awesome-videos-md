"""The three drawn pieces: the speed dial that becomes the wheel, the wordmark in the sky, the closing mark."""
import numpy as np, cv2, math, os, sys; sys.path.insert(0,os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont; from post import finish
R=os.path.join(os.path.dirname(__file__),'../fonts/'); W,H,S=1280,720,2; cl=lambda x:min(max(x,0.),1.); ss=lambda k:cl(k)**2*(3-2*cl(k)); eo=lambda k:1-(1-cl(k))**3
def font(n,s,w=None):
    f=ImageFont.truetype(R+n,int(round(s*S))); w and f.set_variation_by_axes([min(32,max(14,s)),w]); return f
def text(s,f,track=0):
    """spaced text as an alpha image, tightly cropped"""
    w=sum(f.getlength(c)+track*S for c in s)-track*S; im=Image.new('L',(int(w)+20,int(f.size*1.6))); d=ImageDraw.Draw(im); x=10.
    for c in s: d.text((x,f.size*.2),c,font=f,fill=255); x+=f.getlength(c)+track*S
    a=np.asarray(im); ys=np.where(a.max(1)>8)[0]; return a[ys[0]:ys[-1]+1,8:].astype(np.float32)/255
def paste(L,a,cx,cy,k=1.):
    """add alpha a, centred on (cx,cy) in 1280 space, with sub-pixel placing"""
    h,w=a.shape; M=np.float32([[1/S,0,cx-w/S/2],[0,1/S,cy-h/S/2]]); g=cv2.GaussianBlur(a,(0,0),.6); L+=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR)*k
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); RAD=192.; r=np.hypot(xx-W/2+.5,yy-H/2+.5); an=(np.degrees(np.arctan2(xx-W/2+.5,-(yy-H/2+.5)))+360)%360
FN,FS,FK=font('Michroma-Regular.ttf',58),font('Inter.ttf',15,500),font('Michroma-Regular.ttf',44)
aa=lambda d,w:np.clip(w/2+.5-np.abs(d),0,1)
def dial(t):
    """1.5 s. The ring fills as the number climbs; it sits exactly where the wheel's light ring will be."""
    k=ss(t/1.15)**1.15; on=ss(t/.25); im=np.zeros((H,W,3),np.float32); im+=np.exp(-(r/520)**2)[...,None]*np.array([.0035,.014,.018])*on
    sweep=360*k; ring=aa(r-RAD,7.); tk=np.zeros((H,W),np.float32)
    for n,(ra,rb,w,st) in enumerate(((RAD+16,RAD+24,1.4,6),(RAD+16,RAD+34,2.2,30))): d=((an+st/2)%st-st/2)*np.pi/180*r; tk=np.maximum(tk,np.clip(w/2+.5-np.abs(d),0,1)*((r>ra)&(r<rb))*(.35 if n==0 else .8))
    im+=ring[...,None]*np.array([.010,.045,.055])*on; lit=np.clip((sweep-an)*np.pi/180*RAD+.5,0,1); head=np.exp(-np.maximum(sweep-an,0)/26)*(an<=sweep); im+=(ring*lit)[...,None]*(np.array([.45,.95,1.])*(2.2+4.5*k)+head[...,None]*3)
    f=1-ss((t-1.02)/.22); im+=(tk*np.where(an<=sweep,1,.22))[...,None]*np.array([.45,.92,1.])*.8*on*f
    L=np.zeros((H,W),np.float32); paste(L,text(f'{int(round(312*k)):d}',FN,2),W/2,H/2-6); im+=L[...,None]*np.array([.86,.98,1.])*on*f; L=np.zeros((H,W),np.float32); paste(L,text('km/h',FS,1.5),W/2,H/2+44); im+=L[...,None]*np.array([.30,.62,.68])*on*f; return im
def sky(img,t):
    """OSTREL L1 hangs in the sky and is uncovered as the camera tilts down. img: linear frame of the close shot."""
    q=cl(t/2.3); k=q**3*(q*(6*q-15)+10); d=cl((t-2)/3); c=np.array([4.5-.35*d,-9.3+.35*d,1.45]); a=np.array([.25,0,6.6*(1-k)+1.42*k]); z=(a-c)/np.linalg.norm(a-c); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); u=np.cross(x,z); f=43/36*W; m=-(z*[1,1,0]); 
    fwd=z*[1,1,0]; fwd/=np.linalg.norm(fwd); P=fwd*400+np.array([0,0,48.]); py=H/2-f*(P@u)/(P@z); s=ss((t-1.0)/.9)
    L=np.zeros((H,W),np.float32); paste(L,text('OSTREL',FK,13),W/2,py); L2=np.zeros((H,W),np.float32); paste(L2,text('L1  LONG-TAIL STUDY',font('Inter.ttf',15,500),4.2),W/2,py+52); A=np.clip(L+L2*.85*ss((t-2.3)/.8),0,1)[...,None]*s*.94; return img*(1-A)+np.array([.010,.040,.052],np.float32)*A
def mark(t):
    """2.6 s. The wheel ring and the three lamp bars light up on near-black."""
    s=ss(t/.10); g=ss(t/.6); im=np.zeros((H,W,3),np.float32)+np.array([.0045,.0060,.0064]); cx,cy=W/2,H/2; M=np.zeros((H*2,W*2),np.uint8); p=lambda x,y:(int(round((cx+x)*2*16)),int(round((cy+y)*2*16)))
    n=max(2,int(121*eo((t-.02)/.7))); q=np.linspace(-math.pi/2,1.5*math.pi,121)[:n]; pts=np.array([p(36*math.cos(v),36*math.sin(v)) for v in q],np.int32); cv2.polylines(M,[pts],False,255,9,cv2.LINE_AA,4)
    for i in range(3):
        if t>.45+i*.09: cv2.line(M,p(-19+14*i,13),p(-9+14*i,-13),255,13,cv2.LINE_AA,4)
    a=cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; b=1.0+1.9*math.exp(-t*2.6); im+=a[...,None]*np.array([.90,.985,1.])*b*(1-ss((t-2.2)/.4)); return im
if __name__=='__main__':
    o=sys.argv[1]; os.makedirs(o,exist_ok=True)
    for t in(.3,.8,1.1): cv2.imwrite(f'{o}/dial{t}.png',finish(dial(t))[...,::-1])
    for t in(.25,1.2): cv2.imwrite(f'{o}/mark{t}.png',finish(mark(t))[...,::-1])
