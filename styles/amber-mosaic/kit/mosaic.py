"""Amber Mosaic engine: dark film with one small line, pictures that break into pixels, flat fire-coloured blocks on a charcoal grid.
   python3 mosaic.py <scene> <outdir>             every frame as JPEG (1920x1080, 30 fps)
   python3 mosaic.py <scene> <out.jpg> 0.5 1.2    a contact sheet at those times
Scenes: pattern film arrow tags flashes wires title drop.  Beat = 0.6818 s (88 BPM).
The film scene needs the Blender frames from mill.py in $MILL (default ./r)."""
import skia,sys,os,math,random,numpy as np,cv2
from functools import lru_cache
W,H,FPS,B=1920,1080,30,60/88
HERE=os.path.dirname(os.path.abspath(__file__));MILL=os.environ.get('MILL',HERE+'/r')
BG,GRID,WHITE='1C1B1D','2D2B2E','FFF8EA'
FIRE=['FFD21A','FFA815','FF7D12','F54E16','DA1B0E'];PINK='F793CF';DEEP='9E1408'
C=lambda h,a=1.:skia.Color4f(int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,max(0,min(1,a)))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
lerp=lambda a,b,k:a+(b-a)*k
sm=lambda x:(lambda x:x*x*(3-2*x))(clamp(x))
io=lambda x:(lambda x:16*x**5 if x<.5 else 1-(-2*x+2)**5/2)(clamp(x))
out=lambda x:1-(1-clamp(x))**4
def pop(x):                     # grows past full size, then settles
    x=clamp(x);return 0 if x<=0 else 1-math.exp(-7*x)*math.cos(9*x) if x<1 else 1
def hsh(*a): return random.Random(hash(a)).random()
P=lambda col,a=1.,**k:skia.Paint(AntiAlias=k.pop('aa',True),Color4f=C(col,a),**k)
@lru_cache(None)
def font(sz,mono=False):
    f=skia.Font(skia.Typeface.MakeFromFile(HERE+'/fonts/'+('JetBrainsMono-Regular.ttf' if mono else 'Arimo.ttf')),sz);f.setSubpixel(True);f.setHinting(skia.FontHinting.kNone);f.setEdging(skia.Font.Edging.kAntiAlias);return f
def text(c,s,x,y,sz,col=WHITE,a=1.,mono=False,al=0.):
    f=font(sz,mono);w=f.measureText(s)
    if a>0: c.drawString(s,x-w*al,y,f,P(col,a))
    return w
def rect(c,x,y,w,h,col,a=1.,aa=True): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(col,a,aa=aa))
def line(c,s,times,t,x,y,sz,end=None,hot=False,al=.5,k=1.):
    """one centred line; each word fades in from 14 px to the right. hot: it lands orange and cools to white"""
    f=font(sz);ws=s.split();sp=f.measureText(' ');w=[f.measureText(q) for q in ws];X=x-(sum(w)+sp*(len(ws)-1))*al
    o=1 if end is None else 1-clamp((t-end)/.12)
    for q,qw,t0 in zip(ws,w,times):
        u=clamp((t-t0)/.22)
        if u>0:
            h=1-sm((t-t0-.16)/.2) if hot else 0;c1,c2=[[int(z[i:i+2],16) for i in (0,2,4)] for z in (WHITE,FIRE[3])];col=''.join('%02X'%round(lerp(m,n,h)) for m,n in zip(c1,c2))
            c.drawString(q,X+(1-out(u))*sz*.28,y+sz*.35,f,P(col,sm(u)*o*k))
        X+=qw+sp
