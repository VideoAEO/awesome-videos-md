"""Mist and light haze for the lifelike valley, from the distance and height of every pixel."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/k'); from ink import *; import numba as nb
from noise import fbm
@nb.njit(parallel=True,fastmath=True)
def march(P,C,sky,t,ns=26):
    """Low mist lying in the gorge: walk from the camera to the surface, add up moving noise below a height."""
    H,W=sky.shape; o=np.zeros((H,W,2),np.float32)
    for j in nb.prange(H):
        for i in range(W):
            dx=P[j,i,0]-C[0];dy=P[j,i,1]-C[1];dz=P[j,i,2]-C[2]; L=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-6; M=min(L,130.); T=1.; G=0.; jt=((i*73856093 ^ j*19349663)&255)/255.
            for k in range(ns):
                u=(k+jt)/ns; s=M*u*u; ds=M*2*u/ns; x=C[0]+dx/L*s;y=C[1]+dy/L*s;z=C[2]+dz/L*s; low=1/(1+np.exp((z+6.4-9.*fbm(x*.045,y*.045,t*.07,4))*1.1))
                if low>.01: d=low*max(fbm(x*.075+t*.10,y*.075,z*.16+t*.06,4)+.20,0.)*.75; al=1-np.exp(-d*ds); sh=min(max(.72+.055*(z+8)+.9*(fbm(x*.075+t*.10,y*.075,z*.16+t*.06,3)-fbm(x*.075+t*.10-.12,y*.075-.05,z*.16+t*.06+.14,3)),.45),1.05); G+=T*al*sh; T*=1-al
            o[j,i,0]=1-T; o[j,i,1]=G/(1-T+1e-4)
    return o
def haze(im,d,cam,t):
    """im: 0-1 sRGB picture, d: data frame (any size)."""
    H,W=im.shape[:2]; h2,w2=H//2,W//2; P=cv2.resize(d['pos'],(w2,h2),interpolation=cv2.INTER_NEAREST); z=cv2.resize(d['z'],(w2,h2),interpolation=cv2.INTER_NEAREST); sky=cv2.resize(d['ma'],(w2,h2),interpolation=cv2.INTER_NEAREST)==0
    C=np.array(cam[0],np.float64); q=cv2.GaussianBlur
    if sky.any():                                           # give sky pixels a far point along their ray
        from mathutils import Vector
        f=(Vector(cam[1])-Vector(cam[0])).normalized(); r=f.cross(Vector((0,0,1))).normalized(); u=r.cross(f); k=36/cam[2]; yy,xx=np.mgrid[0:h2,0:w2]; a=(xx/w2-.5)*k; b=-(yy/h2-.5)*k*h2/w2; D=np.array(f)+a[...,None]*np.array(r)+b[...,None]*np.array(u); D/=np.linalg.norm(D,axis=-1,keepdims=True); P=np.where(sky[...,None],C+D*400,P).astype(np.float32); z=np.where(sky,400,z)
    mm=march(P.astype(np.float64),C,sky,t); m=q(mm[...,0],(0,0),1.0); g=q(mm[...,1],(0,0),1.6); far=1-np.exp(-np.maximum(z-10,0)/95); far=np.where(sky,.10,far).astype(np.float32); far=q(far,(0,0),1.)
    m,far,g=[cv2.resize(v.astype(np.float32),(W,H))[...,None] for v in(m,far,g)]; air=np.array([.70,.80,.90],np.float32); warm=np.array([.96,.93,.90],np.float32)
    im=im*(1-far*.52)+air*far*.52; return im*(1-m*.95)+(np.array([.62,.70,.80],np.float32)*(1-g)*2.2+warm*(2.2*g-1.2)).clip(0,1)*m*.95
