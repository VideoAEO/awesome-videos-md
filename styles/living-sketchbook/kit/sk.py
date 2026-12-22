"""Living Sketchbook drawing kit: ink, paint and paper, all drawn in code.
Shapes are described once; the same shapes become a hatched ink drawing and a brush-stroke painting."""
import numpy as np, cv2, cairo, math
from numba import njit
W,H=1920,1080          # world size of one page; frames are cropped to 1280x720
CREAM=(243,238,222); GRAPH=(228,234,236)

# ---------- geometry ----------
def curve(p,n=14,closed=False):
    p=np.array(p,float); m=len(p); out=[]
    rng=range(m if closed else m-1)
    for i in rng:
        a,b,c,d=(p[(i-1)%m],p[i],p[(i+1)%m],p[(i+2)%m]) if closed else (p[max(i-1,0)],p[i],p[i+1],p[min(i+2,m-1)])
        t=np.linspace(0,1,n,endpoint=False)[:,None]
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: out.append(p[-1:])
    return np.vstack(out)
def tube(path,w0,w1=None):
    p=np.array(path,float); w1=w0 if w1 is None else w1
    d=np.gradient(p,axis=0); L=np.hypot(*d.T)[:,None]+1e-6; n=np.c_[-d[:,1],d[:,0]]/L
    w=np.linspace(w0,w1,len(p))[:,None]/2
    return np.vstack([p+n*w,(p-n*w)[::-1]])
def ell(cx,cy,rx,ry,n=48,rot=0):
    a=np.linspace(0,2*np.pi,n,endpoint=False); x,y=rx*np.cos(a),ry*np.sin(a)
    return np.c_[cx+x*math.cos(rot)-y*math.sin(rot),cy+x*math.sin(rot)+y*math.cos(rot)]
def rect(x0,y0,x1,y1): return np.array([[x0,y0],[x1,y0],[x1,y1],[x0,y1]],float)
def fbm(h,w,cell,seed,oct=4):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;s=0
    for i in range(oct):
        c=max(2,cell/2**i); g=r.random((int(h/c)+3,int(w/c)+3)).astype(np.float32)
        o+=a*cv2.resize(g,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC)[:h,:w]; s+=a; a*=.5
    return np.clip(o/s,0,1)

# ---------- scene ----------
class Scene:
    def __init__(s,src=None,dst=None):
        s.shapes=[]; s.M=None
        if src is not None: s.M=cv2.getPerspectiveTransform(np.float32(src),np.float32(dst))
    def w(s,p):
        p=np.array(p,float)
        if s.M is None: return p
        q=np.c_[p,np.ones(len(p))]@s.M.T; return q[:,:2]/q[:,2:]
    def _g(s,g): return None if g is None else tuple(s.w([g[:2],g[2:]]).ravel())
    def _a(s,p,a):
        if s.M is None: return a
        c=np.array(p,float).mean(0); q=s.w([c,c+10*np.array([math.cos(a),math.sin(a)])]); d=q[1]-q[0]; return math.atan2(d[1],d[0])
    def sh(s,layer,pts,c,c2=None,g=None,ang=0,tone=.3,tone2=None,ink=(30,32,48),hatch=.8,lw=2.2,t=0.,out=True,detail=1,inkon=True,open_edge=False):
        ang,hatch=s._a(pts,ang),s._a(pts,hatch); s.shapes.append(dict(layer=layer,pts=s.w(pts),c=c,c2=c2,g=s._g(g),ang=ang,tone=tone,tone2=tone2,ink=ink,hatch=hatch,lw=lw,t=t,out=out,detail=detail,inkon=inkon))
    def ln(s,layer,pts,c,w=3,ink=None,lw=1.8,t=0.):      # a thin painted line that is also one ink line
        s.shapes.append(dict(layer=layer,line=True,pts=s.w(pts),c=c,w=w,ink=ink or (30,32,48),lw=lw,t=t))
def _surf(): 
    a=np.zeros((H,W,4),np.uint8); return a,cairo.Context(cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,W,H))
def _path(x,p,close=True):
    x.move_to(*p[0]); [x.line_to(*q) for q in p[1:]]; close and x.close_path()
