"""Four chip dies drawn from nothing: colour + height maps, engraved with a fake light. python die.py -> tex/die.png (2x2), die_flat.png, die_h.png"""
import numpy as np,cv2
rng=np.random.default_rng(11); S=1200
hx=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
TEAL,CYAN,BLUE,INDI,VIO,AMB,LIME,MINT=map(hx,('0F7C86','1BA6B4','1F6FC4','2B3FA0','6A3FB0','B8963A','7FB42E','4FC7A0'))
def new(): return np.zeros((S,S,3),np.float32)+hx('0B1A2C'), np.zeros((S,S),np.float32)
def rect(c,h,x,y,w,d,col,z=1,j=.12):
    x,y,w,d=map(int,(x,y,w,d)); x2,y2=min(x+w,S),min(y+d,S)
    if x2<=x or y2<=y: return
    c[y:y2,x:x2]=col*(1+rng.uniform(-j,j)); h[y:y2,x:x2]=z
def cell(c,h,x,y,w,d,col,kind):
    """one little circuit block with its own engraved pattern"""
    rect(c,h,x,y,w,d,col*.62,.55); g=max(3,int(min(w,d)*.07)); hi=col*1.25; x,y,w,d=map(int,(x+g,y+g,w-2*g,d-2*g))
    if w<6 or d<6: return
    if kind=='rows':
        for k in range(y,y+d-3,9):
            a=x
            while a<x+w-4: n=int(rng.integers(8,46)); rect(c,h,a,k,min(n,x+w-a),5,hi,1); a+=n+5
    elif kind=='cols':
        for k in range(x,x+w-3,9):
            a=y
            while a<y+d-4: n=int(rng.integers(8,46)); rect(c,h,k,a,5,min(n,y+d-a),hi,1); a+=n+5
    elif kind=='nest':
        q=0
        while min(w,d)-2*q>8: cv2.rectangle(c,(x+q,y+q),(x+w-q,y+d-q),hi.tolist(),4); cv2.rectangle(h,(x+q,y+q),(x+w-q,y+d-q),1,4); q+=10
        e=int(rng.integers(0,4)); mx,my=x+w//2,y+d//2; a,b=[(x,my-4,w//2,8),(mx,my-4,w//2,8),(mx-4,y,8,d//2),(mx-4,my,8,d//2)][e][:2],[(w//2,8),(w//2,8),(8,d//2),(8,d//2)][e]; rect(c,h,*a,*b,col*.45,.4)
    elif kind=='pads':
        for a in range(x,x+w-9,16):
            for b in range(y,y+d-9,16): rect(c,h,a,b,10,10,hi,1)
    elif kind=='bar':
        rect(c,h,x,y,w,d,col*1.02,.8,.05)
        for b in range(y+8,y+d-10,26): rect(c,h,x+6,b,w-12,14,hi,1); rect(c,h,x+6+(b%3)*6,b+4,w*.4,5,col*.5,.5)
        for a in range(x+6,x+w-6,14): rect(c,h,a,y+d*.3,7,d*.4,col*.5,.5)
K=['rows','cols','nest','pads']
def split(c,h,x,y,w,d,cols,lo):
    if (w<lo and d<lo) or (max(w,d)<lo*1.9 and rng.random()<.35): cell(c,h,x,y,w-4,d-4,cols[int(rng.integers(len(cols)))],K[int(rng.integers(4))]); return
    f=rng.uniform(.34,.66)
    if w>d: split(c,h,x,y,w*f,d,cols,lo); split(c,h,x+w*f,y,w*(1-f),d,cols,lo)
    else: split(c,h,x,y,w,d*f,cols,lo); split(c,h,x,y+d*f,w,d*(1-f),cols,lo)
def A():   # voices: a ladder of long bars turned on end
    c,h=new(); n=10; W=(S-260)/n
    for i in range(n):
        for k in range(5): cell(c,h,20+i*W,20+k*184,W-8,176,(AMB if i%2 else TEAL),'bar' if i%2 else 'cols')
    for k in range(9): cell(c,h,20+k*129,945,123,110,INDI if k%3 else VIO,'nest')
    for k in range(18): cell(c,h,20+k*64.6,1062,60,116,BLUE,'rows')
    split(c,h,960,20,220,910,[LIME,MINT],120); return c,h
