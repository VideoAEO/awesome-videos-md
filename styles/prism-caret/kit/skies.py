"""Night-sky pictures for Prism Caret, painted with numpy. python3 skies.py <name|all>"""
import os, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, map_coordinates, zoom
W,H=1920,1080; os.makedirs('sky',exist_ok=True)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); u=X/W; v=Y/H; ax=(X-W/2)/H; ay=(Y-H/2)/H
def fbm(seed,base=4,octv=7,sx=1.,sy=1.,h=H,w=W,gain=.5):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); a=1;tot=0
    for o in range(octv):
        gh=max(2,int(base*sy*2**o)); gw=max(2,int(base*sx*2**o*w/h))
        if gh>h or gw>w: break
        n=r.random((gh+3,gw+3),dtype=np.float32)
        yy=np.linspace(1,gh+1,h,dtype=np.float32);xx=np.linspace(1,gw+1,w,dtype=np.float32)
        out+=a*map_coordinates(n,np.meshgrid(yy,xx,indexing='ij'),order=3 if o<4 else 1,mode='nearest'); tot+=a;a*=gain
    return out/tot
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def col(*c): return np.array(c,np.float32)/255
def ramp(t,stops):
    p=[s[0] for s in stops]; return np.stack([np.interp(t,p,[s[1][k]/255 for s in stops]) for k in range(3)],-1).astype(np.float32)