def _fill(x,s,cols,g):
    if cols[1] is not None and g:
        G=cairo.LinearGradient(*g); G.add_color_stop_rgba(0,*cols[0]);G.add_color_stop_rgba(1,*cols[1]); x.set_source(G)
    else: x.set_source_rgba(*cols[0])
    x.fill()
def ref(scene,layer,rough=0):
    """flat colour reference + stroke-direction map for one layer (RGB, alpha, angle)"""
    a,x=_surf(); an=np.zeros((H,W),np.float32)
    f=lambda c:None if c is None else (c[0]/255,c[1]/255,c[2]/255,c[3]/255 if len(c)>3 else 1)
    for s in scene.shapes:
        if s['layer']!=layer: continue
        if s.get('line'):
            _path(x,s['pts'],False); x.set_line_width(s['w']); x.set_line_cap(1); x.set_source_rgba(*f(s['c'])); x.stroke(); 
            continue
        _path(x,s['pts']); _fill(x,s,(f(s['c']),f(s['c2'])),s['g'])
        cv2.fillPoly(an,[np.round(s['pts']).astype(np.int32)],float(s['ang']))
    al=a[...,3:].astype(np.float32); rgb=np.where(al>0,a[...,2::-1]/np.maximum(al,1)*255,0).astype(np.uint8); al8=a[...,3].copy()
    if rough:       # ragged, hand-made edges
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); k=1 if rough>12 else 3
        mx=xx+(fbm(H,W,120/k,11)-.5)*rough*4+(fbm(H,W,16,13,2)-.5)*rough*1.1; my=yy+(fbm(H,W,150/k,12)-.5)*rough*2.4+(fbm(H,W,16,14,2)-.5)*rough*.9
        rgb=cv2.remap(rgb,mx,my,1,borderMode=cv2.BORDER_REPLICATE); al8=cv2.remap(al8,mx,my,1,borderMode=cv2.BORDER_REPLICATE)
    return rgb,al8,an

@njit(cache=True,fastmath=True)
def _strokes(ref,al,an,out,oa,hgt,wd,ln,step,thr,var,seed,free,loose):
    np.random.seed(seed); H,W=al.shape; n=int(H*W/(step*step))
    br=np.zeros(64)
    for k in range(n):
        cx=np.random.random()*W; cy=np.random.random()*H; ix=int(cx);iy=int(cy)
        if al[iy,ix]<128: continue
        th=an[iy,ix]+np.random.normal(0,.22); c,s=np.cos(th),np.sin(th)
        L=ln*(.6+.8*np.random.random()); w=wd*(.7+.6*np.random.random())
        v=np.random.normal(0,var); hu=np.random.normal(0,var*.55)
        r=ref[iy,ix,0]+v+hu; g=ref[iy,ix,1]+v; b=ref[iy,ix,2]+v-hu
        for i in range(64): br[i]=np.random.random()
        R=int(L/2+w)+2; base=np.random.random(); lo=1. if np.random.random()>loose else 3.
        if np.random.random()<.10: r+=var*.9;b+=var*1.6;g-=var*.4   # a stray cool or mauve stroke
        for y in range(max(0,iy-R),min(H,iy+R+1)):
            for x in range(max(0,ix-R),min(W,ix+R+1)):
                dx=x-cx;dy=y-cy; u=dx*c+dy*s; q=-dx*s+dy*c
                if abs(q)>w/2: continue
                bi=br[int((q/w+.5)*22)%64]
                if u>L/2*(.72+.28*bi) or u<-L/2*(.86+.14*bi): continue
                if u>0 and bi<.25*(u/(L/2)): continue         # dry bristles towards the end
                if al[y,x]<100 and not free: continue
                if thr>0:
                    d=abs(ref[y,x,0]-ref[iy,ix,0]*1.)+abs(ref[y,x,1]-ref[iy,ix,1]*1.)+abs(ref[y,x,2]-ref[iy,ix,2]*1.)
                    if d>thr*lo*(.6+.8*bi): continue
                m=(bi-.5)*var*.9
                out[y,x,0]=min(255,max(0,r+m));out[y,x,1]=min(255,max(0,g+m));out[y,x,2]=min(255,max(0,b+m))
                oa[y,x]=255; hgt[y,x]=base*.35+bi*.65
