"""Morning haze, drifting cloud streaks and sun glow added to the valley renders, using the depth pass."""
import numpy as np, cv2, math, sys; sys.path.insert(0,'tools')
from planet import *; from path import *; from noise import *
import numba as nb
SD=np.array([math.sin(math.radians(SUN_AZ))*math.cos(math.radians(SUN_EL+1)),math.cos(math.radians(SUN_AZ))*math.cos(math.radians(SUN_EL+1)),math.sin(math.radians(SUN_EL+1))])
def camera(t,w): p,a,l,r=cam_at(t); return np.array(p),look(np.array(p),a,roll=-r),l/36*w
@nb.njit(parallel=True,fastmath=True)
def _cl(dx,dy,dz,t):
    h,w=dx.shape; o=np.zeros((h,w),np.float32)
    for j in nb.prange(h):
        for i in range(w):
            z=dz[j,i]
            if z>.012:
                k=1/(z+.045); x=dx[j,i]*k; y=dy[j,i]*k; wa=fbm(x*.35,y*.35,t*.03+3,3); v=fbm(x*.42+wa*1.4+t*.02,y*1.05+wa*1.1,5.+t*.02,7,.56); o[j,i]=min(max((v+.04)*2.5,0.),1.)*min(1.,(z-.012)*9)
    return o
def rays(t,w,h):
    c,R,f=camera(t,w); xx,yy=np.meshgrid((np.arange(w)+.5-w/2)/f,-(np.arange(h)+.5-h/2)/f); d=np.stack([xx,yy,np.ones_like(xx)],-1); l=np.linalg.norm(d,axis=-1); return c,R,f,(d/l[...,None])@R.T,l
def valley(rgb,z,t,haze=1.):
    # motion blur leaves speckle in the depth pass: smooth it, and treat the balloon (thin ropes too) as its own layer
    z=np.minimum(z,1e5).astype(np.float32); c0,R0,f0=camera(t,z.shape[1]); (bx,by),bz=proj(np.array(BALLOON),c0,R0,f0,z.shape[1],z.shape[0]); near=None
    if 0<bz<14:
        yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]]; m=(np.abs(z-bz)<1.2)&(np.abs(xx-bx)<.85*f0/bz)&(np.abs(yy-by-.2*f0/bz)<1.25*f0/bz); near=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2)
        inv=cv2.inpaint(np.log(z[::4,::4]).astype(np.float32),cv2.dilate(m[::4,::4].astype(np.uint8),np.ones((3,3))),3,cv2.INPAINT_NS); far=np.exp(cv2.resize(inv,(z.shape[1],z.shape[0]))); z=np.where(cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0,far,z)
    z=cv2.medianBlur(z,5)
    h,w=z.shape; c,R,f,d,l=rays(t,w,h); sky=z>1000; dist=np.where(sky,1e4,z*l); mu=np.clip(d@SD,0,1)
    warm=np.array([1.,.60,.33],np.float32); cool=np.array([.46,.60,.80],np.float32); g=(mu**5)[...,None]; hc=(cool*.40*(1-g)+warm*(.62+1.0*mu[...,None]**28)*g+warm*.05)
    im=rgb.copy(); im=im*np.array([1.10,1.0,.92],np.float32)*1.22
    # clouds in the sky, lit from the sun side
    cl=_cl(d[...,0].astype(np.float32),d[...,1].astype(np.float32),d[...,2].astype(np.float32),t)*cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.0); lc=np.array([1.,.66,.48],np.float32)*(.62+1.3*(mu**6))[...,None]+np.array([.10,.12,.17],np.float32)
    if near is not None: cl=cl*(1-near)
    im=im*(1-.72*cl[...,None])+lc*(.72*cl)[...,None]
    # haze thicker near the water; closed-form through an exponential layer
    H=3.6; dz=np.where(np.abs(d[...,2])<1e-4,1e-4,d[...,2]); D=np.minimum(dist,170.); tau=(.0125-.0045*min(max(t-6.5,0),1))*math.exp(-c[2]/H)*H/dz*(1-np.exp(np.clip(-dz*D/H,-50,50)))+.0020*D; a=1-np.exp(-haze*tau); a=np.where(sky,a*.62,a); a=cv2.GaussianBlur(a,(0,0),1.5)[...,None]
    if near is not None: a=a*(1-near[...,None])+(1-math.exp(-.006*bz))*near[...,None]
    im=im*(1-a)+hc*a
    p,_=proj(SD*1e4,c,R,f,w,h); x,y=int(p[0]),int(p[1]); k=0.
    if 0<=x<w and 0<=y<h: k=sky[max(y-4,0):y+5,max(x-4,0):x+5].mean()
    if near is not None and 0<=x<w and 0<=y<h: k*=1-min(1,near[y,x]*1.5)
    im=sunflare(im,c,R,f,SD,.15*k*(haze>0)); lum=im.mean(-1,keepdims=True); im=np.maximum(lum+(im-lum)*1.18,0); return im
