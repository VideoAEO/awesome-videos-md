"""Everything drawn on top of the 3D frames: terminal type, block glitches, x-ray, heat map, chip, end mark.
python comp.py <move> <outdir> [step]      moves: boot xray flight heat edges close"""
import numpy as np, cv2, sys, os, glob
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); FR=os.path.join(HERE,'../out/frames'); ST=os.path.join(HERE,'../out/st'); W,H=1280,720; FPS=30
FONT=os.path.join(HERE,'fonts/KodeMono-Medium.ttf'); _f={}
def font(s):
    if s not in _f: _f[s]=ImageFont.truetype(FONT,s)
    return _f[s]
def ease(x,p=3): x=min(1,max(0,x)); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def outc(x,p=3): x=min(1,max(0,x)); return 1-(1-x)**p
def lerp(a,b,t): return a+(b-a)*t
def rs(*k): return np.random.default_rng([int(abs(x)*1000)%2**31 for x in k])
_c={}
def frame(shot,i):
    fs=_c.setdefault(shot,sorted(glob.glob(f'{FR}/{shot}/*.png'))); im=cv2.imread(fs[min(max(i,0),len(fs)-1)])
    if im.shape[1]!=W: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
    return im
# ---------- finish
def grade(im,sat=.72,con=1.0,lift=0.):
    f=im.astype(np.float32)/255; g=f@np.array([.114,.587,.299],np.float32); f=g[...,None]+(f-g[...,None])*sat
    if con!=1: f=np.clip(f,0,1); f=f+(f*f*(3-2*f)-f)*(con-1)
    return np.clip(f+lift,0,1)
def bloom(f,th=.75,amt=.5,wide=1.0):
    s=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); b=np.clip(s-th,0,1)/(1-th+1e-6)
    g=cv2.GaussianBlur(b,(0,0),4*wide)*.6+cv2.GaussianBlur(b,(0,0),16*wide)*.4+cv2.GaussianBlur(b,(0,0),44*wide)*.35
    return 1-(1-np.clip(f,0,1))*(1-np.clip(cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)*amt,0,1))
