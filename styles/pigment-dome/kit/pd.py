"""Pigment Dome: the film, frame by frame. python3 pd.py <outdir> <scene>[:frame,frame] ...   1920x1080, 30 fps
Change the numbers in ROWS and the words in each scene. Areas are drawn to scale: a dome twice as big in number is twice the paint."""
import numpy as np, cv2, os, sys, math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); H0=os.path.dirname(os.path.abspath(__file__)); W,H,FPS=1920,1080,30; INK=(17,17,17)
# name, label, paint, last year, forecast (thousands)
ROWS=[('returns','RETURNS','green',14,34),('billing','BILLING','teal',22,30),('sizing','SIZING','violet',27,118),('logins','LOGINS','gold',40,12),('refunds','REFUNDS','blue',61,52),('parcels','LATE PARCELS','red',84,96)]
D={r[0]:r for r in ROWS}
TIME=dict(wash=4.7,flood=4.9,horizon=3.0,rank=4.4,grow=4.6,inside=4.4,scene=4.6,grey=6.2,end=3.0)
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); L=lambda t,a,b:cl((t-a)/(b-a)); mix=lambda a,b,k:a+(b-a)*k
eio=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
eout=lambda x:1-(1-x)**3
E=lambda t,a,b:eio(L(t,a,b)); O=lambda t,a,b:eout(L(t,a,b))
ss=lambda x:(lambda y:y*y*(3-2*y))(np.clip(x,0,1))
def pyr(a):
    o=[a]
    while min(o[-1].shape[:2])>60:o.append(cv2.resize(o[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return o
@lru_cache(None)
def tex(n):
    a=np.array(Image.open(f'{H0}/tex/{n}.png').convert('RGB')).astype('f4')/255; m=np.array(Image.open(f'{H0}/tex/{n}-m.png').convert('RGB')).astype('f4')/255
    return pyr(np.dstack([a,m]))
@lru_cache(None)
def paper(): return np.array(Image.open(f'{H0}/tex/paper.png').convert('RGB'))[:H,:W].astype('f4')/255
def samp(P,cx,cy,s,box):
    """sample pyramid P so its centre sits at cx,cy with s screen px per texture px"""
    l=0
    while s<.6 and l<len(P)-1:l+=1;s*=2
    a=P[l];h,w=a.shape[:2];x0,y0,x1,y1=box
    A=np.float32([[1/s,0,(x0+.5-cx)/s+w/2-.5],[0,1/s,(y0+.5-cy)/s+h/2-.5]])
    return A,a
def disc(F,cx,cy,r,n,R=None,p=1.,clip=None,a=1.,grey=0.,dry=1.,free=False,mask=None,dx=0,dy=0,hole=None):
    """a circle of paint. R = size the paint is drawn at, p = how far it has spread, clip = the line it sits on, free = no round edge"""
    R=R or r
    if a<=0 or p<=0 or r<1:return
    x0,x1=max(0,int(cx-r-2)),min(W,int(cx+r+3));y0,y1=max(0,int(cy-r-2)),min(H,int(cy+r+3))
    if clip is not None:y1=min(y1,int(math.ceil(clip)))
    if x1<=x0 or y1<=y0:return
    A,t=samp(tex(n),cx+dx,cy+dy,R/690,(x0,y0,x1,y1))
    q=cv2.warpAffine(t,A,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    c,T,dr,ro=q[...,:3],q[...,3],q[...,4],q[...,5]
    yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');d=np.hypot(xx+.5-cx,yy+.5-cy)
    if p<1:
        P=p*1.28; cov=np.maximum(ss((P-T)/.09)*.34,ss((P-.16-T-.10*(ro-.5))/.07))
        if free:cov*=ss((r-d)/(r*.12)) if mask is None else 1
    else:cov=np.ones_like(T)
    if not free:
        cov=cov*np.clip(r-d+.5,0,1)
        amt=np.clip((dr-.72)/.2,0,1)*np.clip((d/r-.62)/.38,0,1)*dry
        cov=cov*(1-.9*np.clip((amt*1.25-ro)/.1,0,1))
        c=c*(1-.08*np.exp(-((r-d)/max(1.5,r*.008))**2))[...,None]
    if clip is not None:cov=cov*np.clip(clip-yy,0,1)
    if hole:hx,hr,hw=hole;cov=cov*(1-hw*np.clip(hr-np.hypot(xx+.5-hx,yy+.5-cy)+.5,0,1))
    if grey:g=(c@np.float32([.3,.55,.15]))[...,None];c=c*(1-grey)+(g*.75+.12)*grey
    if mask is not None:cov=cov*mask[y0:y1,x0:x1]
    F[y0:y1,x0:x1]*=1-(cov*a)[...,None]*(1-c)
def spr(F,P,cx,cy,s,a=1.):
    """paste a premultiplied RGBA pyramid, centre at cx,cy"""
    if a<=0:return
    h,w=P[0].shape[:2];x0,x1=max(0,int(cx-w*s/2-2)),min(W,int(cx+w*s/2+3));y0,y1=max(0,int(cy-h*s/2-2)),min(H,int(cy+h*s/2+3))
    if x1<=x0 or y1<=y0:return
    A,t=samp(P,cx,cy,s,(x0,y0,x1,y1));q=cv2.warpAffine(t,A,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)*a
    F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]
@lru_cache(None)
def font(sz,wt):
    f=ImageFont.truetype(f'{H0}/fonts/M.ttf',sz);f.set_variation_by_axes([wt]);return f
def prem(im):a=np.array(im).astype('f4')/255;a[...,:3]*=a[...,3:];return pyr(a)
@lru_cache(4000)
def word(t,sz,wt,col,tr):
    f=font(sz,wt);w=sum(f.getlength(c)+tr*sz for c in t)-tr*sz if tr else f.getlength(t);im=Image.new('RGBA',(int(w)+24,int(sz*1.5)),col+(0,));g=ImageDraw.Draw(im)
    if tr:
        x=12
        for c in t:g.text((x,sz*.75),c,font=f,fill=col+(255,),anchor='lm');x+=f.getlength(c)+tr*sz
    else:g.text((12,sz*.75),t,font=f,fill=col+(255,),anchor='lm')
    return prem(im),w
def text(F,t,x,y,s,a=1.,wt=600,col=INK,tr=0.,al='c'):
    b=160 if s>90 else 96;P,w=word(t,b,wt,col,tr);k=s/b;spr(F,P,x+(w*k/2 if al=='l' else -w*k/2 if al=='r' else 0),y,k,a);return w*k
@lru_cache(None)
def icon(n):return prem(Image.open(f'{H0}/tex/i-{n}.png'))
def rect(F,x0,y0,x1,y1,c=INK,a=1.):
    if a<=0 or x1<=x0:return
    X=np.clip(np.minimum(np.arange(W)+1,x1)-np.maximum(np.arange(W),x0),0,1);Y=np.clip(np.minimum(np.arange(H)+1,y1)-np.maximum(np.arange(H),y0),0,1)
    i,j=np.nonzero(Y)[0],np.nonzero(X)[0]
    if not len(i) or not len(j):return
    s=np.s_[i[0]:i[-1]+1,j[0]:j[-1]+1];m=(Y[i[0]:i[-1]+1,None]*X[None,j[0]:j[-1]+1]*a)[...,None];F[s]=F[s]*(1-m)+np.float32(c)/255*m
def line(F,y,k=1.,w=5.,a=1.):rect(F,0,y,W*k,y+w,INK,a)
def ring(F,cx,cy,r,clip,a=1.,col=(255,255,255),w=5.,dash=0):
    if a<=0:return
    x0,x1=max(0,int(cx-r-8)),min(W,int(cx+r+9));y0,y1=max(0,int(cy-r-8)),min(H,int(clip))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');d=np.hypot(xx+.5-cx,yy+.5-cy);m=np.clip(w/2-abs(d-r)+.5,0,1)
    if dash:m*=np.clip((np.cos(np.arctan2(yy-cy,xx-cx)*dash)+.25)*r/dash*2,0,1)
    m=(m*a)[...,None];F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-m)+np.float32(col)/255*m
def bar(F,t,a=1.,k=1.,x=96,y=70):
    """black title strip, wiped on from the left"""
    P,w=word(t,96,500,(255,255,255),.02);s=44/96;ww=w*s+60;rect(F,x,y,x+ww*k,y+76,INK,a)
    if k>.55:text(F,t,x+30,y+39,44,a*L(k,.55,1),500,(255,255,255),.02,'l')
def whirl(F,k):
    """spin and zoom out of a scene, with blur"""
    if k<=0:return F
    e=k**2.2;o=np.zeros_like(F);n=12
    for i in range(n):
        q=max(0,e-.16*k*i/n);M=cv2.getRotationMatrix2D((W*.55,H*.45),34*q,1+1.7*q);o+=cv2.warpAffine(F,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    o/=n;w=ss(np.float32((k-.55)/.45));return o*(1-w)+paper()*w
def lay(names,vals,k,gap,c=W/2):
    r=[k*math.sqrt(v) for v in vals];t=sum(r)*2+gap*(len(r)-1);x=c-t/2;o={}
    for n,q in zip(names,r):o[n]=(x+q,q);x+=2*q+gap
    return o
N0=[r[0] for r in ROWS];N1=sorted(N0,key=lambda n:D[n][4]);K0,K1,HZ,GAP=21.6,18.0,740,26
A0=lay(N0,[D[n][3] for n in N0],K0,GAP);A1={n:(x,K1*math.sqrt(D[n][4])) for n,(x,_) in lay(N1,[max(D[n][3:]) for n in N1],K1,14).items()}  # room for the dashed ring
kf=lambda v:f'{int(round(v))}K'
def row29(F,cam=(1,0,0),skip=(),a=1.,lab=1.,grey={},rings=1.):
    """the finished forecast row. cam = zoom, x and y shift"""
    z,ox,oy=cam;y=HZ*z+oy
    for n in N1:
        if n in skip:continue
        x,r=A1[n];x=x*z+ox;q=r*z;_,lb,c,o,v=D[n];g=grey.get(n,0);ro=K1*math.sqrt(o)*z
        disc(F,x,y,q,c,clip=y,a=a,grey=g)
        if v>o:ring(F,x,y,ro,y,a*.95*rings,w=4*z**.5)
        else:ring(F,x,y,ro,y,a*.5*rings,(110,110,105),3*z**.5,int(ro/6))
        top=max(q,ro);col=tuple(int(mix(17,140,g)) for _ in 'abc')
        text(F,kf(v),x,y-top-36*z,50*z,a*lab,600,col);text(F,lb,x,y+46*z,34*z,a*lab,600,col,.02)
        if v>o and ro>70*z:text(F,kf(o),x,y-ro+34*z,33*z,a*lab,700,(255,255,255))
def wash(t):
    F=paper().copy()
    for n,x,y,r,s,m in[('ash',360,300,430,0,.62),('blue',1500,330,520,.12,.6),('rose',980,860,470,.25,.55),('ash',1650,880,330,.35,.6),('gold',250,840,330,.3,.52)]:disc(F,x,y,r,n,p=m*O(t,s,s+2.6),free=True,a=.36)
    r=np.random.default_rng(4)
    for i in range(46):
        x,y,q=r.random()*W,r.random()*H,2+r.random()**3*15;k=O(t,.2+r.random()*1.4,1.0+r.random()*1.4)
        if k>0:disc(F,x,y,q*k,['ash','blue','rose','gold'][i%4],R=160,a=.7,dx=60*(i%5-2),dy=50*(i%3-1),dry=0)
    f=font(400,800);S='248,000';x=W/2-f.getlength(S)/2
    for i,(ch,n) in enumerate(zip(S,['red','gold','green','rose','blue','violet','rose'])):
        w=f.getlength(ch);M=Image.new('L',(W,H));ImageDraw.Draw(M).text((x,460),ch,font=f,fill=255,anchor='lm');q=.55+.15*i;p=O(t,q,q+1.3)
        if p>0:disc(F,x+w/2,460,260,n,p=p,free=True,mask=np.array(M).astype('f4')/255,dry=0)
        x+=w
    k=O(t,1.7,2.2);text(F,'questions reached one help desk last year',W/2,742+18*(1-k),56,k,500)
    return whirl(F,L(t,4.2,4.7))
def flood(t):
    F=paper().copy();k=17.2;A=lay(N0,[D[n][3] for n in N0],K0,GAP);c=mix(0,1,eout(L(t,.35,3.9))**1.0)
    z=mix(3.1,1,c);x0=A[N0[0]][0];cx=mix(x0+60,W/2,c);cy=540
    for i,n in enumerate(N0):
        x,r=A[n];s=.1+.5*i;x=(x-cx)*z+W/2;q=r*z;p=L(t,s,s+1.25+.1*i)
        disc(F,x,cy,q,D[n][2],p=1-(1-p)**1.7)
        a=O(t,s+.05,s+.45);w=max(.17,min(.34,46/r))*q;spr(F,icon(n),x+q*.5*(1-a),cy,w*2/400,a)
    return F
def horizon(t):
    A=lay(N0,[D[n][3] for n in N0],K0,GAP);F=paper().copy();y=HZ;up=E(t,.15,.9);dn=E(t,.8,1.6);k=E(t,.8,1.6);line_k=E(t,.35,.95)
    for n in N0:
        x,r=A[n];x1,r1=A0[n];cx,q=mix(x,x1,k),mix(r,r1,k);cy=mix(540,HZ-r-0,up) if t<.8 else mix(HZ-r,HZ,dn)
        cy=mix(mix(540,HZ-r-4,up),HZ,dn);disc(F,cx,cy,q,D[n][2],clip=HZ+3 if t>.6 else None)
        spr(F,icon(n),cx,cy,max(.17,min(.34,46/r))*q*2/400,1-L(t,.75,1.0))
        i=N0.index(n);v=O(t,1.45+.07*i,1.85+.07*i);text(F,kf(D[n][3]),x1,HZ-r1-36+20*(1-v),50,v);text(F,D[n][1],x1,HZ+46,34,v,600,tr=.02)
    line(F,HZ,line_k);bar(F,'WHAT PEOPLE ASKED IN 2026',k=E(t,1.2,1.7));return F
def rank(t):
    F=paper().copy();z=E(t,.5,1.9)
    for n in N0:
        _,lb,c,o,v=D[n];i=N0.index(n);m=E(t,.6+.06*i,1.75+.06*i);xa,ra=A0[n];xb,rb=A1[n];rs=K1*math.sqrt(o);x=mix(xa,xb,m);q=mix(ra,rs,m)
        g1=O(t,1.3,1.9);f=E(t,2.1,2.8);lo=1-L(t,.6,.8);hi=O(t,2.5+.05*N1.index(n),2.9+.05*N1.index(n))
        if v>o:
            disc(F,x,HZ,q,c,R=mix(ra,rb,m),clip=HZ,a=1-f);disc(F,x,HZ,rb*mix(.86,1,g1),c,R=rb,clip=HZ,a=mix(.34*g1,1,f));ring(F,x,HZ,rs,HZ,f*.95,w=4)
            if rs>70:text(F,kf(o),x,HZ-rs+34,33,hi,700,(255,255,255))
        else:disc(F,x,HZ,q,c,clip=HZ,a=1-f);disc(F,x,HZ,rb*mix(1.1,1,g1),c,clip=HZ,a=f);ring(F,x,HZ,rs,HZ,f*.5,(110,110,105),3,int(rs/6))
        text(F,kf(o),xa,HZ-ra-36,50,lo);text(F,lb,xa,HZ+46,34,lo,600,tr=.02)
        top=max(rb,rs) ;text(F,kf(v),xb,HZ-top-36+18*(1-hi),50,hi);text(F,lb,xb,HZ+46,34,hi,600,tr=.02)
    line(F,HZ);text(F,'Made-up numbers, for this example only',96,1010,30,O(t,2.7,3.1),500,(110,110,105),al='l');bar(F,'WHAT PEOPLE ASKED IN 2026',1-L(t,.1,.25));bar(F,'WHAT THEY WILL ASK IN 2029',k=E(t,.3,.8));return F
GX,GY,GR=720,872,590
def grow(t):
    F=paper().copy();x,r=A1['sizing'];z=mix(1,GR/r,E(t,.1,1.1));k=E(t,.1,1.1);sx=mix(x,GX,k);sy=mix(HZ,GY,k)
    ri=GR*math.sqrt(27/118)
    if t<1.1:row29(F,(z,sx-x*z,sy-HZ*z),('sizing',),1-L(t,.75,1.1),1-L(t,.1,.3))
    text(F,'Made-up numbers, for this example only',96,1010,30,1-L(t,.0,.3),500,(110,110,105),al='l')
    d=E(t,.15,1.0);full=r*z;inn=full*math.sqrt(27/118);g=1-(1-L(t,1.35,3.0))**2.2;q=mix(full,inn,d) if t<1.35 else mix(ri,GR,g)
    disc(F,sx,sy,q,'violet',R=full,clip=sy);line(F,sy,w=mix(5,7,k));ring(F,sx,sy,inn,sy,max(1-d,L(t,1.35,1.5)),w=mix(4,6,k))
    v=118*(q/GR)**2 if t>=1.35 else 27
    o=1-L(t,.1,.3);text(F,'118K',sx,sy-full-36,50,o);text(F,'SIZING',sx,sy+46,34,o,600,tr=.02);text(F,'27K',sx,sy-inn+34,33,o,700,(255,255,255))
    a=O(t,.9,1.2);text(F,'27K',sx,sy-inn+62,62,a,700,(255,255,255));text(F,'2026',sx,sy-inn+112,30,O(t,3.0,3.4),600,(255,255,255))
    if t>1.35:text(F,kf(v),sx,sy-q-52 if q<GR-1 else sy-q-52,78,L(t,1.35,1.6))
    text(F,'SIZING',sx,sy+66,54,a,600,tr=.02)
    b=O(t,2.6,3.1);text(F,'4.4x',1590,560+24*(1-b),200,b,700);b=O(t,2.85,3.35);text(F,'more people asking',1590,690+20*(1-b),40,b,500);text(F,'“will it fit me?”',1590,744+20*(1-b),40,b,500)
    bar(F,'WHAT THEY WILL ASK IN 2029');return F
SH=[(790,372),(588,470),(655,640),(742,606),(742,905),(1178,905),(1178,606),(1265,640),(1332,470),(1130,372),(1085,415),(1025,438),(960,446),(895,438),(835,415),(790,372)]
SH=[(960+(x-960)*.76,890+(y-905)*.86) for x,y in SH]
def path(F,P,k,w,a=1.,fill=0.,white=0):
    S=2;m=np.zeros((H*S,W*S),'u1');Q=np.array(P,float);seg=np.hypot(*np.diff(Q,axis=0).T);T=seg.sum()*k;o=[Q[0]]
    for i,s in enumerate(seg):
        if T<=0:break
        o.append(Q[i]+(Q[i+1]-Q[i])*min(1,T/s));T-=s
    cv2.polylines(m,[np.int32(np.array(o)*S*16)],False,255,int(w*S),cv2.LINE_AA,4);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
    if fill:f=np.zeros((H,W),'u1');cv2.fillPoly(f,[np.int32(Q*16)],255,cv2.LINE_AA,4);F*=1-(f.astype('f4')/255*fill)[...,None]
    m=(m*a)[...,None];F[:]=F*(1-m)+m if white else F*(1-m*.93)
def inside(t):
    F=paper().copy();e=E(t,0,.9);cx,cy,r=mix(GX,960,e),mix(GY,950,e),mix(GR,740,e);o=1-L(t,0,.3)
    disc(F,cx,cy,r,'violet',clip=cy,dry=1-e);line(F,cy,w=7);ring(F,cx,cy,r*math.sqrt(27/118),cy,o,w=6);text(F,'27K',cx,cy-r*.478+62,62,o,700,(255,255,255));text(F,'2026',cx,cy-r*.478+112,30,o,600,(255,255,255));text(F,'118K',cx,cy-r-52,78,o)
    text(F,'4.4x',1590,560,200,o,700);text(F,'more people asking',1590,690,40,o,500);text(F,'“will it fit me?”',1590,744,40,o,500);text(F,'SIZING',cx,cy+66*mix(1,.9,e),54,1,600,tr=.02)
    if t>.8:
        path(F,SH,E(t,.8,1.6),7,fill=.13*L(t,1.5,1.9))
        for i,(s,x0,y0,x1,y1,al) in enumerate([('SLEEVES  38%',728,560,664,600,'r'),('LENGTH  17%',794,770,650,770,'r'),('CHEST  29%',1060,740,1262,740,'l'),('SHOULDERS  16%',1090,490,1232,600,'l')]):
            b=1.5+.16*i;k=O(t,b,b+.3)*(1-E(t,4.0,4.3))
            if k>0:path(F,[(x0,y0),(x1,y1)],k,4,white=1);cv2_dot(F,x0,y0,10*k);text(F,s,x1+(-14 if al=='r' else 14),y1,38,O(t,b+.12,b+.42)*(1-L(t,4.0,4.2)),700,(255,255,255),al=al)
    bar(F,'WHAT THEY WILL ASK IN 2029',o);bar(F,'WHAT THEY WANT TO KNOW',k=E(t,.6,1.1));return F
def cv2_dot(F,x,y,r):
    a,b,c,d=int(y-r-2),int(y+r+3),int(x-r-2),int(x+r+3);yy,xx=np.mgrid[a:b,c:d].astype('f4');m=np.clip(r-np.hypot(xx+.5-x,yy+.5-y)+.5,0,1)[...,None];F[a:b,c:d]=F[a:b,c:d]*(1-m)+m
@lru_cache(None)
def port():
    """a painted harbour: container stacks and cranes, on the same line as the dome"""
    Y=860;C=np.ones((H,W,3),'f4');A=np.zeros((H,W),'f4');rg=np.random.default_rng(11);cols=['teal','gold','rose','blue','lemon','red','green','violet']
    def crane(x,h,s,k):
        m=Image.new('L',(W*2,H*2));g=ImageDraw.Draw(m);q=lambda *p:[(int(a*2),int(b*2)) for a,b in p];b=Y;w=9*s
        for d in(-70*s,60*s):g.line(q((x+d,b),(x+d*.8,b-h)),fill=255,width=int(w*2))
        g.line(q((x-70*s,b-h*.45),(x+60*s,b-h*.45)),fill=255,width=int(w*1.6));g.line(q((x-68*s,b-h*.45),(x+50*s,b-h)),fill=255,width=int(w));g.line(q((x-250*s*k,b-h),(x+190*s*k,b-h)),fill=255,width=int(w*2.6));g.line(q((x,b-h),(x,b-h-95*s)),fill=255,width=int(w*1.8))
        for d in(-240,-120,170):g.line(q((x,b-h-92*s),(x+d*s*k,b-h)),fill=255,width=5)
        g.line(q((x-150*s*k,b-h),(x-150*s*k,b-h+110*s)),fill=255,width=4);g.rectangle(q((x-196*s*k,b-h+110*s),(x-104*s*k,b-h+146*s)) if k>0 else q((x-104*s*k,b-h+110*s),(x-196*s*k,b-h+146*s)),fill=255)
        return np.array(m.resize((W,H),Image.LANCZOS)).astype('f4')/255
    def put(m,col):
        nonlocal A;C[:]=C*(1-m[...,None])+np.float32(col)*m[...,None];A=np.maximum(A,m)
    t=tex('ash')[0];wsh=cv2.resize(t[:,:,:3],(W,W))[:H]
    for x,h,s,k in[(470,470,1.0,1),(1330,560,1.2,-1),(1010,400,.8,1)]:m=crane(x,h,s,k);put(m*.96,0);C[:]=np.where(m[...,None]>.02,C*0+np.float32([.13,.17,.28])*(wsh+.25),C)*1
    cw,ch=134,58;hs=[2,3,5,4,6,5,3,4,6,4,5,3,2,1]
    for i,h in enumerate(hs):
        for j in range(h):
            x0=18+i*cw+int(rg.integers(-3,4));y1=Y-j*ch;x1=x0+cw-5;y0=y1-ch+3;n=cols[(i*3+j*5+int(rg.integers(0,3)))%8];u,v=rg.integers(100,1100,2);p=tex(n)[0][u:u+150,v:v+330,:3];p=cv2.resize(p,(x1-x0,y1-y0))
            C[y0:y1,x0:x1]=p*(.93 if (i+j)%2 else 1);A[y0:y1,x0:x1]=1
            for q in range(x0+10,x1-6,11):C[y0+6:y1-6,q:q+2]*=.72
            for a,b,c,d in((y0,y0+3,x0,x1),(y1-3,y1,x0,x1),(y0,y1,x0,x0+3),(y0,y1,x1-3,x1)):C[a:b,c:d]=np.float32([.1,.1,.13])
    C*=.9+.14*wsh[...,1:2];C[Y:]=1;A[Y:]=0;m=cv2.resize(np.array(Image.open(f'{H0}/tex/red-m.png').convert('RGB')).astype('f4')/255,(W,W))[420:420+H];xx=np.arange(W)/W
    e=ss((np.minimum(xx,1-xx)-.02-.10*(m[...,2]))/.05);A*=e.astype('f4');return np.clip(C,0,1),A,m[...,0],m[...,2]
def harbour(F,p,x,cy,r,a0=1.):
    o=np.clip(np.hypot(np.arange(W)[None]-x,np.arange(H)[:,None]-cy)-r,0,1).astype('f4')
    for n,a,b,q,s in[('blue',330,430,640,.0),('rose',1560,400,640,.1),('gold',1010,200,420,.2)]:disc(F,a,b,q,n,p=.56*cl(p*1.1-s),free=True,a=.5*a0,clip=cy,mask=o*ss((q-np.hypot(np.arange(W)[None]-a,np.arange(H)[:,None]-b))/(q*.25)).astype('f4'))
    C,A,T,ro=port();d=np.hypot((np.arange(W)-960)[None]/1100,((np.arange(H)-620)[:,None])/900).astype('f4');P=cl((p-.3)/.7)*1.5;m=(A*ss((P-.1-d-.35*(T-.3)-.22*(ro-.5))/.09)*a0)[...,None];F=F*(1-m)+C*m
    return F
def scene(t):
    F=paper().copy();e=E(t,0,.9);cy=mix(950,860,e);X=1500*(1-e)
    if e<1:disc(F,960+1650*e,mix(950,860,e),mix(740,640,e),'violet',clip=cy,dry=0);o=1-L(t,0,.35);path(F,[(x+1650*e,y+cy-950) for x,y in SH],1,7,o,.13*o)if o>0 else 0
    if e<1:text(F,'SIZING',960+1650*e,cy+66,49+5*e,1-L(t,0,.3),600,tr=.02)
    r=560;x=960-X;disc(F,x,cy,r,'red',clip=cy);ri=r*math.sqrt(84/96);f=1-L(t,1.5,1.9);ring(F,x,cy,ri,cy,f,w=6);text(F,'96K',x,cy-r-50,78,O(t,.5,.9)*f);text(F,'84K',x,cy-ri+66,62,O(t,.5,.9)*f,700,(255,255,255))
    p=1-(1-L(t,1.6,2.75))**1.8
    if p>0:
        F=harbour(F,p,x,cy,r)
    line(F,cy,w=7);text(F,'LATE PARCELS',x,cy+66,54,1,600,tr=.02);bar(F,'WHAT THEY WANT TO KNOW',1-L(t,0,.3));bar(F,'1 IN 3 IS STILL AT THE PORT',k=E(t,2.3,2.8));return F
def grey(t):
    F=paper().copy();x,r=A1['parcels'];e=E(t,0,.9);z=mix(560/r,1,e);sx,sy=mix(960,x,e),mix(860,HZ,e);G=E(t,1.4,1.9);keep=['logins','returns','sizing'];mg=E(t,3.0,4.0);out=1-L(t,3.0,3.5);fade=1-L(t,2.55,2.95)
    if t<.4:row29(F,(z,sx-x*z,sy-HZ*z),('parcels',),L(t,0,.4),0);row29(F,(z,sx-x*z,sy-HZ*z),[n for n in N1 if n!='parcels'],1,0);F=harbour(F,1,sx,sy,r*z,1-L(t,0,.3))
    elif mg<=0:row29(F,(z,sx-x*z,sy-HZ*z),lab=L(t,.5,.9)*fade,rings=fade,grey={n:G for n in N1 if n not in keep})
    else:
        KK=mix(K1,38.5,E(t,3.6,4.4));R1=38.5*math.sqrt(164);cy=mix(HZ,800,E(t,3.55,4.3));j=E(t,3.0,3.8);nest=E(t,3.45,4.1)
        for n in N1:
            if n in keep:continue
            xx,q=A1[n];disc(F,xx+60*(1 if xx>W/2 else -1)*mg,HZ,q,D[n][2],clip=HZ,a=out,grey=1)
        q1,q2,q3=[KK*math.sqrt(v) for v in (12,46,164)]
        xv,xg,xl=[mix(A1[n][0],960,j) for n in('sizing','returns','logins')]
        rg=mix(KK*math.sqrt(34),q2,nest);hw=L(t,3.15,3.4)
        disc(F,xv,cy,mix(KK*math.sqrt(118),q3,nest),'violet',clip=cy,hole=(xg,rg,hw));disc(F,xg,cy,rg,'green',clip=cy,hole=(xl,q1,hw),dry=1-nest);disc(F,xl,cy,q1,'gold',clip=cy,dry=1-nest)
        for q in(q1,q2):ring(F,960,cy,q,cy,L(t,4.1,4.4),w=6)
        for i,(w,q) in enumerate([('SIZING',(q2+q3)/2),('RETURNS',(q1+q2)/2-6),('LOGINS',q1*.42)]):text(F,w,960,cy-q,[40,32,25][i],O(t,4.5+.12*i,4.8+.12*i),700,(255,255,255) if i<2 else INK,.02)
        cy=mix(HZ,800,E(t,3.55,4.3));b=O(t,4.3,4.8);text(F,'164K',960,cy-R1-54+18*(1-b),84,b,700);b=O(t,4.5,5.0);text(F,'answered by three short videos',960,cy+66,50,b,500)
    text(F,'LATE PARCELS',sx,sy+66,54,1-L(t,0,.25),600,tr=.02)
    hy=sy if mg<=0 else mix(HZ,800,E(t,3.55,4.3));line(F,hy,w=mix(7,5,e))
    bar(F,'1 IN 3 IS STILL AT THE PORT',1-L(t,0,.2));bar(F,'WHICH ONES CAN A VIDEO ANSWER?',1-L(t,4.0,4.2),E(t,1.0,1.5));bar(F,'WHAT A VIDEO CAN ANSWER',k=E(t,4.2,4.7));return whirl(F,L(t,5.75,6.2))
def end(t):
    F=paper().copy()
    for n,x,y,r,s,m in[('violet',230,270,520,0,.52),('blue',1690,290,520,.1,.52),('rose',1640,1000,420,.2,.5),('gold',300,1010,400,.3,.5)]:disc(F,x,y,r,n,p=m*O(t,s,s+1.9),free=True,a=.7)
    r=np.random.default_rng(9)
    for i in range(22):
        a=r.random()*6.28;d=470+r.random()*260;k=O(t,.2+r.random()*.6,1+r.random()*.6);disc(F,960+d*math.cos(a)*1.2,500+d*math.sin(a)*.62,(3+r.random()**3*20)*k,['violet','blue','rose'][i%3],R=170,dry=0,dx=40*(i%5-2))
    k=O(t,.7,1.2);ring(F,557,500,58,500,k,INK,16);rect(F,477,500,637,508,INK,k);text(F,'Quillmoor',662,470,150,k,700,al='l');k=O(t,1.1,1.6);text(F,'Answer it once. On video.',960,640+16*(1-k),54,k,500);return F
def main():
    out=sys.argv[1]
    for a in sys.argv[2:]:
        s,_,l=a.partition(':');os.makedirs(f'{out}/{s}',exist_ok=True);n=round(TIME[s]*FPS)
        if '/' in l:i,m=map(int,l.split('/'));fr=range(i,n,m)
        else:fr=[int(x) for x in l.split(',')] if l else range(n)
        for i in fr:Image.fromarray((np.clip(globals()[s](i/FPS),0,1)*255+.5).astype('u1')).save(f'{out}/{s}/{i:04d}.jpg',quality=94,subsampling=0)
if __name__=='__main__':main()
