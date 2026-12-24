"""The seven scenes. Each has art(t, f) -> Canvas, drawn 12 times a second, and ui(a, t), clean cards drawn 24 times a second."""
import numpy as np, cv2, functools
from draw import *
WHT=(250,249,249); I3=np.eye(3)
FLAT=Cam((0,0,1600),(0,0,0),1600)                       # world units = pixels from the centre, y up
w=lambda x,y,z=0.: np.array([x-W/2,H/2-y,z],float)       # screen spot -> world
def bez(p0,p1,p2,u): u=np.asarray(u)[...,None]; return (1-u)**2*np.array(p0,float)+2*u*(1-u)*np.array(p1,float)+u*u*np.array(p2,float)
def loops(x,y,s,n=3,rot=0,sx=1.): t=np.linspace(0,n*2*np.pi,n*22); return np.stack([x+(t/6.28-n/2)*s*sx+np.cos(t+rot)*s*.6,y+np.sin(t+rot)*s],1)
# ---------- 1 steps
STEPS=4.
def shadow(c,cam,prof,pos,size,R,depth,L,t='dark',shade=.62):
    p=np.array(prof); n=len(p); k=np.array([size]*3) if np.isscalar(size) else np.array(size); A=np.c_[p,np.full(n,depth/2)]*k@R.T+pos; B=np.c_[p,np.full(n,-depth/2)]*k@R.T+pos
    g=lambda P:P-np.outer(P[:,1]/L[1],L); a,b=g(A),g(B); P=[cam.clip(a),cam.clip(b)]+[cam.clip(np.array([a[i-1],a[i],b[i],b[i-1]])) for i in range(n)]; P=[q for q in P if q is not None]
    if P: c.poly(P,t,cam.M(np.array([-9,0,-9.]),np.array([1,0,0.]),np.array([0,0,1.]),62),.8,shade=shade)
def steps(t,f):
    b=f//2
    if t<2.1:
        u=t/2.1; e=eout(u,1.7); c=Canvas('concrete',b,ox=int(40*u),scale=1.1)
        c.poly(np.array([[0,0],[W,0],[W,H],[0,H]]),'concrete',rough=0,shade=((0,100,1.12),(1700,900,.78)),scale=2.6)
        cam=Cam((5.0-2.6*e,5.2+1.3*e,4.6-1.0*e),(-1.1+.5*e,2.3+.75*e,-4.6),1250)
        gd=cam.clip(np.array([[-30,0,12],[30,0,12],[30,0,-14.],[-30,0,-14.]])); c.poly(gd,'concrete',rough=0,shade=((300,1080,.98),(1500,300,.7)),scale=2.2)
        L=np.array([.62,-1.,-.12])
        for i in range(9): shadow(c,cam,BOX,np.array([-3.8,(i+1)*.31,-i*1.25]),(12,(i+1)*.62,1.25),I3,1.,L,shade=.72)
        for i in range(8,-1,-1):
            x1=2.2; ys=(i+1)*.62; solid(c,cam,BOX,(x1-6,ys/2-.02,-i*1.25),(12,ys,1.25),None,1.,front='ink' if i%2 else 'char',side='greyw',top='marble',tk=88,rough=1.3,line=2,key=i*3,la=.9)
        hx=1.35; top=6*.62; R=rot(-28+10*u)
        solid(c,cam,GABLE,(hx,top+.42,-5*1.25+.05),.72,R,1.,front='white',side='char',top='brick',tk=520,rough=1.,key=60)
        return c
    u=(t-2.1)/1.9; e=eout(u,1.6); c=Canvas('concrete',b); cam=Cam((-1.7+3.1*e,10.6-.5*e,4.6),(-1.4+2.6*e,0,-.5),1500)
    c.poly(np.array([[0,0],[W,0],[W,H],[0,H]]),'concrete',cam.M(np.array([-9,0,-7.]),np.array([1,0,0.]),np.array([0,0,1.]),95),0,shade=1.03)
    L=np.array([-1.15+.75*e,-1.,-.95+.25*e]); X=[-6.6,-4.4,-2.2,0,2.2,4.4,6.6]
    for i,x in enumerate(X): shadow(c,cam,ARCH if i!=4 else GABLE,np.array([x,.95 if i!=4 else .62*1.5,0.]),(1.9 if i!=4 else 1.5,1.9 if i!=4 else 1.5,1.9 if i!=4 else 1.5),rot(90 if i!=4 else 8+14*e),.42 if i!=4 else 1.,L)
    for i,x in sorted(enumerate(X),key=lambda q:-abs(q[1]-cam.eye[0])):
        if i==4: solid(c,cam,GABLE,(x,.93,0),1.5,rot(8+14*e),1.,front='white',side='dark',top='brick',tk=330,key=9,la=.9); continue
        solid(c,cam,ARCH,(x,.95,0),1.9,rot(90),.42,front='greyw',back='char',side='char',top='marble',tk=240,rough=1.3,key=i*5,la=.9)
    return c
# ---------- 2 letters
LETTERS=4.
def big(c,ch,size,x,y,t,key=0,sx=1.,sy=1.,crop=None,wg=800,kind='s',bg=None,alpha=1.,outline=False,scale=1.):
    m=text_mask(ch,kind,size,wg); ys,xs=np.where(m>.3); m=m[max(0,ys.min()-3):ys.max()+4,max(0,xs.min()-3):xs.max()+4]
    if sx!=1 or sy!=1: m=cv2.resize(m,(max(4,int(m.shape[1]*sx)),max(4,int(m.shape[0]*sy))),interpolation=cv2.INTER_AREA)
    h,ww=m.shape
    if crop: a,b,cc,d=crop; m=m[int(a*h):int(b*h),int(cc*ww):int(d*ww)]
    if outline: m=np.clip(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3)))*.8,0,1)
    c.mask(m,x,y,t,1.2 if not outline else .4,alpha,key,scale); return m.shape
