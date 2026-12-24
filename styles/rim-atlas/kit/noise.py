# Small numpy noise kit shared by every plate.
import numpy as np
from scipy.spatial import cKDTree
def _g(n,seed): return np.random.default_rng(seed).permutation(n)
def perlin(x,y,seed=0):
    x=np.asarray(x,np.float32); y=np.asarray(y,np.float32)
    p=_g(256,seed); p=np.concatenate([p,p]); a=np.linspace(0,2*np.pi,256,endpoint=False); gx,gy=np.cos(a).astype(np.float32),np.sin(a).astype(np.float32)
    xi=np.floor(x).astype(np.int32); yi=np.floor(y).astype(np.int32); xf=x-xi; yf=y-yi; xi&=255; yi&=255
    f=lambda t:t*t*t*(t*(t*6-15)+10)
    def d(i,j):
        h=p[p[(xi+i)&255]+((yi+j)&255)]; return gx[h]*(xf-i)+gy[h]*(yf-j)
    u,v=f(xf),f(yf); a0=d(0,0); a1=d(1,0); b0=d(0,1); b1=d(1,1)
    return ((a0+u*(a1-a0))*(1-v)+(b0+u*(b1-b0))*v)*1.5
def fbm(x,y,o=5,seed=0,lac=2.03,gain=.5):
    s=0; a=1; t=0
    for i in range(o): s=s+a*perlin(x*lac**i+17.3*i,y*lac**i-9.1*i,seed+i); t+=a; a*=gain
    return s/t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
def lin(*c): c=np.array(c,np.float32); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
def hexc(h): return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def ramp(t,stops):
    p=[s[0] for s in stops]; c=np.array([s[1] if not isinstance(s[1],str) else hexc(s[1]) for s in stops]); return np.stack([np.interp(t,p,c[:,k]) for k in range(3)],-1).astype(np.float32)
def voro(x,y,pts):
    d,i=cKDTree(pts).query(np.stack([x.ravel(),y.ravel()],1).astype(np.float64),k=3,workers=-1); return d.reshape(*x.shape,3),i.reshape(*x.shape,3)
def edge(x,y,pts):
    # true distance to the nearest Voronoi edge, and the cell id
    d,i=voro(x,y,pts); q=np.stack([x,y],-1); a=pts[i[...,0]]; e=1e9
    for k in(1,2):
        b=pts[i[...,k]]; n=b-a; n=n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9); e=np.minimum(e,(((a+b)/2-q)*n).sum(-1))
    return e,i[...,0]
def poisson(w,h,r,seed=0,relax=2):
    # evenly spread points over [-w/2,w/2]x[0,h] style boxes, by jittered hex grid
    rg=np.random.default_rng(seed); xs=np.arange(w[0],w[1],r); ys=np.arange(h[0],h[1],r*.866); X,Y=np.meshgrid(xs,ys); X[1::2]+=r/2
    return np.stack([X.ravel(),Y.ravel()],1)+rg.uniform(-r*.36,r*.36,(X.size,2))