def paint(rgb,al,an,seed=1,scale=1.,var=9,thr=70,impasto=30,loose=.1,sizes=((34,110,15),(17,62,8),(8,34,5))):
    out=rgb.copy(); oa=al.copy(); hg=np.full(al.shape,.5,np.float32)
    for i,(w,l,st) in enumerate(sizes):
        rb=cv2.GaussianBlur(rgb,(0,0),max(.6,w*scale*.05)) if i<0 else rgb
        _strokes(rb,al,an,out,oa,hg,w*scale,l*scale,st*scale,thr*(1.4-.3*i),var,seed*7+i,False,loose)
    h=cv2.GaussianBlur(hg,(0,0),.8); e=(np.roll(h,2,0)-np.roll(h,-2,0))+(np.roll(h,2,1)-np.roll(h,-2,1))
    o=out.astype(np.int16)-(e*impasto).astype(np.int16)[...,None]
    return np.dstack([np.clip(o,0,255).astype(np.uint8),oa])

# ---------- ink ----------
@njit(cache=True,fastmath=True)
def _seg(A,C,T,x0,y0,x1,y1,w,cr,cg,cb,t,op):
    H,W=A.shape; L=max(1e-3,((x1-x0)**2+(y1-y0)**2)**.5); r=w/2+1
    for y in range(max(0,int(min(y0,y1)-r)),min(H,int(max(y0,y1)+r)+2)):
        for x in range(max(0,int(min(x0,x1)-r)),min(W,int(max(x0,x1)+r)+2)):
            u=((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/(L*L); u=min(1.,max(0.,u))
            d=((x-x0-u*(x1-x0))**2+(y-y0-u*(y1-y0))**2)**.5
            a=min(1.,max(0.,w/2+.5-d))*op
            if a<=.02: continue
            p=A[y,x]; n=a+p*(1-a); f=a/n
            C[y,x,0]+=(cr-C[y,x,0])*f;C[y,x,1]+=(cg-C[y,x,1])*f;C[y,x,2]+=(cb-C[y,x,2])*f; A[y,x]=n
            if a>.12 or p<.05: T[y,x]=min(T[y,x],t) if p>.3 else t
@njit(cache=True,fastmath=True)
def _poly(A,C,T,P,w,cr,cg,cb,t0,t1,op,wob,seed):
    np.random.seed(seed); n=len(P); ox=np.random.normal(0,wob);oy=np.random.normal(0,wob)
    for i in range(n-1):
        nx=ox*.86+np.random.normal(0,wob*.5);ny=oy*.86+np.random.normal(0,wob*.5)
        ww=w*(.65+.6*np.random.random())
        _seg(A,C,T,P[i,0]+ox,P[i,1]+oy,P[i+1,0]+nx,P[i+1,1]+ny,ww,cr,cg,cb,t0+(t1-t0)*i/n,op); ox,oy=nx,ny
@njit(cache=True,fastmath=True)
def _hatch(A,C,T,M,tone,th,sp,lim,w,cr,cg,cb,t0,dt,seed,op):
    """parallel pen lines at angle th wherever tone > lim inside mask M"""
    np.random.seed(seed); H,W=A.shape; c,s=np.cos(th),np.sin(th)
    ys,xs=np.nonzero(M>0)
    if len(ys)==0: return
    q0=1e9;q1=-1e9;u0=1e9;u1=-1e9
    for i in range(0,len(ys),7):
        q=-xs[i]*s+ys[i]*c;u=xs[i]*c+ys[i]*s
        q0=min(q0,q);q1=max(q1,q);u0=min(u0,u);u1=max(u1,u)
    q=q0
    while q<q1:
        q+=sp*(.55+.9*np.random.random()); u=u0-np.random.random()*20; sl=np.random.normal(0,.03); t=t0+dt*(q-q0)/(q1-q0+1)
        px=py=0.;on=False; j=0.; left=0.
        while u<u1:
            u+=5; j=j*.8+np.random.normal(0,.35); qq=q+j+sl*(u-u0)*.12
            x=u*c-qq*s;y=u*s+qq*c; ix=int(x);iy=int(y); ok=False
            if 0<=ix<W and 0<=iy<H and M[iy,ix]>0 and tone[iy,ix]>lim*(.8+.4*np.random.random()): ok=True
            left-=5
            if left<0:
                left=30+90*np.random.random()
                if np.random.random()<.12: ok=False
            if ok and on: _seg(A,C,T,px,py,x,y,w*(.7+.5*np.random.random()),cr,cg,cb,t+.02*(u-u0)/(u1-u0+1),op)
            on=ok;px=x;py=y
def ink(scene,seed=1,only=None,dens=1.):
    """returns ink alpha, colour, draw-time map (0..1) and the drawn-area mask"""
    A=np.zeros((H,W),np.float32);C=np.zeros((H,W,3),np.float32);T=np.full((H,W),2.,np.float32);cov=np.zeros((H,W),np.uint8)
    rs=np.random.default_rng(seed)
    for k,s in enumerate(scene.shapes):
        if only and s['layer'] not in only: continue
        if not s.get('inkon',True): continue
        sd=seed*1000+k; I=[float(v) for v in s['ink']]
        P=s['pts']
        if s.get('line'):
            Q=resample(P,9); _poly(A,C,T,Q,s['lw'],*I,s['t'],s['t']+.12,.95,.8,sd); continue
        M=np.zeros((H,W),np.uint8); cv2.fillPoly(M,[np.round(P).astype(np.int32)],255)
        A[M>0]=0;T[M>0]=2;cov|=M
        if s['tone']>0 or s['tone2']:
            tone=np.full((H,W),s['tone'],np.float32)
            if s['tone2'] is not None:
                g=s['g'] or (P[:,0].min(),0,P[:,0].max(),0); dx,dy=g[2]-g[0],g[3]-g[1]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
                u=np.clip(((xx-g[0])*dx+(yy-g[1])*dy)/(dx*dx+dy*dy+1e-6),0,1); tone=s['tone']+(s['tone2']-s['tone'])*u
            K=[(0,.06,8),(.05,.26,6),(1.1,.38,7),(-.75,.52,6),(.5,.66,5),(1.5,.82,4.5)]
            dk=[v*.35 for v in I]
            for i,(da,lim,sp) in enumerate(K):
                col=I if i%2==0 else dk
                _hatch(A,C,T,M,tone.astype(np.float32),s['hatch']+da,sp/dens,lim,1.3+.12*i,*col,s['t']+.1+.04*i,.14,sd+i*77,.8)
        if s['out']:
            Q=resample(np.vstack([P,P[:1]]),9)
            _poly(A,C,T,Q,s['lw'],22.,22.,34.,s['t'],s['t']+.1,.95,.7,sd)
            _poly(A,C,T,Q,s['lw']*.55,22.,22.,34.,s['t']+.03,s['t']+.13,.7,1.9,sd+5)
            _poly(A,C,T,Q,s['lw']*.4,*[v*.7 for v in I],s['t']+.05,s['t']+.15,.55,3.,sd+9)
    return A,C.astype(np.uint8),T,cov
def resample(P,d):
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(L[-1]/d)+1); u=np.linspace(0,L[-1],n)
    return np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])]

