"""Drawing kit: rough-edged shapes, pencil lines, brush strokes and simple 3D solids, all filled with the textures.
Everything is drawn at 1920x1080. `boil` picks which of the three takes of a texture is used."""
import numpy as np, cv2, functools, os
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080; HERE=os.path.dirname(os.path.abspath(__file__)); cv2.setNumThreads(1)
@functools.lru_cache(None)
def tex(n): return np.load(f'{HERE}/tex/{n}.npy',mmap_mode='r')
_r=np.random.default_rng(5)
_n=cv2.GaussianBlur(_r.standard_normal((H+600,W+600)).astype(np.float32),(0,0),2.4); _n/=_n.std()
_f=cv2.GaussianBlur(_r.standard_normal((H+600,W+600)).astype(np.float32),(0,0),.8); _f/=_f.std()
INK=(29,28,29)
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (4,2,0))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
lin=lambda t,a,b:clamp((t-a)/(b-a)) if b!=a else float(t>=a)
def eio(x): x=clamp(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def eout(x,p=3): return 1-(1-clamp(x))**p
def ein(x,p=3): return clamp(x)**p
def back(x,s=1.4): x=clamp(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def seed(*k): return np.random.default_rng(abs(hash(tuple(int(v*1000) if isinstance(v,float) else v for v in k)))%2**32)
def ellipse(cx,cy,rx,ry=None,a0=0,a1=360,n=60,rot=0):
    ry=ry or rx; t=np.deg2rad(np.linspace(a0,a1,n)); x=np.cos(t)*rx; y=np.sin(t)*ry; r=np.deg2rad(rot); return np.stack([cx+x*np.cos(r)-y*np.sin(r),cy+x*np.sin(r)+y*np.cos(r)],1)
def rect(x,y,w,h): return np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],np.float32)
def torn(x0,x1,y,amp,below,seedv=0,n=70):      # a torn paper edge running left to right, filled down to `below`
    r=np.random.default_rng(seedv); xs=np.linspace(x0,x1,n); w=np.cumsum(r.normal(0,1,n)); w-=np.linspace(w[0],w[-1],n); w=w/(abs(w).max()+1e-6)*amp+r.normal(0,amp*.05,n)
    return np.concatenate([np.stack([xs,y+w],1),[[x1,below],[x0,below]]])
