"""Olive Terrain drawing kit: a painted map on a globe, a camera, labels bent along the land, pins, tags, lines."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
HERE=ROOT+'/'; W,Hh=1080,1920; S=1.0
FN={'lab':HERE+'fonts/ArchivoX.ttf','cap':HERE+'fonts/BarlowSCB.ttf','old':HERE+'fonts/IMFell.ttf'}
_f={}
def font(n,s):
    k=(n,int(s)); 
    if k not in _f: _f[k]=ImageFont.truetype(FN[n],int(s))
    return _f[k]
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def seg(t,a,b): return clamp((t-a)/(b-a))
def ease(x): return x*x*x*(x*(6*x-15)+10)                    # slow start, slow end
def out(x): return 1-(1-x)**3
def inout(x): return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,s=1.4): x-=1; return 1+(s+1)*x**3+s*x*x if x>-1 else 0.
def mix(a,b,t): return a+(b-a)*t
def lerp(a,b,t): return tuple(mix(x,y,t) for x,y in zip(a,b))
# ---------- textures
class Tex:
    def __init__(s,path,ext,levels=5):
        s.ext=ext; im=cv2.imread(path); s.p=[im]
        for i in range(levels-1): s.p.append(cv2.resize(s.p[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        s.ppd=im.shape[1]/(ext[1]-ext[0])
    def level(s,l,mx,my):
        im=s.p[l]; k=im.shape[1]/(s.ext[1]-s.ext[0])
        return cv2.remap(im,((mx-s.ext[0])*k-.5).astype(np.float32),((s.ext[3]-my)*k-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    def sample(s,mx,my,foot):                                # foot = map degrees per screen pixel
        l=np.clip(np.log2(np.maximum(foot*s.ppd*.8,1)),0,len(s.p)-1.001); lo=int(np.floor(l.min())); hi=int(np.ceil(l.max()))
        o=np.zeros(mx.shape+(3,),np.float32)
        for k in range(lo,hi+1):
            w=np.clip(1-np.abs(l-k),0,1)
            if w.max()>0: o+=s.level(k,mx,my)*w[...,None]
        return o
_T={}
def tex(n):
    if n not in _T: _T[n]=Tex(HERE+f'data/{n}.png',{'world':(-75,75,-75,75),'core':(-20,20,-20,20),'old':(-34,34,-34,34)}[n])
    return _T[n]
# ---------- globe and camera
def vec(x,y):
    r=np.radians(np.hypot(x,y)); a=np.arctan2(y,x); return np.stack([np.sin(r)*np.cos(a),np.sin(r)*np.sin(a),np.cos(r)],-1)
class Cam:
    """at: map point (deg) in the middle of the view, dist: height in globe radii, tilt: lean back in degrees,
    turn: spin of the map, shift: where the point sits on screen (fraction of height, + is up)"""
    def __init__(s,at,dist,tilt=0,turn=0,shift=0.,fov=34,side=0.,w=W,h=Hh):
        n=vec(*map(float,at)); e=1e-3
        up=vec(at[0]-e*np.sin(np.radians(turn)),at[1]+e*np.cos(np.radians(turn)))-n; up-=n*(up@n); up/=np.linalg.norm(up); ri=np.cross(up,n)
        t=np.radians(tilt); f=-n*np.cos(t)+up*np.sin(t); s.pos=n-f*dist; s.f=f; s.r=ri; s.u=np.cross(ri,f)
        s.fl=h/2/np.tan(np.radians(fov/2)); s.w=w; s.h=h; s.cx=w/2+side*w; s.cy=h/2-shift*h; s.dist=dist
    def rays(s):
        x,y=np.meshgrid(np.arange(s.w,dtype=np.float32)+.5,np.arange(s.h,dtype=np.float32)+.5)
        d=((x-s.cx)/s.fl)[...,None]*s.r.astype(np.float32)-((y-s.cy)/s.fl)[...,None]*s.u.astype(np.float32)+s.f.astype(np.float32)
        ln=np.sqrt((d*d).sum(-1)); d/=ln[...,None]; return d
    def hit(s):
        d=s.rays(); p=s.pos.astype(np.float32); b=d@p; c=p@p-1; q=b*b-c; ok=q>0
        t=-b-np.sqrt(np.maximum(q,0)); P=p+d*t[...,None]
        r=np.arccos(np.clip(P[...,2],-1,1)); a=np.arctan2(P[...,1],P[...,0]); rd=np.degrees(r)
        s.miss=np.sqrt(np.maximum(c+1-b*b,0)); s.cosv=np.clip(-(d*P).sum(-1),0.02,1)
        s.mx=rd*np.cos(a); s.my=rd*np.sin(a); s.ok=ok
        s.foot=np.degrees(t/s.fl)/np.sqrt(s.cosv)               # average of the long and short side
        s.edge=np.clip((1-s.miss)*s.fl/max(s.dist,.05)*.9+.5,0,1)*(ok|(s.miss<1.002)); return s
    def proj(s,x,y,lift=0.):
        v=vec(np.asarray(x,float),np.asarray(y,float))*(1+lift)-s.pos; z=v@s.f
        vis=(vec(np.asarray(x,float),np.asarray(y,float))@s.pos)>1.0
        return s.cx+s.fl*(v@s.r)/z, s.cy-s.fl*(v@s.u)/z, z, vis
    def px(s,x,y):                                            # screen pixels per map degree
        return s.fl/s.proj(x,y)[2]*np.pi/180
def ground(c):
    c.hit(); im=tex('world').sample(c.mx,c.my,c.foot)
    k=tex('core'); d=np.maximum(np.abs(c.mx),np.abs(c.my)); a=np.clip((19.6-d)/2.5,0,1)
    if a.max()>0:
        ys=np.where(a.any(1))[0]; s=np.s_[ys[0]:ys[-1]+1]; co=k.sample(c.mx[s],c.my[s],c.foot[s]); im[s]+=(co-im[s])*a[s][...,None]
    # thin haze towards the horizon, blue sky past it
    hz=(1-np.clip(c.cosv,0,1))**4*.55; im+=(np.array([176,170,140],np.float32)-im)*hz[...,None]
    v=np.linspace(0,1,c.h,dtype=np.float32)[:,None]; g=np.clip((c.miss-1)*7,0,1)
    top=np.array([140,108,92],np.float32); low=np.array([62,58,50],np.float32); sky=top*(1-v[...,None])+low*v[...,None]
    glow=np.exp(-np.clip(c.miss-1,0,9)*16)[...,None]*np.array([64,72,46],np.float32)*(1-.6*v[...,None]); sky=np.broadcast_to(sky,im.shape)*(1-.35*g[...,None])+glow
    e=c.edge[...,None]; return im*e+sky*(1-e)
def finish(im,dark=.34):
    v=np.linspace(0,1,im.shape[0],dtype=np.float32)[:,None,None]; x=np.linspace(-1,1,im.shape[1],dtype=np.float32)[None,:,None]
    im*=1-dark*np.clip((v-.68)/.32,0,1)**1.5; im*=1-.10*np.clip(1-v/.25,0,1); im*=1-.07*x*x; return im
# ---------- things that lie on the map
def over(im,rgb,a,s=None):
    t=im if s is None else im[s]; t+=(rgb-t)*a
def decal(im,c,rgba,at,wdeg,turn=0.,alpha=1.,anchor=(.5,.5)):
    """Paste a picture flat on the map. rgba: BGRA float 0-255 colours, alpha 0-1, straight."""
    if alpha<=0 or wdeg<=0: return
    h,w=rgba.shape[:2]; k=wdeg/w; t=np.radians(turn); ct,st=np.cos(t),np.sin(t)
    cr=np.array([[x*w,y*h] for x in np.linspace(0,1,7) for y in(0,.5,1)])-np.array([anchor[0]*w,anchor[1]*h]); lx,ly=cr[:,0]*k,-cr[:,1]*k
    X,Y,z,v=c.proj(at[0]+lx*ct-ly*st,at[1]+lx*st+ly*ct)
    if (z<=0).any() or not v.any(): return
    x0,x1=int(max(0,X.min()-6)),int(min(c.w,X.max()+6)); y0,y1=int(max(0,Y.min()-6)),int(min(c.h,Y.max()+6))
    if x1<=x0 or y1<=y0: return
    s=np.s_[y0:y1,x0:x1]; dx=c.mx[s]-at[0]; dy=c.my[s]-at[1]
    u=(dx*ct+dy*st)/k+anchor[0]*w-.5; q=-(-dx*st+dy*ct)/k+anchor[1]*h-.5
    pr=rgba.copy(); f=float(np.median(c.foot[s]))/k                      # shrink first so it stays clean
    while f>1.6 and min(pr.shape[:2])>8:
        pm=pr.copy(); pm[...,:3]*=pm[...,3:]; pm=cv2.resize(pm,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); pr=pm; pr[...,:3]/=np.maximum(pr[...,3:],1e-4); f/=2
    fx,fy=pr.shape[1]/w,pr.shape[0]/h; pm=pr; pm=pm.copy(); pm[...,:3]*=pm[...,3:]
    o=cv2.remap(pm,((u+.5)*fx-.5).astype(np.float32),((q+.5)*fy-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    a=o[...,3:]*alpha*c.ok[s][...,None]; im[s]=im[s]*(1-a)+o[...,:3]*alpha*c.ok[s][...,None]
def rgba(img): 
    a=np.asarray(img,np.float32); return np.dstack([a[...,2],a[...,1],a[...,0],a[...,3]/255])
_L={}
def label(txt,bend=0.,track=.22,col=(255,255,255),band=None,ba=.55,size=150,fn='lab',pad=.28):
    """Capital letters on an arc. bend: degrees the whole word turns through (+ = arch)."""
    k=(txt,bend,track,col,band,ba,size,fn)
    if k in _L: return _L[k]
    f=font(fn,size); ad=[f.getlength(ch) for ch in txt]; L=sum(ad)+track*size*(len(txt)-1); p=int(size*pad)
    cap=-f.getbbox('H',anchor='ls')[1]
    b=np.radians(bend)
    if abs(b)<1e-3: w,h=int(L+2*p),int(cap+2*p); Rr=None
    else: Rr=L/b; sag=abs(Rr)*(1-np.cos(b/2)); w,h=int(2*abs(Rr)*np.sin(abs(b)/2)+2*p+cap),int(sag+cap+2.4*p+cap*.3)
    im=Image.new('RGBA',(w,h),(col[0],col[1],col[2],0)); d=ImageDraw.Draw(im)
    def at(s):                                                # s from -L/2..L/2 -> x,y,angle of the letter's middle
        if Rr is None: return w/2+s,h/2,0.
        a=s/Rr; cy=p*1.2+cap/2+Rr if Rr>0 else h-p*1.2-cap/2+Rr
        return w/2+Rr*np.sin(a),cy-Rr*np.cos(a),a
    if band:
        pts=[]
        for sd in(-1,1):
            q=[]
            for s in np.linspace(-L/2-p*.8,L/2+p*.8,40):
                x,y,a=at(s); hh=(cap/2+p*.62)*sd; q.append((x-hh*np.sin(a)*-1*-1,y+hh*np.cos(a)))
            pts+=q if sd<0 else q[::-1]
        bi=Image.new('RGBA',(w,h),band+(0,)); ImageDraw.Draw(bi).polygon(pts,fill=band+(int(255*ba),)); im=bi
    x=-L/2
    for ch,a_ in zip(txt,ad):
        X,Y,a=at(x+a_/2); g=Image.new('L',(int(size*2),int(size*2)),0); ImageDraw.Draw(g).text((size-a_/2,size+cap/2),ch,font=f,fill=255,anchor='ls')
        g=g.rotate(-np.degrees(a),Image.BICUBIC); lay=Image.new('L',(w,h),0); lay.paste(g,(int(round(X-size)),int(round(Y-size)))); im=Image.composite(Image.new('RGBA',(w,h),col+(255,)),im,lay) if False else _put(im,lay,col)
        x+=a_+track*size
    _L[k]=rgba(im); return _L[k]
def _put(im,m,col):
    a=np.asarray(im,np.float32).copy(); q=np.asarray(m,np.float32)[...,None]/255; al=a[...,3:]/255; oa=q+al*(1-q)
    a[...,:3]=(np.array(col,np.float32)*q+a[...,:3]*al*(1-q))/np.maximum(oa,1e-4); a[...,3:]=oa*255; return Image.fromarray(a.astype(np.uint8))
def disc(draw,size=420,ring=(38,38,92),fill=(255,255,255)):
    """Round pin that lies on the map. draw(d,size) paints the inside."""
    s=size*2; im=Image.new('RGBA',(s,s),ring+(0,)); inn=Image.new('RGBA',(s,s),fill+(255,)); draw(ImageDraw.Draw(inn),s)
    m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse([s*.075,s*.075,s*.925,s*.925],fill=255)
    sh=Image.new('RGBA',(s,s),(20,24,14,0)); 
    ImageDraw.Draw(im).ellipse([s*.04,s*.04,s*.96,s*.96],fill=ring+(255,)); im.paste(inn,(0,0),m); return rgba(im.resize((size,size),Image.LANCZOS))
def tag(txt,bg,seen=1.,wipe=1.,seed=3,size=120,fg=(255,255,255)):
    """Solid name bar. wipe 0-1 grows it out of its right end; letters turn on in a scrambled order with seen 0-1."""
    f=font('lab',size); L=f.getlength(txt); p=size*.26; w,h=int(L+2*p),int(size*1.12); im=Image.new('RGBA',(w,h),bg+(0,)); d=ImageDraw.Draw(im)
    d.rectangle([w*(1-wipe),0,w,h],fill=bg+(255,)); o=np.random.default_rng(seed).permutation(len(txt)); x=p; cap=-f.getbbox('H',anchor='ls')[1]
    for i,ch in enumerate(txt):
        a=clamp(seen*(len(txt)+3)-o[i],0,3)/3
        if a>0 and x>=w*(1-wipe): d.text((x,h/2+cap/2),ch,font=f,fill=tuple(int(mix(b,g,a)) for b,g in zip(bg,fg))+(255,),anchor='ls')
        x+=f.getlength(ch)
    return rgba(im)
# ---------- lines and lights
def line(im,c,xs,ys,w,col,a=1.,glow=0.,dash=None,off=0.):
    """w in px at 1080 wide. dash=(on,gap) in map degrees."""
    xs,ys=np.asarray(xs,float),np.asarray(ys,float); s=np.r_[0,np.cumsum(np.hypot(np.diff(xs),np.diff(ys)))]
    if s[-1]<=0: return
    q=np.arange(0,s[-1],min(.12,s[-1]/8)); q=np.r_[q,s[-1]]; xs,ys=np.interp(q,s,xs),np.interp(q,s,ys); X,Y,z,v=c.proj(xs,ys)
    m=np.zeros((c.h,c.w),np.uint8); on=v&(z>0)
    if dash: on&=((q+off)%(sum(dash)))<dash[0]
    i=0; P=np.stack([X,Y],-1); 
    while i<len(q):
        if not on[i]: i+=1; continue
        j=i
        while j+1<len(q) and on[j+1]: j+=1
        if j>i: cv2.polylines(m,[np.clip(P[i:j+1]*16,-3e5,3e5).astype(np.int32)],False,255,max(1,int(round(w))),cv2.LINE_AA,4)
        i=j+1
    if glow:
        g=cv2.resize(m,(c.w//4,c.h//4),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(g,(0,0),glow/4); g=cv2.resize(g,(c.w,c.h)).astype(np.float32)/255; im+=(np.array(col[::-1],np.float32)-im)*np.clip(g*1.1,0,.55)[...,None]*a
    ys_=np.where(m.any(1))[0]
    if len(ys_): sl=np.s_[ys_[0]:ys_[-1]+1]; im[sl]+=(np.array(col[::-1],np.float32)-im[sl])*(m[sl].astype(np.float32)/255*a)[...,None]
def light(im,c,x,y,r,col,a=1.,core=(255,255,255),flat=True):
    """Small glowing point; r = glow radius in px."""
    X,Y,z,v=c.proj(x,y)
    if not v or a<=0: return
    R=int(r*2.2)+2; x0,x1,y0,y1=int(max(0,X-R)),int(min(c.w,X+R)),int(max(0,Y-R)),int(min(c.h,Y+R))
    if x1<=x0 or y1<=y0: return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.hypot(xx-X,(yy-Y)*1.15)/r; g=np.exp(-d*d*1.6)*.85*a; s=np.s_[y0:y1,x0:x1]
    im[s]+=(np.array(col[::-1],np.float32)-im[s])*g[...,None]
    for rr,cc in((.30,col),(.12,core)): m=np.clip((rr-d)*r*.9+.5,0,1)*a; im[s]+=(np.array(cc[::-1],np.float32)-im[s])*m[...,None]
def cone(im,c,at,a0,a1,reach,col,a=.8,soft=5.):
    """A see-through wedge that sweeps out from a point. Angles in map degrees, anticlockwise from right."""
    dx,dy=c.mx-at[0],c.my-at[1]; d=np.hypot(dx,dy); an=np.degrees(np.arctan2(dy,dx)); mid=(a0+a1)/2; q=np.abs((an-mid+180)%360-180)
    f=np.maximum(c.foot,1e-4); m=np.clip(((a1-a0)/2-q)*np.pi/180*d/f+.5,0,1)*np.clip((reach-d)/soft,0,1)*c.ok
    e=np.exp(-((((a1-a0)/2-q)*np.pi/180*d/f)/1.6)**2)*np.clip((reach-d)/soft,0,1)*c.ok
    im+=(np.array(col[::-1],np.float32)-im)*(m*a)[...,None]; im*=1-.35*(e*a)[...,None]
# ---------- captions and face
_C={}
def caption(im,txt,y=.752,boxed=True):
    k=(txt,boxed)
    if k not in _C:
        f=font('cap',62); ls=txt.split('\n'); lh=74; ws=[f.getlength(l) for l in ls]; w,h=int(max(ws)+44),int(lh*len(ls)+14)
        o=Image.new('RGBA',(w,h),(40,44,34,0)); 
        if boxed: ImageDraw.Draw(o).rectangle([0,0,w,h],fill=(52,56,46,120))
        sh=Image.new('L',(w,h),0); m=Image.new('L',(w,h),0)
        for i,l in enumerate(ls):
            for q,dd in((sh,4),(m,0)): ImageDraw.Draw(q).text((w/2+dd*.6,i*lh+lh/2+6+dd),l,font=f,fill=255,anchor='mm')
        o=_put(o,sh.point(lambda v:int(v*.62)),(18,20,14)); o=_put(o,m,(255,255,255)); _C[k]=rgba(o)
    p=_C[k]; h,w=p.shape[:2]; x=(im.shape[1]-w)//2; yy=int(y*im.shape[0]-(37)); s=np.s_[yy:yy+h,x:x+w]; im[s]+=(p[...,:3]-im[s])*p[...,3:]
def caps(im,t,L,**k):
    for a,b,s in L:
        if a<=t<b: caption(im,s,**k)
