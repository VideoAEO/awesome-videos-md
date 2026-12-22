"""Living Sketchbook: every move as a function of time. python3 anim.py <move> [frame times...]  or  render <move>"""
import sys,os,pickle,subprocess as sp; from sk import *; from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); CA=HERE+'/cache/'; FPS=30
_P={}
def RM(i,x,y,f=1,**k): return cv2.remap(i,np.asarray(x,np.float32),np.asarray(y,np.float32),f,**k)
def pg(n):
    if n not in _P: _P[n]=pickle.load(open(CA+n+'.pkl','rb'))
    return _P[n]
step=lambda t,k=3:int(t*FPS+1e-6)//k            # drawings change every 3rd frame, the camera every frame
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
NOISE=fbm(H,W,190,77); FINE=fbm(H,W,26,78,3); BRI=cv2.resize(fbm(H//6,W,9,79,2),(W,H))
def tint(im,m): return np.clip(im.astype(np.float32)*np.array(m,np.float32),0,255).astype(np.uint8)
def line_ink(bg,D,v,p=2.,soft=.02,fill=(250,244,230),dim=1.):
    A,C,T,cov=D['line'][v%2]
    if p<1.5: m=((cv2.erode(T,np.ones((9,9)))<p)&(cov>0)).astype(np.float32)
    else: m=(cov>0).astype(np.float32)
    m=cv2.GaussianBlur(m,(0,0),.7); b=over(bg,np.array(fill)*dim,m)
    C2=(C*(.35+.65*dim)).astype(np.uint8); return inkover(b,A,C2,T,p,soft)
def ink_page(n,v,p=2.,pl=2.,soft=.05,pap=None):
    D=pg(n); A,C,T=D['ink'][v%2]; im=inkover(D['paper'] if pap is None else pap,A,C,T,p,soft)
    return line_ink(im,D,v,pl) if pl>0 else im
def shift(l,dx=0,dy=0,rot=0,c=(870,790)):
    M=cv2.getRotationMatrix2D(c,rot,1); M[:,2]+=(dx,dy); return cv2.warpAffine(l,M,(W,H),flags=1,borderMode=cv2.BORDER_CONSTANT)
# ---------- painted worlds ----------
def w_boat(t):
    D=pg('boat');L=D['L'];k=step(t);v=k%3;s=k*.1
    im=cam(L['sky'][v][...,:3],960+8*s,540,1.03,out=(W,H))[0]; im=im.copy()
    sea=L['sea'][v]; m=xx+(7+9*(yy-600)/480)*np.sin(yy/13+s*2.6)*.8; my=yy+3*np.sin(xx/90+s*2+yy/40)
    im=lay(im,RM(sea,m,my,1,borderMode=cv2.BORDER_REPLICATE))
    r=L['refl'][v]; im=lay(im,RM(r,xx+14*np.sin(yy/9+s*3.4),yy,1))
    im=lay(im,shift(L['boat'][v],0,5*math.sin(s*1.9),1.5*math.sin(s*1.5+.6))); im=lay(im,L['post'][v])
    return im
def glow(im,x,y,r,col,a):
    x,y,r=int(x),int(y),int(r); x0,x1,y0,y1=max(0,x-r),min(im.shape[1],x+r),max(0,y-r),min(im.shape[0],y+r)
    if x1<=x0 or y1<=y0: return
    g=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.hypot(g[0]-y,g[1]-x)/r; m=np.clip(1-d,0,1)**2.2*a
    im[y0:y1,x0:x1]=np.clip(im[y0:y1,x0:x1]+m[...,None]*np.array(col,np.float32),0,255)
def w_light(t,on=1.,bulbs_t=9.,beam=None):
    D=pg('light');L=D['L'];k=step(t);v=k%3;s=k*.1
    im=L['sky'][v][...,:3].copy(); st=L['stars'][0].copy(); st[...,3]=(st[...,3]*(.45+.55*(np.sin(NOISE*90+s*3)>-.2))).astype(np.uint8); im=lay(im,st)
    if beam is not None:
        lx,ly=D['lamp']; f=np.zeros((H,W),np.float32)
        for a in (beam,beam+math.pi):
            th=np.arctan2(yy-ly,xx-lx); d=np.abs((th-a+math.pi)%(2*math.pi)-math.pi); R=np.hypot(xx-lx,yy-ly)
            f+=np.clip(1-d/.15,0,1)**.8*np.clip(1.05-R/1700,0,1)
        f*=.45+1.1*RM(FINE,np.abs(np.arctan2(yy-ly,xx-lx)*760+v*31)%(W-2),np.hypot(xx-lx,yy-ly)/7); im=over(im,(255,226,150),np.clip(f*.62*on,0,.8))
    dk=.34+.66*on
    for l in ('land','tower'): x=L[l][v].copy(); x[...,:3]=tint(x[...,:3],(dk,dk,min(1,dk*1.15))); im=lay(im,x)
    for l in ('lit','lamp'): x=L[l][v].copy(); x[...,:3]=tint(x[...,:3],[.3+.7*on]*3); im=lay(im,x)
    tw=L['tower'][v]; m=np.zeros((H,W),np.uint8)
    im=line_ink(im,D,k,fill=(214,222,236),dim=.45+.55*on)
    g=im.astype(np.float32); lx,ly=D['lamp']; glow(g,lx,ly,330,(255,190,90),.75*on*(1+.06*math.sin(s*7)))
    for i,(x,y) in enumerate(D['bulbs']):
        o=float(ss(0,.12,bulbs_t-i*.07)); 
        if o>0: glow(g,x,y,95,(255,196,96),.95*o); glow(g,x,y,26,(255,240,200),.9*o)
    return g.astype(np.uint8)
def w_wash(t,wind=1.):
    D=pg('wash');L=D['L'];k=step(t);v=k%3;s=k*.1
    im=lay(L['wall'][v][...,:3],L['shade'][0]); P=D['path']; ly=np.interp(xx[0],P[:,0],P[:,1])[None]
    h=np.clip((yy-ly)/330,0,1.4); sw=h**1.3*(26*np.sin(s*2.7+xx/210)+9*np.sin(s*5.3+xx/70))*wind
    c=RM(L['cloth'][v],xx+sw-10*h*wind,yy+7*h*np.sin(s*3.3+xx/120)*wind,1)
    sh=RM(c[...,3],xx-26,yy-20,1); im=over(im,(66,40,86),cv2.GaussianBlur(sh,(0,0),4)/255*.42)
    return line_ink(lay(im,c),D,k)
WIN=[(1300,378,34,36),(1380,374,34,36),(1188,340,24,24),(1184,396,32,56)]
VILL=np.random.default_rng(6).uniform((30,440),(470,500),(26,2))
def w_hill(t,day=0.):
    """day 0 = afternoon, 1 = dusk, 2 = night"""
    D=pg('hill');L=D['L'];k=step(t);v=k%3;s=k*.1; dr=lambda a:cam(a[v][...,:3],960+16*s,540,1.05,out=(W,H))[0]
    a,b=(L['sky'],D['dusk']) if day<1 else (D['dusk'],D['night']); f=float(np.clip(day if day<1 else day-1,0,1)); f=f*f*(3-2*f)
    sky=cv2.addWeighted(dr(a),1-f,dr(b),f,0)
    G=np.array([(1.04,1.0,.9),(.86,.56,.62),(.24,.32,.56)]); g=G[0]*(1-f)+G[1]*f if day<1 else G[1]*(1-f)+G[2]*f
    ld=L['land'][v]; al=ld[...,3:]/255.; col=ld[...,:3].astype(np.float32)*g.astype(np.float32)
    if day<1.2:   # cloud shadows and one warm patch of sun crossing the fields
        n=RM(NOISE,xx*.7-s*120+200,yy*1.5-300,1,borderMode=cv2.BORDER_REFLECT); m=ss(.50,.60,n+.05*FINE)*ss(520,600,yy)*(1-ss(.8,1.2,day))
        col*=1-.42*m[...,None].astype(np.float32)*np.array([1,.8,.45],np.float32)
    im=(sky*(1-al)+col*al).clip(0,255).astype(np.uint8)
    lum=[1,.8,.42][0]*(1-min(day,1))+.8*min(day,1) if day<1 else .8*(2-day)+.46*(day-1)
    fc=np.array((250,244,230))*(1 if day<1 else 1)*np.array([1,1-.06*min(day,1),1-.06*min(day,1)+.1*max(0,day-1)])
    im=line_ink(im,D,k,fill=fc,dim=lum)
    o=float(ss(1.25,1.6,day))
    if o>0:
        r=im.astype(np.float32)
        for i,(x,y,w,h) in enumerate(WIN):
            oo=float(ss(0,.12,day-1.3-i*.09))
            r[y:y+h,x:x+w]=r[y:y+h,x:x+w]*(1-oo)+np.array((255,206,112))*oo*(.86+.14*FINE[y:y+h,x:x+w,None]*2); glow(r,x+w/2,y+h/2,120,(255,150,50),.6*oo)
            r[y+h//2-1:y+h//2+2,x:x+w]*=(1-.6*oo); r[y:y+h,x+w//2-1:x+w//2+2]*=(1-.6*oo)
        for i,(x,y) in enumerate(VILL):
            oo=float(ss(0,.1,day-1.35-i*.018)); glow(r,x,y,16,(255,190,90),1.3*oo); r[int(y)-1:int(y)+2,int(x)-2:int(x)+3]=r[int(y)-1:int(y)+2,int(x)-2:int(x)+3]*(1-oo)+np.array((255,232,170))*oo
        im=r.clip(0,255).astype(np.uint8)
    return im
# ---------- on-screen pieces ----------
def pen(im,x,y,a=.62,ang=.34,sc=1.):
    """the soft shadow of a pen and hand, tip at (x,y) in screen pixels"""
    h,w=im.shape[:2]; m=np.zeros((h//4,w//4),np.uint8); c,s=math.cos(ang),math.sin(ang)
    P=lambda u,q:((x+(u*c-q*s)*sc)/4*16,(y+(u*s+q*c)*sc)/4*16); po=lambda L:np.array([P(*l) for l in L],np.int32)
    cv2.fillPoly(m,[po([(0,0),(60,-16),(260,-26),(620,-48),(620,62),(260,34),(60,18)])],255,cv2.LINE_AA,4)
    for u,q,r in ((330,64,56),(400,92,74),(480,128,102),(620,190,170),(800,250,230)): cv2.circle(m,tuple(int(v/16) for v in P(u,q)),int(r*sc/4),255,-1,cv2.LINE_AA)
    Y,X=np.mgrid[0:h//4,0:w//4].astype(np.float32); d=np.hypot(X-x/4,Y-y/4)*4/sc; o=m.astype(np.float32); b0=cv2.GaussianBlur(o,(0,0),.8)
    for lo,hi,sg in ((20,130,2.2),(130,330,5.5),(330,700,10)): f=ss(lo,hi,d).astype(np.float32); b0=b0*(1-f)+cv2.GaussianBlur(o,(0,0),sg)*f
    m=cv2.resize(b0,(w,h),interpolation=cv2.INTER_CUBIC)/255*a
    return over(im,(44,46,60),np.clip(m,0,1))
def vig(im,a=.28):
    h,w=im.shape[:2]; k=(h,w,a)
    if k not in _P: y,x=np.mgrid[0:h,0:w]; _P[k]=(1-a*np.clip(np.hypot((x-w/2)/w,(y-h/2)/h)*1.5-.25,0,1)**1.6).astype(np.float32)[...,None]
    return (im*_P[k]).astype(np.uint8)
def zblur(im,cx,cy,amt,n=8,rot=0,dx=0,dy=0):
    """zoom / whip blur"""
    if amt<=0 and not(dx or dy): return im
    h,w=im.shape[0]//2,im.shape[1]//2; sm=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); cx/=2;cy/=2;dx/=2;dy/=2; o=np.zeros((h,w,3),np.float32); n=int(np.clip((amt*640+math.hypot(dx,dy))/3,10,44))
    for i in range(n):
        f=(i/(n-1)-.5); z=1+amt*f; M=np.float32([[z,0,cx-z*cx+dx*f],[0,z,cy-z*cy+dy*f]]); o+=cv2.warpAffine(sm,M,(w,h),flags=1,borderMode=cv2.BORDER_REFLECT)
    return cv2.resize((o/n).astype(np.uint8),(w*2,h*2),interpolation=1)
def at(P,u):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; return np.array([np.interp(u*L[-1],L,P[:,0]),np.interp(u*L[-1],L,P[:,1])])
lerp=lambda a,b,f:a+(b-a)*f
# ---------- 1 draw ----------
def m_draw(t):
    D=pg('boat'); k=step(t,2); path=np.vstack([curve([(250,586),(360,618),(466,588)]),curve([(250,626),(360,658),(466,628)]),curve([(250,666),(360,698),(456,668)]),D['path']])
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(path,axis=0).T))]; u0=L[-len(D['path'])]/L[-1]; u=float(np.interp(t,[.3,1.1,2.0],[u0,u0+.36*(1-u0),1]))
    dist=u*L[-1]; tip=at(path,u); loops=[L[i] for i in (14*2,14*4+1,14*6+2)]
    A,C,T,cov=D['line'][k%2]; T=np.where((T<.168)|(xx<470),1.5,T).astype(np.float32); D=dict(D,line=[(A,C,T,cov)]*len(D['line'])); Pp=D['path']; rem=dist-L[-len(Pp)]
    pl=.17*min(1,dist/L[-len(Pp)]) if rem<0 else .17+.75*rem/(L[-1]-L[-len(Pp)])
    q=float(np.interp(t,[1.95,3.15],[0,1])); pap=D['paper']
    im=pap
    if q>0: im=ink_page('boat',k,q*1.05,-1)
    if t>.35: im=line_ink(im,D,k,pl if u<1 else 2.,.015,fill=(248,243,228))
    z=float(np.interp(t,[0,.35,1.2,1.95],[2.5,2.45,2.15,1.55])); f=float(eio((t-1.9)/1.0)); cx,cy=lerp(tip[0]-40*(1-f),900,f),lerp(tip[1]-10,520,f)
    if t<.6: cx,cy=lerp(420,cx,ss(.3,.6,t)),lerp(600,cy,ss(.3,.6,t))
    z=lerp(z,1.13,f)-.012*max(0,t-2.9); r=lerp(-.09,-.035,f); fr,M=cam(im,cx,cy,z,r)
    b=float(np.interp(t,[1.9,2.25,2.8],[0,.16,0])); bl=zblur(fr,640,360,b)
    if b>.01:
        a=cam((cov>0).astype(np.uint8)*255,cx,cy,z,r)[0]/255.; bl=over(bl,fr,cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2))
    if t<3.25:
        tp=M@np.array([*tip,1])
        if u>=1: g=(t-1.95); tp=np.array([640+330*math.sin(g*9),340+190*math.cos(g*7.3)+g*70])
        off=600*(1-ss(.1,.38,t))+900*ss(2.9,3.25,t); bl=pen(bl,tp[0]+off,tp[1]+off*.3,sc=1.15)
    return vig(bl,.16)
# ---------- 2 bloom ----------
def bmap():
    if 'bm' not in _P: d=np.hypot(xx-1420,(yy-480)*1.25)/1650; _P['bm']=wipe_map(d+.10*(NOISE-.5),.5,3,54,230,.045)
    return _P['bm']
def m_bloom(t):
    D=pg('boat');k=step(t); p=float(np.interp(t,[.25,1.95],[-.1,1.3])); im=ink_page('boat',k,2.,-1)
    if p>-.1:
        pt=w_boat(t); T=bmap(); a=ss(0,.02,p-T).astype(np.float32); c=ss(.05,.24,p-T).astype(np.float32)
        gray=pt.mean(2,keepdims=True)*.32+np.array([150,150,146]); pt=(gray*(1-c[...,None])+pt*c[...,None]); im=over(im,pt,a)
    im=line_ink(im,D,k); f=float(eio((t-1.1)/2.9)); 
    return vig(cam(im,lerp(900,975,f),lerp(520,540,f),lerp(1.115,1.03,f)+.36*float(ss(.2,1.4,t)*(1-ss(1.4,3.4,t))),lerp(-.035,.012,f))[0],.22)
# ---------- 3 burn ----------
def m_burn(t):
    D=pg('light');k=step(t); lx,ly=D['lamp']; q=float(np.interp(t,[0,1.0],[.02,1.1])); im=ink_page('light',k,q,float(np.interp(t,[0,.55],[.0,1.0])) if t<.6 else 2.)
    dim=float(ss(1.05,1.35,t)); im=tint(im,[1-.42*dim,1-.38*dim,1-.34*dim]); g=im.astype(np.float32); glow(g,lx,ly,260,(150,140,100),dim*(1-ss(1.7,2.,t))*1.1); im=g.clip(0,255).astype(np.uint8)
    R=float(np.interp(t,[1.35,1.7,2.55],[0,70,2300])) if t<1.7 else 70+2200*((t-1.7)/.9)**2.2
    if t>1.35:
        d=np.hypot(xx-lx,yy-ly)*(1+.0)+ (NOISE-.5)*(60+R*.95)+(FINE-.5)*46-R       # <0 is burnt away
        on=float(ss(2.45,2.8,t)); nt=w_light(t,on=on,bulbs_t=t-2.95,beam=-.5+(t-2.4)*.42)
        sc=np.exp(-np.clip(d,0,None)/20)*.9; im=over(im,(96,58,26),sc.astype(np.float32)*(d>0)); im=over(im,(18,12,14),ss(9,1,d).astype(np.float32) if False else np.clip((9-d)/8,0,1).astype(np.float32))
        im=over(im,nt,np.clip(-d/2.5,0,1).astype(np.float32)); em=np.exp(-((d-2.5)/2.6)**2)*(np.roll(FINE,k*17,1)>.5); im=over(im,(255,176,52),np.clip(em*1.3,0,1).astype(np.float32))
        im=line_ink(im,D,k,dim=1) if t<1.4 else im
    f=float(eio((t-2.2)/2.4)); z=lerp(1.42,1.05,f)+.10*float(1-eo(t/1.0)); 
    return vig(cam(im,lerp(lx+40,975,f),lerp(ly+250,540,f),z,lerp(.05,-.02,f))[0],.3)
# ---------- 4 brush away ----------
def emap():
    if 'em' not in _P: d=.62*(1-xx/W)+.38*(yy/H); _P['em']=wipe_map(d+.12*(NOISE-.5),2.45,9,40,170,.03)
    return _P['em']
def m_erase(t):
    D=pg('wash');k=step(t) if t<3.1 else 31+int((t-3.1)*30)//8; im=w_wash(t,1-.75*float(ss(1.6,2.6,t))); p=float(np.interp(t,[1.5,3.1],[-.06,1.12]))
    if p>-.05: im=over(im,ink_page('wash',k,2.,-1),ss(0,.012,p-emap()).astype(np.float32)); im=line_ink(im,D,k)
    f=float(eio(t/3.9)); fr=cam(im,lerp(1230,960,f),lerp(560,548,f),lerp(1.45,1.055,f),lerp(-.03,.02,f))[0]
    return vig(fr,.22)
# ---------- 5 rip, then day to night ----------
def m_dusk(t):
    k=step(t); day=float(np.interp(t,[1.3,2.5,2.9,4.0],[0,1,1.05,2])); im=w_hill(t,day); f=float(eio((t-.8)/3.6)); C=(lerp(860,1010,f),lerp(600,448,f),lerp(1.12,1.28,f),lerp(-.02,.015,f))
    fr=cam(im,*C)[0]
    if t<1.35:
        pg_=cam(ink_page('hill',0 if t<.5 else k),*C)[0]; e=float(np.clip((t-.52)/.75,0,1)); h,w=720,1280
        if 'rip' not in _P: _P['rip']=tear_edge(1500,7,4)
        Y,X=np.mgrid[0:h,0:w].astype(np.float32); s=X-(980-Y*.55)+_P['rip'][Y.astype(int)]        # the tear line, top right to bottom left
        run=float(np.clip((t-.25)/.32,0,1)); out=fr
        for sg in (-1,1):
            o=eio(e)*760; dx,dy,ro=sg*o,sg*o*.28,sg*float(eio(e))*.16
            R=cv2.getRotationMatrix2D((w/2+sg*400,h*1.1),-math.degrees(ro),1); R[:,2]+=(dx,dy)
            m=np.where(Y<run*h*1.1,np.clip(sg*s-3,0,1),(sg*s>=-1).astype(np.float32)).astype(np.float32); rim=np.clip(1-(sg*s)/(9+5*FINE[:h,:w]*2),0,1)*(Y<run*h*1.1)
            pc=over(pg_,(252,250,244),rim.astype(np.float32)); pc=cv2.warpAffine(pc,R,(w,h)); a=cv2.warpAffine(m.astype(np.float32),R,(w,h))
            shd=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,10],[0,1,16]]),(w,h)),(0,0),14); out=over(out,(20,16,30),shd*.5*min(1,e*6)); out=over(out,pc,a)
        fr=out if run>0 else pg_
    return vig(fr,.22)
