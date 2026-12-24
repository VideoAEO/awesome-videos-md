"""Branching growth fields. Light 'walks' outward over ground that is randomly hard or easy, so the front grows fingers and the
paths it took make a branching tree, like frost or lightning. frost(src mask, seed) -> arrival 0..1, tree 0..1"""
import numpy as np,cv2
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra
def frost(src,seed=1,hard=1.5,grain=2.2,free=None):
    h,w=src.shape; r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),grain); n/=n.std(); n2=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),grain*5); n2/=n2.std(); c=np.exp(hard*n*.8+hard*.45*n2)
    if free is not None: c=np.where(free,c,1e4)
    I=np.arange(h*w).reshape(h,w); a,b,d=[],[],[]
    for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
        y0,y1=0,h-dy; x0,x1=max(0,-dx),w-max(0,dx); p=I[y0:y1,x0:x1]; q=I[y0+dy:y1+dy,x0+dx:x1+dx]; k=np.hypot(dx,dy)*(c.ravel()[p]+c.ravel()[q])/2; a+=[p.ravel()]; b+=[q.ravel()]; d+=[k.ravel()]
    a,b,d=map(np.concatenate,(a,b,d)); G=coo_matrix((d,(a,b)),shape=(h*w,h*w)).tocsr(); S=I[src]
    T,P,_=dijkstra(G,directed=False,indices=S,min_only=True,return_predecessors=True); o=np.argsort(-T); f=np.ones(h*w)
    for i in o:
        if P[i]>=0: f[P[i]]+=f[i]
    ok=T<5e3 if free is None else (T<5e4)&free.ravel(); t=(np.argsort(np.argsort(T))/T.size).reshape(h,w); f=np.log1p(f).reshape(h,w); f=np.where(src,0,f); f=np.clip((f-1.6)/(np.percentile(f,99.7)-1.6),0,1); T=T.reshape(h,w); T=T/np.percentile(T[ok.reshape(h,w)],99.5)
    return np.clip(T,0,1.2).astype(np.float32),f.astype(np.float32)
if __name__=='__main__':
    n=440; y,x=np.mgrid[0:n,0:n]; d=np.maximum(abs(x-n/2),abs(y-n/2))/(n/2); T,f=frost(d<.485,4); T2,f2=frost(d>.975,7); np.savez('tex/frost.npz',T=T,f=f,T2=T2,f2=f2)
    cv2.imwrite('/tmp/f.jpg',np.hstack([np.clip(T,0,1)*255,f*255,f2*255]))