class Canvas:
    def __init__(s,bg='paper',boil=0,ox=0,oy=0,scale=1.0):
        s.boil=boil; s.a=np.empty((H,W,3),np.uint8); s.fill(bg,ox,oy,scale)
    def fill(s,bg,ox=0,oy=0,scale=1.0):
        M=np.float32([[1/scale*.62,0,ox],[0,1/scale*.62,oy]]); s.a[:]=cv2.warpAffine(tex(bg)[s.boil%3],M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    def _box(s,pts,pad=6):
        x0=max(0,int(np.floor(pts[:,0].min()))-pad); y0=max(0,int(np.floor(pts[:,1].min()))-pad); x1=min(W,int(np.ceil(pts[:,0].max()))+pad); y1=min(H,int(np.ceil(pts[:,1].max()))+pad)
        return (x0,y0,x1,y1) if x1>x0+1 and y1>y0+1 else None
    def _rough(s,m,x0,y0,k,o):
        h,w=m.shape; ox=(s.boil*97+o*31)%560; oy=(s.boil*53+o*17)%560
        if k<=0: return m
        m=cv2.GaussianBlur(m,(0,0),1.0+.5*k); m=m+_n[y0+oy:y0+oy+h,x0+ox:x0+ox+w]*.13*k*(4*m*(1-m)); return np.clip((m-.5)*(3.2/k**.3)+.5,0,1)
    def paste(s,m,x0,y0,src,alpha=1.):
        h,w=m.shape; d=s.a[y0:y0+h,x0:x0+w]; m=(m*alpha)[...,None]; d[:]=np.clip(d*(1-m)+src*m,0,255).astype(np.uint8)
    def poly(s,pts,t,M=None,rough=1.,alpha=1.,shade=None,line=0,holes=(),key=0,scale=1.,rot=0.,shift=(0,0),lcol=INK,la=.75):
        """pts: Nx2. t: texture name or BGR colour. M: 3x3 texture px -> screen."""
        P=[np.asarray(p,np.float64) for p in (pts if isinstance(pts,list) and np.ndim(pts[0])==2 else [pts])]; allp=np.concatenate(P)
        if not np.isfinite(allp).all(): return
        allp=np.clip(allp,-9000,9000); P=[np.clip(p,-9000,9000) for p in P]; b=s._box(allp)
        if not b: return
        x0,y0,x1,y1=b; m=np.zeros((y1-y0,x1-x0),np.uint8); o=np.array([x0,y0])
        for p in P: cv2.fillPoly(m,[np.int32(np.round((p-o)*16))],255,cv2.LINE_AA,4)
        for p in holes: cv2.fillPoly(m,[np.int32(np.round((np.asarray(p)-o)*16))],0,cv2.LINE_AA,4)
        m=s._rough(m.astype(np.float32)/255,x0,y0,rough,key)
        s.paste(m,x0,y0,s.src(t,x0,y0,x1,y1,M,allp,scale,rot,shift,shade,key),alpha)
        if line:
            for p in list(P)+list(holes): s.line(np.vstack([p,p[:1]]),line,lcol,la,key=key)
    def src(s,t,x0,y0,x1,y1,M,allp,scale=1.,rot=0.,shift=(0,0),shade=None,key=0):
        if isinstance(t,tuple): src=np.broadcast_to(np.array(t,np.float32),(y1-y0,x1-x0,3))
        else:
            T=tex(t)[(s.boil+key)%3]
            if M is None:
                c=allp.mean(0); r=np.deg2rad(rot); k=max(scale*.8,float(np.hypot(*np.ptp(np.clip(allp,-300,2300),axis=0)))/1180); M=np.array([[k*np.cos(r),-k*np.sin(r),c[0]],[k*np.sin(r),k*np.cos(r),c[1]],[0,0,1]])@np.array([[1,0,-600+shift[0]],[0,1,-600+shift[1]],[0,0,1.]])
            N=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M
            try: src=cv2.warpPerspective(T,N,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
            except cv2.error: return np.full((y1-y0,x1-x0,3),60,np.float32)
        if shade is not None:
            if np.isscalar(shade): src=src*shade
            else:                                   # (x,y,value) , (x,y,value): straight blend between two points
                (ax,ay,av),(bx,by,bv)=shade; d=np.array([bx-ax,by-ay],float); L=(d**2).sum()+1e-6; yy,xx=np.ogrid[y0:y1,x0:x1]
                u=np.clip(((xx-ax)*d[0]+(yy-ay)*d[1])/L,0,1); src=src*(av+(bv-av)*u)[...,None]
        return src
    def mask(s,m,x,y,t,rough=1.,alpha=1.,key=0,scale=1.,rot=0,shade=None):   # float mask placed at x,y
        x=int(round(x)); y=int(round(y)); h,w=m.shape; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if x1<=x0+2 or y1<=y0+2: return
        m=s._rough(m[y0-y:y1-y,x0-x:x1-x].astype(np.float32),x0,y0,rough,key); s.paste(m,x0,y0,s.src(t,x0,y0,x1,y1,None,np.array([[x,y],[x+w,y+h]],float),scale,rot,(0,0),shade,key),alpha)
    def line(s,pts,w=2.,col=INK,alpha=.8,jit=.9,key=0,upto=1.,dry=.35):
        pts=np.asarray(pts,np.float64)
        if upto<=0 or not np.isfinite(pts).all(): return
        seg=np.hypot(*np.diff(pts,axis=0).T); L=np.r_[0,np.cumsum(seg)]
        if L[-1]<2 or L[-1]>30000: return
        n=int(clamp(L[-1]*upto/22,2,700)); u=np.linspace(0,L[-1]*upto,n)
        keep=np.r_[u,L[(L<L[-1]*upto)&(L>0)]]; keep.sort(); q=np.stack([np.interp(keep,L,pts[:,0]),np.interp(keep,L,pts[:,1])],1)
        if jit: q=q+np.random.default_rng((key*7919+s.boil*31+len(keep))%2**31).normal(0,jit*.45,q.shape)
        b=s._box(q,int(w)+4)
        if not b: return
        x0,y0,x1,y1=b; m=np.zeros((y1-y0,x1-x0),np.uint8); ww=max(1,int(round(w))); cv2.polylines(m,[np.int32((q-[x0,y0])*16)],False,int(255*clamp(w/ww,.3,1)),ww,cv2.LINE_AA,4)
        g=np.clip(1.0-dry*.5+_f[y0+s.boil%9*41:y1+s.boil%9*41,x0+s.boil%9*67:x1+s.boil%9*67]*dry,0,1); s.paste(m.astype(np.float32)/255*g,x0,y0,np.array(col,np.float32),alpha)
    def brush(s,path,w,col=INK,alpha=.96,key=0,a=0.,b=1.,dry=.5):      # a loaded dry brush, drawn between a and b of its length
        p=np.asarray(path,np.float64); seg=np.hypot(*np.diff(p,axis=0).T); L=np.r_[0,np.cumsum(seg)]; n=max(8,int(L[-1]/7)); u=np.linspace(0,1,n)*L[-1]; q=np.stack([np.interp(u,L,p[:,0]),np.interp(u,L,p[:,1])],1); q=cv2.GaussianBlur(q.astype(np.float32),(1,9),0,borderType=cv2.BORDER_REPLICATE).astype(np.float64)
        d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-6; nn=np.stack([-d[:,1],d[:,0]],1); i0,i1=int(clamp(a)*n),int(clamp(b)*n)
        if i1-i0<3: return
        bx=s._box(q[i0:i1],int(w)+6)
        if not bx: return
        x0,y0,x1,y1=bx; m=np.zeros((y1-y0,x1-x0),np.uint8); r=np.random.default_rng(key*101+s.boil); B=int(w*1.1)
        for k in range(B):
            o=(k/(B-1)-.5)*w+r.normal(0,.5); e=abs(o)/(w/2); s0=i0+int(r.uniform(0,3+5*e)); s1=i1-int(r.uniform(0,3+6*e))
            if s1-s0<3: continue
            qq=q[s0:s1]+nn[s0:s1]*o-[x0,y0]; cut=[(0,len(qq))]
            if r.random()<dry*(.25+e): c=int(r.uniform(.2,.9)*len(qq)); g=int(r.uniform(3,14)); cut=[(0,c),(min(len(qq),c+g),len(qq))]
            for c0,c1 in cut:
                if c1-c0>2: cv2.polylines(m,[np.int32(qq[c0:c1]*16)],False,int(r.uniform(195,255)),2,cv2.LINE_AA,4)
        g=np.clip(1.05+_f[y0:y1,x0:x1]*.12,0,1); s.paste(m.astype(np.float32)/255*g,x0,y0,np.array(col,np.float32),alpha)
# ---- 3D ----
def rot(yaw=0,pitch=0,roll=0):
    a,b,c=np.deg2rad([yaw,pitch,roll]); Y=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); X=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]); Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]); return Z@X@Y