# ---------- mural ----------
MW,MH,MS=2560,1440,.94
STR=[('boat',240,985),('light',655,1160),('wash',345,900),('hill',610,1480)]
def ycross(n,x):
    P=pg(n)['path']; 
    if n=='hill': i=np.argmin(np.hypot(P[:,0]-(x+6),P[:,1]-596)); return P[i,1]
    i=np.argmin(abs(P[:,0]-x)); return P[i,1]
def mural():
    if 'mu' in _P: return _P['mu']
    if os.path.exists(CA+'mural.pkl'): _P['mu']=pickle.load(open(CA+'mural.pkl','rb')); return _P['mu']
    X=26.; Y=6.; S=[];path=[]
    for i,(n,a,b) in enumerate(STR):
        if i: Y=yo+ycross(STR[i-1][0],STR[i-1][2])*MS-ycross(n,a)*MS
        S.append([n,a,b,X,Y]); yo=Y; X+=(b-a)*MS-10
    y0=min(s[4] for s in S); sh=(MH-(max(s[4] for s in S)-y0+H*MS))/2-y0; 
    for s in S: s[4]+=sh
    out=[]; r=np.random.default_rng(3)
    for i,(n,a,b,X,Y) in enumerate(S):
        M=np.float32([[MS,0,X-a*MS],[0,MS,Y]]); g=lambda im,f=1:cv2.warpAffine(im,M,(MW,MH),flags=f)
        yv=np.arange(MH); sl=(yv-MH/2)/MH; le=X+tear_edge(MH,5,20+i)+(-70 if i in(1,3) else 50)*sl*(i>0); re=X+(b-a)*MS+tear_edge(MH,5,30+i)+18
        te=Y+14+tear_edge(MW,3,40+i); be=Y+H*MS-14+tear_edge(MW,3,50+i); gy,gx=np.mgrid[0:MH,0:MW].astype(np.float32)
        d=np.minimum(np.minimum(gx-le[:,None],re[:,None]-gx),np.minimum(gy-te[None],be[None]-gy)); m=np.clip(d,0,1); rim=np.clip(1-d/7,0,1)
        inks=[over(g(ink_page(n,v)),(255,253,246),rim*.9) for v in (0,1)]
        pt={'boat':lambda:w_boat(1.),'light':lambda:w_light(1.,beam=-.12),'wash':lambda:w_wash(.8),'hill':lambda:w_hill(1.,1.0)}[n](); pt=over(g(pt),(255,250,240),rim*.9)
        A,C,T,cov=pg(n)['line'][0]; ln=line_ink(np.zeros((H,W,3),np.uint8)+240,pg(n),0); la=g((cov>0).astype(np.float32))*m
        P=pg(n)['path']; P=P[(P[:,0]>=a-3)&(P[:,0]<=b+3)] if n!='hill' else P[np.argmin(np.hypot(P[:,0]-a,P[:,1]-596)):]
        path.append(P*MS+[X-a*MS,Y]); out.append(dict(n=n,m=m,ink=inks,paint=pt,line=g(ln),la=la,X=X,Y=Y,w=(b-a)*MS))
    D=dict(s=out,path=np.vstack(path)); lay_=lambda key:None
    for key in ('ink','paint'):
        im=np.zeros((MH,MW,3),np.uint8); al=np.zeros((MH,MW),np.float32); im[:]=(238,230,208)
        for s in out:
            sd=cv2.GaussianBlur(s['m'],(0,0),9); im=over(im,(40,30,30),np.roll(sd,(8,8),(0,1))*.4*al if al.any() else sd*0); im=over(im,s['ink'][0] if key=='ink' else s['paint'],s['m']); al=np.maximum(al,s['m'])
        D[key]=im; D['al']=al
    l=np.zeros((MH,MW,3),np.uint8); la=np.zeros((MH,MW),np.float32)
    for s in out: l=np.where(s['m'][...,None]>.5,s['line'],l); la=np.where(s['m']>.5,s['la'],la)
    # the lighthouse deck carries the line across, so it never breaks during the run
    pl=np.zeros((MH,MW),np.uint8); cv2.fillPoly(pl,[np.int32([(794,683),(962,662),(970,668),(940,693),(806,705)])],255,cv2.LINE_AA); pl=pl/255.
    l=over(l,D['ink'],pl.astype(np.float32)); la=np.maximum(la,pl).astype(np.float32)
    D['line']=l; D['la']=la; pickle.dump(D,open(CA+'mural.pkl','wb'),4); _P['mu']=D; return D