def stars(seed,n,maxb=1.,mask=None,sz=(.55,1.5)):
    r=np.random.default_rng(seed); im=np.zeros((H,W,3),np.float32)
    layers=[(sz[0],n,.9),(1.0,n//6,1.),(sz[1],n//40,1.6)]
    for s,k,b in layers:
        l=np.zeros((H,W,3),np.float32); y=r.integers(0,H,k);x=r.integers(0,W,k); t=r.random(k)
        c=np.stack([.75+.25*t,.82+.1*t,1-.28*t],-1)*(r.random(k)**3)[:,None]
        np.add.at(l,(y,x),c); l=G(l,(s,s,0))*(6.28*s*s)*b; im+=l
    if mask is not None: im*=mask[...,None]
    return im*maxb
def ridge(seed,base,amp,rough=6):
    r=np.random.default_rng(seed); x=np.arange(W); y=np.zeros(W)
    for o in range(rough+3):
        k=int(3*2**o)+3; y+=np.interp(x,np.linspace(0,W,k),r.random(k)-.5)*amp/1.75**o
    return base+y
def under(line,soft=1.): return np.clip((Y-line[None,:])/soft+.5,0,1)
def pines(seed,line,n=150,hmin=40,hmax=170):
    r=np.random.default_rng(seed); m=np.zeros((H,W),np.float32)
    for _ in range(n):
        cx=r.integers(-20,W+20); h=r.uniform(hmin,hmax)*(.6+.8*abs(cx/W-.5)*2); by=line[min(W-1,max(0,cx))]+8; w=h*.2
        y0=int(max(0,by-h)); y1=int(min(H,by+30))
        for y in range(y0,y1):
            f=(y-(by-h))/h; saw=(f*13)%1; half=w*f*(.55+.6*saw)*(1+.25*np.sin(y*1.7+cx))+1
            a=int(max(0,cx-half)); b=int(min(W,cx+half))
            if b>a: m[y,a:b]=1
    return G(m,.7)
def save(n,im,grain=.012):
    im=im+np.random.default_rng(1).normal(0,grain,(H,W,1)).astype(np.float32)
    im=np.clip(im,0,1); Image.fromarray((im*255).astype(np.uint8)).save(f'sky/{n}.jpg',quality=93)
def trails():
    im=ramp(v,[(0,(6,14,40)),(.55,(24,46,98)),(.8,(92,92,138)),(1,(210,140,110))])
    r=np.random.default_rng(3); cx,cy=W*.42,H*.60; rad=np.hypot(X-cx,Y-cy); ang=np.arctan2(Y-cy,X-cx)
    R=int(rad.max())+2; val=np.zeros((R,3),np.float32); acc=np.zeros((H,W,3),np.float32)
    ri=rad/2.2; R=int(ri.max())+2
    for k in range(3):
        a0=r.random(R)*6.283; ln=.55+.5*r.random(R); b=(r.random(R)**4)*1.5; t=r.random(R)
        c=np.stack([.7+.3*t,.8+.08*t,1-.3*t],-1)*b[:,None]
        i=np.clip(ri.astype(int),0,R-1); f=ri-i; w=np.exp(-((f-.5)/.24)**2)
        d=(ang-a0[i])%6.283; on=ss(d,0,.03)*(1-ss(d,ln[i]-.05,ln[i])); acc+=c[i]*(w*on)[...,None]
    im=im+acc*(1-ss(v,.7,.95)*.7)[...,None]
    l=ridge(5,H*.84,H*.16); m=under(l,1.5); im=im*(1-m[...,None])+col(7,9,18)*m[...,None]; save('trails',im)
def aurora():
    im=ramp(v,[(0,(4,8,28)),(.6,(8,26,52)),(1,(20,54,70))])+stars(8,5000,.8)
    for s,yb,am,cA,cB in [(11,.60,.16,(40,255,160),(120,70,255)),(12,.46,.2,(60,240,190),(230,70,190)),(13,.70,.1,(120,255,120),(50,150,255))]:
        r=np.random.default_rng(s); x=np.linspace(0,1,W); base=yb+am*np.sin(x*4.2+r.random()*6)+.05*np.sin(x*11+s)
        rays=fbm(s,3,7,3.,.02)[H//2]; rays=(rays-rays.min())/(np.ptp(rays)); fine=np.interp(np.arange(W),np.linspace(0,W,260),r.random(260))
        b=(rays**1.6*.9+.25*fine*rays)[None]; d=base[None]-v
        up=np.where(d>0,np.exp(-d/(.13+.12*rays[None])),np.exp(d/.012)); mixv=np.clip(d/.34,0,1)[...,None]
        im+=(col(*cA)*(1-mixv)+col(*cB)*mixv)*(up*b)[...,None]*.95
    l=ridge(21,H*.86,H*.10); m=np.maximum(under(l),pines(4,l)); im=im*(1-m[...,None])+col(3,8,14)*m[...,None]; save('aurora',im)
def moon():
    # lit sphere, craters stamped into a height field
    N=1700; r=np.random.default_rng(7); yy,xx=np.mgrid[0:N,0:N].astype(np.float32); hgt=fbm(2,4,8,1,1,N,N)*16
    for i in range(1300):
        R=min(120,4.5/(r.random()**.56)); cx,cy=r.uniform(0,N,2); a=int(max(0,cx-R*1.8));b=int(min(N,cx+R*1.8));c=int(max(0,cy-R*1.8));d=int(min(N,cy+R*1.8))
        if b-a<3 or d-c<3: continue
        q=np.hypot(xx[c:d,a:b]-cx,yy[c:d,a:b]-cy)/R; dp=R**.86*.17
        hgt[c:d,a:b]+=np.where(q<1,dp*(q**4*1.5-1.1),dp*.4*np.exp(-(q-1)*4.5))
    gy,gx=np.gradient(G(hgt,1.1)); fd=.55; alb=.62+.5*(fbm(9,2,6,1,1,N,N)-.5)*1.6
    rad=N*.56; px=(xx-N*.40)/rad; py=(yy-N*.55)/rad; rr=px*px+py*py; z=np.sqrt(np.clip(1-rr,0,1))
    n=np.stack([px-gx*fd,py-gy*fd,z],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    L=np.array([.74,-.40,.30]);L/=np.linalg.norm(L); s=np.clip((n*L).sum(-1),0,None)*ss(1-rr,0,.004)
    img=(np.tanh(s*alb*1.25)*.95)[...,None]*np.array([1,.96,.9],np.float32)
    big=np.zeros((H,W,3),np.float32); y0=(N-H)//2; big[:, :1700]=img[y0:y0+H,:]
    mask=np.zeros((H,W),np.float32); mask[:,:1700]=ss(1-rr,0,.004)[y0:y0+H]
    save('moon',big+stars(3,1800,.5)*(1-mask)[...,None]+col(8,12,24)*(1-mask)[...,None])
def eclipse():
    d=np.hypot(ax-.12,ay+.02); a=np.arctan2(ay+.02,ax-.12); R=.235
    ang=(a+np.pi)/6.2832*(W-1); nz=fbm(5,5,7,3,.4); nz=(nz+np.roll(nz[:,::-1],W//2,1))/2
    st=map_coordinates(nz,[np.clip((d*500),0,H-1),ang],order=1,mode='wrap'); st=np.clip((st-.36)*3.6,0,1.6)
    cor=np.exp(-(d-R)/(.05+.13*st))*(d>R*.985); cor=np.where(d>R*.985,cor,0)
    im=ramp(np.clip(d/1.1,0,1),[(0,(26,38,72)),(.5,(9,15,38)),(1,(3,5,16))])+stars(6,2500,.6)
    im+=cor[...,None]*col(228,234,255)*1.05+np.exp(-np.abs(d-R)/.006)[...,None]*col(255,170,140)*.55
    b=np.hypot(ax-.12-R*.71,ay+.02+R*.71); im+=np.exp(-(b/.03)**1.1)[...,None]*1.7+np.exp(-b/.12)[...,None]*col(255,220,180)*.4
    m=1-ss(d,R*.992,R*1.002); m=m*(1-np.clip(np.exp(-(b/.03)**1.4),0,1)); im=im*(1-m[...,None])+col(5,6,14)*m[...,None]; save('eclipse',im)
def ringed():
    im=ramp(v,[(0,(8,9,30)),(1,(34,18,58))])+stars(16,3500,.8)
    th=-.36; x=(ax+.04)*np.cos(th)-(ay-.0)*np.sin(th); y=(ax+.04)*np.sin(th)+(ay)*np.cos(th); R=.30; tilt=.27
    rr=np.hypot(x,y/tilt); prof=fbm(31,30,6,1,.02)[0]; t=np.clip((rr-.38)/.36,0,1); pr=np.interp(t,np.linspace(0,1,W),prof); pr=np.clip((pr-.3)*2.2,.1,1)
    ra=ss(rr,.375,.385)*(1-ss(rr,.725,.74))*(.25+.75*pr)*(1-.85*np.exp(-((rr-.60)/.008)**2))
    rc=ramp(t,[(0,(190,140,110)),(.4,(255,222,180)),(.7,(240,196,160)),(1,(170,130,150))])
    z=np.sqrt(np.clip(R*R-x*x-y*y,0,None))/R; m=ss(z,0,.06); lat=(y/R*.97-z*.26)
    w=lat+.02*(fbm(17,5,6,1,1)-.5)*2.4; bn=np.interp(w,np.linspace(-1.2,1.2,W),fbm(44,14,5,1,.02)[0]); bc=ramp(np.clip((bn-.3)*2.4,0,1),[(0,(196,126,92)),(.5,(238,186,132)),(1,(255,232,198))])
    lit=np.clip(x/R*-.62+(-y/R)*.35+z*.72,0,1)**.8; sh=1-.6*np.exp(-((y/R+z*-.02-.12)/.055)**2)*(np.abs(x)<R)
    pl=bc*(lit*sh*1.12)[...,None]
    shad=1-.93*ss(R-np.abs(y*1.0+.0),0,.02)*((x>0)&(x<.9))*ss(.30-np.abs(y-.02*0),0,.05)*(rr<.74)*0
    back=(y<0); rl=rc*(ra*shad)[...,None]
    im=im*(1-(ra*back)[...,None])+rl*back[...,None]; im=im*(1-m[...,None])+pl*m[...,None]; f=(~back)
    im=im*(1-(ra*f)[...,None])+rl*f[...,None]; save('ringed',im)
def milky():
    th=-.95; d=(ax+.05)*np.sin(th)+(ay+.1)*np.cos(th); a=(ax)*np.cos(th)-ay*np.sin(th)
    n=fbm(51,3,8); n2=fbm(52,5,8); band=np.exp(-(d/(.15+.05*n))**2)*(.6+.5*np.exp(-(a/.7)**2)); dust=ss(n2+.32*np.exp(-(d/.055)**2),.56,.80)
    im=ramp(v,[(0,(5,10,30)),(.7,(14,28,58)),(1,(64,64,88))])
    im+=band[...,None]*1.15*(ramp(np.clip(np.exp(-(d/.08)**2)*n*1.7,0,1),[(0,(50,70,130)),(.5,(170,140,170)),(1,(255,214,176))]))*(1-.86*dust[...,None]*np.array([.92,.96,1.0],np.float32))*.95
    r=np.random.default_rng(1); im+=stars(61,16000,1.,.35+1.6*band*(1-.6*dust))+stars(62,2500,.7)
    im+=np.exp(-((1-v)/.16))[...,None]*col(255,176,110)*.28
    l=ridge(9,H*.90,H*.07); m=np.maximum(under(l),pines(14,l,170,90,330)); im=im*(1-m[...,None])+col(4,6,12)*m[...,None]; save('milky',im)
def dusk():
    hz=.72; t=np.clip(v/hz,0,1); im=ramp(t,[(0,(22,38,92)),(.45,(92,88,158)),(.75,(238,132,120)),(.93,(255,190,120)),(1,(255,214,150))])
    c=fbm(71,3,7,.5,3.2); cm=ss(c,.5,.68)*ss(v,.1,.35)*(1-ss(v,.62,.72)); im=im*(1-.6*cm[...,None])+ramp(t,[(0,(60,60,120)),(.6,(255,120,120)),(1,(255,170,110))])*(.6*cm[...,None])
    mx,my=.30,-.22; a=np.hypot(ax-mx,ay-my); b=np.hypot(ax-mx+.022,ay-my+.012); R=.062
    cres=(1-ss(a,R-.0015,R+.0015))*ss(b,R*1.02-.002,R*1.02+.002); im+=cres[...,None]*col(255,246,226)+np.exp(-a/.09)[...,None]*col(255,220,200)*.16
    im+=stars(5,350,.8,(1-ss(v,.2,.45)))
    im+=np.exp(-((np.hypot(ax-.12,ay+.10))/.005)**2)[...,None]*1.2
    wv=ss(v,hz,hz+.001); sy=np.clip(2*hz-v+.0*u,0,hz); dist=(v-hz)/(1-hz); rp=fbm(81,9,7,.5,10); off=((rp-.5)*.30*np.sqrt(np.clip(dist,0,1))+0)*H
    ref=np.stack([map_coordinates(im[...,k],[np.clip(sy*H+off,0,hz*H-2),X],order=1) for k in range(3)],-1)*.72
    im=im*(1-wv[...,None])+(ref+ss(rp,.6,.8)[...,None]*col(255,190,150)*.16)*wv[...,None]
    l=ridge(27,H*.735,H*.12)+ (np.abs(u[0]-.0)*H*.16); m=under(l)*(v<hz+.004); im=im*(1-m[...,None])+col(46,34,72)*m[...,None]; save('dusk',im)
def meteor():
    im=ramp(v,[(0,(8,14,44)),(.6,(38,44,104)),(.78,(120,84,130)),(1,(210,130,110))])+stars(90,7000,.9)
    def streak(x0,y0,x1,y1,w,b):
        dx,dy=x1-x0,y1-y0;L=np.hypot(dx,dy);s=((ax-x0)*dx+(ay-y0)*dy)/L/L;p=np.abs((ax-x0)*dy-(ay-y0)*dx)/L
        t=np.clip(s,0,1);on=(s>0)&(s<1);return (np.exp(-(p/(w*(.15+t)))**2)*t**1.6*(1-ss(s,.985,1.))*b*on+np.exp(-p/(w*5))*t**2*on*b*.25*(1-ss(s,.93,1.)))[...,None]
    im+=streak(-.62,-.42,.18,.02,.0042,1.7)*col(235,246,255)+streak(.35,-.38,.62,-.23,.002,.9)*col(255,225,200)+streak(-.3,-.05,-.05,.09,.0016,.7)
    for s,b,amp,c in [(33,.80,.10,(94,58,92)),(34,.88,.11,(58,34,66)),(35,.97,.10,(26,16,38))]:
        r=np.random.default_rng(s);x=np.linspace(0,1,W);l=H*(b+amp*(.5*np.sin(x*5+r.random()*6)+.25*np.sin(x*11+r.random()*6)));m=under(l,1.5)[...,None]
        sl=np.gradient(l)[None,:]; q=col(*c)*(1+np.clip(sl*1.2,-.45,.7))[...,None]; im=im*(1-m)+q*m
    save('meteor',im)
F=dict(trails=trails,aurora=aurora,moon=moon,eclipse=eclipse,ringed=ringed,milky=milky,dusk=dusk,meteor=meteor)
if __name__=='__main__':
    for k in (F if sys.argv[1]=='all' else [sys.argv[1]]): F[k]()
