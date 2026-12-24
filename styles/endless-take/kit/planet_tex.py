"""Bake a made-up planet: land, colour, clouds and a web of city lights. 8192x4096 equirect."""
import numpy as np, numba as nb, cv2, sys
sys.path.insert(0,'tools'); from noise import *
W,H=8192,4096
@nb.njit(parallel=True,fastmath=True)
def bake(W,H):
    h=np.zeros((H,W),np.float32); c=np.zeros((H,W),np.float32); m=np.zeros((H,W),np.float32)
    for j in nb.prange(H):
        la=np.pi*(0.5-(j+.5)/H); cl=np.cos(la); z=np.sin(la)
        for i in range(W):
            lo=2*np.pi*(i+.5)/W-np.pi; x=cl*np.cos(lo); y=cl*np.sin(lo)
            wx=fbm(x*1.7+5,y*1.7,z*1.7,4); wy=fbm(x*1.7,y*1.7+9,z*1.7,4); wz=fbm(x*1.7,y*1.7,z*1.7+3,4)
            a=fbm(x*1.35+wx*.7+2.2,y*1.35+wy*.7,z*1.35+wz*.7,11,0.54)
            h[j,i]=a; m[j,i]=ridge(x*5+wx,y*5+wy,z*5+wz,6)
            # clouds: long swirls, broken by fine detail
            qx=fbm(x*2.2+wy*1.4,y*2.2+wz*1.4,z*4.2+wx*1.4,5); qy=fbm(x*2.2+7,y*2.2+qx,z*4.0,5)
            c[j,i]=fbm(x*3+qx*2.4,y*3+qy*2.4,z*5.2+qx*1.6,9,0.58)
    return h,c,m
h,c,m=bake(W,H)
np.save('tex/h.npy',h.astype(np.float16)); print('land',(h>0.03).mean(), 'cloud pct',np.percentile(c,[10,50,90]))
SEA=0.03; land=np.clip((h-SEA)/0.004,0,1)
lat=np.abs(np.linspace(1,-1,H))[:,None]*90
# colour (linear-ish)
def mix(a,b,t): return a+(b-a)*t[...,None]
hh=np.clip((h-SEA)/0.3,0,1); dry=np.clip(0.5+3.0*(cv2.GaussianBlur(np.hstack([m[:,-200:],m,m[:,:200]]),(0,0),40)[:,200:-200]-m.mean())-0.55*np.cos(np.radians(lat*3.6))-0.12,0,1).astype(np.float32)
col=mix(np.array([.045,.075,.03],np.float32)+np.zeros((H,W,3),np.float32),np.array([.30,.21,.115],np.float32),np.clip(dry*1.2-.2,0,1))
col=mix(col,np.array([.20,.17,.14],np.float32),np.clip(m*hh*2.4,0,1)*.8); col=mix(col,np.array([.8,.83,.88],np.float32),np.clip((hh*m*2.2+(lat/90)**2*1.1-.95)*2.2,0,1))
sea=mix(np.array([.006,.022,.06],np.float32)+np.zeros((H,W,3),np.float32),np.array([.02,.10,.14],np.float32),np.clip(1+(h-SEA)/0.035,0,1)**2)
fine=(m-cv2.GaussianBlur(m,(0,0),25)); col*=np.clip(1+1.1*fine,.45,1.6)[...,None]; col=mix(sea,col,land); cv2.imwrite('tex/col.png',(np.clip(col[...,::-1],0,1)**(1/2.2)*255).astype(np.uint8))
cl=np.clip((c-0.02)/0.34,0,1)**1.15; cv2.imwrite('tex/cloud.png',(cl*255).astype(np.uint8)); cv2.imwrite('tex/land.png',(land*255).astype(np.uint8))
# city lights
rng=np.random.default_rng(5); L=np.zeros((H,W),np.float32); lm=(land>.9)
dist=cv2.distanceTransform(lm.astype(np.uint8),cv2.DIST_L2,5)
w=np.where(lm,np.exp(-dist/70)*1.0+.10,0)*np.clip(1-lat/68,0,1)**.6*np.cos(np.radians(lat))
pop=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(1024,512)),(0,0),9),(W,H)); pop=np.clip((pop-np.percentile(pop,45))/np.ptp(pop)*3.2,0,1)**1.6; w=w*(pop+.02)
s=8; ws=w[::s,::s].ravel().astype(np.float64); ws/=ws.sum(); N=3600
idx=rng.choice(ws.size,N,replace=False,p=ws); cy=(idx//(W//s))*s+rng.integers(0,s,N); cx=(idx%(W//s))*s+rng.integers(0,s,N)
size=np.minimum(rng.pareto(1.25,N)+.25,16)
def splat(x,y,v):
    x=np.asarray(x).astype(int)%W; y=np.clip(np.asarray(y).astype(int),0,H-1); ok=lm[y,x]; np.add.at(L,(y[ok],x[ok]),(v*np.ones(len(x)))[ok])
cosl=np.cos(np.radians(90-180*cy/H)).clip(.2)
for k in range(N):
    n=int(14+60*size[k]); r=rng.exponential(1.6+1.9*size[k]**.72,n); a=rng.random(n)*6.283
    splat(cx[k]+r*np.cos(a)/cosl[k],cy[k]+r*np.sin(a),rng.random(n)**2*.9+.12)
    splat([cx[k]],[cy[k]],1.2+size[k]*.5)
from scipy.spatial import cKDTree
T=cKDTree(np.c_[cx*cosl,cy]); d,nn=T.query(np.c_[cx*cosl,cy],k=5)
for k in range(N):
    for q in range(1,4):
        if d[k,q]>150: continue
        b=nn[k,q]; n=int(d[k,q]*1.1)+2; t=np.linspace(0,1,n); off=np.cumsum(rng.normal(0,.55,n)); off-=t*off[-1]
        dx=cx[b]-cx[k]; dy=cy[b]-cy[k]; l=np.hypot(dx,dy)+1e-3; keep=rng.random(n)<.5
        splat((cx[k]+dx*t-dy/l*off)[keep],(cy[k]+dy*t+dx/l*off)[keep],.10+.25*rng.random(n)[keep]**3)
L=L+cv2.GaussianBlur(L,(0,0),1.1)*1.0+cv2.GaussianBlur(L,(0,0),5)*.55
np.save('tex/lights.npy',L.astype(np.float16)); cv2.imwrite('tex/lights_prev.jpg',cv2.resize(np.clip(L*160,0,255).astype(np.uint8),(1600,800),interpolation=cv2.INTER_AREA))
p=cv2.resize(cv2.imread('tex/col.png'),(1600,800),interpolation=cv2.INTER_AREA); q=cv2.resize(cv2.imread('tex/cloud.png'),(1600,800),interpolation=cv2.INTER_AREA)