def grain(f,i,a=.012): return f+cv2.resize(rs(i,7).normal(0,a,(H//1,W//1)).astype(np.float32),(W,H))[...,None]
def u8(f): return (np.clip(f,0,1)*255+.5).astype(np.uint8)
# ---------- terminal type
SZ,ADV=37,31.5
def term(f,text,t,t0,t1=99,y=360,cps=15,x=None,size=SZ,adv=ADV,col=(.93,.95,.95),seed=1,wipe=.28,cursor=True,small=False):
    """Types a line, drops inverted blocks on it, then wipes it out with a block. f is float BGR."""
    if t<t0 or t>t1+wipe: return f
    n=len(text); k=min(n,int((t-t0)*cps)+1); full=n*adv; x=(W-full)/2 if x is None else x
    top=int(y-size*.52); bot=int(y+size*.50); fr=int(round(t*FPS))
    L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L); inv=np.zeros((H,W),bool); q0=0
    if t>t1: q0=int(n*(t-t1)/wipe)+1                       # block that eats the line from the left
    for i in range(q0,k): d.text((x+i*adv,y),text[i],font=font(size),fill=255,anchor='lm')
    a=np.asarray(L).astype(np.float32)/255
    g=rs(seed,fr//3); typing=k<n
    # slanted letters for a few frames
    if (typing and g.random()<.30) or (not typing and g.random()<.05):
        s=int(g.integers(0,max(1,k))); w=int(g.integers(2,6)); xa=int(x+s*adv); xb=min(W-10,int(x+(s+w)*adv)); r=a[top:bot,xa:xb].copy()
        for j in range(bot-top): a[top+j,xa:xb]=np.roll(r[j],int((bot-top)/2-j)//3)
    if cursor and (typing or (t-t0)%.8<.5) and t<=t1:
        cx=int(x+k*adv+2); a[top+3:bot-3,cx:cx+int(adv*.38)]=np.maximum(a[top+3:bot-3,cx:cx+int(adv*.38)],.95 if typing else .6)
    if (typing and g.random()<.42) or (not typing and t<=t1 and g.random()<.045):
        w=int(g.integers(2,7)); s=max(0,k-w-int(g.integers(0,3))); xa=int(x+s*adv-5); xb=int(xa+w*adv); inv[top-1:bot+1,max(0,xa):min(W,xb)]=1
    if t>t1: w=5; xa=int(x+(q0-1)*adv); inv[top-1:bot+1,max(0,xa):min(W,int(xa+w*adv))]=1
    a=np.where(inv,1-a*1.0,a)
    a[::3]*=.62                                             # scan lines
    if t<=t1 and typing and g.random()<.35:                 # a dark block runs ahead of the cursor
        xa=int(x+(k+.6)*adv); f=f.copy(); f[top:bot,xa:min(W,xa+int(3*adv))]*=.15
    gl=cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),2.2); gl=cv2.resize(gl,(W,H))
    f=f*(1-.35*np.clip(gl*1.6,0,1)[...,None]); c=np.array(col[::-1],np.float32)
    return f*(1-a[...,None])+a[...,None]*c+gl[...,None]*c*.10
# ---------- code panels
CODE='''fn open_iris(&mut self, dark: Lux) -> Beam {
    let leaves = self.iris.leaves(13);
    if dark < Lux(0.4) { leaves.rotate(40.5); }
    self.lamp.ramp(0..=100, ease::out)
}
#[on(room_dark)]
async fn wake(unit: Tarrow) -> Result<()> {
    unit.fan.hold(rpm::SILENT)?;
    unit.lens.focus(wall.distance())?;
    log::info!("wall found at 3.20 m");
    match unit.heat.read() {
        Heat::Low  => unit.lamp.full(),
        Heat::High => unit.fan.step(1),
    }
    frame::push(unit.lens, Fit::Wall);
}
impl Drop for Beam { fn drop(&mut self) { self.fade(); } }
let keystone = wall.corners().solve()?;
unit.color.match_paint(wall.tint());'''.split('\n')
def codeblock(x,y,size,n0,nch,w=W,h=H,lines=9,lead=1.32):
    L=Image.new('L',(w,h),0); d=ImageDraw.Draw(L); c=0
    for j in range(lines):
        s=CODE[(n0+j)%len(CODE)]; q=s[:max(0,nch-c)]; c+=len(s); 
        if q: d.text((x,y+j*size*lead),q,font=font(size),fill=255)
    return np.asarray(L).astype(np.float32)/255
def blocks(A,B,t,dur,seed,code=True,tint=(.88,.93,.92)):
    """Cut from A to B through hard-edged rectangles that hold code, black, or the next shot. A and B are float frames."""
    if t<=0: return A
    if t>=dur: return B
    f=A.copy(); u=t/dur; step=int(t*FPS)//2; m=3+int(u*9)
    for k in range(m):
        g=rs(seed,k,(step+k)//3); gx,gy=16,12; w=int(g.integers(3,12))*W//gx; h=int(g.integers(2,7))*H//gy; x=int(g.integers(-1,gx-1))*W//gx; y=int(g.integers(0,gy-1))*H//gy
        x0,x1,y0,y1=max(0,x),min(W,x+w),max(0,y),min(H,y+h); r=g.random()
        if r<.18+.5*u: f[y0:y1,x0:x1]=B[y0:y1,x0:x1]
        elif r<.80: f[y0:y1,x0:x1]=0
        else: dx=int(g.integers(-120,120)); f[y0:y1,x0:x1]=np.roll(A,dx,1)[y0:y1,x0:x1]
    if code:
        for k in range(3):
            g=rs(seed+5,k); s=[13,24,34][k]; st=[.02,.22,.45][k]*dur
            if t<st or t>st+.5*dur: continue
            x,y=int(g.integers(40,W-560)),int(g.integers(60,H-330)); a=codeblock(x,y,s,int(g.integers(0,14)),int((t-st)*900),lines=[10,7,6][k])
            if k!=1: a=cv2.GaussianBlur(a,(0,0),1.3)
            bb=f[y-14:y+int(s*9),x-20:]; bb*=.08; a[::3]*=.6; f=f*(1-a[...,None])+a[...,None]*np.array(tint[::-1],np.float32)
    return f
def shake(f,t,seed,amt=26,p=.5):
    """A few rows slip sideways."""
    g=rs(seed,int(t*FPS)//2)
    if g.random()>p: return f
    f=f.copy()
    for _ in range(int(g.integers(1,5))): y=int(g.integers(0,H-40)); h=int(g.integers(4,60)); f[y:y+h]=np.roll(f[y:y+h],int(g.integers(-amt,amt)),1)
    return f
def crop(im,cx,cy,w,interp=cv2.INTER_LINEAR,ang=0):
    """Sub-pixel camera over a big still."""
    s=W/w; M=cv2.getRotationMatrix2D((cx,cy),ang,s); M[0,2]+=W/2-cx; M[1,2]+=H/2-cy
    if s<.75: im2=cv2.GaussianBlur(im,(0,0),.42/s) if im.dtype==np.uint8 else im; im=im2
    return cv2.warpAffine(im,M,(W,H),flags=interp,borderMode=cv2.BORDER_CONSTANT)
# ---------- moves
_vg=None
def rings(f):
    """Lets the outer rings of the lens fall into black."""
    global _vg
    if _vg is None: yy,xx=np.mgrid[0:H,0:W].astype(np.float32); q=np.hypot(xx-W/2,yy-H/2); _vg=(1-.72*np.clip((q-255)/240,0,1)**.8)[...,None]
    return f*_vg
def boot(i):
    t=i/FPS; f=bloom(rings(grade(frame('iris',i),.6,1.35)**1.12),.62,.30+.75*ease((t-3.3)/.8),1.3)
    f=term(f,'WAITING FOR DARK',t,.75,2.35,seed=3)
    f=term(f,'NOW OPEN',t,2.66,3.62,seed=9,cps=17)
    return f
PX=2880/26.4; FAN=(1440+3.6*PX,810+2.9*PX)
_x={}
def xprep():
    if _x: return _x
    b=cv2.imread(f'{ST}/body.png').astype(np.float32)/255; n=cv2.imread(f'{ST}/body_n.png').astype(np.float32)/255
    def edges(n,k): 
        n=cv2.GaussianBlur(n,(0,0),.8); return np.sqrt(sum(cv2.Sobel(n[...,c],cv2.CV_32F,1,0)**2+cv2.Sobel(n[...,c],cv2.CV_32F,0,1)**2 for c in range(3)))*k
    g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); e=np.clip(edges(n,1.5),0,1)**.8*.85+np.clip(edges(np.dstack([g]*3),.32),0,1)*.45
    e=np.clip(e,0,1); e=np.clip(e+cv2.GaussianBlur(e,(0,0),5)*.35,0,1)
    _x['line']=(e*255).astype(np.uint8); _x['real']=(np.clip(grade((b*255),.62,1.2)*1.25,0,1)*255).astype(np.uint8)
    F=cv2.imread(f'{ST}/fan.png',-1).astype(np.float32)/255; a=F[...,3]; fg=cv2.cvtColor(F[...,:3],cv2.COLOR_BGR2GRAY)*a
    s=PX/(1100/6.0); _x['fan']=np.dstack([np.clip(fg*1.9,0,1),a]); _x['fs']=s; return _x
def fanlayer(ang,cx,cy,w,blur=5):
    X=xprep(); s=X['fs']*W/w; px=W/2+(FAN[0]-cx)*W/w; py=H/2+(FAN[1]-cy)*W/w; acc=0
    for k in range(blur):
        M=cv2.getRotationMatrix2D((550,550),ang+k*.55,s); M[0,2]+=px-550; M[1,2]+=py-550
        src=X['fan'] if s>.7 else cv2.GaussianBlur(X['fan'],(0,0),.42/s); acc=acc+cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR)
    return acc/blur
def insideview(t):
    X=xprep(); u=ease((t-1.15)/1.25); w=lerp(lerp(1150,1040,min(1,t/1.2)),3350,u); cx=lerp(FAN[0]+110,1440,u); cy=lerp(FAN[1]-40,810,u); ang=lerp(-7,0,u)
    ln=crop(X['line'],cx,cy,w,ang=ang*(1-u)).astype(np.float32)/255; fl=fanlayer(-t*250,cx,cy,w); fa=fl[...,1:]*1.0
    line=np.dstack([ln*1.0,ln*.97,ln*.93])*(1-fa*.9)+fl[...,:1]*np.array([1,.97,.94],np.float32)*1.0
    real=crop(X['real'],cx,cy,w,ang=ang*(1-u)).astype(np.float32)/255; real=real*(1-fa)+fl[...,:1]*np.array([.62,.55,.50],np.float32)*.8
    m=ease((t-1.75)/.7); xs=np.linspace(0,1,W,dtype=np.float32); sw=np.clip((m*1.25-xs)/.18,0,1)[None,:,None]
    return bloom(np.clip(line*(1-sw)+real*sw+np.exp(-((xs-m*1.25+.09)/.03)**2)[None,:,None]*line*.6*(0<m<1),0,1),.7,.35)
def xray(i):
    t=i/FPS
    if t<.6: 
        A=bloom(rings(grade(frame('iris',min(149,138+i)),.6,1.35)**1.12),.62,1.05,1.3); B=insideview(max(0,t-.45)); return blocks(A,B,t+.03,.6,21)
    if t<3.4:
        f=insideview(t-.45); bl=1-outc((t-.55)/.35)
        if bl>.02: f=cv2.GaussianBlur(f,(0,0),9*bl+.01)
        if t<1.0: f=shake(f,t,4,30,.6)
        if t>3.2: f=f*(1-ease((t-3.2)/.2))
        return f
    j=i-int(3.4*FPS); j+=14*(j>=20); s=j/FPS                      # ends while the lid is still falling: the closed product waits for the reveal
    f=bloom(grade(frame('explode',j),.62,1.25),.8,.3)
    if s<.22: f=shake(f,s,8,160,.9)
    if s>1.70: f=shake(f,s,3,120,1)
    return f
def flight(i):
    t=i/FPS; f=bloom(grade(frame('fly',i),.45,1.45)*.92,.70,.55,1.2)
    for a in (.0,1.55,2.75):                               # exposure kicks, as if a lamp fired
        if a<=t<a+.2: f=1-(1-f)*(1-.55*(1-(t-a)/.2)*np.clip(f*2.4,0,1))
    return f
STOPS=[(0,(.05,.02,.20)),(.16,(.16,.17,.50)),(.32,(.17,.38,.66)),(.48,(.12,.63,.68)),(.62,(.16,.86,.58)),(.76,(.74,.95,.33)),(.88,(1,.92,.25)),(.95,(1,.55,.12)),(1,(.95,.16,.08))]
LUT=np.stack([np.interp(np.linspace(0,1,1024),[s[0] for s in STOPS],[s[1][c] for s in STOPS]) for c in (2,1,0)],1).astype(np.float32)
CP=2880/11.2; CC=(1440-CP,810)
_n=None
def noise():
    global _n
    if _n is None:
        g=np.random.default_rng(3); a=0
        for k,o in enumerate((8,16,32,64)): 
            z=g.normal(0,1,(o,o*2)).astype(np.float32); z=np.pad(z,2,mode='wrap'); z=cv2.resize(z,(2048+4*2048//(o*2),1024+4*1024//o),interpolation=cv2.INTER_CUBIC); q=2*1024//o; a=a+z[q:q+1024,q:q+2048]*.6**k
        _n=a/np.abs(a).max()
    return _n
def samp(x,y): 
    n=noise(); return cv2.remap(n,(x*2048%2048).astype(np.float32),(y*1024%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
_h={}
def heatview(t):
    if not _h:
        b=cv2.imread(f'{ST}/chip.png').astype(np.float32)/255; g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); yy,xx=np.mgrid[0:1620,0:2880].astype(np.float32); x=(xx-CC[0])/CP; y=(yy-CC[1])/CP
        box=lambda cx,cy,w,h,s: 1/(1+np.exp((np.maximum(np.abs(x-cx)-w,np.abs(y-cy)-h))/s))
        d=box(0,0,.8,1.15,.02); inner=1-box(0,0,.66,1.0,.10); sub=box(0,0,1.7,1.7,.03); mem=sum(box(sx*1.25,sy*.72,.31,.6,.02) for sx in(-1,1) for sy in(-1,1))
        glow=np.exp(-np.maximum(0,np.hypot(np.maximum(np.abs(x)-.8,0),np.maximum(np.abs(y)-1.15,0)))/1.6)
        _h.update(g=cv2.resize(np.clip(g*1.5,0,1),(1440,810),interpolation=cv2.INTER_AREA),d=cv2.resize(d,(1440,810)),e=cv2.resize(d*inner,(1440,810)),s=cv2.resize(sub,(1440,810)),m=cv2.resize(np.clip(mem,0,1),(1440,810)),w=cv2.resize(glow,(1440,810)))
    q=_h; w0=lerp(880,800,outc(t/1.8)); cx,cy=CC[0]/2+lerp(26,0,t/1.8),CC[1]/2
    c={k:crop(v,cx,cy,w0) for k,v in q.items()}; pp=W/w0*CP/2
    xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); X=(xx-W/2+(CC[0]/2-cx)*-1*0)/pp-(CC[0]/2-cx)/ (CP/2); Y=(yy-H/2)/pp
    v=.17+.24*c['w']+.20*c['g']+.10*c['s']+.10*c['m']; r=lerp(.45,1,outc((t-.05)/1.2)); p=samp(X*.09+t*.05,Y*.12)
    v=np.where(c['d']>.5,.50+.26*r+.09*p*r+.24*c['e']*r+.05*c['g'],v)
    # cool air from the right, parting round the chip and breaking up behind it
    xs=X*.80; ys=Y*.80; rr=np.maximum(xs*xs+ys*ys*.75,.62); a2=1.15; psi=ys*(1-a2/np.maximum(rr*1.35,a2*1.02))
    dn=np.clip((-X+.6)/3.2,0,1); tb=samp(X*.10+t*.42,Y*.16+.3)*dn**1.4*1.15+samp(X*.32+t*.95,Y*.42)*dn*.30
    ph=(psi+tb*.55)*2.9; band=np.abs((ph%1)-.5)*2; wd=.20+.34*dn; front=1/(1+np.exp((-X-lerp(-5.5,6.5,outc(t/.75,2)))*4))
    sm=np.clip((wd-band)/.13,0,1)*front*(np.abs(Y)<9)*np.clip((rr-.63)/.25,0,1); wake=np.exp(-(Y/.75)**2)*np.clip((-X-.9)/.7,0,1)*np.clip(.45+1.2*samp(X*.22+t*.9,Y*.36+.6),0,1)*front
    sm=np.clip(sm+wake*.9,0,1)*(1-.55*c['d']); v=v*(1-sm*.93); 
    return cv2.remap(LUT.reshape(1,1024,3),(np.clip(v,0,1)*1023).astype(np.float32),np.zeros((H,W),np.float32),cv2.INTER_LINEAR)
LIME=np.array([.52,.85,.66],np.float32); NAVY=np.array([.36,.17,.10],np.float32)
def limecode(t,seed,inv=False):
    """Three planes of code at different sizes slide past each other."""
    a=np.zeros((H,W),np.float32)
    for k,(s,n,y,vx,bl) in enumerate(((15,2,60,-60,.8),(26,8,300,-150,0),(64,14,150,-520,2.2),(20,11,540,-90,.6))):
        g=rs(seed,k); b=codeblock(int(g.integers(60,420)+vx*t),int(y+g.integers(-30,30)),s,n+seed,int(90+t*700),lines=[8,6,2,5][k])
        if bl: b=cv2.GaussianBlur(b,(0,0),bl)
        a=np.maximum(a,b*(.75 if k!=1 else 1))
    a[::3]*=.72
    if rs(seed,int(t*FPS)//2).random()<.6:
        g=rs(seed,int(t*FPS)//2,9); y=int(g.integers(100,560)); x=int(g.integers(100,900)); a[y:y+44,x:x+int(g.integers(90,360))]=1-a[y:y+44,x:x+300].mean()
    a=a[...,None]; f=LIME*(1-a)+NAVY*a if not inv else LIME*a*.8
    return shake(f.astype(np.float32),t,seed+2,90,.7)
_r={}
def realchip(t,w,pulse=1.):
    if not _r:
        b=cv2.imread(f'{ST}/chip.png').astype(np.float32)/255; yy,xx=np.mgrid[0:1620,0:2880].astype(np.float32); x=np.abs((xx-CC[0])/CP); y=np.abs((yy-CC[1])/CP)
        d=((x<.8)&(y<1.15)).astype(np.float32)[...,None]; g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)[...,None]
        o=g*np.array([1.75,1.25,.40],np.float32)+np.array([.10,.05,.005],np.float32); mm=((np.abs(x-1.25)<.31)&(np.abs(y-.72)<.6)).astype(np.float32)[...,None]; o=o+mm*np.array([.42,.36,.06],np.float32)
        dd=np.clip((g+(b-g)*1.5)*3.0,0,1); _r['im']=(np.clip(o*(1-d)+dd*d,0,1)*255).astype(np.uint8)
        L=np.zeros((1620,2880),np.uint8); gg=np.random.default_rng(5); P=[]
        for k in range(150):                                # light pulses that leave the chip on 45 degree paths
            s=gg.integers(0,4); a=gg.uniform(-1.6,1.6); p=np.array([(a,-1.75),(a,1.75),(-1.75,a),(1.75,a)][s]); o_=np.array([(0,-1),(0,1),(-1,0),(1,0)][s],float); q=[p]
            for j in range(4): q.append(q[-1]+o_*gg.uniform(.15,1.4)); dg=o_+np.array([-o_[1],o_[0]])*gg.choice([-1,1]); q.append(q[-1]+dg*gg.uniform(.08,.5))
            P.append((np.array(q)*CP+np.array(CC),gg.uniform(-.2,.6),gg.uniform(5,11)))
        _r['P']=P
    f=crop(_r['im'],CC[0],CC[1],w,ang=lerp(-4,0,min(1,t/.8))).astype(np.float32)/255
    L=np.zeros((H,W),np.uint8); s=W/w
    for q,t0,v in _r['P']:
        z=(q-np.array(CC))*s+np.array([W/2,H/2]); seg=np.linalg.norm(np.diff(q,axis=0),axis=1)/CP; cum=np.r_[0,np.cumsum(seg)]; h=(t-t0)*v
        if h<0: continue
        ts=np.linspace(max(0,h-1.5),min(cum[-1],h),24)
        if h-1.5>cum[-1]: continue
        pts=np.stack([np.interp(ts,cum,z[:,c]) for c in (0,1)],1); cv2.polylines(L,[np.round(pts*8).astype(np.int32)],False,235,max(1,int(2.2*s)),cv2.LINE_AA,3)
    l=L.astype(np.float32)/255; l=np.clip(l+cv2.GaussianBlur(l,(0,0),5)*1.2,0,1)[...,None]*pulse
    return f*(1-l)+l*np.array([1,.97,.86],np.float32)
def heat(i):
    t=i/FPS
    if t<.12: return shake(heatview(t),t,2,200,1)
    if t<1.75: return heatview(t)
    if t<2.0: return limecode(t-1.75,1)
    if t<2.3: return limecode(t-1.75,1,True)
    if t<3.1: s=t-2.3; return bloom(realchip(s,lerp(1050,1230,outc(s/.8))),.8,.3)
    if t<3.9:                                              # the rush: seven looks in 0.8 s
        j=int(round((t-3.1)*FPS)); u=j/FPS
        if j<4: return limecode(u+.2,6)
        if j<8: return shake(insideview(.75+u),t,31,60,.6)
        if j<11: return shake(heatview(1.1+u),t,32,120,.7)
        if j<14: return limecode(u,3,True)
        if j<17: return bloom(realchip(.5+u,620),.8,.3)
        if j<21: return shake(bloom(grade(frame('explode',30+j),.62,1.25),.8,.3),t,33,160,.6)
        return limecode(u,8)
    s=t-3.9; k=1-ease((s-.35)/.3); return bloom(realchip(s+.35,lerp(1900,2500,outc(s/.65)))*np.array([.75,.6,.5],np.float32)*k,.7,.4)
EDGE=[('reveal',0,54),('lid',0,54),('edge',2,62),('vent',0,48)]
def edges(i):
    n=0
    for k,(s,a,b) in enumerate(EDGE):
        if i<n+b-a: break
        n+=b-a
    j=i-n+a; f=bloom(grade(frame(s,j),.62,1.2),.86,.22 if s=='reveal' else .35)*(.72 if s=='lid' else 1); t=i/FPS
    T2=108/FPS                                             # words run across the last two shots
    f=term(f,'NO SCREEN',t,T2+.3,T2+1.65,x=588,seed=4); f=term(f,'JUST A WALL',t,T2+2.03,T2+3.27,seed=6)
    return f
def mark(f,t,cx=640,cy=312,s=30):
    """The ring of three leaves flickers for a second, then settles."""
    import math
    for k in range(3):
        g=rs(77,k,int(t*FPS)//2); v=0 if t<.12*k else (g.choice([0,.25,.6,1]) if t<1.05 else 1)
        if t>3.0: v=v*(1 if g.random()<.5 else 0)*(t<3.35)
        if v<=0: continue
        a=np.radians(90+120*k+np.linspace(0,100,40)); o=math.radians(34); p=np.r_[np.c_[np.cos(a),-np.sin(a)]*1.2,(np.c_[np.cos(a+o),-np.sin(a+o)]*.62)[::-1]]*s+np.array([cx,cy])
        L=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(L,[np.round(p*4).astype(np.int32)],255)
        l=cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255*v; f=f+l[...,None]*.94+cv2.resize(cv2.GaussianBlur(cv2.resize(l,(320,180),interpolation=cv2.INTER_AREA),(0,0),13),(W,H))[...,None]*.95
    return f
def close(i):
    t=i/FPS
    if i<160:
        f=grade(frame('front',i),.62,1.2); on=ease((t-3.86)/.25) if t>3.86 else (.5 if 3.55<t and np.mean(frame('front',i)[380:560,300:560])>95 else 0)
        f=bloom(f,.86-.16*on,.22+1.5*on,1.0+.9*on)
        if on>0:                                          # lens glow and a thin streak across the glass
            a=np.clip(frame('front',i).astype(np.float32).min(2)/255-.93,0,1)*14; a[:300]=0; a[620:]=0; a[:, :200]=0; a[:,760:]=0; s=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(a,0,1),(320,180),interpolation=cv2.INTER_AREA),(0,0),sigmaX=60,sigmaY=1.1),(W,H)); f=f+s[...,None]*np.array([1,.85,.72],np.float32)*1.5*on
        f=term(f,'NAME: TARROW_ONE',t,.4,2.0,seed=5); f=term(f,'LIGHT: 3000 LUMENS',t,2.15,3.5,seed=8,cps=20)
        if t<.10: f=shake(f,t,5,120,1)
        if t>5.2: f=f*(1-ease((t-5.2)/.14)) if t>5.24 else shake(f,t,9,200,1)
        return f
    t-=160/FPS; f=np.zeros((H,W,3),np.float32); t-=.25
    if t<0: return f
    f=mark(f,t); f=term(f,'SEE IT IN THE DARK',t,.55,3.0,y=404,size=26,adv=21,seed=2,cps=20); f=term(f,'TARROW.EXAMPLE',t,.95,3.1,y=440,size=26,adv=21,seed=12,cps=20); return f
MOVES={'boot':(boot,138),'xray':(xray,int(3.4*FPS)+42),'flight':(flight,126),'heat':(heat,136),'edges':(edges,sum(b-a for _,a,b in EDGE)),'close':(close,160+int(3.75*FPS))}
def one(a):
    m,i,out=a; cv2.setNumThreads(1); f=MOVES[m][0](i); cv2.imwrite(f'{out}/{i:04d}.png',u8(grain(f,i)),[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    m,out=sys.argv[1:3]; st=sys.argv[3] if len(sys.argv)>3 else '1'; os.makedirs(out,exist_ok=True); fr=[int(x) for x in st.split(',')] if ',' in st else range(0,MOVES[m][1],int(st))
    with ProcessPoolExecutor(3) as p: list(p.map(one,[(m,i,out) for i in fr]))