class Cam:                                    # x right, y up, z towards the viewer
    def __init__(s,eye,look,f=1600,cx=W/2,cy=H/2,roll=0):
        s.eye=np.array(eye,float); z=s.eye-np.array(look,float); z/=np.linalg.norm(z); up=np.array([0,1,0.]) if abs(z[1])<.999 else np.array([0,0,-1.]); x=np.cross(up,z); x/=np.linalg.norm(x); s.R=np.stack([x,np.cross(z,x),z]); s.f,s.cx,s.cy=f,cx,cy
        if roll: s.R=rot(0,0,roll)@s.R
    def v(s,P): return (np.asarray(P,float)-s.eye)@s.R.T
    def p(s,P):
        v=s.v(P); z=np.minimum(v[...,2],-1e-3); return np.stack([s.cx-s.f*v[...,0]/z,s.cy+s.f*v[...,1]/z],-1)
    def clip(s,P,near=.25):
        v=s.v(P); out=[]
        for i in range(len(v)):
            a,b=v[i-1],v[i]; ia,ib=a[2]<-near,b[2]<-near
            if ia!=ib: k=(-near-a[2])/(b[2]-a[2]); out.append(a+(b-a)*k)
            if ib: out.append(b)
        if len(out)<3: return None
        out=np.array(out); return np.stack([s.cx-s.f*out[:,0]/out[:,2],s.cy+s.f*out[:,1]/out[:,2]],1)
    def M(s,o,u,v,k):                          # texture px -> screen, k texture px per unit
        E=np.stack([u/k,v/k,np.asarray(o,float)-s.eye],1); K=np.array([[-s.f,0,s.cx],[0,s.f,s.cy],[0,0,1.]]); return K@s.R@E
