import sys; from cast import *
rnd=np.random.RandomState
def blink(k,phase,per=34): return ((k+phase)%per) in(0,1)
def bg(seed,col,k,boil=0): put(slab(seed+(k//4)%boil if boil else seed),mat(col,0,.75),T(0,0,0),3)
def words(t,x,y,cap,col=CREAM,z=.02,gl=.25,wt=560,H=None): put(piece(('text',t,cap,wt),H or cap*.28,cap*.13,4,.012,.006,min(330,int(70*len(t)**.8))),mat(col,gl),T(x,y,z),9)
# ---- 1 the sip
def sip(k):
    bg(1,SKY,k)
    nod=kf(k,[(0,0),(9,-.32),(11,-.34),(13,.04),(16,0)]); wired=k>=40; j=((-1)**k*.05 if k>43 else 0)
    gulp=k in(27,30,33); sip_=24<=k<=35
    pop=kf(k,[(39,0),(40,1.25),(42,.92),(44,1)]) if wired else 0
    lid=kf(k,[(0,.5),(8,.9),(11,1),(13,.4),(22,.5),(24,1)]) if k<37 else (1 if k<40 else 0)
    look=(.5,-.7) if 14<k<24 else ((0,0) if k<14 else ((.55*((k//4)%2*2-1),.1) if k>46 else (0,0)))
    sq=1.03 if gulp else 1.
    P=T(j,-.45+nod+(.12 if gulp else 0)+(.28*(pop-1) if 0<pop else 0)+(-.18 if 36<=k<40 else 0),.02,(-1)**(k)*.012 if k>43 else nod*.06,(1.03 if gulp else 1.)*(1+.06*max(0,pop-1)),(.97 if gulp else 1.)*(1+.2*max(0,pop-1)))
    mo='flat' if k<21 else ('oo' if k<37 else ('flat' if k<40 else 'grit'))
    moss(P,look,lid,mo,.2 if wired else .42,max(0,min(1.15,pop)),brow=pop if wired else 0,puff=1 if gulp else (.45 if sip_ else 0),mo_s=1.0)
    mx,my,mt=kf(k,[(0,(3.5,-2.7,0)),(14,(3.5,-2.9,0)),(22,(.6,-2.6,.12)),(24,(.4,-2.35,.3)),(36,(.4,-2.25,.38)),(39,(3.7,-2.9,0)),(41,(3.8,-3.0,.0))])
    if gulp: my+=.1
    if k>43: mx+=(-1)**k*.07; mt=(-1)**(k//2)*.05
    mug(T(mx,my,1.7),tilt=mt,steam=k//2 if k<20 else None); paw(T(mx+1.42,my-.35,2.0,.2+mt*.5),grip=.6)
    if k>43:
        for i in range(3):   # coffee drops shaken out of the mug
            t=((k+i*3)%9)/9; put(piece(('ell',.13,.17),.16,.13,i,.01,.01),mat('#4A2A1C',.7,.3),T(mx-.5+i*.5+(i-1)*t*1.2,my+1.2+2.2*t-3.4*t*t,2.2),70+i)
# ---- 2 the dive
def dive(k):
    F=[1,1,1,1.35,2.2,3.8,6.2,9.5][min(k,7)]; op=k>=1; Py=-.45; my=-.15-1.98
    t=(F-1)/8.5; cx,cy=lp(0,0,t),lp(Py+my,0,min(1,t*2.2)); zf=F**.25
    bg(1,SKY,k); P=T(cx,cy-my*F,.02,0,F,F,zf)
    moss(P,(0,0),0,'wide' if op else 'grit',.2,1.1,brow=1,inside=ROSE,collar=F<3)
    if op:
        s=F/9.5; M=T(cx,cy-1.4*s,.02+(1.42)*zf,0,1.7*s,1.7*s,max(.25,s)); dozer(M,0,(0,.2),.45,'smile',sd=0)
# ---- 3 the pile
PILE=[]
def _pile():
    r=rnd(4)
    for row in range(8):
        for i in range(11):
            x=-8.6+i*1.72+(row%2)*.86+r.rand()*.3-.15; y=-5.2+row*1.22+r.rand()*.2-.1; PILE.append((row+r.rand()*1.5,x,y,row,int(r.rand()*3),r.rand()))
    PILE.sort()
_pile()
def sign(t,x=-5.7,y=3.4,z=.02):
    put(piece(('poly',((-1.75,.62),(0,.72),(1.75,.62),(1.85,0),(1.75,-.62),(0,-.7),(-1.75,-.62),(-1.85,0))),.3,.25,6,.02,.02),mat(MUST),at(x,y,z),1); f=(34-z)/34; words(t,x*f,y*f-.35,.7,BARK,z+.27)
def at(x,y,z,*a): f=(34-z)/34; return T(x*f,y*f,z,*a)
def pile(k):
    bg(2,ROSE,k); n=0 if k<7 else int(min(len(PILE),1.6*1.27**(k-7)+ (k-7)*1.0)); full=k>=26; hit=k>=33
    for i,(o,x,y,row,v,ph) in enumerate(PILE[:n]):
        born=next(q for q in range(7,60) if int(min(len(PILE),1.6*1.27**(q-7)+(q-7)))>i); a=k-born
        if abs(x)<1.5 and -3.9<y<-1.3: continue
        if abs(x)<1.9 and y<-2: v=1
        dy,sx,sy=[(1.5,.8,1.3),(0,1.25,.72),(0,.94,1.08)][a] if a<3 else (0,1,1); wv=.06*math.sin(k*.9+x) if full and not hit else 0
        look=((0-x)*.12,(.6-y)*.2) if hit else (.4*math.sin(ph*40),.3); L=math.hypot(*look); look=(look[0]/max(1,L),look[1]/max(1,L))
        dozer(T(x,y+dy+wv,.02+(7-row)*.2,(ph-.5)*.25,1.12*sx,1.12*sy),v,look,.25 if hit else (1. if blink(k,int(ph*34)) else .42+ph*.2),'o' if hit else ('smile','flat','smile')[v],cap=(i%5!=2),sd=i*3)
    sq=(1.22,.66) if k in(34,35) else ((1.1,.84) if k>35 else (1,1)); look=(-.7,.2) if 9<k<15 else ((.7,.2) if 15<=k<21 else (0,.35))
    if hit: look=(0,.9)
    ly=kf(k,[(3,-1.4),(5,-.8),(8,-2.7)]); hop=(.88,1.15) if k in(5,6,7) else ((1.2,.78) if k==8 else (1,1))
    dozer(at(0,ly,.02 if k<15 else 1.75,0,1.7*sq[0]*hop[0],1.7*sq[1]*hop[1]),0,look,1. if blink(k,22,30) or k in(34,35) else (.2 if hit else .45),'o' if hit else 'smile',cap=not hit,sd=0)
    if hit:
        y=[1.8,-.45,-.6,-.15,-.25][min(k-33,4)]+(.05*(-1)**k if k>38 else 0); s=[(.8,1.35),(1.2,.75),(1.12,.85),(.95,1.08),(1,1)][min(k-33,4)]
        jitter(at(0,y,2.3,0,1.2*s[0],1.2*s[1]),(.8*((k//5)%2*2-1) if k>39 else 0,0),'wide' if k<41 else 'grit',k//2,sd=20,leg=((-1)**k*.3,(-1)**k*.3) if k>39 else(0,0))
    if k>=3: sign('8 AM' if k<12 else('noon' if k<17 else('4 PM' if k<22 else '9 PM')),z=.02 if k<19 else 1.9)
# ---- 4 the smear into two slabs
def crescent(P,L,w,sd,col,H=.3,gl=.2): put(piece(('coil',((-L,-L*.12),(-L*.4,L*.14),(L*.35,L*.13),(L,-L*.18)),w*.5,w),H,w,sd,.02,.02),mat(col,gl),P,sd)
def split(k):
    bg(2,ROSE,k)
    if k<9:
        a=kf(k,[(0,0),(4,0),(6,-.5),(8,2.1)],lambda t:t); sx=1.55 if k>=7 else (.9 if 5<=k<7 else 1); sy=1/sx
        dozer(T(-3.6+a,-1.5,.02,-.12 if k>=7 else 0,1.9*sx,1.9*sy),0,(.9,.1),.5 if k<6 else .2,'flat' if k<6 else 'o',sd=0); jitter(T(3.6-a,-2.4,.3,.12 if k>=7 else 0,1.75*sx,1.75*sy),(-.9,.1),'grit' if k<6 else 'wide',k,sd=30); return
    if k<11:
        big=k==10; s=2.1 if big else 1.15; R=T(0,0,.02,-.55 if big else .25,s,s,1)
        put(piece(('poly',((-3.4,-.4),(-2.6,1.0),(-.6,1.7),(1.4,1.2),(2.4,.1),(.8,.35),(-.6,-.2),(-1.8,-1.3))),.5,.6,1,.05,.04),mat(TEAL),R,1); put(piece(('poly',((3.4,.4),(2.6,-1.0),(.6,-1.7),(-1.4,-1.2),(-2.4,-.1),(-.8,-.35),(.6,.2),(1.8,1.3))),.62,.6,2,.05,.04),mat(ORNG),R,2)
        for i,(x,y,q,pc) in enumerate(((-1.35,.72,.62,TEALD),(1.35,-.72,.7,ORNGD))):   # one dizzy eye each: a white ball with a rolled spiral
            put(piece(('ell',q,q),.3,.3,i,.02,.02),mat(WHITE,.35),R@T(x,y,.42),i); put(piece(('coil',tuple((round(q*.82*(1-t/13)*math.cos(t*.8+i*2),3),round(q*.82*(1-t/13)*math.sin(t*.8+i*2),3)) for t in range(12)),.085,.05),.14,.08,i,.01,.01),mat(INK,.5),R@T(x,y,.68),i+5)
        crescent(R@T(-2.3,.2,.45,.9),.8,.2,5,NAVY); crescent(R@T(2.2,-.25,.45,.9),.7,.1,4,ORNGD); crescent(R@T(.1,1.05,.45,-.1),.7,.12,3,CREAM)
        return
    put(piece(('poly',((-10,-7),(-10,7),(-2.3,7),(-1.2,3.5),(.0,0),(1.2,-3.5),(2.3,-7)),False),.35,.3,3,-1,.03,560),mat(TEAL,0,.45),T(-.05,0,.05),1)
    put(piece(('poly',((10,-7),(10,7),(-2.3,7),(-1.2,3.5),(.0,0),(1.2,-3.5),(2.3,-7)),False),.35,.3,8,-1,.03,560),mat(ORNG,0,.45),T(.07,0,.05),2)
    r=rnd(9)
    if k<15:
        for i in range(17):
            g=[1,.7,.4,.18][k-11]; x,y=r.rand()*11-5.5,r.rand()*7-3.5; q=(.18+.3*r.rand())*g; c=(WHITE,TEALD,ORNGD,NAVY)[i%4]; put(piece(('ell',.3,.3),.25,.3,i%3,.02,.02),mat(c,.2),T(x*(1+.12*(k-11)),y*(1+.12*(k-11)),.35,0,q/.3),i)
    b1=blink(k,20,26) or k<13; b2=k<12
    eye(T(-5.7,2.35,.36),0,0,.95,0,(.75,-.3),1. if b1 else .52,TEALD,.4,.08,1); eye(T(-3.35,2.45,.36),0,0,.88,0,(.75,-.3),1. if b1 else .52,TEALD,.4,-.06,5)
    jx=(-1)**k*.03
    eye(T(3.0+jx,2.3,.36),0,0,1.05,0,(-.75,.0) if k<30 else (.0,-.6),1. if b2 else 0,ORNGD,.22,0,11,shine=False); eye(T(5.5+jx,2.45,.36),0,0,1.15,0,(-.75,.0) if k<30 else (.0,-.6),1. if b2 else 0,ORNGD,.2,0,15,shine=False)
    if k>=13: mouth(T(-4.5,.75,.36,-.03),'flat',1.15,0,60); mouth(T(4.3,.55,.36),'grit',1.0,0,70)
    if k>=17: words('Adenosine',-4.45,-1.7,.84,'#33180F',.36)
    if k>=20: words('makes you sleepy',-4.3,-2.95,.5,'#33180F',.36)
    if k>=25: words('Caffeine',4.55,-1.7,.84,'#33180F',.36)
    if k>=28: words('takes its seat',4.75,-2.95,.5,'#33180F',.36)
# ---- 5 the stolen seats
CH=(-4.7,0,4.7)
def seats(k):
    bg(2,ROSE,k); sc=1.32; Y=-2.95
    for i,x in enumerate(CH):
        h=1-(.05 if k in{0:(8,38),1:(14,28),2:(22,)}[i] else 0); armchair(T(x,Y,.02,0,sc,sc*h),i*6)
    def sit(i,k0,kout,dirn,v,start):
        x=CH[i]
        if k<k0 or k>=kout+5: return
        if k<k0+7:
            t=(k-k0+1)/8; px=lp(start,x,t); py=lp(3,Y+1.0,t)+4*t*(1-t)*1.2; s=(.85,1.2) if t<.9 else (1.05,.95); dozer(T(px,py,.9,(.5-t)*.5*(-1 if start<x else 1),1.45*s[0],1.45*s[1]),v,(0,-.6),.4,'o',sd=i*20)
        elif k<kout:
            a=k-k0-7; s=[(1.25,.7),(.93,1.1),(1.04,.96)][a] if a<3 else (1,1+.02*math.sin(k*.6)); dozer(T(x,Y+1.0,.75,.06*math.sin(k*.3+i),1.4*s[0],1.4*s[1]),v,(0,0),kf(a,[(0,.3),(5,.6),(8,1)]),'smile',sd=i*20)
            if a>7:
                q=(k//3)%3
                for z in range(q+1): put(piece(('coil',((-.2,.2),(.2,.2),(-.2,-.2),(.2,-.2)),.05,.05),.12,.05,z,.01,.01),mat(CREAM),T(x+1.2+z*.35,1.2+z*.6,.5,.1,.8+z*.3),z)
        else:
            t=(k-kout)/4; dozer(T(x+dirn*(1+t*9),Y+2+4.6*t,2.2,-dirn*(.5+t*1.4),1.4*(1.7-.4*t),1.4*(.62+.3*t)),v,(0,.5),0,'o',cap=False,sd=i*20)
    sit(0,0,37,1,0,-9); sit(1,6,27,-1,2,-2)
    def jit(i,k0,start,v):
        if k<k0: return
        x=CH[i]; a=k-k0; d=1 if start>x else -1
        if a<3:
            X=[start,lp(start,x,.55),x+d*1.3][a]; jitter(T(X,Y+.9,1.4,d*.1,2.3 if a else 1.7,.95),(-d,0),'wide',a,legs=False,sd=60+i*20)
            for q in range(3 if i!=1 else 0): put(piece(('coil',((0,0),(1.4,.05),(2.6,0)),.1,.03),.14,.1,q,.01,.01),mat(ORNG),T(X+d*2.2+(0 if d>0 else -2.6),Y+1.3+q*.6,.4),q)
        else:
            s=[(1.3,.7),(.88,1.16),(1.06,.95)][a-3] if a<6 else (1,1); w=(-1)**(k+i)*.04 if a>8 else 0; jitter(T(x+w,Y+.95,.78,w,1.35*s[0],1.35*s[1]),((-1)**(k//6+i)*.8,0) if k<46 else (.25*(0-x)/5,-.8),'grit',(k//2+i),legs=False,sd=60+i*20)
    jit(2,18,10,0); jit(1,25,10,1); jit(0,35,-10,2)
    if k>=45:
        for i,(x,v) in enumerate(((-2.35,0),(2.35,2))):
            up=[.3,.75,1.1,1][min(k-45-i*2,3)] if k>=45+i*2 else 0
            if up: dozer(T(x,-6.7+1.95*up,2.6,(-.06,.06)[i],1.5),v,(.3*(1 if i else -1),.95),1. if blink(k,i*7,17) else .3,'sad',sd=200+i*20)
    if k>=43: words('Same seats. Wrong guests.',0,3.2,.78,CREAM)
# ---- 6 the crash
def arc(cx,cy,rx,ry,a,b,n=9): return [(cx+rx*math.cos(math.radians(a+(b-a)*i/(n-1))),cy+ry*math.sin(math.radians(a+(b-a)*i/(n-1)))) for i in range(n)]
LET=[('C',[arc(.62,1,.62,1,48,312)]),('R',[[(0,0),(0,1),(0,2)],[(0,2),(.55,1.98),(.98,1.75),(.98,1.3),(.55,1.02),(.1,1.0),(.5,.75),(.8,.4),(1.1,0)]]),('A',[[(0,0),(.3,.95),(.65,2.05)],[(.65,2.05),(1.0,.95),(1.3,0)],[(.24,.68),(.65,.66),(1.06,.68)]]),('S',[[(1.05,1.62),(.8,1.95),(.4,1.98),(.08,1.6),(.3,1.15),(.75,.9),(1.08,.5),(.8,.07),(.35,.02),(0,.38)]]),('H',[[(0,0),(0,1),(0,2)],[(1.05,2),(1.05,1),(1.05,0)],[(.0,1.02),(.5,1),(1.05,1.02)]])]
BASE=-2.75; STK=[]; SL=[]; _x=-6.45
for q_,(L_,ss) in enumerate(LET):
    for s in ss: STK.append([(round(_x+p[0]*1.72,3),round(p[1]*1.72,3)) for p in s]); SL.append(q_)
    _x+={'C':2.75,'R':2.7,'A':2.85,'S':2.6,'H':2}[L_]
LAND={0:23,2:27,4:31}; LX={0:-5.35,2:.05,4:5.5}
def crash(k):
    bg(5,'#22357A',k)
    words('When the caffeine wears off:',0,3.3,.72,CREAM)
    t0=2; sq=lambda q:([.62,.84,.7,.74][min(k-LAND[q],3)] if q in LAND and k>=LAND[q] else 1)
    for i,s in enumerate(STK):
        a=k-t0-i*1.6; h=sq(SL[i]); cx=LX.get(SL[i],0); w=1+(1-h)*.18
        if a<0: continue
        f=min(1,(a+1)/3); D=spline(s,10,False); m=max(4,int(len(D)*f)); D=D[:m][::max(1,m//9)] if f<1 else D[::4]; D=np.vstack([D,spline(s,10,False)[m-1]]); pts=tuple((round(cx+(float(x)-cx)*w,3),round(float(y)*h,3)) for x,y in D)
        put(piece(('coil',pts,.27,.25),.42,.26,i%4,.02,.015),mat(ORNG,.72),T(0,BASE,.04+.03*(i%2)),i)
        if f<1: put(piece(('ell',.4,.36),.55,.4,2,.03,.02),mat(ORNG,.72),T(pts[-1][0],BASE+pts[-1][1],.05),40)
    for q,kl in LAND.items():
        a=k-kl+3
        if a<0: continue
        top=BASE+3.44*sq(q); y=[top+5.5,top+5.5,top+1.25][a] if a<3 else top+.52; z=[(.85,1.2)]*3+[(1.3,.68),(.92,1.12),(1.05,.95)]; sx,sy=z[a] if a<6 else (1,1+.015*math.sin(k*.6))
        dozer(T(LX[q],y,.55,(.12 if q else -.1) if a<3 else 0,1.3*sx,1.3*sy),(0,0,1,0,0)[q],(0,-.7) if a<8 else (0,.1),kf(a,[(0,.2),(8,.45),(13,1)]),'o' if a<4 else 'smile',sd=300+q*20)
    done=t0+len(STK)*1.6+1
    if k>=done:
        for i,x in enumerate((-5.35,-3.72,-1.8,-1.02,1.28,2.6,4.45,6.26)):
            a=int(k-done-(i*5)%7)
            if a<0: continue
            c=a%11 if a>=4 else a; L=[.2,.4,.65,.9,1.05,.5,.3,.25,.25,.35,.5][c]; w=.13
            put(piece(('coil',((0,.1),(.0,-L*.5),(0,-L)),.12,w if c<5 else .1),.26,.13,i%3,.01,.01),mat(ORNG,.8),T(x,BASE,.05),60+i)
            if c<5: put(piece(('ell',.2,.25),.32,.2,1,.01,.01),mat(ORNG,.8),T(x,BASE-L,.06),70+i)
# ---- 8 good night
def night_end(k):
    bg(1,SKY,k); br=math.sin(k*2*math.pi/24); P=T(-3.35,-.75+.07*br,.02,.05+.012*br,.86,.86*(1+.012*br))
    moss(P,(0,0),1,'snore' if br>-.1 else 'oo',.42,0,puff=.5*max(0,br))
    s=.35+.75*(.5+.5*math.sin(k*2*math.pi/24-.5)); put(piece(('ell',.8,.8),.75,.8,3,.0,.01),mat('#A9D8EE',.85,.2),P@T(.78+.55*s,-.85+.3*s,1.3,0,s),90)
    for i in range(3):
        t=((k+i*8)%24)/24
        if t<.94: put(piece(('coil',((-.25,.28),(.05,.28),(.27,.27),(.02,.0),(-.25,-.28),(.02,-.28),(.27,-.27)),.075,.075),.17,.08,i,.01,.01),mat(CREAM,.1),T(.1+t*1.7+.15*math.sin(t*9),1.75+t*2.6,.05,-.25+.3*math.sin(t*9),.5+t*1.0),95+i)
    if k>=6: words('Last cup',4.55,.55,1.0,CREAM)
    if k>=9: words('by lunch.',4.55,-.95,1.0,CREAM)
    if k>=14:
        put(piece(('poly',((-1.8,.42),(0,.5),(1.8,.42),(1.92,0),(1.8,-.42),(0,-.48),(-1.8,-.42),(-1.92,0))),.24,.2,6,.02,.02),mat(MUST),T(4.55,-2.6,.02),1); words('Yawnsley',4.55,-2.83,.46,BARK,.24)
SC={'sip':(sip,56),'dive':(dive,8),'pile':(pile,50),'split':(split,42),'seats':(seats,62),'crash':(crash,44),'end':(night_end,48)}
if __name__=='__main__':
    n=sys.argv[1]; test=sys.argv[2]=='t'; fn,N=SC[n]; out=HERE+f'/{"t" if test else "f"}/{n}'; os.makedirs(out,exist_ok=True)
    setup(*((480,270,4) if test else (1440,810,6))); S.cycles.use_adaptive_sampling=False; S.cycles.max_bounces=2; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.denoising_quality="FAST"
    if test: S.render.threads_mode='FIXED'; S.render.threads=1
    st=int(sys.argv[3]) if len(sys.argv)>3 else 1; ks=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(0,N,st)
    for k in ks:
        p=f'{out}/{k:03d}.jpg'
        if os.path.exists(p) and not test: continue
        clear(); fn(k); shoot(p)
