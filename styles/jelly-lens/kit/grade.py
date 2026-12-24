"""Finish the Blender frames for the lenses: colour, sun rays under water, falling snow. python grade.py <renders> <pics> [fill]"""
import cv2, numpy as np, sys, os, glob
SRC,DST=sys.argv[1:3]; FILL=len(sys.argv)>3; W,H=1280,720
SAT=dict(lake=1.32,winter=1.22,reef=1.22,wool=1.12,candy=1.08,china=1.12,light=1.3,shroom=1.15); GAIN=dict(lake=1.10,winter=1.18,reef=1.10,wool=1.04,shroom=1.25,light=1.2,boat=.84,cactus=.95); N=dict(lake=84,winter=84,reef=120,wool=42,candy=42,china=50)
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); rs=np.random.default_rng(3); SN=rs.random((420,4)).astype(np.float32)
yy2=np.mgrid[0:H,0:W][0].astype(np.float32)
def rays(i):
    t=i/30; a=np.arctan2(xx-250-30*np.sin(t*.3),yy+190); r=np.zeros_like(xx)
    for k,(f,s,p) in enumerate(((17,.5,0),(31,-.7,2),(53,.9,4))): r+=np.clip(np.sin(a*f+s*t+p),0,1)**2*(.5/(k+1))
    r*=np.clip(1-yy/(H/2)*1.05,0,1)**1.3; return cv2.resize(cv2.GaussianBlur(r,(0,0),2),(W,H))[...,None]
def snow(im,i):
    t=i/30; L=np.zeros((H,W),np.float32)
    for x,y,z,p in SN:
        d=.35+z*z*1.6; X=((x*W+t*26*d+12*np.sin(t*1.5+p*6))%(W+40))-20; Y=((y*H+t*105*d)%(H+40))-20; cv2.circle(L,(int(X*16),int(Y*16)),int(16*(.8+1.9*z*z)),float(.35+.5*(1-z)),-1,cv2.LINE_AA,4)
    L=cv2.GaussianBlur(L,(0,0),.9)[...,None]; return im*(1-L*.85)+np.array([1,.97,.93],np.float32)*L*.85
def do(s,i,src):
    im=cv2.imread(src).astype(np.float32)/255; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); im=im+(im-cv2.GaussianBlur(im,(0,0),1.3))*.55
    g=im.mean(2,keepdims=True); im=g+(im-g)*SAT.get(s,1.08); im*=GAIN.get(s,1); 
    if s=='lake': im*=np.array([.95,1.0,1.06],np.float32)
    if s=='reef': im=im+rays(i)*np.array([.62,.60,.36],np.float32)*.62
    im=np.clip(im,0,1); im=im+.10*(im-.5)*(1-np.abs(2*im-1)) ; glow=cv2.GaussianBlur(cv2.resize(np.clip(im-.78,0,1),(W//4,H//4)),(0,0),7); im=im+cv2.resize(glow,(W,H))*.5
    if s=='winter':   # open water between the ice sheets: dark blue, not black
        m=np.clip(np.minimum((yy2-365)/20,(465-yy2)/20),0,1); im=np.maximum(im,m[...,None]*np.array([.30,.16,.075],np.float32)); im=snow(im,i)
    os.makedirs(f'{DST}/{s}',exist_ok=True); cv2.imwrite(f'{DST}/{s}/{i:04d}.jpg',(np.clip(im,0,1)*255+.5).astype(np.uint8),[1,95])
from concurrent.futures import ThreadPoolExecutor
J=[]
for s in sorted(os.listdir(SRC)):
    have=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'{SRC}/{s}/*.png'))
    for i in range(N.get(s,1)) if FILL else have:
        if have: J.append((s,i,f'{SRC}/{s}/{min(have,key=lambda h:abs(h-i)):04d}.png'))
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda a:do(*a),J))
for a,b,k in (('reefstill','reef',96),('snowstill','winter',50)):
    if os.path.exists(f'{DST}/{b}/{k:04d}.jpg'): os.makedirs(f'{DST}/{a}',exist_ok=True); im=cv2.imread(f'{DST}/{b}/{k:04d}.jpg'); cv2.imwrite(f'{DST}/{a}/0000.jpg',im[40:330,820:1280] if a=='snowstill' else im[60:360,700:1240])
