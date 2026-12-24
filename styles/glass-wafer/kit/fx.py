"""Light, words and stage for the Glass Wafer shots. Works on 1280x720 float RGB 0..1"""
import numpy as np,cv2,json,glob,functools
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720; Y,X=np.mgrid[0:H,0:W].astype(np.float32); CREAM=np.array([1,.93,.82],np.float32); GOLD=np.array([1,.74,.38],np.float32); WHITE=np.ones(3,np.float32)
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(cl((t-a)/(b-a))); out=lambda a,b,t,p=3:1-(1-cl((t-a)/(b-a)))**p
def io(a,b,t,p=3): x=cl((t-a)/(b-a)); return x**p/(x**p+(1-x)**p)
win=lambda a,b,c,d,t:ss(a,b,t)*(1-ss(c,d,t))
rd=lambda p:cv2.imread(p,-1)[...,[2,1,0]+([3] if cv2.imread(p,-1).shape[2]==4 else [])].astype(np.float32)/255
@functools.lru_cache(None)
def _sky(n): return cv2.resize(rd(f'tex/{n}.png'),(1500,844),interpolation=cv2.INTER_CUBIC)
def sky(t,n='sky'): return cv2.warpAffine(_sky(n),np.float32([[1,0,-110-60*np.sin(t*.16)],[0,1,-62-30*np.cos(t*.2)]]),(W,H))
def screen(a,l): return 1-(1-np.clip(a,0,1))*(1-np.clip(l,0,1))
def blur(a,s):
    k=max(1,int(s/3)); 
    if k>1: b=cv2.resize(a,(a.shape[1]//k,a.shape[0]//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(b,(0,0),s/k),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(a,(0,0),s)
def light(img,m,core=WHITE,halo=GOLD,k=1.0,s1=5,s2=26,a1=.7,a2=.75):
    """m: mask 0..1 of the hot core. White core, tinted halo, laid on like light"""
    g=(blur(m,s2)*a2*k)[...,None]; q=np.clip(g*.85,0,.8); img=screen(img,g*.45*halo); img=img*(1-q)+(halo*.72+.28)*q           # a pale stage can't get brighter, so the glow also tints it
    img=screen(img,(blur(m,s1)*a1*k)[...,None]*(halo*.4+core*.6)); return screen(img,(np.clip(m*k,0,1))[...,None]*core)
@functools.lru_cache(None)
def F(s,w): return ImageFont.truetype(f'fonts/Barlow-{w}.ttf',s)
@functools.lru_cache(None)
def layer(items):
    im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im)
    for x,y,s,sz,w,an in items: d.text((x*2,y*2),s,font=F(sz*2,w),fill=255,anchor=an)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
def words(img,items,a,col=(.03,.045,.08)):
    if a<=0: return img
    m=(layer(tuple(items))*a)[...,None]; return img*(1-m)+np.array(col,np.float32)*m
def over(bg,rgba,a=1): m=rgba[...,3:]*a; return bg*(1-m)+rgba[...,:3]*m
_r=np.random.default_rng(8)
def noise(gx,gy,seed=0,oct=4):
    """smooth noise, gx x gy cells over the frame"""
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=.5
    for k in range(oct): o+=a*(cv2.resize(r.random((max(2,int(gy*2**k))+2,max(2,int(gx*2**k))+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)-.5)*2; a*=.55
    return o
def proj(P,p): p=np.asarray(p,float); q=np.c_[p,np.ones(len(p))]@np.asarray(P).T; return np.c_[(q[:,0]/q[:,3]*.5+.5)*W,(.5-q[:,1]/q[:,3]*.5)*H]
def cams(d):
    J={}
    for f in glob.glob(f'{d}/cam-*.json'): J.update({int(k):v for k,v in json.load(open(f)).items()})
    return J
def trails(P,paths,bright,thick=2.0):
    """paths: list of (N,3) points on the board; bright(i,s)->0..1 for each step s in 0..1"""
    m=np.zeros((H,W),np.uint8)
    for i,p in enumerate(paths):
        q=proj(P,p); b=bright(i,np.linspace(0,1,len(p)-1))
        for a,c,v in zip(q[:-1],q[1:],b):
            if v>.02 and abs(a).max()<9000 and abs(c).max()<9000: cv2.line(m,tuple(int(x*16) for x in a),tuple(int(x*16) for x in c),int(255*cl(v)),max(1,int(round(thick))),cv2.LINE_AA,4)
    return m.astype(np.float32)/255
def fine(pts,n=70):
    pts=np.array(pts,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; s=np.linspace(0,d[-1],n); return np.c_[[np.interp(s,d,pts[:,k]) for k in range(3)]].T
def save(img,p): cv2.imwrite(p,(np.clip(img,0,1)[...,::-1]*255+np.random.default_rng(1).random((H,W,1))).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
def dots(m,xy,r,v):
    for (x,y),q in zip(xy,v):
        if q>.02 and -50<x<W+50 and -50<y<H+50: cv2.circle(m,(int(x*16),int(y*16)),int(r*16),float(q),-1,cv2.LINE_AA,4)
def flatten(T,h=.25,n=400):
    """trim islands that would arrive later than all the ground round them, so the growing edge leaves no dots behind"""
    m=T-h; k=np.ones((3,3),np.uint8)
    for _ in range(n):
        q=np.minimum(cv2.dilate(m,k),T)
        if np.abs(q-m).max()<1e-4: break
        m=q
    return m+(T-m)*.35
