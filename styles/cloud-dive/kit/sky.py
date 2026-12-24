"""Cumulus sky drawn from nothing: puffs are piled into cloud shapes, baked to a grid, then ray-marched with sunlight.
Units are hundreds of metres. No photos and no downloads.   python3 sky.py <outdir> <w> <h> <first> <last> [step]"""
import numpy as np, math, os, sys
from numba import njit, prange
N=128
@njit(parallel=True,cache=True)
def worley(n,cells,seed):
    np.random.seed(seed); pts=np.random.random((cells,cells,cells,3)); out=np.empty((n,n,n),np.float32)
    for i in prange(n):
        for j in range(n):
            for k in range(n):
                x,y,z=i*cells/n,j*cells/n,k*cells/n; a,b,c=int(x),int(y),int(z); m=9.
                for u in(-1,0,1):
                    for v in(-1,0,1):
                        for w in(-1,0,1):
                            p=pts[(a+u)%cells,(b+v)%cells,(c+w)%cells]
                            d=(a+u+p[0]-x)**2+(b+v+p[1]-y)**2+(c+w+p[2]-z)**2
                            if d<m: m=d
                out[i,j,k]=1-min(1.,math.sqrt(m))
    return out
def noise_tex():
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'noise.npy')
    if os.path.exists(f): return np.load(f)
    t=.55*worley(N,5,1)+.28*worley(N,11,2)+.17*worley(N,23,3); t=(t-t.min())/(t.max()-t.min()); np.save(f,t.astype(np.float32)); return t.astype(np.float32)
V=.10                                    # voxel size
def pile(rng,cx,cy,base,R,H):
    """one cumulus: big puffs on a flat base, smaller ones budding off them"""
    P=[]; n=int(10+R*3.2)
    for _ in range(n):
        a=rng.uniform(0,2*math.pi); q=math.sqrt(rng.uniform(0,1)); r=R*rng.uniform(.26,.42)*(1-.45*q); top=H*(1-q**1.6)*rng.uniform(.35,1)
        P.append((cx+math.cos(a)*q*R,cy+math.sin(a)*q*R*.8,base+r*.45+top,r))
    for lvl,(k,s) in enumerate(((7,.52),(5,.5))):
        for x,y,z,r in list(P[-n*(1 if lvl==0 else 7):]):
            for _ in range(k):
                d=rng.normal(size=3); d[2]=abs(d[2])*.9-.15; d/=np.linalg.norm(d); rr=r*s*rng.uniform(.6,1.15)
                P.append((x+d[0]*r*.86,y+d[1]*r*.86,z+d[2]*r*.86,rr))
    return P
@njit(cache=True)
def bake(P,base,org,shape):
    g=np.full(shape,-1.,np.float32)
    for q in range(len(P)):
        x,y,z,r=P[q]; e=r+.8
        i0,i1=max(0,int((x-e-org[0])/V)),min(shape[0],int((x+e-org[0])/V)+1); j0,j1=max(0,int((y-e-org[1])/V)),min(shape[1],int((y+e-org[1])/V)+1); k0,k1=max(0,int((z-e-org[2])/V)),min(shape[2],int((z+e-org[2])/V)+1)
        for i in range(i0,i1):
            dx=org[0]+i*V-x
            for j in range(j0,j1):
                dy=org[1]+j*V-y
                for k in range(k0,k1):
                    h=org[2]+k*V; d=r-math.sqrt(dx*dx+dy*dy+(h-z)**2); d=min(d,(h-base[q])*1.2)
                    a=g[i,j,k]; m=max(a,d); t=max(0.,.16-abs(a-d))/.16; m+=t*t*.04
                    if m>g[i,j,k]: g[i,j,k]=m
    return g
@njit(inline='always',cache=True)
def tri(g,x,y,z):
    a,b,c=g.shape
    if x<0 or y<0 or z<0 or x>=a-1 or y>=b-1 or z>=c-1: return -1.
    i,j,k=int(x),int(y),int(z); u,v,w=x-i,y-j,z-k
    return ((g[i,j,k]*(1-w)+g[i,j,k+1]*w)*(1-v)+(g[i,j+1,k]*(1-w)+g[i,j+1,k+1]*w)*v)*(1-u)+((g[i+1,j,k]*(1-w)+g[i+1,j,k+1]*w)*(1-v)+(g[i+1,j+1,k]*(1-w)+g[i+1,j+1,k+1]*w)*v)*u
@njit(inline='always',cache=True)
def nz(t,x,y,z):
    x,y,z=(x%1)*N,(y%1)*N,(z%1)*N; i,j,k=int(x)%N,int(y)%N,int(z)%N; u,v,w=x-int(x),y-int(y),z-int(z); i1,j1,k1=(i+1)%N,(j+1)%N,(k+1)%N
    return ((t[i,j,k]*(1-w)+t[i,j,k1]*w)*(1-v)+(t[i,j1,k]*(1-w)+t[i,j1,k1]*w)*v)*(1-u)+((t[i1,j,k]*(1-w)+t[i1,j,k1]*w)*(1-v)+(t[i1,j1,k]*(1-w)+t[i1,j1,k1]*w)*v)*u
@njit(inline='always',cache=True)
def dens(g,t,ox,oy,oz,x,y,z,fine):
    d=tri(g,(x-ox)/V,(y-oy)/V,(z-oz)/V)
    if d<-.55: return 0.
    n=nz(t,x*.21,y*.21,z*.21)-.5
    d+=.62*n
    if fine: d+=.26*(nz(t,x*.83+.3,y*.83,z*.83)-.5)+.12*(nz(t,x*2.6,y*2.6,z*2.6+.2)-.5)+.05*(nz(t,x*7.1,y*7.1+.4,z*7.1)-.5)
    if d<=0: return 0.
    s=min(1.,d/.26); return s*s*(3-2*s)
