# Flecked cream paper and matching black card, 1920x1080. python3 paper.py <outdir>
import numpy as np, cv2, sys
from scipy.ndimage import gaussian_filter as G
o=sys.argv[1]; r=np.random.default_rng(7); H,W=1080,1920
n=lambda s:(lambda a:(a-a.mean())/a.std())(G(r.standard_normal((H,W)),s,mode='wrap'))
def flecks(k,lo,hi):
    m=np.zeros((H*2,W*2),np.float32)
    for _ in range(k):
        x,y=r.integers(0,W*2),r.integers(0,H*2); a=r.uniform(0,np.pi); L=r.uniform(lo,hi); b=a+r.uniform(-.6,.6)
        p=np.array([[x,y],[x+L*np.cos(a),y+L*np.sin(a)],[x+L*np.cos(a)+L*.7*np.cos(b),y+L*np.sin(a)+L*.7*np.sin(b)]],np.int32)
        cv2.polylines(m,[p],False,float(r.uniform(.25,1)),1,cv2.LINE_AA)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
base=np.array([228,237,240],np.float32)  # BGR
t=1.1*n(.8)+1.0*n(3)+.55*n(40)
p=base+t[...,None]*np.array([1.1,1,1])
f=flecks(5200,2,9); g=flecks(620,5,18)
p-=f[...,None]*np.array([66,58,52]); p-=g[...,None]*np.array([92,80,68]); p+=flecks(1800,3,9)[...,None]*14
cv2.imwrite(o+'/paper.jpg',np.clip(p,0,255).astype(np.uint8),[1,95])
d=np.array([12,12,13],np.float32)+(1.0*n(.8)+.9*n(4)+.8*n(60))[...,None]+flecks(2600,2,9)[...,None]*12
cv2.imwrite(o+'/black.jpg',np.clip(d,0,255).astype(np.uint8),[1,95])
