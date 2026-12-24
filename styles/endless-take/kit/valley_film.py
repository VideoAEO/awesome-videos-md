"""The valley part of the film: cloud break, twin sweep, prompt bars, labels, look changes, burst. python tools/valley_film.py first last step out   (film frames 254-660)"""
import sys,os,json; sys.path.insert(0,os.path.dirname(__file__)); ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from grade import *; from words import *; import exr; from cloud import *; import close; from planet import _g
OFF=278; TB=np.array(json.load(open(ROOT+'/tex/turbines.json'))); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
P1,P2,P3,P4='Which turbines ice up tonight?','Cut it out of paper','Now in toy bricks','Turn it into a plan'
B=[(P1,3.35,15.),(P2,7.98,14.),(P3,10.42,14.),(P4,12.95,14.)]     # prompt, start (valley seconds), typing speed
W1,W2,W3,W4=(3.18,.65),(7.42,.58),(9.74,.50),(12.0,.52)              # sweep to twin, back to real, paper, bricks
def load(m,f): return exr.read(f'{ROOT}/r/{m}{f:04d}.exr' if f>=0 else f'{ROOT}/r/{m}-{-f:03d}.exr')
def look8(m,f):
    r,z=load(m,f); im=valley(r,z,f/24) if m=='real' else r*(.9 if m!='wire' else 1.05); 
    if m=='wire': k=np.clip((1.9*im[...,1]-im[...,2])/(.5*im[...,1]+1e-6),0,1)*(im.max(-1)<.05)*(z<1000); c,R,fo=camera(f/24,W); (bx,by),bz=proj(np.array(BALLOON),c,R,fo,W,H); k=k*(np.hypot(xx-bx,yy-by-.15*fo/bz)>1.25*fo/bz)[...]; k=k[...,None].astype(np.float32); im=im*(1-k)+(im*3+.03)*np.array([.4,1.5,2.9],np.float32)*k     # little trees glow blue too
    x=tone(im,1.4 if m=='wire' else 1.); return x.astype(np.float32),z
def dist(z,f): return np.where(z>1000,1e4,z*rays(f/24,W,H)[4])
def sweep(A,Bm,z,f,t0,d):
    """light edge runs over the ground from the camera to the ridges, then up through the sky. The balloon changes when the edge passes behind it"""
    u=np.clip((f/24-t0)/d,0,1); sky=z>1000; L=np.log(np.minimum(dist(z,f),260.)/1.1); c,R,fo=camera(f/24,W); (bx,by),bz=proj(np.array(BALLOON),c,R,fo,W,H); near=(np.abs(z-bz)<3)&(np.hypot(xx-bx,yy-by-.15*fo/bz)<1.5*fo/bz)
    sky=sky|(cv2.dilate(near.astype(np.uint8),np.ones((5,5)))>0)
    a,b=np.percentile(L[~sky],(1,99)); hy=np.nonzero((z>1000).any(1))[0].max(); g_=(L-a)/(b-a)*.66+.012*np.sin(xx/71.)+.008*np.sin(xx/29.+1); s_=.60+.40*np.clip((hy-yy)/hy,0,1)
    e=u*1.22-.08; k=np.where(sky,np.clip((e-s_)/.16+.5,0,1),np.clip((e-g_)/.018+.5,0,1)); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.); k=k*k*(3-2*k)
    g=np.where(sky,.22*np.exp(-((s_-e)/.07)**2),np.exp(-((g_-e)/.016)**2)).astype(np.float32); g=g+cv2.GaussianBlur(g,(0,0),9)*.9; o=A*(1-k[...,None])+Bm*k[...,None]; return 1-(1-o)*(1-np.clip(g[...,None]*np.array([.62,.90,1.],np.float32),0,1)*(1-.3*u))
_n=cv2.GaussianBlur(np.random.default_rng(5).normal(size=(H,W)).astype(np.float32),(0,0),3); _n/=_n.std(); _n2=cv2.GaussianBlur(np.random.default_rng(6).normal(size=(H,W)).astype(np.float32),(0,0),22); _n2/=_n2.std()
def tear(A,Bm,u):
    """torn-paper edge sweeping from the top right"""
    e=u+.06*np.sin(2*np.pi*(u-.5)); D=((W-xx)+(yy)*.55)/(W+H*.55)+_n2*.012+_n*.0018; s=e*1.16-.08; k=np.clip((s-D)*420,0,1)[...,None]; rim=np.clip((s+.012+_n2*.003-D)*420,0,1)[...,None]; sh=cv2.GaussianBlur(rim,(0,0),16)[...,None]*(1-rim)
    A=A*(1-.55*sh); A=A*(1-rim)+(np.array([.985,.97,.94],np.float32)*(1+.02*_n[...,None]))*rim; return A*(1-k)+Bm*k