# ---------------------------------------------------------------- pixel art
PAL=dict(Y=FIRE[0],A=FIRE[1],O=FIRE[2],R=FIRE[3],D=FIRE[4],E=DEEP,W=WHITE,B='FFF1D6',P=PINK,b='2F6BE0',c='7FB2FF',n='173A8C',s='C9D2DE',k='4B5360',t='B4713A',T='7A4522',G='5AD1A0',m='2F9E77',g='7FDDB6',j='1B6A52')
def mirror(rows): return [r+r[-2::-1] for r in rows]
MOTH=mirror(['.......W...','........W..','YYYYY....WB','YAAAAYY..BB','.YAAWAAYABB','.YAWDWAAABB','..AAWAAOOBB','..OOAOOOORB','...OOOORRRB','....RRRRRRB','...OORRRDRB','...OWORDD.B','...ROOD...B','....RD.....'])
MARK=[''.join('.' if q=='.' or j in(4,5) and i in(4,5,15,16) or j==11 and i in(4,16) else 'W' for i,q in enumerate(r)) for j,r in enumerate(MOTH)]
COCOON=mirror(['...AY','..AAY','.OAYA','.OAAY','OOYAA','OAAAY','OOAYA','ROOAA','RAOOY','.ROOA','.RROO','..RRO','...RR'])
SEED=['.O.','OYO','.R.']
SPOOL=mirror(['ttttttt','TTTTTTT','.sgssgs','.mmgmmm','.gmmmgm','.mmgmmm','.mgmmgm','.mmmgmm','.jmmmjm','.jjmjjj','TTTTTTT','ttttttt'])
BOOK=['.nnnnnnnn.','nbbbbbbbbn','nbcccccbbn','nbbbbbbbbn','nbccccbbbn','nbbbbbbbbn','nbbbbbYbbn','nbbbbbYbbn','nWWWWWYWWn','.nnnnnnnn.']
BELL=mirror(['....Y','....A','..YYA','.YYAA','.YAAA','.YAAO','.YAAO','YAAOO','OOOOO','....R'])
DROP=mirror(['....P','....P','...PP','...PP','..PPP','.PPPP','.WPPP','.WPPP','.PWPP','..RRR'])
ARROW=['..X..','..X..','..X..','..X..','X.X.X','.XXX.','..X..']
def art(c,rows,x,y,s,a=1.,f=None,col=None):
    """draws a pixel picture centred on x,y with cell size s; f(i,j) -> (dx,dy,alpha) moves single cells"""
    w=len(rows[0]);h=len(rows);x0=x-w*s/2;y0=y-h*s/2
    for j,r in enumerate(rows):
        for i,q in enumerate(r):
            if q=='.': continue
            dx=dy=0;k=1.
            if f:
                z=f(i,j)
                if z is None: continue
                dx,dy,k=z
            c.drawRect(skia.Rect.MakeXYWH(x0+(i+dx)*s-.25,y0+(j+dy)*s-.25,s+.5,s+.5),P(col or PAL.get(q,FIRE[3]),a*k,aa=not(col and a*k==1)))
def grid(c,x0,y0,x1,y1,s,a=1.,col=GRID,lw=1.5):
    p=P(col,a,StrokeWidth=lw,Style=skia.Paint.kStroke_Style)
    for i in range(math.floor(x0/s),math.ceil(x1/s)+1): c.drawLine(i*s,y0,i*s,y1,p)
    for j in range(math.floor(y0/s),math.ceil(y1/s)+1): c.drawLine(x0,j*s,x1,j*s,p)