def band(): S=mural()['s']; return max(q['Y'] for q in S)+26,min(q['Y'] for q in S)+H*MS-26
def desk():
    if 'dk' not in _P:
        g=cv2.resize(fbm(240,MW,60,5),(MW,MH)); g2=cv2.resize(fbm(MH//2,MW//40,6,6),(MW,MH)); y=np.mgrid[0:MH,0:MW].astype(np.float32); pl=(np.abs((y[0]%360)-1.5)<2.5)
        im=np.array([52,36,28],np.float32)*(.55+.7*g[...,None]+.25*g2[...,None]); im[pl]*=.45; _P['dk']=im.clip(0,255).astype(np.uint8)
        d=np.hypot((y[1]-1180)/1500,(y[0]-560)/1000); _P['sp']=np.clip(1.10-.72*d,.2,1.08).astype(np.float32)
    return _P['dk'],_P['sp']
WORDS=[('the',0,.60,.84,1.86),('long',1,.66,.88,2.2),('way',2,.50,.88,2.62),('home',3,.30,.24,2.95)]      # page, position in the band all pages share, start
def word(w):
    if w not in _P:
        f=ImageFont.truetype(HERE+'/fonts/EduNSWACTFoundation.ttf',150); b=f.getbbox(w); im=Image.new('L',(b[2]+70,250)); ImageDraw.Draw(im).text((30,10),w,font=f,fill=255); m=np.array(im,np.float32)/255; h,ww=m.shape
        sl=tear_edge(ww+60,2.2,len(w)+9); _P[w]=(m,ww)
    return _P[w]
def slips(im,t,static=False):
    """word slips: a scrap of paper with a strip of tape, the word written on by the pen"""
    tip=None
    S=mural()['s']; ya,yb=band()
    for i,(w,p,fx,fy,t0) in enumerate(WORDS):
        x=S[p]['X']+S[p]['w']*fx-130; y=ya+(yb-ya)*fy
        m,ww=word(w); h=m.shape[0]; e=1 if static else float(eo((t-t0+.42)/.22))
        if e<=0: continue
        pw,ph=ww+50,h+16; gy,gx=np.mgrid[0:ph,0:pw].astype(np.float32); d=np.minimum(np.minimum(gx-8-tear_edge(ph,2.,i+60)[:,None],pw-9-gx+tear_edge(ph,2.,i+70)[:,None]),np.minimum(gy-8+tear_edge(pw,2.,i+80)[None],ph-9-gy-tear_edge(pw,2.,i+90)[None]))
        a=np.clip(d,0,1); c=paper('graph' if i%2==0 else 'ruled',i+90,h=ph,w=pw); c=over(c,(255,254,250),np.clip(1-d/5,0,1)*.9)
        q=1. if static else float(np.clip((t-t0)/(.085*len(w)),0,1)); X=np.mgrid[0:h,0:ww][1]; s=np.clip((q*(ww+20)-X)/6,0,1)*m; c[8:8+h,25:25+ww]=over(c[8:8+h,25:25+ww],(34,56,150),s*.95)
        rot=[-4,3,-3,4][i]; z=1+.5*(1-e); M=cv2.getRotationMatrix2D((pw/2,ph/2),rot,z); M[:,2]+=(x-pw/2+130,y-ph/2)
        A=cv2.warpAffine(a,M,(MW,MH))*min(1,e*8); sh=cv2.GaussianBlur(np.roll(A[::4,::4],(3,3),(0,1)),(0,0),3); im=over(im,(30,24,30),cv2.resize(sh,(MW,MH))*.4); im=over(im,cv2.warpAffine(c,M,(MW,MH)),A)
        tp=np.zeros_like(a); tp[0:26,pw//2-60:pw//2+60]=1; M2=M.copy(); M2[:,2]+=(0,-10*1); im=over(im,(226,206,150),cv2.warpAffine(tp,M2,(MW,MH))*.72*min(1,e*8))
        if t>=t0 and q<1 and not static: tip=M@np.array([25+30+q*(ww-50),8+100+34*math.sin(q*len(w)*7),1])
    return im,tip
DROP=[(.0,-900,300,-.5),(.28,200,-1300,.35),(.56,-150,1350,-.4),(.84,1500,-250,.45)]
def m_join(t):
    D=mural(); dk,spt=desk(); k=step(t)
    if t<3.45:
        im=dk
        for i,s in enumerate(D['s']):
            t0,dx,dy,ro=DROP[i]; e=float(eo((t-t0)/.55)); g=0 if t>1.75 else 1-float(eio((t-1.45)/.3))
            if t<t0: continue
            ox,oy=[(-26,-34),(-8,30),(14,-30),(34,26)][i]; r=ro*(1-e)+[.035,-.04,.03,-.035][i]*g; M=cv2.getRotationMatrix2D((s['X']+s['w']/2,MH/2),math.degrees(r),1); M[:,2]+=(dx*(1-e)+ox*g*1.5,dy*(1-e)+oy*g)
            mv=(1-e)>.002 or g>0; wp=(lambda a:cv2.warpAffine(a,M,(MW,MH))) if mv else (lambda a:a)
            m=wp(s['m']); sh=cv2.GaussianBlur(np.roll(m[::4,::4],(4+int(20*(1-e)),4+int(20*(1-e))),(0,1)),(0,0),3+8*(1-e)); im=over(im,(8,5,6),cv2.resize(sh,(MW,MH))*.55); im=over(im,wp(s['ink'][k%2]),m)
        im,tip=slips(im,t); im=(im*spt[...,None]*np.array([1,.93,.78],np.float32)).clip(0,255).astype(np.uint8)
        f=float(eio((t-1.2)/2.)); C=(lerp(1160,1280,f),lerp(700,720,f),lerp(.90,.755,f),lerp(-.05,0,f)); C=(C[0],C[1],C[2],C[3]); fr,M=cam(im,*C)
        if tip is not None: p=M@np.array([*tip,1]); fr=pen(fr,p[0],p[1],a=.7,sc=.8)
        return vig(fr,.45)
    # run along the line: the background smears, the line stays sharp, paint floods in behind it
    u=float(eio((t-3.45)/2.0)); P=D['path']; tp=at(P,min(1,u)); z=(.755+1.15*math.sin(math.pi*min(1,u))**.8)
    f=float(ss(.0,.16,u)*(1-ss(.8,1,u))); cx,cy=lerp(1280,tp[0],f),lerp(720,tp[1],f); a2=at(P,min(1,u+.02)); v=(a2-tp); r=-float(np.clip(math.atan2(v[1],v[0]),-.5,.5))*.35*f
    X=np.arange(MW,dtype=np.float32)[None]; pm=np.clip((tp[0]+40+1100*float(ss(5.15,5.8,t))-X)/160+ (NOISE[0:1,:1]*0),0,1)
    ink_=(D['ink']*np.array([1,.94,.8],np.float32)*spt[...,None]).clip(0,255).astype(np.uint8) if 'im' not in _P else _P['im']; _P['im']=ink_
    e=float(np.clip((t-5.75)/.5,0,1)); im=over(ink_,D['paint'],np.broadcast_to(pm*(1-0*e),(MH,MW)).astype(np.float32)); im=over(dk//3,im,np.maximum(D['al'],float(ss(.3,1.,f))))
    im,_=slips(im,9,True); w_=float(ss(3.45,3.8,t))
    if w_<1:            # carry the lamp-lit desk over from the first half so nothing jumps
        if 'od' not in _P: sd=cv2.GaussianBlur(np.roll(D['al'],(4,4),(0,1)),(0,0),12); o_=over(over(dk,(8,5,6),sd*.55),D['ink'],D['al']); o_,_=slips(o_,9,True); _P['od']=(o_*spt[...,None]*np.array([1,.93,.78],np.float32)).clip(0,255).astype(np.uint8)
        im=cv2.addWeighted(_P['od'],1-w_,im,w_,0)
    fr,M=cam(im,cx,cy,z,r); sp_=f*(1 if u<1 else 0); q=M[:,:2]@v; q=q/max(1e-6,np.hypot(*q))
    if sp_>.02: fr=zblur(fr,640,360,.10*sp_,9,dx=q[0]*230*sp_,dy=q[1]*230*sp_)
    la=cam(D['la'],cx,cy,z,r)[0]; ln=cam(D['line'],cx,cy,z,r)[0]
    if 'cv' not in _P: _P['cv']=(255-(slips(np.zeros((MH,MW,3),np.uint8)+255,9,True)[0].astype(int)-slips(np.zeros((MH,MW,3),np.uint8),9,True)[0]).max(2)).clip(0,255).astype(np.uint8)
    if f<1: la=la*(1-cam(np.where(_P['cv']>200,_P['cv'],0).astype(np.uint8),cx,cy,z,r)[0]/255.*(1-f)).astype(np.float32)
    fr=over(fr,ln,la*w_)
    fl=float(np.exp(-((t-5.5)/.12)**2)); 
    if fl>.02: fr=np.clip(fr+(cam((D['al']*255).astype(np.uint8),cx,cy,z,r)[0]/255.)[...,None]*fl*34*np.array([1,.93,.75]),0,255).astype(np.uint8)
    return vig(fr,.32)
# ---------- 7 folding book, end title ----------
def bookstrip():
    if 'bk' not in _P:
        D=mural(); ims=[]; ya,yb=[int(v) for v in band()]; yb=min(MH,yb+95); ya=max(0,ya-25); q=D['s'][-1]; x1=int(q['X']+q['w'])
        for key in ('ink','paint'): im,_=slips(over(D[key],D['line'],D['la']) if key=='paint' else D[key],9,True); im=over(im,(238,230,208),1-D['al']); ims.append(im[ya:yb,30:x1])
        _P['bk']=ims+[D['line'][ya:yb,30:x1],D['la'][ya:yb,30:x1]]
    return _P['bk']
def m_book(t):
    ink_,pt,ln,la=bookstrip(); h,w=ink_.shape[:2]; n=8; pw=w/n; k=step(t); e=float(eo((t-.1)/1.7)); th=math.radians(lerp(86,31+2*math.sin(t*.9),e)); f=1500.; o=float(ss(.8,1.9,t)); fk=1+.03*math.sin(k*2.1)+.02*math.sin(k*5.3)
    yaw=lerp(-.30,.10,float(eio(t/5))); pit=.17; dist=lerp(3500,2800,float(eio(t/4.6)))
    def pj(P):
        P=np.array(P,float); x=P[:,0]*math.cos(yaw)+P[:,2]*math.sin(yaw); z=-P[:,0]*math.sin(yaw)+P[:,2]*math.cos(yaw); y=P[:,1]; y2=y*math.cos(pit)-z*math.sin(pit); z2=y*math.sin(pit)+z*math.cos(pit); return np.c_[640+f*x/(z2+dist),(372+f*y2/(z2+dist))]
    if 'tb' not in _P:
        Y,X=np.mgrid[0:720,0:1280].astype(np.float32); g=cv2.resize(fbm(160,1280,40,8),(1280,720)); b=np.zeros((720,1280,3),np.float32)+np.array([20,17,24]); ho=300; d=np.clip((Y-ho)/420,0,1); wd=np.array([92,56,34],np.float32)*(.5+.55*g[...,None])*(.45+.75*d[...,None]); b=np.where((Y>ho)[...,None],wd,b)
        r=np.random.default_rng(4); bk=np.zeros_like(b)
        for i in range(24): cv2.circle(bk,(int(r.uniform(0,1280)),int(r.uniform(30,270))),int(r.uniform(10,34)),tuple(float(v) for v in np.array([(255,170,80),(255,120,60),(120,150,220)][i%3])*r.uniform(.08,.3)),-1,cv2.LINE_AA)
        b=np.maximum(b,b+cv2.GaussianBlur(bk,(0,0),3)); _P['tb']=cv2.GaussianBlur(b,(0,0),5); _P['pool']=np.exp(-(((X-640)/560)**2+((Y-560)/150)**2)).astype(np.float32)[...,None]
    im=_P['tb']*(.5+.5*o*fk)+_P['pool']*np.array([255,150,66])*(.10+.62*o*fk)
    V=[];x=-n*pw*math.cos(th)/2
    for i in range(n+1): V.append((x,(pw*math.sin(th)/2)*(1 if i%2 else -1))); x+=pw*math.cos(th)
    hh=h/2; order=sorted(range(n),key=lambda i:-(V[i][1]+V[i+1][1])/2+abs(i-n/2)*0)
    # shadow on the table
    sh=np.zeros((720,1280),np.uint8); base=pj([(a,hh,b) for a,b in V]); off=pj([(a*1.03,hh,b-330) for a,b in V]); cv2.fillPoly(sh,[np.vstack([base,off[::-1]]).astype(np.int32)],255); im*=1-(cv2.GaussianBlur(sh,(0,0),16)/255*.5)[...,None]; ct=np.zeros((720,1280),np.uint8); cv2.polylines(ct,[base.astype(np.int32)],False,255,14,cv2.LINE_AA); im*=1-(cv2.GaussianBlur(ct,(0,0),7)/255*.8)[...,None]
    for i in order:
        (xa,za),(xb,zb)=V[i],V[i+1]; q=pj([(xa,-hh,za),(xb,-hh,zb),(xb,hh,zb),(xa,hh,za)]); 
        s0=np.float32([[i*pw,0],[(i+1)*pw,0],[(i+1)*pw,h],[i*pw,h]]); M=cv2.getPerspectiveTransform(s0,np.float32(q)); 
        x0,x1=int(i*pw),int((i+1)*pw); src=ink_ if i>=n*float(ss(1.9,3.3,t))*1.02 else pt; c=np.zeros((720,1280,3),np.uint8)
        c=cv2.warpPerspective(src,M,(1280,720),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        m=np.zeros((720,1280),np.uint8); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4); m=(m/255.)[...,None]
        lit=(.92 if i%2 else .62); Y,X=np.mgrid[0:720,0:1280].astype(np.float32); cxs=q[:,0].mean(); g=np.exp(-((X-640)/520)**2-((Y-430)/330)**2)[...,None]
        amb=np.array([.86,.80,.84])*lit; warm=np.array([1.32,1.02,.70])*(.44+.52*g)*(.86 if i%2 else 1.05)*fk
        c=c*(amb*(1-o)+warm*o)
        lp=cv2.warpPerspective(la,M,(1280,720),flags=1)[...,None]; run=float(np.interp(t,[2.2,3.9],[-.1,1.1])); gl=np.clip((run*w-0)/w*1280-(X-0)+0,0,60)[...,None]/60; c=c+lp*gl*np.array([95,72,36])*o
        im=im*(1-m)+c*m
    if o>0: im=im+cv2.GaussianBlur(np.clip(im-185,0,255).astype(np.float32),(0,0),14)*.45*o
    fd=float(ss(4.7,5.2,t)); return vig((im.clip(0,255)*(1-fd)).astype(np.uint8),.4)
def m_end(t):
    im=np.zeros((720,1280,3),np.uint8); f=ImageFont.truetype(HERE+'/fonts/EduNSWACTFoundation.ttf',84)
    p=Image.new('L',(1280,720)); d=ImageDraw.Draw(p); tx='the long way home'; w=d.textlength(tx,font=f); d.text((640-w/2,300),tx,font=f,fill=255); m=np.array(p,np.float32)/255
    X=np.mgrid[0:720,0:1280][1]; q=(t-.15)/1.25; s=np.clip((640-w/2-10+q*(w+40)-X)/8,0,1)*m*(1-float(ss(2.3,2.7,t))); im=over(im,(238,234,222),s.astype(np.float32))
    L=curve([(400,452),(520,470),(640,452),(760,436),(880,456)],20); n=int(np.clip((t-1.3)/.5,0,1)*len(L)); 
    if n>1: cv2.polylines(im,[np.round(L[:n]*16).astype(np.int32)],False,tuple(int(v*(1-float(ss(2.3,2.7,t)))) for v in (206,60,60)),3,cv2.LINE_AA,4)
    return im
MOVES=dict(draw=(m_draw,4.1),bloom=(m_bloom,4.4),burn=(m_burn,5.0),erase=(m_erase,4.2),dusk=(m_dusk,4.9),join=(m_join,6.6),book=(m_book,5.2),end=(m_end,2.8))
def rd(m,d,a,s):
    import time; f,D=MOVES[m]; os.makedirs(d,exist_ok=True)
    for i in range(a,int(D*FPS+.5),s): cv2.imwrite(f'{d}/{i:04d}.png',f(i/FPS)[...,::-1],[16,1])
if __name__=='__main__':
    if sys.argv[1]=='render': rd(sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
    elif sys.argv[1]=='mural': mural()
    else:
        import time; m=sys.argv[1]; F=[]
        for t in sys.argv[2:]:
            z=time.time(); a=cv2.resize(MOVES[m][0](float(t)),(800,450),interpolation=3); print(t,round(time.time()-z,2)); cv2.putText(a,t,(6,20),0,.6,(255,60,60),2); F.append(a)
        while len(F)%2: F.append(F[0]*0)
        cv2.imwrite(f'check-{m}.jpg',np.vstack([np.hstack(F[i:i+2]) for i in range(0,len(F),2)])[...,::-1],[1,86])