def B():   # tape engine: squares inside squares
    c,h=new(); q=20
    for r,(col,t) in enumerate([(BLUE,96),(CYAN,84),(VIO,60),(TEAL,96)]):
        L=S-2*q; n=max(3,int(L/(t*1.5))); s=L/n
        for i in range(n):
            for (x,y) in [(q+i*s,q),(q+i*s,S-q-t)]: cell(c,h,x,y,s-6,t-6,col,K[r%4])
        n=max(2,int((L-2*t)/(t*1.5))); s=(L-2*t)/n
        for i in range(n):
            for (x,y) in [(q,q+t+i*s),(S-q-t,q+t+i*s)]: cell(c,h,x,y,t-6,s-6,col,K[(r+1)%4])
        q+=t+4
    split(c,h,q,q,S-2*q,S-2*q,[AMB,LIME],130); return c,h
def C():   # memory: even banks
    c,h=new()
    for i in range(6):
        for k in range(4):
            x,y=20+i*195,20+k*292; col=CYAN if (i+k)%2 else BLUE
            cell(c,h,x,y,185,196,col,'pads'); cell(c,h,x,y+202,185,38,MINT,'bar'); cell(c,h,x,y+244,185,36,INDI,'rows')
    return c,h
def D():   # control: a patchwork
    c,h=new(); split(c,h,20,20,S-240,S-40,[TEAL,CYAN,BLUE,MINT,LIME],170); split(c,h,S-215,20,195,S-40,[VIO,INDI],100); return c,h
c=np.zeros((2*S,2*S,3),np.float32); h=np.zeros((2*S,2*S),np.float32)
for f,(x,y) in ((A,(0,0)),(B,(S,0)),(C,(0,S)),(D,(S,S))): a,b=f(); c[y:y+S,x:x+S]=a; h[y:y+S,x:x+S]=b
h=cv2.GaussianBlur(h,(0,0),1.1); gx=cv2.Sobel(h,cv2.CV_32F,1,0); gy=cv2.Sobel(h,cv2.CV_32F,0,1)
Y,X=np.mgrid[0:2*S,0:2*S]/(2*S); sh=np.clip(.62+.42*h-(0.16*gx+.26*gy),.12,2.2); sweep=1.12-.35*Y+.12*np.sin(X*7+Y*3)
lit=np.clip(c*sh[...,None]*sweep[...,None]+np.clip(-gy-.5*gx,0,4)[...,None]*16,0,255)
cv2.imwrite('tex/die.png',lit[...,::-1]); cv2.imwrite('tex/die_flat.png',np.clip(c*(.35+.8*h[...,None]),0,255)[...,::-1]); cv2.imwrite('tex/die_h.png',h*255)
cv2.imwrite('/tmp/d.jpg',cv2.resize(lit,(1100,1100),interpolation=cv2.INTER_AREA)[...,::-1])
# moulded tray relief for the clear sampler: ribs, runs of parallel lines with 45 degree bends, pockets
T=np.zeros((1300,2048),np.float32); 
for _ in range(46):
    x,y=rng.integers(40,2000),rng.integers(40,1260); n=int(rng.integers(3,8)); L1,L2,L3=rng.integers(60,340),rng.integers(20,120),rng.integers(60,300); sx,sy=rng.choice([-1,1],2)
    for k in range(n): o=k*13; P=np.array([(x,y+o),(x+sx*L1+(-o*.4*sx*sy),y+o),(x+sx*(L1+L2)-o*.4*sx*sy,y+o+sy*L2),(x+sx*(L1+L2+L3),y+o+sy*L2)],np.int32); cv2.polylines(T,[P],False,.7,5,cv2.LINE_AA)
for _ in range(34):
    x,y,w,d=rng.integers(20,1900),rng.integers(20,1200),rng.integers(50,240),rng.integers(40,170); cv2.rectangle(T,(x,y),(x+w,y+d),float(rng.uniform(.3,1)),-1); cv2.rectangle(T,(x,y),(x+w,y+d),1,6)
for _ in range(60): cv2.circle(T,(int(rng.integers(20,2020)),int(rng.integers(20,1280))),int(rng.integers(6,18)),1,4,cv2.LINE_AA)
cv2.imwrite('tex/tray_h.png',(cv2.GaussianBlur(T,(0,0),1.5)*255).astype(np.uint8))