@njit(parallel=True,cache=True)
def shadow(g,t,org,sun,q):
    a,b,c=g.shape[0]//q,g.shape[1]//q,g.shape[2]//q; out=np.zeros((a,b,c),np.float32)
    for i in prange(a):
        for j in range(b):
            for k in range(c):
                x,y,z=org[0]+i*q*V,org[1]+j*q*V,org[2]+k*q*V; s=0.; h=.14
                for m in range(26):
                    e=h*(m+.5); s+=dens(g,t,org[0],org[1],org[2],x+sun[0]*e,y+sun[1]*e,z+sun[2]*e,False)*h
                    if m==14: h=.30
                out[i,j,k]=s
    return out
@njit(inline='always',cache=True)
def skycol(dz,cs,out):
    u=max(0.,min(1.,(dz+.04)/.80)); u=u**.66; w=max(0.,min(1.,-(dz+.02)/.75))**.7
    for c in range(3):
        out[c]=(.66,.875,1.0)[c]*(1-u)+(.085,.375,.86)[c]*u
        out[c]=out[c]*(1-w)+(.36,.66,.96)[c]*w
    g=max(0.,cs)**6*.20+max(0.,cs)**60*.3
    for c in range(3): out[c]+=g*(1.0,.97,.90)[c]
@njit(parallel=True,cache=True)
def march(g,t,sh,q,org,cam,R,F,up,sun,W,H,fov,haze,seed,far):
    img=np.empty((H,W,3),np.float32); k=math.tan(fov/2); SIG=5.2
    for y in prange(H):
        col=np.zeros(3)
        for x in range(W):
            u=(2*(x+.5)/W-1)*k; v=(1-2*(y+.5)/H)*k*H/W
            dx=F[0]+R[0]*u+up[0]*v; dy=F[1]+R[1]*u+up[1]*v; dz=F[2]+R[2]*u+up[2]*v; l=math.sqrt(dx*dx+dy*dy+dz*dz); dx/=l; dy/=l; dz/=l
            cs=dx*sun[0]+dy*sun[1]+dz*sun[2]; skycol(dz,cs,col); r0,r1,r2=col[0],col[1],col[2]
            ph=.55*((1-.42)/(1.18-.84*cs)**1.5*1.0)+.62
            T=1.; a0=a1=a2=0.; z0=org[2]; z1=org[2]+g.shape[2]*V
            ta=0.; tb=far
            if abs(dz)>1e-5:
                p,qq=(z0-cam[2])/dz,(z1-cam[2])/dz
                if p>qq: p,qq=qq,p
                ta=max(ta,p); tb=min(tb,qq)
            h=((x*0.7548776662+y*0.5698402910+seed*.618)%1.); s=ta+h*.05
            while s<tb and T>.012:
                step=.026+s*.0034; px,py,pz=cam[0]+dx*s,cam[1]+dy*s,cam[2]+dz*s
                e=tri(g,(px-org[0])/V,(py-org[1])/V,(pz-org[2])/V)
                if e<-.55: s+=step*3.4; continue
                d=dens(g,t,org[0],org[1],org[2],px,py,pz,True)
                if d>0:
                    o=max(0.,tri(sh,(px-org[0])/(q*V),(py-org[1])/(q*V),(pz-org[2])/(q*V)))
                    lt=.62*math.exp(-SIG*.55*o)+.30*math.exp(-SIG*.13*o)+.12*math.exp(-SIG*.035*o)
                    pw=1-.42*math.exp(-d*2.2)
                    am=.40+.30*min(1.,max(0.,(pz-org[2])/(3.4)))
                    c0=lt*ph*1.06*pw+am*.74; c1=lt*ph*1.05*pw+am*.93; c2=lt*ph*1.03*pw+am*1.13
                    f=1-math.exp(-haze*max(0.,s-3)); hz=(.66,.86,1.0)
                    c0=c0*(1-f)+hz[0]*f; c1=c1*(1-f)+hz[1]*f; c2=c2*(1-f)+hz[2]*f
                    al=1-math.exp(-d*SIG*step*1.7); a0+=T*al*c0; a1+=T*al*c1; a2+=T*al*c2; T*=1-al
                s+=step
            img[y,x,0]=a0+T*r0; img[y,x,1]=a1+T*r1; img[y,x,2]=a2+T*r2
    return img
def tone(a):
    a=np.maximum(a,0); k=.80; b=np.where(a>k,k+(1-k)*(1-np.exp(-(a-k)/(1-k))),a); return b
SUN=np.array([-.42,.30,.80]); SUN/=np.linalg.norm(SUN)
class Sky:
    def __init__(s,clouds,org,size,seed=3,sun=SUN):
        rng=np.random.default_rng(seed); P=[]; B=[]
        for c in clouds: p=pile(rng,*c); P+=p; B+=[c[2]]*len(p)
        s.org=np.array(org,float); s.g=bake(np.array(P),np.array(B,float),s.org,tuple(int(v/V) for v in size)); s.t=noise_tex(); s.q=2; s.sun=sun; s.sh=shadow(s.g,s.t,s.org,sun,s.q)
    def view(s,cam,look,fov=60,w=1280,h=720,roll=0,haze=.016,seed=0,far=70.,up=(0,0,1)):
        F=np.array(look,float)-cam; F/=np.linalg.norm(F); R=np.cross(F,np.array(up,float)); R/=np.linalg.norm(R); U=np.cross(R,F); c,q=math.cos(roll),math.sin(roll); R,U=R*c+U*q,U*c-R*q
        return march(s.g,s.t,s.sh,s.q,s.org,np.array(cam,float),R,F,U,s.sun,w,h,math.radians(fov),haze,seed,far)
