"""Paint the invented world as an olive relief map. Writes two textures: the whole world and a sharp middle.
python3 bake.py world|core"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, sys
import world as w
which=sys.argv[1]; EXT=(-w.R,w.R,-w.R,w.R) if which=='world' else (-20,20,-20,20); n=6144 if which=='world' else 5760
if len(sys.argv)>2: n=int(sys.argv[2])
H,I,X,Y=w.build(n,EXT); px=n/(EXT[1]-EXT[0])
G=lambda a,s:cv2.GaussianBlur(a,(0,0),max(s,.3))
def B(a,s):                     # wide blur at reduced size
    k=max(1,int(s/4)); 
    if k==1: return G(a,s)
    t=cv2.resize(a,(n//k,n//k),interpolation=cv2.INTER_AREA); return cv2.resize(G(t,s/k),(n,n),interpolation=cv2.INTER_LINEAR)
L=(H>0).astype(np.float32); land=G(L,.6)
hh=np.clip(H,0,None); rel=240*L+np.clip(hh,0,5000)*1.0
def shade(z,k):                 # light from the upper left
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,scale=.125)*px; gy=cv2.Sobel(z,cv2.CV_32F,0,1,scale=.125)*px
    gx*=k; gy*=k; nz=1/np.sqrt(1+gx*gx+gy*gy); l=np.array([-.50,-.52,.69]); return (-gx*l[0]-gy*l[1]+l[2])*nz-l[2]
f=lambda d:max(.3,d*px)
sh=.62*shade(G(rel,f(.012)),1/3800)+.55*shade(G(rel,f(.05)),1/3000)+.45*shade(B(rel,f(.25)),1/2200)
del rel
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],np.float32)
def ramp(z,st):
    xs=[a for a,_ in st]; c=np.stack([hx(b) for _,b in st]); return np.stack([np.interp(z,xs,c[:,i]).astype(np.float32) for i in range(3)],-1)
N=w.noise(X*1.0,Y*1.0,700); hz=np.clip(B(hh,f(.35))+N*160,0,None)
COL={'sub':[(0,'#98ad28'),(500,'#a0b62a'),(1500,'#abc036')],'rust':[(0,'#c89a74'),(350,'#bd8e67'),(900,'#97734f'),(1700,'#6e5539'),(2600,'#8b7350')],
 'teal':[(0,'#235c78'),(700,'#1e506c'),(1600,'#295c78')],'isles':[(0,'#76827a'),(600,'#6c7972'),(1500,'#828c84')],
 'south':[(0,'#5d6b58'),(700,'#4b5948'),(2200,'#3f4b40')],'north':[(0,'#7f7a55'),(800,'#6f6a49'),(2500,'#a3966c')],'spit':[(0,'#8f968f'),(1000,'#a3a9a2')],'isl2':[(0,'#7c8175'),(1000,'#6d7368')]}
# sea: pale shelf, darker olive-grey deeps, soft edges
dep=B(np.clip(-H,0,5000),f(.45)); sea=ramp(dep+N*350,[(0,'#aab291'),(250,'#a5ad8d'),(1500,'#8f977e'),(3800,'#7f8972'),(5000,'#788270')])
sea+=(shade(B(-dep,f(.2)),1/2600)*44)[...,None]
halo=np.clip(B(L,f(.55))*1.6,0,1)*(1-land); sea+=halo[...,None]*np.array([10,16,15],np.float32)
M=np.float32([[1,0,f(.10)],[0,1,f(.11)]]); cs=cv2.warpAffine(G(L,f(.045)),M,(n,n)); sea*=(1-.42*cs*(1-land))[...,None]
lc=np.zeros_like(sea)
for i,nm in enumerate(w.ID):
    m=I==i+1
    if m.any(): ys,xs=np.where(m.any(1))[0],np.where(m.any(0))[0]; s=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; lc[s]=np.where(m[s][...,None],ramp(hz[s],COL[nm]),lc[s])
k=np.clip(1+sh*np.where(I==w.ID.index('sub')+1,.72,1.2).astype(np.float32),.36,1.24)[...,None]  # softer light on the lime country
# shadows go cool-green on lime, brighter lit slopes
lc=lc*k+np.clip(k-1.08,0,1)*np.array([12,40,34],np.float32)
o=sea*(1-land[...,None])+lc*land[...,None]
r=np.random.default_rng(1); o+=(G(r.standard_normal((n,n)).astype(np.float32),.8)*2.6)[...,None]
o=np.clip(o,0,255).astype(np.uint8); cv2.imwrite(f'data/{which}.png',o,[cv2.IMWRITE_PNG_COMPRESSION,1]); np.save(f'data/{which}_id.npy',np.where(H>0,I,0).astype(np.uint8))
cv2.imwrite(f'z/{which}.jpg',cv2.resize(o,(1500,1500),interpolation=cv2.INTER_AREA))