def arc(cx,cy,r,a0,a1,n=18): t=np.deg2rad(np.linspace(a0,a1,n)); return [(cx+r*np.cos(x),cy+r*np.sin(x)) for x in t]
GABLE=[(-.5,-.62),(.5,-.62),(.5,.2),(0,.66),(-.5,.2)]; BOX=[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]; WEDGE=[(-.5,-.5),(.5,-.5),(-.5,.5)]
ARCH=[(-.5,-.5),(-.3,-.5)]+arc(0,-.12,.3,180,0)+[(.3,-.5),(.5,-.5),(.5,.5),(-.5,.5)]; QUART=[(-.5,-.5)]+arc(.5,-.5,.62,180,90)+[(.5,.5),(-.5,.5)]
STAIR=[(-.5,-.5),(.5,-.5),(.5,-.25),(.25,-.25),(.25,0),(0,0),(0,.25),(-.25,.25),(-.25,.5),(-.5,.5)]
def solid(c,cam,prof,pos,size,R=None,depth=1.,front='white',side='char',top=None,back=None,edges=None,tk=500,rough=1.,line=2,lcol=INK,la=.75,key=0,shades=None,only=None,off=0.,mark=None):
    """An extruded outline. front/side/top are textures; edges={i:texture} overrides one side."""
    R=np.eye(3) if R is None else R; sx=np.broadcast_to(size,(3,)) if np.ndim(size) else np.array([size]*3,float); p=np.array(prof,float); n=len(p); d=depth/2
    Fp=np.c_[p,np.full(n,d)]*sx@R.T+pos; Bp=np.c_[p,np.full(n,-d)]*sx@R.T+pos; ax=[R[:,i] for i in range(3)]; todo=[]
    area=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(n)); sg=1 if area>0 else -1
    for i in range(n):
        j=(i+1)%n; e=(p[j]-p[i])*sx[:2]; L=np.hypot(*e); nr=np.array([e[1],-e[0],0])*sg/L@R.T; mid=(Fp[i]+Fp[j]+Bp[i]+Bp[j])/4
        if (cam.eye-mid)@nr<=1e-6: continue
        t=(edges or {}).get(i) or (top if top and nr[1]>.45 else side); u=(Fp[j]-Fp[i])/L; todo.append((np.linalg.norm(cam.eye-mid),i,t,[Fp[i],Fp[j],Bp[j],Bp[i]],(Fp[i],u,(Bp[i]-Fp[i])/np.linalg.norm(Bp[i]-Fp[i])),L))
    todo.sort(key=lambda q:-q[0]); smooth=n>12
    for dd,i,t,q,(o,u,v),L in todo:
        if only is not None and i not in only: continue
        P=cam.clip(np.array(q)); 
        if P is None: continue
        curve=smooth and L<.2*sx.max(); sh=(shades or {}).get(i); M=cam.M(q[0] if not curve else pos,u if not curve else ax[0],v if not curve else ax[2],tk)
        c.poly(P,t,M,0 if curve else rough,shade=sh,line=0 if curve else line,key=key+(0 if curve else i),lcol=lcol,la=la)
    for P3,nz,t in ((Fp,ax[2],front),(Bp,-ax[2],back or front)):
        mid=P3.mean(0)
        if (cam.eye-mid)@nz<=0 or (only is not None and 'cap' not in only): continue
        P=cam.clip(P3)
        if P is None: continue
        M=cam.M(pos+nz*0+(P3[0]-pos)@nz*nz-ax[0]*sx[0]*.5+ax[1]*sx[1]*.7,ax[0],-ax[1],tk); c.poly(P,t,M,rough,line=line,key=key+77,shade=(shades or {}).get('cap'),lcol=lcol,la=la)
        if mark: mark(c,cam,pos+(P3[0]-pos)@nz*nz,ax[0],ax[1],sx)