def strip(c,txt,x,y,ww,hh,t,upto,key,dy=0):
    c.poly(rect(x,y,ww,hh),t,rough=1,key=key)
    n=len(txt)
    for i,ch in enumerate(txt):
        if i>=upto: break
        m=text_mask(ch,'h',46,700); q=np.random.default_rng(i+key).normal(0,1) ; c.mask(m,x+(i+.5)*ww/n-m.shape[1]/2+3,y+hh/2-m.shape[0]/2+2+(dy*((-1)**i)),INK,.5)
TILES=[('oat','char'),('ink','white'),('lilac','crayk'),('hatchk','oat'),('green','pink'),('fadep','ink'),('white','rayk'),('greyw','marble')]
def tile(c,k,ch,bg,fg,e,side,zoom,off,key):              # one giant letter cut to its own printed square, wiped in from one side
    x,y=(k%4)*480,(k//4)*540; ww,hh=480,540
    x0,x1,y0,y1=[(0,ww*e,0,hh),(ww*(1-e),ww,0,hh),(0,ww,0,hh*e),(0,ww,hh*(1-e),hh)][side]; x0,x1,y0,y1=map(int,(x0,x1,y0,y1))
    if x1-x0<6 or y1-y0<6: return
    c.poly(rect(x+x0,y+y0,x1-x0,y1-y0),bg,key=key,rough=1.1,scale=1.1)
    m=text_mask(ch,'s',int(600*zoom),760); ys,xs=np.where(m>.3); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w_=m.shape; M=np.zeros((hh+900,ww+900),np.float32)
    a=int(450+hh/2-h/2+off[1]); b=int(450+ww/2-w_/2+off[0]); a=max(0,a); b=max(0,b); M[a:a+h,b:b+w_]=m[:M.shape[0]-a,:M.shape[1]-b]; M=M[450:450+hh,450:450+ww]
    c.mask(M[y0:y1,x0:x1],x+x0,y+y0,fg,1.2,1.,key+1,.9)
def letters(t,f):
    b=f//2; c=Canvas('paper',b,ox=30)
    if t<2.:                                             # eight letters, eight squares
        for n,k in enumerate((5,0,3,6,1,4,7,2)):
            e=eout(lin(t,-.1+n*.115,.24+n*.115)); sw=(t>=1.15+.09*k); bg,fg=TILES[(k*3+(5 if sw else 0))%8]; z=(1.,1.12,1.45,1.)[(k+(2 if sw else 0))%4]
            tile(c,k,'SKETCHES'[k],bg,fg,e,(n*3+k)%4,z*(1+.05*t),((k%3-1)*46*(z-.6),((k*2)%3-1)*60*(z-.6)),10+k*4)
        return c
    # one line of letters stands up like a street front, then settles to one plain word
    word='Structure'; F=font('s',600,620); base=640; k=eio(lin(t,2.95,3.62)); adv=[F.getlength(ch)/600 for ch in word]; tall=[3.1,2.0,2.7,1.75,2.45,3.3,2.1,2.9,1.9]; tw=font('s',250,620).getlength(word)
    S=250; sp=1.52-.52*k; x=960-tw*sp/2; by=880-(880-base)*k
    c.line([(60,by+3),(1860,by+3)],2.6,INK,.8*(1-k),key=5,upto=eout(lin(t,2.,2.3))) if k<.98 else None
    for i,ch in enumerate(word):
        g=back(lin(t,2.0+.05*((i*4)%9),2.34+.05*((i*4)%9)),1.1); sy=(1+(tall[i]-1)*(1-k))*max(g,0); sx=1+.34*(1-k); w_=adv[i]*S*sp
        if g>.03:
            bb=F.getbbox(ch,anchor='ls'); m=text_mask(ch,'s',600,620); ys,xs=np.where(m>.3); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; q=S/600; ww=max(4,int(m.shape[1]*q*sx)); hh=max(4,int(m.shape[0]*q*sy)); bot=by+bb[3]*q*min(sy,1); x_=x+w_/2-adv[i]*S*sx/2+bb[0]*q*sx
            tx='char' if k>.6 else ('char','hatchd','ink','rayg','dark')[(i+(f//5 if i in(2,5,7) else 0))%5]
            c.mask(cv2.resize(m,(ww,hh),interpolation=cv2.INTER_AREA if hh<m.shape[0]*1.2 else cv2.INTER_CUBIC),x_,bot-hh,tx,1.,1.,30+i)
            if k<.5 and i%2==0:                          # pencil height marks, as on an elevation drawing
                hx=x+w_-4; u=eout(lin(t,2.35+.04*i,2.7+.04*i))*(1-lin(t,2.9,3.1)); c.line([(hx,by),(hx,by-hh-34)],1.5,(110,108,110),.7,key=60+i,upto=u); c.line([(hx-16,by-hh-34),(hx+16,by-hh-34)],1.8,INK,.7,key=70+i,upto=u)
        x+=w_
    return c
# ---------- 3 gather + turn
GATHER=6.2
G0=96; BX,BY=960,500
def plan():
    r=np.random.default_rng(21); mods=[]; prof=[9,8,8,6,5,3,2]
    for side in (0,1):
        used=set()
        for col in range(7):
            for row in range(prof[col]):
                if (col,row) in used: continue
                cw=2 if col<6 and row<prof[col+1] and (col+1,row) not in used and r.random()<.42 else 1; ch=2 if row+1<prof[col] and (cw==1 or row+1<prof[col+1]) and (col,row+1) not in used and r.random()<.36 else 1
                for a in range(cw):
                    for b in range(ch): used.add((col+a,row+b))
                x=col*G0 if side==0 else W-(col+cw)*G0; y=H-24-(row+ch)*G0; d=(6-col-cw/2)*.34+row*.42; mods.append(dict(x=x,y=y,w=cw*G0,h=ch*G0,d=d+r.uniform(0,.5),k=int(r.integers(0,14)),i=len(mods),side=side))
    m=sorted(mods,key=lambda q:q['d']); n=len(m)
    for j,q in enumerate(m): q['t']=.55+3.1*(j/n)**.85
    return m
PLAN=plan()
SOL=['char','oat','greyw','pink','concd','lilac','aub','mint','slate','marble','olive','rose','ink','concrete']; PRT=['hatchk','bandp','stripes','weaver','fade','crayk','hatchg','bandk','rayk','grid','bandb','pencil','weavek','hatchp']
def module(c,q,t,f):
    x,y,ww,hh,k,i=q['x'],q['y'],q['w'],q['h'],q['k'],q['i']; e=eout(lin(t,q['t'],q['t']+.33)); 
    if e<=0: return
    s=(f+i*3)//10; base=SOL[(k+i)%14]; pr=PRT[(k*5+i)%14]; pr='bandp' if pr=='stripes' else pr
    if q['side']==0: x0=x+ww*(1-e); X=lambda u:x+ww*(1-e)+u*ww*e
    else: X=lambda u:x+u*ww*e
    r=lambda a,b_,c_,d:rect(X(a),y+b_*hh,(c_-a)*ww*e,(d-b_)*hh); kind=(k+i*5)%11
    c.poly(r(0,0,1,1),base if kind not in (0,5) else pr,key=i,rough=.9,scale=.7,shift=(i*47%300,0))
    if e<.7: return
    if kind==1: c.poly(ellipse(x+ww/2,y+hh/2,min(ww,hh)*.36),pr,key=i+1,scale=.45)
    elif kind==2:
        n=ww//48
        for j in range(n): c.poly(np.concatenate([ellipse(x+(j+.5)*48,y+hh*.55,15,15,180,360,20),[[x+(j+.5)*48+15,y+hh-2],[x+(j+.5)*48-15,y+hh-2]]]),'ink' if base not in('char','aub','plum','green') else 'white',key=i+j,rough=.6)
    elif kind==3:
        for j in range(4): 
            if (j+s)%4!=0: c.poly(rect(x+ww*j/4,y+hh*(1-(j+1)/4),ww/4+1,hh*(j+1)/4),'char' if base!='char' else 'oat',key=i+j,rough=.7)
    elif kind==4:
        for j in range(3): m=8+j*13; c.line(np.vstack([rect(x+m,y+m,ww-2*m,hh-2*m),[[x+m,y+m]]]),2.4,(235,232,232) if base in('char','aub','plum','green','greyw','slate','brick','olive') else INK,.9,key=i+j,jit=.5)
    elif kind==6: c.poly(np.array([[x+ww*.08,y+hh],[x+ww/2,y+hh*.12],[x+ww*.92,y+hh]]),pr,key=i+2,scale=.5,line=1.5)
    elif kind==7: c.poly(ellipse(x+(0 if s%2 else ww),y+hh,ww*.95,hh*.95),pr,key=i+3,scale=.5) if ww==hh else c.poly(r(.5,0,1,1),pr,key=i+3,scale=.5)
    elif kind==8: big(c,'aRnK5hEg'[(i+s)%8],int(hh*.85),x+ww*.24,y+hh*.2,'ink' if base not in('char','aub','plum','green') else 'white',i+4)
    elif kind==9: c.poly(r(0,.5,1,1),pr,key=i+5,scale=.5)
    elif kind==10:
        for a in range(2):
            for b in range(2): 
                if (a+b+s)%2: c.poly(r(a/2,b/2,a/2+.5,b/2+.5),pr,key=i+a,scale=.5,rough=.7)
def scrapset():
    r=np.random.default_rng(8); o=[]
    for i in range(74): x0=r.uniform(-60,1980); o.append(dict(t=-.9+3.6*i/74+r.uniform(0,.1),d=r.uniform(1.0,1.5),p0=(x0,r.uniform(-160,60) if 200<x0<1720 else r.uniform(-60,420)),p1=(960+(x0-960)*.62+r.normal(0,60),r.uniform(120,470)),k=int(r.integers(0,8)),s=r.uniform(.6,1.5),r=r.uniform(-90,90),sp=r.uniform(-120,120),c=int(r.integers(0,12)),i=i,sh=r.uniform(.6,1.1,9)))
    return o
SCR=scrapset()
def scrap(c,q,t):
    u=lin(t,q['t'],q['t']+q['d'])
    if u<=0 or u>=1: return
    e=u**1.7; x,y=bez(q['p0'],q['p1'],(BX,BY-70),e); s=q['s']*(1-.72*ein(lin(u,.6,1),1.4)); a=np.deg2rad(q['r']+q['sp']*u); R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); T=lambda P:np.asarray(P,float)*s@R+[x,y]; k,i=q['k'],q['i']
    if k in(0,1): n=6 if k==0 else 5; th=np.linspace(0,6.283,n,endpoint=False); c.poly(T(np.stack([np.cos(th)*q['sh'][:n]*88,np.sin(th)*q['sh'][3:3+n]*52],1)),['greyw','slate','aub','crayk','plum','rose','hatchk','brick','concd','oat','bandp','fade'][q['c']],key=i,rough=1.2,scale=.7)
    elif k==2: c.line(T(loops(0,0,20,4,sx=1.3)),3,INK,.9,key=i)
    elif k==3: 
        for j in range(9): c.line(T([(-40+j*9,-22+((j*7)%5)*2),(-28+j*9,24)]),2,INK,.75,key=i+j)
    elif k==4: c.brush(T(bez((-80,10),(0,-44),(80,16),np.linspace(0,1,14))),15*s+3,(150,136,132) if q['c']%3==0 else((104,84,96) if q['c']%3==1 else INK),key=i)
    elif k==5: big(c,'hRa&Ek?gS5mT'[q['c']],int(74*s)+12,x-20,y-30,'ink',i)
    elif k==6: c.poly(T(ellipse(0,0,58,34)),['pencil','lilac','mint','hatchg'][q['c']%4],key=i,rough=2.6,alpha=.9)
    else: c.line(T([(-70,0),(-20,-7),(60,3)]),4,INK,.9,key=i); c.poly(T(rect(-12,14,34,13)),'ink',key=i,rough=.7)
def gather(t,f):
    b=f//2; z=ein(lin(t,5.45,6.2),2.4); c=Canvas('paper',b,scale=1+z*.4); T1=4.0
    if z>0:                                              # the camera dives at the block, so the town slides out past us
        k=1+z*1.6; M=np.float32([[k,0,960-960*k],[0,k,BY-BY*k]])
    for q in PLAN:
        tr=lin(t,q['t']-.3,q['t'])                        # each tile leaves the block as a small square and slides to its place
        if 0<tr<1:
            gx=q['x']+(q['w'] if q['side']==0 else 0); gy=q['y']+q['h']/2; e=eio(tr); s=16+26*e; p=bez((BX,BY+90),(BX,gy),(gx,gy),e); c.poly(rect(p[0]-s/2,p[1]-s/2,s,s),SOL[(q['k']+q['i'])%14],key=q['i'],rough=.8)
        module(c,q,t,f)
    c.line([(0,H-22),(W,H-22)],3,INK,.85,key=900,upto=1)
    for i,yy in enumerate((300,560,760)): c.line([(700,yy),(1220,yy-60+40*i)],1.2,(150,148,150),.5,key=910+i,upto=eout(lin(t,.3+i*.6,1.4+i*.6)))
    if z>0: c.a=cv2.warpAffine(c.a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    for q in SCR: scrap(c,q,t)
    pul=1+.05*(f%3==0 and t<3.4); size=(150+110*eio(lin(t,1.2,4.)))*pul; tw=eio(lin(t,3.0,4.2)); tn=eio(lin(t,4.9,5.5)); drift=lin(t,4.0,5.2)
    yaw=(38+26*drift)*tw*(1-tn)+0*tn; pit=(24+4*drift)*tw*(1-tn); rl=-9*tw*(1-tn); size=size*(1+z*9)
    solid(c,FLAT,GABLE,w(BX,BY+z*40),size,rot(yaw,pit,rl),1.,front='dark',side='char',top='greyw' if tn<.6 else 'char',tk=2.6/(1+z*9),key=700+f%3,rough=1.4,line=2,la=.5,shades={'cap':1.12})
    if z>.42: c.poly(rect(0,0,W,H),'dark',rough=0,scale=2.4)            # the face fills the frame
    return c
# ---------- 4 window
WINDOW=4.2
BLUE=(120,150,190)
@functools.lru_cache(None)
def wincard():
    c=Card(1180,700,(255,255,255),18); c.d.rounded_rectangle([0,0,1180*2-1,1400-1],36,None,(224,222,222),2); return c.done()
@functools.lru_cache(None)
def sidecard():
    c=Card(250,700,(24,23,24),18); c.r(200,0,50,700,(24,23,24),0); c.t(28,44,'Hodderly',27,(250,250,250),500,'s')
    for i,n in enumerate(['New question','Drawings','Site notes','Tasks','Library']): c.r(28,92+i*40-8,16,16,None,4,(150,148,150),1.5) if i else c.t(28,92,'+',24,(255,255,255),400); c.t(56,92+i*40,n,17,(236,234,234) if i<1 else (190,188,188),500 if i<1 else 400)
    c.t(28,320,'Sites',15,(130,128,130),600)
    for i,(n,k) in enumerate([('Harbour Steps',(177,96,72)),('Mill Lane School',(110,98,160)),('North Pier Hall',(96,140,130))]): c.r(28,350+i*42,17,17,k,5); c.t(56,359+i*42,n,17,(214,212,212),400)
    c.e(42,652,14,(110,98,160)); c.t(42,652,'P',14,(255,255,255),600,anchor='mm'); c.t(68,652,'Priya, site lead',16,(200,198,198),400); return c.done()
@functools.lru_cache(None)
def tcard(txt,kind,size,wg,col): c=Card(int(font(kind,size*2,wg).getlength(txt)/2)+46,int(size*1.7),(255,255,255,0),1); c.t(20,size*.85,txt,size,col,wg,kind); return c.done()
@functools.lru_cache(None)
def askcard():
    c=Card(760,150,(247,246,246),16); c.t(28,116,'+',26,(90,88,90),400); c.r(60,101,150,30,(255,255,255),9,(226,224,224),1); c.r(74,109,14,14,(177,96,72),4); c.t(98,116,'Harbour Steps',16,(60,58,60),500); c.r(706,98,36,36,(24,23,24),11); c.l([(724,125),(724,107)],(255,255,255),2.4); c.l([(716,115),(724,107),(732,115)],(255,255,255),2.4); return c.done()
@functools.lru_cache(None)
def chip(txt,col): 
    ww=int(font('h',17,500).getlength(txt))+62; c=Card(ww,44,(255,255,255),12); c.d.rounded_rectangle([0,0,ww*2-1,87],24,None,(228,226,226),2); c.r(16,14,16,16,col,5); c.t(42,22,txt,17,(50,48,50),500); return c.done()
ICO=dict(d=(177,96,72),n=(110,98,160),s=(96,140,130),k=(60,58,60))
def geo(c,f,u):                                          # big blocks behind the window
    d=u*26; c.poly(rect(-20,-20,620-d,330),'hatchg',key=1,scale=1.1); c.poly(ellipse(120-d,1000,430),'char',key=2,scale=1.2)
    c.poly(np.array([[1240+d,-20],[1960,-20],[1960,300],[1420+d,300]]),'plum',key=3,line=0)
    for i in range(4): m=36+i*30; c.line([(1330+d+m*.9,m),(1940,m)],3,(200,190,214),.85,key=10+i)
    c.poly(np.array([[1420+d,300],[1960,300],[1960,760],[1640+d,760]]),'weavek',key=4,scale=.9); c.poly(np.array([[1240+d,-20],[1420+d,300],[1640+d,760],[1500+d,760],[1100+d,-20]]),'fade',key=5)
    c.poly(np.array([[1500+d,760],[1960,760],[1960,1100],[1320+d,1100]]),'rose',key=6); c.poly(np.array([[430-d,820],[1500+d,820],[1320+d,1100],[430-d,1100]]),'hatchk',key=7,scale=.9)
    c.poly(np.array([[560-d,-20],[1100+d,-20],[1240+d,240],[560-d,240]]),'oat',key=8)
    for i in range(3): c.poly(ellipse(690+i*150-d,240,58,150,180,360),'green' if i%2 else 'aub',key=20+i)
def window(t,f): c=Canvas('white',f//2); geo(c,f,t/WINDOW); return c
def typed(a,txt,kind,size,wg,col,x,y,n,sc=1.,center=None):
    s=txt[:max(0,int(n))]
    if not s: return
    im=tcard(s,kind,size,wg,col); X=(center-font(kind,size*2,wg).getlength(txt)/2*sc/2 if center is not None else x); put(a,im,X+(im.w/2-20)*sc,y,sc,1,0)
Q='Do the stair drawings match the new survey?'
def window_ui(a,t):
    e=back(lin(t,0,.42),1.1); sc=(.9+.1*e)*(1+.03*lin(t,.4,4.2)); al=lin(t,0,.12); cx,cy=960,548+40*(1-eout(lin(t,0,.42))); put(a,wincard(),cx,cy,sc,al,.26)
    X=lambda x:cx+(x-590)*sc; Y=lambda y:cy+(y-350)*sc; sw=eout(lin(t,1.35,1.8)); mid=590+125*sw
    # thin guide lines while it lays itself out
    g=lin(t,.25,.5)*(1-lin(t,1.9,2.2))
    if g>0:
        for p in (((X(0),Y(212+48)),(X(1180),Y(212+48))),((X(mid-380),Y(0)),(X(mid-380),Y(700))),((X(mid+380),Y(0)),(X(mid+380),Y(700)))):
            o=a.copy(); cv2.line(o,tuple(int(v*16) for v in p[0]),tuple(int(v*16) for v in p[1]),(200,160,120),1,cv2.LINE_AA,4); a[:]=cv2.addWeighted(o,g*.8,a,1-g*.8,0)
    typed(a,'What are we building today?','s',46,500,(30,29,30),0,Y(212+48),lin(t,.12,.98)*27,sc,X(mid))
    k=eout(lin(t,.55,.9)); put(a,askcard(),X(mid),Y(330+20*(1-k)+48),sc,k,0)
    if t<2.05: put(a,tcard('Ask about any drawing, note or task','h',20,400,(140,138,140)),X(mid-380+28)+tcard('Ask about any drawing, note or task','h',20,400,(140,138,140)).w*sc/2-20*sc,Y(292+48),sc,k*(1-lin(t,1.95,2.05)),0)
    typed(a,Q,'h',20,500,(30,29,30),X(mid-380+28),Y(292+48),lin(t,2.05,3.55)*len(Q),sc)
    xx=mid-380
    for i,(s,cl) in enumerate([('Drawings',ICO['d']),('Site notes',ICO['n']),('Survey',ICO['s']),('Tasks',ICO['k'])]):
        ch=chip(s,cl); k=eout(lin(t,.8+i*.09,1.15+i*.09)); put(a,ch,X(xx+ch.w/2),Y(440+16*(1-k)+48),sc,k,0); xx+=ch.w+12
    if sw>0:
        lim=Y(0)+700*sc*sw
        def cr(x0,y0,x1,y1): 
            yy,xg=np.mgrid[y0:y1,x0:x1]; edge=lim+26*np.sin((xg-X(0))/(250*sc)*3.14)*(1-sw)*4; return np.clip(edge-yy,0,1)[...,None].astype(np.float32)
        put(a,sidecard(),X(125),Y(350),sc,1,0,cr if sw<1 else None)
    cx2,cy2=X(mid+344),Y(328+48); m=eio(lin(t,3.1,3.75)); cur=(X(mid+520)+(cx2-X(mid+520))*m,Y(600+48)+(cy2+2-Y(600+48))*m); cursor(a,*cur,1-.12*(1 if 3.8<t<3.92 else 0),lin(t,3.0,3.1))
@functools.lru_cache(None)
def curs(): c=Card(40,46,(0,0,0,0),1); P=[(8,5),(8,34),(15.5,27.5),(20.5,38),(25,36),(20,25.8),(30,25)]; c.d.polygon([(x*2,y*2) for x,y in P],(22,21,22),(255,255,255),4); return c.done()
def cursor(a,x,y,s=1.,al=1.): put(a,curs(),x+12*s,y+18*s,s*1.1,al,.2)
# ---------- 5 coats
COATS=4.5
def stage(c,k,u,f):
    d=u*40
    if k==0:
        c.fill('oat'); c.poly(rect(640,-10,640,1100),'green',rough=0,key=1); c.poly(rect(1280,-10,660,1100),'rose',rough=0,key=2)
        c.poly(torn(640,1280,200,46,-20,4),'bandp',key=3); c.poly(torn(640,1280,960,36,1100,5),'bandp',key=4)
        for i in range(6): c.poly(rect(40+((i*2+f//4)%5)*110,60 if i%2 else 905+(i%3)*50,110,70),'aub',key=5+i)
        for i in range(5): c.poly(rect(1330+i*110,800+i*0,46,300),'pink' if i%2 else 'weaver',key=20+i); c.poly(ellipse(1353+i*110,800,23,40,180,360),'pink' if i%2 else 'weaver',key=30+i)
    elif k==1:
        c.fill('white'); c.poly(ellipse(-60-d,540,620),'lilac',key=1,line=2); c.poly(ellipse(1980+d,540,620),'pink',key=2,line=2); c.poly(ellipse(960,1240+d,470),'green',key=3); c.poly(ellipse(960,-160-d,470),'bandk',key=4,scale=1.3); c.poly(ellipse(70,560,300,240),'rayk',key=5); 
        for i in range(4): c.line([(300,330+i*140),(1620,330+i*140)],1.8,INK,.5,key=6+i)
        c.poly(rect(1560,470,200,170),'gridd',key=12,scale=.6)
    elif k==2:
        c.fill('grid'); c.poly(np.array([[-10,-10],[760+d,-10],[-10,900+d]]),'crayg',key=1,scale=1.4); c.poly(np.array([[1930,1090],[1160-d,1090],[1930,150-d]]),'fadep',key=2,scale=1.6); c.brush(bez((1250,120),(1700,60),(1500,420),np.linspace(0,1,40)).tolist()+bez((1500,420),(1380,560),(1830,470),np.linspace(0,1,30)).tolist(),44,key=3,b=.35+.65*eout(u)); c.poly(rect(200,840,330,130),'brick',key=4); c.poly(rect(530,840,130,130),'oat',key=5)
    elif k==3:
        c.fill('olive'); c.poly(np.array([[960,-420+d],[2100,1500],[-180,1500]]),'white',key=1,line=2); c.poly(np.array([[960,150],[1500,1090],[960,1090]]),'bandk',key=2,scale=1.3); c.poly(np.array([[960,150],[420,1090],[960,1090]]),'lilac',key=3); c.poly(ellipse(1650,330-d,210),'plum',key=4); c.poly(ellipse(300,300+d,150),'hatchk',key=5); c.poly(torn(-10,620,900,40,1100,9),'aub',key=6); c.brush(loops(330,170,60,2,sx=2.2),26,key=8,b=eout(u))
    elif k==4:
        c.fill('pink'); R0=760+d; H6=[(960+R0*np.sin(a),540-R0*np.cos(a)) for a in np.arange(6)*np.pi/3]
        for i,tx in enumerate(['green','fade','plum','ink','bandb','slate']): c.poly(np.array([[960,540],H6[i],H6[(i+1)%6]]),tx,key=i,line=2,scale=1.2,rot=i*60)
        c.poly(ellipse(130,150,90),'hatchk',key=9); c.poly(ellipse(1790,930,120),'mint',key=10)
    elif k==5:
        c.fill('mint')
        for i,tx in enumerate(['plum','oat','aub','white','slate','hatchk']): r=1120-i*170+d; c.poly(np.concatenate([ellipse(960,760,r,r,180,360),[[960+r,1100],[960-r,1100]]]),tx,key=i,line=1.6,scale=1.3)
        c.poly(rect(0,960,1920,130),'crayk',key=8,scale=1.3)
    else:
        c.fill('ink'); 
        for i in range(12): a=i*np.pi/6+u*.12; c.poly(np.array([[960,540],[960+1500*np.cos(a),540+1500*np.sin(a)],[960+1500*np.cos(a+.24),540+1500*np.sin(a+.24)]]),['white','greyw','lilac'][i%3],key=i)
        c.poly(ellipse(960,540,420),'dark',key=20)
LOOK=[None,(ARCH,'rayg','char','crayb'),(STAIR,'white','plum','bandl'),(GABLE,'weaver','aub','brick'),(QUART,'mint','fadep','hatchk'),(GABLE,'bandp','ink','oat'),(ARCH,'white','brick','marble')]
def dot(c,cam,o,u,v,s): pass
def coats(t,f):
    b=f//2; c=Canvas('oat',b)
    if t<1.5:
        u=t/1.5; stage(c,0,u,f); m=eio(lin(t,1.0,1.5)); pop=[back(lin(t,.0+i*.12,.3+i*.12),1.2) for i in range(3)]
        for i,(pr,a,s,tp,k) in enumerate([(ARCH,'white','fade','white',1),(GABLE,'bandl','aub','brick',2),(STAIR,'plum','pink','hatchp',3)]):
            if pop[i]<=.02: continue
            x=(320,960,1600)[i]; x=x+(960-x)*m; yaw=(-34+68*eio(lin(t,.25,1.1)))*(1 if i!=1 else -1)+90*m; solid(c,FLAT,pr,w(x,540,-i*2),360*pop[i]*(1+.1*m if i==1 else max(.05,1-1.02*m)),rot(yaw,16+6*m,0),.9,front=a,side=s,top=tp,tk=2.4,key=40+i*9)
            if m<.05 and i==0: P=ellipse(x,0,1,1)
        return c
    k=min(6,1+int((t-1.5)/.5+1e-6)); u=(t-1.5-(k-1)*.5)/.5; stage(c,k,u,f); pr,a,s,tp=LOOK[k]; e=eout(u,2.6); yaw=(-62+92*e)*(1 if k%2 else -1); solid(c,FLAT,pr,w(960,555),430*(.9+.1*eout(u*1.6)),rot(yaw,20-3*k%7,0),.95,front=a,side=s,top=tp,tk=2.3,key=50+k*9,line=2.4,la=.9); 
    a_=t*3.1; c.poly(ellipse(960+430*np.cos(a_),555+150*np.sin(a_),19),'brick' if k not in(3,5) else 'ink',key=99,line=1.5) if np.sin(a_)>-.2 else None
    return c
# ---------- 6 street
STREET=5.
LOTS=[(205,STAIR,(250,250),1,300),(585,ARCH,(190,330),1,212),(960,GABLE,(330,330),1,0),(1345,BOX,(170,430),1,212),(1712,WEDGE,(270,270),1,300)]   # x, shape, width and height, way round, card height
GY=985
def street(t,f):                                         # five buildings on one line, each with its card hung above it
    b=f//2; c=Canvas('paper',b,ox=120); c.line([(0,GY),(W,GY)],3,INK,.85,key=1,upto=eout(lin(t,0,.6)))
    for i in range(30): x=30+i*64; c.line([(x,GY+14),(x-20,GY+44)],1.5,INK,.5,key=100+i,upto=lin(t,.1+i*.015,.3+i*.015))
    top=[300+98,212+98,432,212+98,300+98]
    COAT=[(('pencil','char','hatchg'),('white','aub','greyw'),('marble','ink','brick'),('hatchk','char','greyw'),('pencil','aub','dark')),
          (('mint','fadep','slate'),('pink','plum','lilac'),('weaver','char','rose'),('fadep','ink','greyw'),('lilac','plum','pencil')),
          (('bandl','green','oat'),('oat','slate','weaver'),('bandg','green','brick'),('rose','aub','marble'),('grid','char','olive'))]
    for i,(x,pr,(ww,hh),mx,yc) in enumerate(LOTS):
        e=back(lin(t,.05+.09*i,.5+.09*i),1.1)
        if e<=.03: continue
        t1,t2=2.+.09*i,3.+.09*i; ph=(t>=t1)+(t>=t2); fr,sd,tp=COAT[ph][i]; dt=lin(t,t1,t1+.3) if ph==1 else lin(t,t2,t2+.3) if ph==2 else 1; sq=1-.13*np.sin(np.pi*dt)
        P=np.array(pr); h=hh*e*sq; lo,hi=P[:,1].min(),P[:,1].max(); cy=GY-3+lo*h; y3=540-cy
        yt=GY-3-(hi-lo)*h; c.line([(x,GY-60 if i in(0,4) else yt-8),(x,top[i]-10)],1.8,INK,.65,key=20+i,upto=eout(lin(t,.45+.08*i,.85+.08*i)))
        solid(c,FLAT,P,(x-960,y3,-40),(ww*(2-sq),h,ww*.9),rot((20 if x<960 else -20 if x>960 else -14)+5*np.sin(t*.9+i),0,0),1.,front=fr,side=sd,top=tp,tk=1.7 if i==3 else 3.,key=30+i*11,line=1.8,la=.7)
    return c
@functools.lru_cache(None)
def pcard():                                             # the job in the middle: a dark ticket with a small stair that fills in
    c=Card(330,330,(34,31,36),6); c.t(28,52,'Harbour Steps',36,(246,243,238),500,'s'); c.l([(28,86),(302,86)],(92,86,94),1); c.t(28,112,'North side, stair B',17,(196,188,192),450)
    for k in range(14): hh=14+k*7.6; c.r(28+k*19.6,248-hh,17,hh,(214,190,192) if k<8 else (177,96,72) if k==8 else (72,66,74),0)
    c.l([(28,249),(302,249)],(196,188,192),1); c.t(28,284,'9 of 14 steps checked',18,(246,243,238),500)
    return c.done()
tint=lambda c,k: tuple(int(255-(255-v)*k) for v in c)
def lcard(title,rows,tag=None):
    c=Card(330,196,(255,255,255),6); c.r(0,0,8,196,rows[0][1],0); c.t(26,28,title,23,(28,27,28),500,'s'); c.l([(26,50),(310,50)],(60,57,60),1)
    for i,r in enumerate(rows):
        y=78+i*43; c.e(33,y,4.5,r[1]); c.t(48,y,r[0],16.5 if False else 17,(44,42,44),500)
        if len(r)>2: ww=int(font('h',14,600).getlength(r[2]))+20; c.r(312-ww,y-13,ww,26,tint(r[1],.18),8); c.t(312-ww/2,y,r[2],14,tuple(int(v*.7) for v in r[1]),600,anchor='mm')
        if i<2: c.l([(26,y+21),(310,y+21)],(236,234,234),1)
    return c.done()
D,N,S_=(177,96,72),(110,98,160),(70,130,112)
@functools.lru_cache(None)
def streetcards(): return [[lcard('Drawings',[('Stair plan, rev C',D),('Sea wall section',D),('Handrail detail',D)]),lcard('Site notes',[('Tide covers step 1',N),('Gate opens at 7',N),('Quarry closed Friday',N)]),lcard('Survey',[('14 steps measured',S_),('2 levels moved',S_),('North side, 9 March',S_)]),lcard('Crew',[('Jonas, concrete',N),('Mei, drawings',N),('Lars, quarry',N)])],
  [lcard('Redraw',[('Stair plan, step 9',D),('Handrail, post 3',D),('Sea wall is fine',S_)]),lcard('Next visit',[('Low tide, 10:40',S_),('Bring the level',S_),('Measure step 9',S_)]),lcard('What it found',[('Step 9 is 40 mm low',D),('Plan shows 13 steps',D),('Survey shows 14',S_)]),lcard('Told today',[('Mei, new drawing',N),('Lars, one more tread',N),('Jonas, wait a day',N)])]]
class Turned:                                            # a card part way through turning over
    def __init__(s,c,k): s.w=max(2.,c.w*k); s.h=c.h; s.a=cv2.resize(c.a,(max(2,int(c.w*2*k)),c.h*2),interpolation=cv2.INTER_AREA)
def street_ui(a,t):
    e=back(lin(t,.1,.45),1.2); put(a,pcard(),960,262+14*(1-e),(.7+.3*e)*1.06,lin(t,.1,.2),.18)
    for n,i in enumerate((0,1,3,4)):
        x,yc=LOTS[i][0],LOTS[i][4]; k=eout(lin(t,.5+n*.1,.9+n*.1)); u=lin(t,2.25+.16*n,2.65+.16*n); fl=abs(np.cos(np.pi*eio(u))); q=streetcards()[1 if u>.5 else 0][n]
        if fl<.03: continue
        put(a,q if fl>.995 else Turned(q,fl),x,yc-40*(1-k),1.,k,.15)
# ---------- 7 unfold
UNFOLD=5.6
def hinge(P,o,ax,ang): ax=np.array(ax,float); ax/=np.linalg.norm(ax); a=np.deg2rad(ang); v=np.asarray(P,float)-o; return o+v*np.cos(a)+np.cross(ax,v)*np.sin(a)+np.outer(v@ax,ax)*(1-np.cos(a))
@functools.lru_cache(None)
def logo():
    c=Card(700,300,(255,255,255,0),1); c.t(350,176,'Hodderly',104,(30,29,30),500,'s','mm'); c.t(350,262,'Every drawing. One plan.',30,(96,94,96),450,'h','mm'); return c.done()
def unfold(t,f):
    b=f//2; op=lin(t,1.75,3.05); a=eio(op); white=lin(t,1.55,2.75); c=Canvas('dark',b); c.poly(rect(0,0,W,H),'dark',rough=0,shade=((960,420,1.05),(100,1080,.62)),scale=2.4)
    d=6.6+1.8*eout(lin(t,0,1.6),2.2)+1.6*lin(t,1.6,5.6); yaw=-60+(60+32)*eout(lin(t,0,1.7),2.); cam=Cam((d*np.sin(np.deg2rad(yaw))*.72,d*.62,d*np.cos(np.deg2rad(yaw))*.72),(0,.12+.0*a,0),1500)
    hw,y0,ye,yt=.8,0.,1.3,2.0; D2=.8; scr=cam.p
    corners=np.array([[-hw,0,D2],[hw,0,D2],[hw,0,-D2],[-hw,0,-D2]]); flood=ein(lin(t,2.0,2.72),1.5)
    if white>0:                                          # light spills along the ground from every corner
        s=ein(white,2.2)
        for i,p in enumerate(corners):
            q=p/np.hypot(p[0],p[2]); n=np.array([-q[2],0,q[0]]); r0,r1=.0,40.; wd=.02+.55*s; P=cam.clip(np.array([q*0+p*.9-n*wd*.8,q*0+p*.9+n*wd*.8,q*r1+n*wd*r1*(.12+1.35*flood),q*r1-n*wd*r1*(.12+1.35*flood)])); 
            if P is not None: c.poly(P,'white',key=i,rough=1.4,shade=1.)
        if flood>=1: c.fill('paper')
    out=ein(lin(t,2.72,3.4),1.8)*9
    fl=np.array([[-hw,0,D2],[hw,0,D2],[hw,0,-D2],[-hw,0,-D2]]); 
    if white>0 and flood<1: c.poly(cam.clip(fl*1.02),'white',key=9)
    an=90*a; V=lambda *p:np.array(p,float); pan=[]
    F=V([-hw,0,D2],[hw,0,D2],[hw,ye,D2],[0,yt,D2],[-hw,ye,D2]); pan.append((hinge(F,V(0,0,D2),(1,0,0),an)+[0,0,out],'char',0)); B=F*[1,1,-1]; pan.append((hinge(B,V(0,0,-D2),(1,0,0),-an)-[0,0,out],'char',1))
    for s in (-1,1):
        Lw=V([s*hw,0,D2],[s*hw,ye,D2],[s*hw,ye,-D2],[s*hw,0,-D2]); Rf=V([s*hw,ye,D2],[0,yt,D2],[0,yt,-D2],[s*hw,ye,-D2]); slope=np.rad2deg(np.arctan2(hw,yt-ye)); Rf=hinge(Rf,V(s*hw,ye,0),(0,0,1),-s*slope*a); pan.append((hinge(Lw,V(s*hw,0,0),(0,0,1),-s*an)+[s*out,0,0],'ink',2+s)); pan.append((hinge(Rf,V(s*hw,0,0),(0,0,1),-s*an)+[s*out,0,0],'greyw',5+s))
    if a>.02 and out<8.9:                                # one shared shadow under all the walls
        Z=[z for z in (cam.clip(P) for P,_,_ in pan) if z is not None]
        if Z: c.poly([z+[10+20*a,16+26*a] for z in Z],(200,198,200) if flood>.6 else (40,39,40),rough=2,alpha=.35,key=8)
    for P,tx,k in sorted(pan,key=lambda q:-np.linalg.norm(cam.eye-q[0].mean(0))):
        q=cam.clip(P)
        if q is None or out>8.9: continue
        u=P[1]-P[0]; u/=np.linalg.norm(u); n=np.cross(P[1]-P[0],P[2]-P[0]); n/=np.linalg.norm(n); c.poly(q,tx,cam.M(P[0],u,np.cross(n,u),420),1.4,key=20+k*3,line=2,lcol=(235,235,235) if .02<white<.75 else INK,la=.9 if white>0 else .5,shade=1.12 if tx=='char' else 1.)
    if t>3.1:
        k=eout(lin(t,3.1,3.45)); m=np.array(GABLE)*150*(.86+.14*k); cx,cy=960,400; P=np.stack([cx+m[:,0],cy-m[:,1]],1); r=150*(.86+.14*k); door=np.concatenate([ellipse(cx,cy+30*.3+22,.17*r,.17*r,180,360,20),[[cx+.17*r,cy+.62*r+2],[cx-.17*r,cy+.62*r+2]]]); c.poly(P,'char',key=60,alpha=k,holes=[door])
        rr=np.random.default_rng(4)
        for i in range(5): x,y=rr.uniform(300,1650),rr.uniform(140,960); c.line([(x,y),(x+rr.uniform(20,60),y-rr.uniform(-12,20))],1.4,(130,128,130),.5,key=i) if abs(x-960)>330 else None
    return c
def unfold_ui(a,t): k=eout(lin(t,3.4,3.9)); put(a,logo(),960,622+14*(1-k),1.,k,0)
ORDER=[('steps',steps,None,STEPS),('letters',letters,None,LETTERS),('gather',gather,None,GATHER),('window',window,window_ui,WINDOW),('coats',coats,None,COATS),('street',street,street_ui,STREET),('unfold',unfold,unfold_ui,UNFOLD)]
# The music beats every 0.6 s. Each scene is drawn on its own clock; WARP = (film time, scene time) puts its big moments on a beat.
WARP={'steps':((0,0),(2.4,2.1),(4.2,4.)),'letters':((0,0),(1.8,2.),(3.,3.),(4.2,4.)),'gather':((0,0),(3.6,4.),(6.,6.2)),'window':((0,0),(4.2,4.2)),
'coats':((0,0),(1.8,1.5),(5.4,4.5)),'street':((0,0),(1.8,2.),(3.,3.),(4.8,5.)),'unfold':((0,0),(1.8,1.75),(3.,3.1),(6.,5.6))}
LEN={k:v[-1][0] for k,v in WARP.items()}; START={}; _t=0.
for _o in ORDER: START[_o[0]]=round(_t*12)*2; _t+=LEN[_o[0]]
TOT={}; _k=list(START); 
for _i,_n in enumerate(_k): TOT[_n]=(START[_k[_i+1]] if _i+1<len(_k) else round(_t*12)*2)-START[_n]
def clock(name,t): p=WARP[name]; return float(np.interp(t,[a for a,_ in p],[b for _,b in p]))
def frame(name,i,cache={}):                              # i counts 24 a second; the drawing changes every second frame
    _,art,ui,_d=next(o for o in ORDER if o[0]==name); f=i//2
    if cache.get('k')!=(name,f): cache.clear(); cache['k']=(name,f); cache['a']=art(clock(name,f/12)+1e-6,f).a
    a=cache['a'].copy()
    if ui: ui(a,clock(name,i/24)+1e-6)
    return a
