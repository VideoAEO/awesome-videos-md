# Engraved hill plate: contour lines and hachures drawn from a made-up height field. python3 plate.py <outdir>
import numpy as np, cv2, sys, json
from scipy.ndimage import gaussian_filter as G, map_coordinates as M
from skimage import measure
o=sys.argv[1]; r=np.random.default_rng(23); h,w=540,860; S=4
y,x=np.mgrid[0:h,0:w].astype(float)
g=lambda cx,cy,sx,sy,a,t=0:(lambda u,v:a*np.exp(-(u*u/sx**2+v*v/sy**2)/2))((x-cx)*np.cos(t)+(y-cy)*np.sin(t),-(x-cx)*np.sin(t)+(y-cy)*np.cos(t))
n=lambda s:(lambda a:a/a.std())(G(r.standard_normal((h,w)),s,mode='reflect'))
Z=g(560,190,88,70,1.55,.4)+g(300,330,120,60,.62,-.5)+g(150,150,90,60,.5,.6)+g(740,400,90,70,.55,.2)+g(420,470,120,40,.3)+.16*n(46)+.05*n(18)
Z=G(Z,2.2)
im=np.full((h*S,w*S),255,np.uint8)
wob=[G(r.standard_normal((h,w)),5)*9 for _ in '12']
def jit(p): 
    q=p.copy(); q[:,0]+=.35*M(wob[0],p.T[::-1] if 0 else [p[:,1],p[:,0]],order=1,mode='nearest'); q[:,1]+=.35*M(wob[1],[p[:,1],p[:,0]],order=1,mode='nearest'); return q
lv=np.arange(Z.min()+.02,Z.max(),.031)
for k,l in enumerate(lv):
    for c in measure.find_contours(Z,l):
        if len(c)<26: continue
        p=jit(c[:,::-1]); 
        # break the line now and then, like a worn plate
        cut=0; i=0
        while i<len(p)-2:
            L=int(r.integers(60,340)); seg=p[i:i+L]
            th=4 if k%5==0 else 2
            cv2.polylines(im,[np.round(seg*S*16).astype(np.int32)],False,20,th+int(r.random()<.25),cv2.LINE_AA,4); i+=L+int(r.integers(0,3))
gy,gx=np.gradient(Z); s=np.hypot(gx,gy); 
for _ in range(26000):
    a,b=r.uniform(0,w-1),r.uniform(0,h-1); v=s[int(b),int(a)]
    lit=(gx[int(b),int(a)]*.7+gy[int(b),int(a)]*.7)/(v+1e-6)   # shade the side away from the light
    if r.random()>np.clip((v-.0045)*150*(lit<.25),0,1): continue
    p=[(a,b)]
    for _ in range(int(r.integers(5,11))):
        i,j=int(np.clip(p[-1][1],0,h-1)),int(np.clip(p[-1][0],0,w-1)); m=s[i,j]+1e-6; p.append((p[-1][0]-gx[i,j]/m*.9,p[-1][1]-gy[i,j]/m*.9))
    cv2.polylines(im,[np.round(np.array(p)*S*16).astype(np.int32)],False,30,2,cv2.LINE_AA,4)
cv2.rectangle(im,(6,6),(w*S-7,h*S-7),10,9); cv2.rectangle(im,(34,34),(w*S-35,h*S-35),30,2)
a=255-im; cv2.imwrite(o+'/plate.png',np.dstack([np.full_like(a,24),np.full_like(a,26),np.full_like(a,29),a]))
# route: least-effort walk from the west gate to the top, then to the east gate
from skimage.graph import route_through_array as R
C=.02+s*2.2+.004*np.abs(n(9)); top=np.unravel_index(Z.argmax(),Z.shape)
W=[(330,2),(395,120),(250,215),(300,330),(372,396),(350,450),tuple(top),(262,628),(330,690),(372,760),(392,w-40)]
seg=[R(C,W[i],W[i+1],fully_connected=True,geometric=True)[0] for i in range(len(W)-1)]
p1=sum(seg[:6],[]); p2=sum(seg[6:],[])
P=np.array(p1+p2[1:],float)[:,::-1]; P=np.stack([G(P[:,0],7,mode='nearest'),G(P[:,1],7,mode='nearest')],1)[::3]
json.dump(dict(w=w,h=h,top=len(p1)//3,p=[[round(a,1),round(b,1)] for a,b in P]),open(o+'/route.json','w')); print(len(P),len(p1)//3,top)
