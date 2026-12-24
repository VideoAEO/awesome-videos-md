"""Flying through cloud: a small ray-march through moving noise."""
import numpy as np, numba as nb, cv2
from noise import fbm
@nb.njit(parallel=True,fastmath=True)
def _m(w,h,z,amt,cut,warm):
    o=np.zeros((h,w,4),np.float32); f=w*.9
    for j in nb.prange(h):
        for i in range(w):
            dx=(i+.5-w/2)/f; dy=-(j+.5-h/2)/f; n=1/np.sqrt(dx*dx+dy*dy+1); dx*=n;dy*=n;dz=n
            T=1.; r=0.;g=0.;b=0.; jt=((i*73856093 ^ j*19349663)&255)/255.; t=.12+.13*jt
            while t<5.2 and T>.02:
                x=dx*t;y=dy*t;zz=dz*t+z; d=fbm(x*.85,y*.85,zz*.55,5,.55)
                den=(d+cut)*amt*min(1.,t*1.4)
                if den>0:
                    s=fbm(x*.85-.22,y*.85+.24,zz*.55+.05,3,.55); lit=min(max(.80+(d-s)*1.25,.40),1.12); a=1-np.exp(-den*.13*3.2); k=T*a
                    r+=k*(lit*(1.0)+.02);g+=k*(lit*(.965-.05*warm)+.035);b+=k*(lit*(.93-.14*warm)+.09); T*=1-a
                t+=.13+.03*t
            o[j,i,0]=r;o[j,i,1]=g;o[j,i,2]=b;o[j,i,3]=1-T
    return o
def cloud(z,amt,cut,warm=.3,W=1280,H=720): return cv2.resize(cv2.GaussianBlur(_m(W//2,H//2,z,amt,cut,warm),(0,0),1.3),(W,H),interpolation=cv2.INTER_CUBIC)
def lay(im,c): return im*(1-c[...,3:])+c[...,:3]*1.15
def zoomblur(im,k,n=10,c=(640,360)):
    if k<.004: return im
    H,W=im.shape[:2]; o=np.zeros_like(im)
    for q in range(n): s=1+k*q/n; o+=cv2.warpAffine(im,np.float32([[s,0,c[0]*(1-s)],[0,s,c[1]*(1-s)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return o/n
_yy,_xx=np.mgrid[0:720,0:1280].astype(np.float32); _k=np.clip(np.hypot((_xx-330)/1150,(_yy-120)/760),0,1)[...,None]
DEEP=(np.array([.98,.66,.40],np.float32)*(1-_k)+np.array([.17,.26,.42],np.float32)*_k).astype(np.float32)     # what shows between the clouds halfway down: warm by the sun, cool away from it
def _s(a,b,t): u=min(max((t-a)/(b-a),0.),1.); return u*u*(3-2*u)
def veil(T):
    """The cloud passage, film seconds 9.1-11.9: cloud layer (linear rgba) and how much of the world behind is hidden by the deep-cloud colour."""
    q=T-9.1; z=q*2.4+q*q*1.9 if T<10.6 else 7.875+(T-10.6)*6.5
    c=cloud(z,3.0*_s(9.1,9.7,T)*(1-.6*_s(10.7,11.7,T)),-.42+.50*_s(9.15,9.8,T)-.33*_s(9.75,10.05,T)+.14*_s(10.25,10.6,T)-.64*_s(10.65,11.75,T)); return c,_s(9.5,9.85,T)*(1-_s(10.58,11.1,T))
