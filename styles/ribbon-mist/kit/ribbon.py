"""Dust that gathers into ribbons of light flowing over the car. python ribbon.py <outdir> <width> <a:b:step>   (24 fps, 6.4 s)"""
import numpy as np, sys, os, cv2, math; sys.path.insert(0,os.path.dirname(__file__))
import numba as nb; from shape import tub,front,rear,sill,smin,blade; from post import finish
FPS,DUR=24,6.4; cl=lambda x:np.clip(x,0,1); ss=lambda k:cl(k)**2*(3-2*cl(k)); q5=lambda k:cl(k)**3*(cl(k)*(6*cl(k)-15)+10)
NX,NT=520,900; X0,X1=-3.0,2.55
def hull():
    """cross-section outlines along the car, resampled by arc length: s=0 right sill, .5 roof, 1 left sill"""
    p='out/hull2.npy'
    if os.path.exists(p): return np.load(p)
    from skimage.measure import find_contours; g=lambda x,y,z:smin(smin(smin(tub(x,y,z),front(x,y,z),.20),rear(x,y,z),.24),sill(x,y,z),.05); f=lambda x,y,z:np.minimum(g(x,y,z),blade(x,y,z)); y=np.arange(-1.15,1.15,.008); z=np.arange(.02,1.2,.008); Yg,Zg=np.meshgrid(y,z,indexing='ij'); O=np.zeros((NX,NT,2),np.float32); st=np.linspace(0,1,NT); ok=np.zeros(NX,bool)
    for i,x in enumerate(np.linspace(X0,X1,NX)):
        C=[c for c in find_contours(np.maximum(f(x,np.abs(Yg),Zg),.17-Zg),0) if len(c)>30]
        if not C: continue
        c=max(C,key=len); q=np.c_[y[0]+c[:,0]*.008,z[0]+c[:,1]*.008]; q=q[q[:,1]>.18]; 
        if len(q)<20: continue
        j=np.argmax(np.hypot(*np.diff(np.r_[q,q[:1]],axis=0).T)); q=np.roll(q,-(j+1),0); q=q if q[0,0]<q[-1,0] else q[::-1]; q=q if q[len(q)//2,1]>.2 else q; l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; O[i]=np.c_[np.interp(st,l/l[-1],q[:,0]),np.interp(st,l/l[-1],q[:,1])]; ok[i]=1
    k=np.where(ok)[0]; O[:k[0]]=O[k[0]]; O[k[-1]:]=O[k[-1]]; O[...,0]=(O[...,0]-O[:,::-1,0])/2; O[...,1]=(O[...,1]+O[:,::-1,1])/2; O=np.stack([cv2.GaussianBlur(O[...,c],(0,0),sigmaX=3,sigmaY=4) for c in(0,1)],-1); np.save(p,O); return O
HU=hull()
rg=np.random.default_rng(5); N=900000; LN=34
TH=np.linspace(.015,.985,LN)+rg.normal(0,.006,LN); lb=rg.uniform(.30,1.,LN)
li=rg.integers(0,LN,N); dust=rg.random(N)<.34; w=np.abs(rg.normal(0,.0026,N))*np.sign(rg.random(N)-.5)*(1+5*(rg.random(N)<.18)); th0=np.where(dust,rg.random(N),TH[li]+w); u0=rg.random(N); sp=rg.uniform(.9,1.1,N)*.16; off=np.where(dust,np.abs(rg.normal(0,.05,N)),np.abs(rg.normal(0,.008,N))); bri=np.where(dust,.20,lb[li])*rg.uniform(.4,1.6,N); dl=rg.random(N); ring=(rg.random(N)<.05); ra=rg.uniform(0,2*np.pi,N); rs=np.where(rg.random(N)<.5,1,-1); rr=np.where(rg.random(N)<.6,.235,.330)+rg.normal(0,.0025,N); dust&=~ring; rnd=rg.normal(0,1,(N,3)).astype(np.float32); big=rg.random(N)<.004; bri*=np.where(big,1,1.)
out0=lambda a:np.where(a>1,a-1,0)+np.where(a<0,-a,0)
samp2_=lambda M,a,b:np.concatenate([samp2(M,a[i:i+30000],b[i:i+30000]) for i in range(0,N,30000)])
samp2=lambda M,a,b:cv2.remap(M.astype(np.float32),(b*(NT-1)).astype(np.float32).reshape(-1,1),(a*(NX-1)).astype(np.float32).reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0]
def world(t):
    # particles run along the body from nose to tail, and start before / end after it as free air
    u=(u0+sp*t*1.15)%1.; x=3.5-u*7.6; a=(x-X0)/(X1-X0); inside=cl(a); wv=.018*np.sin(x*2.1+li*1.7+t*1.3)*(1+2.*(1-cl((a+.05)*8))); T=th0+wv*(.35+.65*dust); ca=np.clip(a,.004,.968); y=samp2_(HU[...,0],ca,cl(T)); z=samp2_(HU[...,1],ca,cl(T)); sc=1-.35*cl(out0(a)*2); y=y*sc; n=np.hypot(y,z-.3)+1e-6; ny,nz=y/n,(z-.3)/n; y=y+ny*off; z=z+nz*off
    nf=cl(1-np.where(a>.925,np.maximum(a-.925,0)*16,0))*cl(1-np.where(a<0,-a*5,0)); P=np.stack([x,y,z],1); nrm=np.stack([0*x,ny,nz],1)
    W_=ra+t*2.2; RP=np.stack([1.46+rr*np.cos(W_),rs*.93,.335+rr*np.sin(W_)],1); P=np.where(ring[:,None],RP,P); nrm=np.where(ring[:,None],np.stack([0*x,rs*1.,0*x],1),nrm); nf=np.where(ring,1.,nf)
    # the loose state: slow dunes of dust
    k=1-q5((t-.15-1.0*dl-.95*cl((3.2-x)/6.6))/2.0); q=x*.55; h=.55*np.sin(q*1.1+y*.8+t*.5)+.32*np.sin(q*2.3-y*1.7+t*.8+1.)+.16*np.sin(q*4.7+y*3.1-t); yy=np.where(dust,y*2.7+rnd[:,1]*.55,(TH[li]-.5)*5+rnd[:,1]*.03)+.35*np.sin(q*2+t*.6); Q=np.stack([x*1.18+rnd[:,0]*.35,yy,.45+h*.75+rnd[:,2]*np.where(dust,.40,.012)],1); return P*(1-k[:,None])+Q*k[:,None],nrm,nf,k
@nb.njit(fastmath=True)
def splat(im,x,y,v):
    H,W=im.shape
    for i in range(len(x)):
        a=x[i]-.5; b=y[i]-.5; ix=int(math.floor(a)); iy=int(math.floor(b))
        if ix<0 or iy<0 or ix>=W-1 or iy>=H-1: continue
        fx=a-ix; fy=b-iy; k=v[i]; im[iy,ix]+=k*(1-fx)*(1-fy); im[iy,ix+1]+=k*fx*(1-fy); im[iy+1,ix]+=k*(1-fx)*fy; im[iy+1,ix+1]+=k*fx*fy
def cam(t):
    k=q5((t-.0)/4.9); d=cl(t/DUR); mix=lambda a,b:np.array(a)*(1-k)+np.array(b)*k
    A=math.radians(-14*(1-k)-34*k-5*d); r=4.0*(1-k)+7.5*k-.35*d; return np.array([r*math.cos(A)+.0,r*math.sin(A),.62*(1-k)+1.25*k]),mix((.6,-.2,.62),(.05,0,.52)),46,mix((1.4,-.6,.6),(0,-.6,.5))
def frame(t,W):
    H=W*9//16; c,a,l,fo=cam(t); f=l/36*W; z=(a-c)/np.linalg.norm(a-c); rt=np.cross(z,[0,0,1]); rt/=np.linalg.norm(rt); up=np.cross(rt,z); L=[np.zeros((H>>i,W>>i),np.float32) for i in(0,1,2,3)]; fd=(fo-c)@z; g=W/1280
    for j in range(3):
        P,nr,nf,k=world(t+(j-1)*.011); d=P-c; zz=d@z; ok=zz>.25; zz=np.maximum(zz,.25); x=W/2+f*(d@rt)/zz; y=H/2-f*(d@up)/zz; face=-(nr*d).sum(1)/np.linalg.norm(d,axis=1); vis=.13+.87*ss((face+.12)/.35); vis=vis*(1-k)+k*.8
        coc=np.abs(1/zz-1/fd)*fd*f*.0065*(.25+.75*k+.12); pulse=1+2.4*np.exp(-((P[:,0]-(-3.6+7.6*(t-4.55)/1.0))/.42)**2)*(1-k)
        v=(bri*vis*(nf*(1-k)+k*.55)*pulse*ok*(1+22*big*(.25+.75*k)*(.6+.4*np.sin(rnd[:,0]*40+t*9)))*np.clip((5.2/zz)**1.1,.2,3)*(1+.5*k)).astype(np.float32); lv=np.clip(np.floor(np.log2(np.maximum(coc,1e-3))),-1,2).astype(int)+1
        for i in range(4):
            m=lv==i; splat(L[i],(x[m]/2**i).astype(np.float32),(y[m]/2**i).astype(np.float32),v[m])
    s=sum(cv2.resize(cv2.GaussianBlur(b,(0,0),(.55,1.0,1.1,1.2)[i]),(W,H),interpolation=cv2.INTER_CUBIC)/4**i for i,b in enumerate(L)); s=np.maximum(s,0)*(.095*g**2)
    fade=ss(t/.5)*(1-ss((t-5.85)/.5)); s=s*fade; s=1.25*(1-np.exp(-s**1.18*.9)); h=cv2.GaussianBlur(cv2.resize(s,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9*g); h=cv2.resize(h,(W,H),interpolation=cv2.INTER_CUBIC)
    col=np.stack([s*.10+s**2.6*.75,s*.60+s**2*.42,s*.66+s**2*.42],-1); col+=h[...,None]*np.array([.015,.16,.20]); return col.astype(np.float32)
if __name__=='__main__':
    o,W=sys.argv[1],int(sys.argv[2]); os.makedirs(o,exist_ok=True); a,b,st=(int(v) if v else d for v,d in zip(sys.argv[3].split(':'),(0,round(DUR*FPS),1)))
    for n in range(a,b,st):
        p=f'{o}/ribbon{n:04d}.png'
        if not os.path.exists(p): cv2.imwrite(p,finish(frame(n/FPS,W),n,.9)[...,::-1])