def disc(cam,o,u,v,r,n=48,sq=1.): t=np.linspace(0,2*np.pi,n,endpoint=False); return cam.p(np.asarray(o)+np.outer(np.cos(t)*r,u)+np.outer(np.sin(t)*r*sq,v))
# ---- type and cards ----
@functools.lru_cache(None)
def font(kind,size,wght):
    f=ImageFont.truetype(f"{HERE}/fonts/{'Newsreader' if kind=='s' else 'HankenGrotesk'}.ttf",size)
    ax=f.get_variation_axes(); f.set_variation_by_axes([wght] if len(ax)==1 else [clamp(size/2,6,72) if 'ptical' in str(a['name']) else wght for a in ax]); return f
@functools.lru_cache(600)
def text_mask(txt,kind,size,wght,track=0):
    f=font(kind,size,wght); w=sum(f.getlength(ch)+track for ch in txt) if track else f.getlength(txt); im=Image.new('L',(int(w)+size,int(size*1.5)),0); d=ImageDraw.Draw(im)
    if track:
        x=size*.2
        for ch in txt: d.text((x,size*.1),ch,255,f); x+=f.getlength(ch)+track
    else: d.text((size*.2,size*.1),txt,255,f)
    return np.asarray(im,np.float32)/255
class Card:                                  # clean UI drawn at 2x, then placed with sub-pixel moves
    def __init__(s,w,h,fill=(255,255,255),r=14):
        s.w,s.h=w,h; s.im=Image.new('RGBA',(w*2,h*2),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.d.rounded_rectangle([0,0,w*2-1,h*2-1],r*2,fill)
    def t(s,x,y,txt,size=16,col=(30,30,32),w=450,k='h',anchor='lm'): s.d.text((x*2,y*2),txt,tuple(col),font(k,size*2,w),anchor=anchor); return s
    def r(s,x,y,w,h,col,rad=6,out=None,ow=1): s.d.rounded_rectangle([x*2,y*2,(x+w)*2,(y+h)*2],rad*2,col,outline=out,width=int(ow*2) if out else 0); return s
    def e(s,x,y,r,col): s.d.ellipse([(x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2],col); return s
    def l(s,pts,col,w=1): s.d.line([(x*2,y*2) for x,y in pts],col,int(w*2),joint='curve'); return s
    def done(s): s.a=np.asarray(s.im).astype(np.float32); s.a[...,:3]=s.a[...,2::-1]*s.a[...,3:]/255; return s
def put(a,card,cx,cy,sc=1.,alpha=1.,shadow=.16,crop=None):            # centre at cx,cy ; a is the frame
    if alpha<=0 or sc<=0: return
    k=sc/2; w,h=card.w*sc,card.h*sc; pad=int(46*max(sc,.4)); X0=int(np.floor(cx-w/2))-pad; Y0=int(np.floor(cy-h/2))-pad; x0,y0=max(0,X0),max(0,Y0); x1,y1=min(W,int(cx+w/2)+pad+2),min(H,int(cy+h/2)+pad+2)
    if x1<=x0 or y1<=y0: return
    src=card.a; 
    if k<.42: q=cv2.resize(src,None,fx=k*1.15,fy=k*1.15,interpolation=cv2.INTER_AREA); kk=card.w*sc/q.shape[1]
    else: q,kk=src,k
    M=np.float32([[kk,0,cx-w/2-x0+.5*kk-.5],[0,kk,cy-h/2-y0+.5*kk-.5]]); o=cv2.warpAffine(q,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if kk>.8 else cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    if crop is not None: o=o*crop(x0,y0,x1,y1)
    al=o[...,3:]/255*alpha; d=a[y0:y1,x0:x1]
    if shadow:
        sh=cv2.GaussianBlur(cv2.warpAffine(al[...,0],np.float32([[1,0,0],[0,1,8*sc]]),(x1-x0,y1-y0)),(0,0),14*max(sc,.3))[...,None]; base=d*(1-sh*shadow)
    else: base=d.astype(np.float32)
    d[:]=np.clip(base*(1-al)+o[...,:3]*alpha,0,255).astype(np.uint8)