# ---------------------------------------------------------------- pictures
rng=np.random.default_rng(3);GR=rng.normal(0,1,(1200,2100)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=(1-.42*np.clip(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None]
SPOT=(1-.46*np.exp(-((xx-W/2)/520)**2-((yy-H/2)/150)**2))[...,None];VIG=VIG*SPOT      # a soft dim patch keeps the line readable
GRADE=dict(vats=.66,cones=.95,loom=.80,spindles=.80,cloth=.74)
NF=dict(vats=66,cones=42,loom=66,spindles=48,cloth=84)
@lru_cache(8)
def raw(n,i): return cv2.cvtColor(cv2.imread(f'{MILL}/{n}/{i:03d}.png'),cv2.COLOR_BGR2RGB)
@lru_cache(8)
def shot(n,i,dark=True):
    i=int(clamp(i,0,NF[n]-1));im=cv2.resize(raw(n,i),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    if n in('cloth','vats'): g=im.mean(2,keepdims=True);im=g+(im-g)*1.22
    im=255*np.clip(im/255,0,1)**1.12
    if dark: im=im*GRADE[n]*VIG
    dx,dy=(i*337)%180,(i*211)%120
    return np.clip(im+GR[dy:dy+H,dx:dx+W,None]*4.5,0,255).astype(np.uint8)
def chunk(im,s):
    return cv2.resize(cv2.resize(im,(max(1,round(W/s)),max(1,round(H/s))),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)
def smear(im,k,cell=26,fine=False,seed=1):
    """pixels grow, then every bright run in a row is sorted from light to dark until the row is one long streak"""
    s=4 if fine else max(4,int(lerp(6,cell,sm(k*2.4))/2)*2);nh,nw=round(H/s),round(W/s);lo=cv2.resize(im,(nw,nh),interpolation=cv2.INTER_AREA);L=lo.astype(np.float32)@np.float32([.3,.59,.11])
    q=sm((k-.22)/.62);out_=lo.copy()
    if q>0:
        r=np.random.default_rng(seed);rows=np.repeat(r.random(nh//(5 if fine else 1)+1),5 if fine else 1)[:nh];mx=np.percentile(L,97)
        for j in range(nh):
            th=mx*(1-q*1.25)+rows[j]*22*(1-q);m=L[j]>th;d=np.flatnonzero(np.diff(np.r_[0,m.astype(np.int8),0]))
            for a,b in zip(d[::2],d[1::2]):
                if b-a>1: o=np.argsort(-L[j,a:b],kind='stable');out_[j,a:b]=lo[j,a:b][o]
        if not fine:
            e=(r.random((nh,nw))<.028*q)&(np.arange(nw)<nw*.72);pal=np.array([[245,78,22],[255,125,18],[47,200,170]],np.uint8);out_[e]=(out_[e]*.45+pal[r.integers(0,3,e.sum())]*.55).astype(np.uint8)
        else: out_=cv2.blur(out_,(int(1+24*q),1))
    return cv2.resize(out_,(W,H),interpolation=cv2.INTER_NEAREST if not fine else cv2.INTER_LINEAR)
def patch(a,b,k,s=40):
    """a cluster of blocks grows from the middle and shows the next picture before the cut"""
    nx,ny=W//s,H//s;lo=cv2.resize(b,(nx,ny),interpolation=cv2.INTER_AREA);lo=(np.clip(lo.astype(np.float32)*1.1+6,0,205)*cv2.resize(SPOT,(nx,ny))[...,None]*.9).astype(np.uint8)
    r=np.random.default_rng(9);j,i=np.mgrid[0:ny,0:nx];d=np.hypot((i-nx/2+.5)/nx*2.0,(j-ny/2+.5)/ny*1.35)+r.random((ny,nx))*.34;m=d<k
    M=cv2.resize(m.astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST).astype(bool);o=a.copy();o[M]=cv2.resize(lo,(W,H),interpolation=cv2.INTER_NEAREST)[M];return o
def put(c,im,r=None):
    i=skia.Image.fromarray(np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(),colorType=skia.kRGBA_8888_ColorType);c.drawImageRect(i,r or skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
def window(k): return skia.Rect.MakeXYWH(W/2*(1-k),H/2*(1-k),W*k,H*k)
def winsize(t,full):            # snaps open, creeps, then fills the frame
    return .46*out(t/.2)+.12*clamp(t/full)+(.42*io((t-full+.12)/.24) if t>full-.12 else 0)
# ---------------------------------------------------------------- 1 the pattern
CELL=(64,40)
def cellcol(i,j):
    v=(abs(i%14-7)+j)%13
    return {0:FIRE[0],1:FIRE[1],3:FIRE[3],4:FIRE[3],6:PINK,8:FIRE[2],9:FIRE[2] if (i%14)%7 else None}.get(v)
def pattern(c,t,T=5*B):
    c.clear(C(BG));cw,ch=CELL;n=42;row0=.22;dr=.068
    z=lerp(.56,1.3,io((t-1.85)/1.35))+.05*clamp((t-3)/1);live=(t-row0)/dr;cy=lerp(8*ch,24.4*ch,sm(t/2.3))+clamp(t-2.3)*14
    c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-n*cw/2,-cy)
    vis=int(clamp(live+7,0,60));p=P(GRID,1,StrokeWidth=1.5/z**.6,Style=skia.Paint.kStroke_Style)
    for j in range(vis+1): c.drawLine(0,j*ch,n*cw*clamp((live+7-j)*.8),j*ch,p)
    for i in range(0,n+1,2): c.drawLine(i*cw,0,i*cw,vis*ch,p)
    for j in range(60):
        u=live-j
        if u<=0: break
        lr=j%2==0
        for i in range(n):
            col=cellcol(i,j)
            if not col: continue
            x=(i if lr else n-1-i)/n;a=sm((u-x*1.0)/2.6)
            if a>0: rect(c,i*cw-.4,j*ch-.4,cw+.8,ch+.8,col,a)
        if u<1: x=n*cw*(u if lr else 1-u);rect(c,x-12,j*ch+10,24,20,WHITE,1)
        if j%4==2:
            a=clamp(u*.8);L=170*out(u/3);c.drawLine(-L,(j+.5)*ch,-8,(j+.5)*ch,P(WHITE,.6*a,StrokeWidth=2/z**.5));rect(c,-8,(j+.5)*ch-6,12,12,WHITE,a);text(c,f'row {j:02d}',-L-16,(j+.5)*ch+13,36,WHITE,a*.9,True,1)
    c.restore()
# ---------------------------------------------------------------- 2 the film
CUT=dict(vats=(0,2.5),cones=(2.5,4.25),loom=(4.25,6.75),spindles=(6.75,9),cloth=(9,13))
SZ=78
def film(c,t):
    b=t/B;n=next((k for k,(a,z) in CUT.items() if a<=b<z),'cloth');a,z=CUT[n];lt=(b-a)*B;i=int(round(lt*FPS))+dict(loom=2,cones=4).get(n,0);im=shot(n,i)
    if n=='vats':
        full=1.15*B;k=winsize(t,full)
        if b>1.85: im=patch(im,shot('cones',4,False),(b-1.85)/.65*1.12)
        if k<.995: pattern(c,5*B+t);put(c,im,window(k))
        else: put(c,im)
    elif n=='loom' and b>6.1: put(c,smear(im,(b-6.1)/.55))
    elif n=='spindles' and lt<.72: put(c,chunk(np.clip(shot(n,0)*1.25,0,255).astype(np.uint8) if 0 else shot(n,i),44 if lt<.60 else 20))
    elif n=='cloth' and b>12.45: put(c,smear(im,(b-12.45)/.5,fine=True))
    else: put(c,im)
    y=H/2
    line(c,'The best weavers',[.35*B,.75*B,1.15*B],t,W/2,y,SZ,2.5*B-.02)
    line(c,'know by touch.',[2.65*B,3.05*B,3.4*B],t,W/2,y,SZ,5.1*B)
    line(c,'They hear',[5.35*B,5.7*B],t,W/2,y,SZ,6.75*B-.02)
    line(c,'a loom go wrong.',[6.95*B,7.2*B,7.6*B,7.95*B],t,W/2,y,SZ,9*B-.02)
    line(c,'Then they retire.',[9.5*B,9.95*B,10.4*B],t,W/2,y,SZ)
# ---------------------------------------------------------------- 3 the arrow
def arrow(c,t):
    b=t/B;c.clear(C(BG));k=io((b-1.35)/1.15);z=lerp(1.55,1.0,k)*(1+.004*t);cy=lerp(0,190,k)-7*t
    c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(0,-cy);grid(c,-1100,-900,1100,1200,150)
    line(c,'What they know',[.05,.3,.55],t,0,0,70)
    u=out((t-1.0*B)/.3);art(c,ARROW,0,190+(1-u)*-70,13,u,col=FIRE[3])
    line(c,'walks out with them.',[1.9*B,2.2*B,2.55*B,2.9*B],t,0,380,70,hot=True);c.restore()
# ---------------------------------------------------------------- 4 word tags over glowing fibres
_r=np.random.default_rng(5);FIB=[(b,_r.normal(0,1),_r.normal(0,1),_r.random()*6,_r.random()) for b in range(3) for _ in range(46)]
def fibres(t):
    s=skia.Surface(W//2,H//2);c=s.getCanvas();c.clear(C('000000'));c.scale(.5,.5);T=np.linspace(-.05,1.05,70)
    for b,o1,o2,p,q in FIB:
        fan=np.clip((T-.38)/.6,0,1)**1.5;w=np.sin(3.2*T+p*.12+t*.55+b)
        if b==0: y=300-150*np.sin(T*2.4)+980*np.clip(T-.42,0,1)**1.7+22*w+o1*18+o2*125*fan;x=T*W*1.02
        elif b==1: y=70-20*T+200*T**2+16*w+o1*16+o2*46*fan;x=W*(1.02-T)
        else: y=1080-120*T+40*w+o1*26+o2*50*fan;x=T*W
        pa=skia.Path();pa.addPoly([skia.Point(float(m),float(n)) for m,n in zip(x,y)],False)
        col=['E0360C','FF7A14','FFB02A','B81E08'][int(q*3.99)] if b<2 else 'A8160A'
        for lw,a in ((13,.10),(5,.22),(1.8,.75 if b<2 else .3)): c.drawPath(pa,P(col,a*(.6+.4*math.sin(p+t*2)),StrokeWidth=lw,Style=skia.Paint.kStroke_Style,BlendMode=skia.BlendMode.kPlus))
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32);g=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(480,270)),(0,0),9),(960,540));a=np.clip(a*1.15+g*.55,0,255);a[...,1]=np.clip(a[...,1]+np.maximum(0,a[...,0]+g[...,0]*.4-250)*.35,0,255)
    return cv2.resize(a.astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)
NOTE=['Soak the wool twice if the room is dry .','Slow the loom when it starts to hum .','Blue needs longer than you think .','Never trust a brand new reed .']
TC=['3C78E6',FIRE[3],'8A6BC4',FIRE[4],'3E9B74','D9669F']
def tags(c,t):
    full=.95*B;k=winsize(t,full);im=fibres(t)
    if k<.995: arrow(c,5*B+t-.001);put(c,im,window(k))
    else: put(c,im)
    kk=min(1,k);c.save();c.translate(W/2,H/2);c.scale(kk,kk);f=font(58);y=-196;n=0;last=0
    for r,L in enumerate(NOTE):
        parts=[q for w in L.split(' ') for q in ([w] if '|' not in w else w.split('|'))];ws=[f.measureText(q)+32 for q in parts];x=-590
        for q,w in zip(parts,ws):
            h=hsh('t',r,n);t0=.16+h*.42;a=clamp((t-t0)/.08);ci=(last+1+int(hsh('c',n)*5))%6;last=ci;col=TC[ci];n+=1
            if a>0:
                fl=(t-(2.05*B+h*1.0*B))/.26;num=str(1000+int(hsh('n',n)*8999))[:max(1,min(4,len(q)))] if len(q)>1 else '7';sy=abs(math.cos(math.pi*clamp(fl)));s=num if fl>.5 else q
                c.save();c.translate(x,y+40);c.scale(1,max(.04,sy));rect(c,0,-40,w,80,col,a)
                if a>.6: text(c,s,w/2,20,58,WHITE,1,False,.5)
                c.restore()
            x+=w
        y+=98
    c.restore()
# ---------------------------------------------------------------- 5 three quick pictures
def glow(c,draw,sig):
    c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig,sig)));draw();c.restore();draw()