# ---------- paper ----------
def paper(kind='ruled',seed=1,tilt=0.,h=H,w=W):
    base=np.array(GRAPH if kind=='graph' else CREAM,np.float32)
    n=fbm(h,w,260,seed)-.5; f=fbm(h,w,5,seed+1,2)-.5; im=base+(n*16+f*9)[...,None]
    d=np.zeros((h,w),np.float32); r=np.zeros((h,w),np.float32); t=math.tan(tilt)
    def L(m,a,b,v): cv2.line(m,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),v,2,cv2.LINE_AA,3)
    if kind=='graph':
        for y in range(-600,h+600,44): L(d,(0,y),(w,y+w*t),.34)
        for x in range(-600,w+600,44): L(d,(x,0),(x-h*t,h),.34)
    else:
        for y in range(-600,h+600,86): L(d,(0,y),(w,y+w*t),.42)
        L(r,(150,0),(150-h*t,h),.5); L(r,(160,0),(160-h*t,h),.35)
    im-=d[...,None]*np.array([74,56,30],np.float32); im-=r[...,None]*np.array([20,90,90],np.float32)
    return np.clip(im,0,255).astype(np.uint8)
def tear_edge(n,amp,seed):
    r=np.random.default_rng(seed); a=np.zeros(n)
    for k,s in ((60,1),(22,.5),(8,.35),(3,.2)): a+=s*np.interp(np.arange(n),np.arange(0,n+k,k),r.normal(0,1,len(np.arange(0,n+k,k))))
    return a*amp