_c=np.random.default_rng(9).random((H//40,W//40))
def blocks(A,Bm,u):
    """square tiles pop in, spreading out from the balloon"""
    o=A.copy(); s=40
    for j in range(H//s):
        for i in range(W//s):
            d=np.hypot((i+.5)*s-640,((j+.5)*s-330)*1.2)/860; p=eo((u*1.55-d*1.0-_c[j,i]*.22)/.30,2)
            if p<=0: continue
            if p>.86: p=1
            h=s/2*p; cx,cy=(i+.5)*s,(j+.5)*s; a,b,c,d_=int(cy-h),int(cy+h+.5),int(cx-h),int(cx+h+.5); q=Bm[a:b,c:d_]
            if p<1: q=q*1.0; q[:2]=np.minimum(q[:2]+.25,1); q[-2:]*=.6
            o[a:b,c:d_]=q
    return o
def labels(im,f,t):
    """thin lines and readings pinned to the turbines"""
    c,R,fo=camera(t,W); L=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); T=np.array([[a,b-.14,h] for a,b,_,h in TB]); p,z=proj(T,c,R,fo,W,H); ans=5.95; out=1-ss(7.2,7.45,t)
    for i,(k,n,txt,hot,up,dx) in enumerate(((0,'T4','−4.1°  ice 01:00',1,-62,-112),(1,'T3','−1.2°  clear',0,190,-95),(2,'T5','−3.6°  ice 01:30',1,78,-52),(3,'T2','−0.8°  clear',0,250,40),(5,'T8','−3.9°  ice 03:00',1,170,190))):
        x,y=p[k]; a=float(ss(3.95+i*.10,4.2+i*.10,t))*out
        if z[k]<.3 or a<=0 or not(-50<x<W+50): continue
        g=eo((t-3.95-i*.1)/.45); h=ss(ans+i*.05,ans+.2+i*.05,t)*hot; col=tuple(int(v) for v in np.array((190,225,255))*(1-h)+np.array((255,138,60))*h); X,Y=x+dx*g,y-up*g; al=int(255*a)
        r=(5+5*h); d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),outline=(*col,al),width=2*S)
        if h>0: q=(t*1.1+i*.3)%1; rr_=10+26*q; d.ellipse(((x-rr_)*S,(y-rr_)*S,(x+rr_)*S,(y+rr_)*S),outline=(*col,int(200*(1-q)*h*out)),width=S)
        d.line((x*S,(y-r)*S,X*S,Y*S),fill=(*col,int(al*.7)),width=int(1.3*S)); ln=150; s_=1 if dx>=0 else -1; d.line((X*S,Y*S,(X+s_*ln*g)*S,Y*S),fill=(*col,int(al*.7)),width=int(1.3*S)); xt=X if s_>0 else X-ln; tg=int(255*a*ss(.25,.5,t-3.95-i*.1))
        d.text(((xt+4)*S,(Y-9)*S),n,font=font(17*S,'SemiBold'),fill=(255,255,255,tg),anchor='ls'); m=txt if t>ans+i*.05 else txt.split('  ')[0]; d.text(((xt+34)*S,(Y-9)*S),m,font=font(15*S),fill=(*col,tg),anchor='ls')
    return over(im,L.resize((W,H),Image.LANCZOS))
def frame(F):
    f=F-OFF; t=f/24; T=F/24
    def u(w): return (t-w[0])/w[1]
    if u(W1)<=0: x,_=look8('real',f)
    elif u(W1)<1: a,z=look8('real',f); b,_=look8('wire',f); x=sweep(a,b,z,f,*W1)
    elif u(W2)<=0: x,_=look8('wire',f)
    elif u(W2)<1: a,z=look8('wire',f); b,_=look8('real',f); x=sweep(a,b,z,f,*W2)
    elif u(W3)<=0: x,_=look8('real',f)
    elif u(W3)<1: x=tear(look8('real',f)[0],look8('paper',f)[0],u(W3))
    elif u(W4)<=0: x,_=look8('paper',f)
    elif u(W4)<1: x=blocks(look8('paper',f)[0],look8('blocks',f)[0],u(W4))
    else:
        x,z=look8('blocks',f)
        if T>26.7: m=cv2.GaussianBlur(cv2.medianBlur((z<9).astype(np.uint8)*255,7).astype(np.float32)/255,(0,0),1.3)[...,None]; k=ss(26.7,27.0,T); x=np.clip(x*(1+m*k*np.array([.42,.18,.0],np.float32)),0,1); m=m*(1-ss(27.0,27.2,T)); x=x*(1-k*(1-m))+np.array([246,248,251],np.float32)/255*k*(1-m)
    if T<11.9: c,w=veil(T); x=x*(1-w)+tone(DEEP)*w; x=x*(1-c[...,3:])+tone(c[...,:3]*1.15)*c[...,3:] if c[...,3].max()>.003 else x
    x=x+_g.normal(0,.009,x.shape[:2])[...,None]*(.35+.65*(1-x)); im=(np.clip(x,0,1)*255+.5).astype(np.uint8)
    if 3.9<t<7.5: im=labels(im,f,t)
    for s,t0,c in B: im,_=bar(im,s,t0,t,c)
    if T>26.8: im=close.frame(T,im)
    return im
if __name__=='__main__':
    a,b,s=map(int,sys.argv[1:4])
    for F in range(a,b+1,s): cv2.imwrite(f'{sys.argv[4]}{F:04d}.png',frame(F)[...,::-1])