F1,F2,F3=1.35,1.3,1.6          # beats: cone, columns, ring
def flashes(c,t):
    b=t/B
    if F3<=b<F3+F1:            # a cone of yarn as one long glowing line
        t-=F3*B;b=t/B
        c.clear(C('000000'));turn=t*1.5;hot=b>.68;pts=[];n=64
        for i in range(n*40):
            u=i/(n*40);a=u*n*math.tau+turn;r=(235-150*u if u<.9 else 78)+3*math.sin(5*a+u*30);pts.append((960+r*math.cos(a),840-600*u+r*.26*math.sin(a),math.sin(a)))
        def d():
            for front in (0,1):
                p=skia.Path();on=False
                for x,y,s in pts:
                    if (s>=0)==bool(front): (p.lineTo if on else p.moveTo)(x,y);on=True
                    else: on=False
                c.drawPath(p,P(('FFB04A' if front else 'E0480F') if hot else ('9CC4FF' if front else '2C50E8'),.95 if front else .45,StrokeWidth=2.2 if front else 1.6,Style=skia.Paint.kStroke_Style,BlendMode=skia.BlendMode.kPlus))
        glow(c,d,10)
        for q in range(5): u=clamp((t-.05*q)/.2);text(c,['pull','twist','weight','damp','age'][q],1330,330+q*105+12,38,WHITE,u,True);c.drawLine(1225-22*q,330+q*105,1310,330+q*105,P(WHITE,.6*u,StrokeWidth=2));rect(c,1219-22*q,324+q*105,12,12,FIRE[3],u)
    elif b>=F3:                 # columns of blocks that stack up over blurred cloth
        t2=t-(F1+F3)*B;im=shot('cloth',20+int(t2*FPS),False);im=cv2.GaussianBlur(cv2.warpAffine(im,cv2.getRotationMatrix2D((980,420),16,2.6),(W,H)),(0,0),16);put(c,(im*.62).astype(np.uint8))
        lab=['touch','sound','colour','time'];x0,y0=610,800
        for q in range(4):
            x=x0+q*190;text(c,lab[q],x+65,y0+62,38,WHITE,clamp((t2-.05*q)/.1),False,.5)
            for i in range((7,4,8,3)[q]):
                u=clamp((t2-.05*q-.055*i)/.09)
                if u>0: rect(c,x,y0-72*(i+1)-(1-out(u))*40,130,60,FIRE[i//2],u)
    else:                       # a ring of blocks, every one tied to the others
        t3=t;c.clear(C('000000'));n=44;R=380;pt=[(960+R*1.25*math.cos(q/n*math.tau-1.57+t3*.12),540+R*math.sin(q/n*math.tau-1.57+t3*.12)) for q in range(n)];g=out((t3-.28)/.55)
        def d():
            for i in range(n):
                for s,col in ((11,'C2349A'),(15,'FF7A14'),(19,'8E2BB8'),(7,'F54E16')):
                    x,y=pt[i];X,Y=pt[(i+s)%n];c.drawLine(x,y,lerp(x,X,g),lerp(y,Y,g),P(col,.42,StrokeWidth=1.5,BlendMode=skia.BlendMode.kPlus))
        if g>0: glow(c,d,7)
        for i,(x,y) in enumerate(pt):
            if t3>hsh('r',i)*.32: rect(c,x-11,y-11,22,22,FIRE[3])
# ---------------------------------------------------------------- 6 icons, card and wires
GLY=dict(a=['..X..','.X.X.','X...X','.X.X.','..X..'],b=['XXXXX','X...X','X.X.X','X...X','XXXXX'],c=['X.X.X','X.X.X','XXXXX','..X..','..X..'],d=['X.X.X','.X.X.','X.X.X','.X.X.','X.X.X'],e=['.X.X.','XXXXX','XXXXX','.XXX.','..X..'],f=['.XXX.','X...X','X.X.X','X...X','.XXX.'])
def tile(c,x,y,s,rows,cell,a=1.,glowa=0.):
    if s<=0: return
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-85*s,y-85*s,170*s,170*s),12*s,12*s)
    if glowa>0: c.drawRRect(r,P('FFB48A',.5*glowa*a,Style=skia.Paint.kStroke_Style,StrokeWidth=10,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawRRect(r,P(BG,a));c.drawRRect(r,P('5A565C',a,Style=skia.Paint.kStroke_Style,StrokeWidth=2));art(c,rows,x,y,cell*s,a)
def wire(c,pts,k,dots,t,a=1.):
    p=skia.Path();p.moveTo(*pts[0]);[p.lineTo(*q) for q in pts[1:]];m=skia.PathMeasure(p,False);L=m.getLength();s=skia.Path();m.getSegment(0,L*clamp(k),s,True);c.drawPath(s,P('57535A',a,Style=skia.Paint.kStroke_Style,StrokeWidth=2.5))
    for d in range(dots):
        u=((t*.42+d/dots)%1);q=m.getPosTan(L*u)
        if u<k and q: x,y=(q[0].x(),q[0].y());rect(c,x-4,y-4,8,8,WHITE,a)
    return m,L
def card(c,x,y,w,h,g,a=1.):
    r=skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h);c.drawRect(r,P(BG,a));c.drawRect(r,P('67636A',a,Style=skia.Paint.kStroke_Style,StrokeWidth=2.5))
def cells(c,x,y,n,s,k,a=1.):
    p=P('413E43',a,StrokeWidth=1.5);h=n*s
    for j in range(n+1):
        if j/n<=k+.001: c.drawLine(x-h/2,y+h/2-j*s,x+h/2,y+h/2-j*s,p)
    for i in range(n+1): c.drawLine(x-h/2+i*s,y+h/2,x-h/2+i*s,y+h/2-h*clamp(k),p)
def typed(c,s,x,y,sz,t,a=1.):
    f=font(sz);X=x-f.measureText(s)/2
    for i,q in enumerate(s):
        u=clamp((t-i*.045)/.16)
        if u>0: c.drawString(q,X+f.measureText(s[:i]),y+(1-out(u))*16,f,P(WHITE,u*a))
IC=[(BOOK,9.5),(BELL,10),(DROP,10),(SPOOL,8)]
XS=(-560,0,560)
def machine(c,t,a=1.):
    """everything on the wires scene, drawn round 0,0"""
    b=t/B;mv=io((b-1.7)/1.0);S=[.05,.17,.29,.41]
    big=io((b-2.0)/.8);sq=io((b-7.0)/.7);cw=lerp(170,400,big);ch=lerp(170,lerp(500,400,sq),big);cy=lerp(0,0,big)
    # wires: three in at the top, two out at the bottom
    wk=out((b-3.0)/1.1);gone=1-clamp((b-7.1)/.5)
    if wk>0 and gone>0:
        top=-ch/2;bot=ch/2;paths=[]
        for i,x in enumerate(XS): e=(i-1)*70;paths.append([(x,-560),(x,top-90),(e,top-90),(e,top)] if i!=1 else [(0,-560),(0,top)])
        for x in (-400,400): e=x/6;paths.append([(e,bot),(e,bot+70),(x,bot+70),(x,620)])
        chips=[(0,.36,1,'a'),(1,.38,3,'b'),(2,.30,2,'c'),(3,.62,1,'d'),(4,.62,3,'e'),(0,.02,0,'f'),(2,.02,3,'e')]
        for q,pts in enumerate(paths): wire(c,pts,wk if q<3 else out((b-3.8)/1.),3,t+q*.21,gone*a)
        for q,u0,col,g in chips:
            pts=paths[q];p=skia.Path();p.moveTo(*pts[0]);[p.lineTo(*z) for z in pts[1:]];m=skia.PathMeasure(p,False);st=3.3+.18*q+(.9 if u0<.1 else 0);s=pop((b-st)*B/.45)*(1-sm((b-6.5-.09*q)/.45));u=u0+.05*(b-3.3)*(.8 if q%2 else 1)
            pt=m.getPosTan(m.getLength()*clamp(u))
            if s>0 and pt: x,y=pt[0].x(),pt[0].y();rect(c,x-46*s,y-46*s,92*s,92*s,FIRE[col]);art(c,GLY[g],x,y,8*s,1,col=WHITE)
    # source tiles rise away while the last one becomes the card
    for i in range(3):
        rows,cs=IC[i];x=lerp((i%2-.5)*200,XS[i],mv);y=lerp((i//2-.5)*200,-330,mv);s=pop((t-S[i])/.42)*lerp(1,.62,mv)*(1-sm((b-3.0)/.4));tile(c,x,y,s,rows,cs)
    x=lerp(100,0,mv)
    if big<=0: tile(c,x,lerp(100,0,mv),pop((t-S[3])/.42),SPOOL,8,1,sm((b-1.05)/.3)*(1-sm((b-2.0)/.4)))
    else:
        card(c,x,cy,cw,ch,1);gy=lerp(-45,0,sq)*big;gk=out((b-2.35)/.6)
        cells(c,x,gy,22,16,gk)
        z=lerp(8,16,io((b-2.75)/.35));dec=(b-5.0)/1.35
        def f(i,j):
            h=hsh('d',i,j);u=(dec-h*.8)/.2
            return (0,0,1) if u<=0 else ((0,u*1.6,1-u) if u<1 else None)
        if dec<1.05: art(c,SPOOL,x,gy,z,1,f)
        if b>5.75 and b<7.9: s=pop((b-5.75)*B/.3);art(c,SEED,0,gy,16*(s if s>0 else 0))
        if b>7.75:            # seed, cocoon, then the moth slides in slice by slice
            k=(b-7.75)*B
            if b<9.0: art(c,COCOON,0,gy,16,1,lambda i,j:(0,0,1) if hsh('c',i,j)*.28+abs(j-6)*.02<k else None)
            else:
                k=(b-9.0)*B;art(c,MOTH,0,gy,16,1,lambda i,j:(lambda u:(round((1-out(u))*(9 if j%2 else -9)),0,clamp(u*3)) if u>0 else None)((k-abs(j-6)*.018)/.26))
        na=1-sm((b-6.9)/.3)
        if b<5.35: typed(c,'The old way',x,ch/2-34,40,t-2.6*B,1-clamp((b-5.2)/.15))
        else: typed(c,'Your way',x,ch/2-34,40,t-5.4*B,na)
def rails(c,k,a,right=1.):
    """faint lines that plug into the card, with white studs"""
    R=[[(-200,-90),(-520,-90),(-520,-700)],[(-200,60),(-1300,60)],[(-60,-200),(-60,-700)],[(120,-200),(120,-420),(900,-420),(900,-700)],[(200,30),(1500,30)],[(60,200),(60,430),(1200,430),(1200,700)],[(-90,200),(-90,700)]]
    for i,p in enumerate(R):
        u=out((k-i*.07)/.5)
        v=right if i==4 else 1
        if u>0 and v>0: wire(c,p,u,0,0,a*.7*v);x,y=p[0];rect(c,x-6,y-6,12,12,WHITE,a*v*clamp(u*4))
def wires(c,t):
    b=t/B;c.clear(C(BG));c.save();c.translate(W/2,H/2);z=1+.006*t;c.scale(z,z)
    if b>7.3: rails(c,(b-7.3)*B,1)
    machine(c,t);c.restore()
# ---------------------------------------------------------------- 7 the name
def title(c,t):
    b=t/B;c.clear(C(BG));k=io((b-.1)/.95);z=1.06-.06*k+.005*t;x=lerp(0,-560,k);lift=io((b-4.3)/.75)
    c.save();c.translate(W/2,H/2-lift*1150);c.scale(z,z);c.save();c.translate(x,0);rails(c,9,1,1-clamp((b-.3)/.5));card(c,0,0,400,400,1);cells(c,0,0,22,16,1)
    def f(i,j):
        h=hsh('m',i,j);s=math.sin((i+j*.6)*.35-t*5.5);return (0,0,1)
    art(c,MOTH,0,0,16,1,f);u=(b-1.6)/.9
    if 0<u<1:
        c.save();p=skia.Path();q=lerp(-260,300,u);p.addPoly([skia.Point(q,-200),skia.Point(q+70,-200),skia.Point(q-60,200),skia.Point(q-130,200)],True);c.clipPath(p);art(c,MOTH,0,0,16,1,None,'FFF3C4');c.restore()
    c.restore();c.restore()
    k=(b-.85)*B
    if k>0:                     # the name starts as fat grey pixels and sharpens in steps
        s=next((s for s,e in ((36,.10),(22,.20),(14,.30),(8,.40),(4,.48)) if k<e),1);w0,h0=1150,300
        S=skia.Surface(w0,h0);d=S.getCanvas();d.clear(skia.ColorTRANSPARENT);text(d,'Wefthold',20,212,218,WHITE,1);im=S.makeImageSnapshot()
        a=clamp(.25+k/.5);yo=H/2-h0/2+12-lift*1150
        if s>1:
            a_=S.toarray(colorType=skia.kRGBA_8888_ColorType);q=cv2.resize(cv2.resize(a_,(w0//s,h0//s),interpolation=cv2.INTER_AREA),(w0,h0),interpolation=cv2.INTER_NEAREST);im=skia.Image.fromarray(q.copy(),colorType=skia.kRGBA_8888_ColorType)
        c.drawImage(im,700,yo,skia.SamplingOptions(),P(WHITE,a))
# ---------------------------------------------------------------- 8 last line, then five stripes let the mark down on threads
def drop(c,t):
    b=t/B;c.clear(C(BG))
    line(c,'Keep what your best people know.',[.05+.13*i for i in range(6)],t,W/2,H/2,66,(2.75+.72)*B)
    f0=2.75;sw=66;ph=[.12,.05,0,.08,.15]
    if b<f0: return
    k=io((b-4.0)/1.0);z=lerp(1.0,.52,k)       # stripes fall, camera pulls back to the mark
    w=lerp(sw*2.2,sw,k);bottom=[H*1.25*(clamp((b-f0-p)/.95)**2.6) for p in ph];cell=16.;my=H/2+20;up=io((b-5.05)/.6)
    mh=len(MARK)*cell;edge=my-mh/2
    if b<4.0:
        for i in range(5): x=W/2+(i-2.5)*w;rect(c,x-.5,-5,w+1,bottom[i],FIRE[i])
    else:
        w=lerp(sw*2.2,3*cell,k);bt=lerp(H*1.25,edge+2*cell,k);tp=lerp(-5,edge+2*cell,up)
        for i in range(5): x=W/2+(i-2.5)*w;rect(c,x-.5,tp,w+1,max(0,bt-tp),FIRE[i])
        art(c,MARK,W/2,my+lerp(H*.8,0,k),lerp(cell*1.8,cell,k),1,None,WHITE)
        text(c,'Wefthold',W/2,my+230,64,WHITE,sm((b-5.75)/.4),False,.5)
SC=dict(pattern=(pattern,5),film=(film,13),arrow=(arrow,5),tags=(tags,4),flashes=(flashes,F1+F2+F3),wires=(wires,10.5),title=(title,5.1),drop=(drop,8.4))
ORDER=list(SC)
def frame(n,t): s=skia.Surface(W,H);SC[n][0](s.getCanvas(),t);return s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
def spans():
    """whole frames per scene, so the cuts stay on the beat"""
    o={};x=0
    for n in ORDER: a=round(x*B*FPS);x+=SC[n][1];o[n]=(a,round(x*B*FPS))
    return o
if __name__=='__main__':
    n,o=sys.argv[1:3];ts=[float(x) for x in sys.argv[3:]]
    if ts:
        cs=4;w=640;im=np.zeros((((len(ts)+cs-1)//cs)*360,cs*w,3),np.uint8)
        for i,t in enumerate(ts):
            f=cv2.resize(frame(n,t),(w,360),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{t:.2f}',(6,18),0,.5,(0,255,255),1);im[i//cs*360:i//cs*360+360,(i%cs)*w:(i%cs+1)*w]=f
        cv2.imwrite(o,im[...,::-1])
    else:
        os.makedirs(o,exist_ok=True);a,z=spans()[n];part=os.environ.get('PART','0/1').split('/')
        for i in range(int(part[0]),z-a,int(part[1])): cv2.imwrite(f'{o}/{i:04d}.jpg',frame(n,i/FPS)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