# ---------- compositing ----------
def over(bg,rgb,a):
    """bg uint8, rgb uint8 or colour, a float 0..1 (H,W)"""
    a=a[...,None] if a.ndim==2 else a
    return (bg+(np.asarray(rgb,np.float32)-bg)*a).clip(0,255).astype(np.uint8)
def lay(bg,rgba): return cv2_blend(bg,rgba)
@njit(cache=True,parallel=False)
def cv2_blend(bg,l):
    H,W,_=bg.shape; o=np.empty_like(bg)
    for y in range(H):
        for x in range(W):
            a=int(l[y,x,3])
            for c in range(3): o[y,x,c]=(bg[y,x,c]*(255-a)+l[y,x,c]*a)//255
    return o
@njit(cache=True,fastmath=True)
def inkover(bg,A,C,T,p,soft):
    H,W,_=bg.shape; o=np.empty_like(bg)
    for y in range(H):
        for x in range(W):
            a=A[y,x]
            if a>0: a*=min(1.,max(0.,(p-T[y,x])/soft))
            for c in range(3): o[y,x,c]=np.uint8(bg[y,x,c]*(1-a)+C[y,x,c]*a)
    return o
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def eio(t): t=np.clip(t,0,1); return np.where(t<.5,4*t**3,1-(-2*t+2)**3/2)
def eo(t): t=np.clip(t,0,1); return 1-(1-t)**3
def cam(img,cx,cy,z,rot=0,out=(1280,720),border=cv2.BORDER_REPLICATE,interp=None):
    """camera centred on world (cx,cy); z=1 shows 1920 px across"""
    if img.shape[1]==W and img.shape[0]==H:      # keep the view inside the page
        a,b=abs(math.cos(rot)),abs(math.sin(rot)); hx=(960*a+540*b)/z; hy=(540*a+960*b)/z; cx=min(max(cx,hx),W-hx) if hx<960 else 960; cy=min(max(cy,hy),H-hy) if hy<540 else 540
    s=out[0]/W*z; c,si=math.cos(rot)*s,math.sin(rot)*s
    M=np.array([[c,-si,out[0]/2-c*cx+si*cy],[si,c,out[1]/2-si*cx-c*cy]])
    return cv2.warpAffine(img,M,out,flags=interp or (cv2.INTER_AREA if s<.5 else cv2.INTER_LINEAR),borderMode=border),M
def brush_time(fn,seed=3,wd=60,ln=230,jit=.05):
    """time map for a paint wipe with ragged bristle edges. fn(x,y)->0..1 when that spot is reached"""
    T=np.full((H,W),9.,np.float32); _bt(T,seed,wd,ln,*fn); return T
def wipe_map(field,ang,seed=3,wd=46,ln=190,jit=.03,step=17):
    T=field.astype(np.float32).copy(); _wm(field.astype(np.float32),T,ang,wd,ln,jit,step,seed); return T
@njit(cache=True,fastmath=True)
def _wm(F,T,ang,wd,ln,jit,step,seed):
    np.random.seed(seed);H,W=F.shape; br=np.zeros(40)
    for k in range(int(H*W/step/step)):
        cx=np.random.random()*W;cy=np.random.random()*H; th=ang+np.random.normal(0,.18);c,s=np.cos(th),np.sin(th)
        t=F[int(cy),int(cx)]+np.random.normal(0,jit); L=ln*(.5+np.random.random()); w=wd*(.5+np.random.random())
        for i in range(40): br[i]=np.random.random()
        R=int(L/2+w/2)+1
        for y in range(max(0,int(cy)-R),min(H,int(cy)+R)):
            for x in range(max(0,int(cx)-R),min(W,int(cx)+R)):
                u=(x-cx)*c+(y-cy)*s;q=-(x-cx)*s+(y-cy)*c
                if abs(q)>w/2 or abs(u)>L/2: continue
                b=br[int((q/w+.5)*39)]
                if abs(u)>L/2*(.55+.45*b)*(1-(2*q/w)**4*.5): continue
                T[y,x]=t+b*.05+.03*abs(u)/L
