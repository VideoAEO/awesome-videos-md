"""Fast 3D gradient noise for the planet, the terrain and the clouds (numba)."""
import numpy as np, numba as nb
_p=np.random.default_rng(41).permutation(256).astype(np.int32); P=np.concatenate([_p,_p])
_g=np.random.default_rng(42).normal(size=(256,3)); G=(_g/np.linalg.norm(_g,axis=1)[:,None]).astype(np.float32)
@nb.njit(fastmath=True,inline='always')
def _f(t): return t*t*t*(t*(t*6-15)+10)
@nb.njit(fastmath=True)
def n3(x,y,z):
    xi=int(np.floor(x)); yi=int(np.floor(y)); zi=int(np.floor(z)); fx=x-xi; fy=y-yi; fz=z-zi; xi&=255; yi&=255; zi&=255
    u=_f(fx); v=_f(fy); w=_f(fz); r=0.0
    for i in range(2):
        for j in range(2):
            for k in range(2):
                g=G[P[P[P[(xi+i)&255]+((yi+j)&255)]+((zi+k)&255)]]
                d=g[0]*(fx-i)+g[1]*(fy-j)+g[2]*(fz-k)
                r+=d*(u if i else 1-u)*(v if j else 1-v)*(w if k else 1-w)
    return r*1.5
@nb.njit(fastmath=True)
def fbm(x,y,z,o,gain=0.5,lac=2.03):
    a=1.0; s=0.0; t=0.0
    for i in range(o):
        s+=a*n3(x,y,z); t+=a; a*=gain; x=x*lac+17.3; y=y*lac+9.1; z=z*lac+4.7
    return s/t
@nb.njit(fastmath=True)
def ridge(x,y,z,o,gain=0.5):
    a=1.0; s=0.0; t=0.0; pr=1.0
    for i in range(o):
        v=1-abs(n3(x,y,z))*1.6; v=max(v,0.0); v*=v; s+=a*v*pr; pr=min(1.0,v*1.4); t+=a; a*=gain; x=x*2.03+17.3; y=y*2.03+9.1; z=z*2.03+4.7
    return s/t
