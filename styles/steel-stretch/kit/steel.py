"""Steel Stretch engine: words lit like steel whose letters stretch to fill the frame.
   python3 steel.py <scene> <outdir>            every frame as JPEG (1920x1080, 24 fps)
   python3 steel.py <scene> <out.jpg> 0.5 1.2   a contact sheet at those times
Scenes: stretch macro schematic dial warp roll wall end. Beat = 0.375 s (160 BPM)."""
import skia, sys, os, math, random, numpy as np
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
W,H,FPS,B=1920,1080,24,.375
M,G=28,24                      # frame margin, gap between rows
HERE=os.path.dirname(os.path.abspath(__file__));R=os.environ.get('SS_RENDERS',HERE+'/r')
F=TTFont(HERE+'/fonts/RobotoFlex.ttf');CM=F.getBestCmap();CAP=1456/2048*F['head'].unitsPerEm
class SP(BasePen):
    def __init__(s,gs): super().__init__(gs); s.p=skia.Path()
    def _moveTo(s,a): s.p.moveTo(a[0],-a[1])
    def _lineTo(s,a): s.p.lineTo(a[0],-a[1])
    def _curveToOne(s,a,b,c): s.p.cubicTo(a[0],-a[1],b[0],-b[1],c[0],-c[1])
    def _qCurveToOne(s,a,b): s.p.quadTo(a[0],-a[1],b[0],-b[1])
    def _closePath(s): s.p.close()
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
lerp=lambda a,b,k:a+(b-a)*k
smooth=lambda x:(lambda x:x*x*(3-2*x))(clamp(x))
out=lambda x:1-(1-clamp(x))**4
def snap(x):                   # fast arrival, 3 % overshoot, settled in ~0.3 s
    x=clamp(x);return 1-math.exp(-9*x)*math.cos(7.5*x) if x<1 else 1.
def heavy(w): return np.interp(w,[25,45,75,151],[660,770,850,880])
@lru_cache(None)
def gset(w,wt): return F.getGlyphSet(location=dict(wdth=w,wght=wt,opsz=60))
@lru_cache(None)
def glyph(ch,w,wt):
    """outline with cap height 1, ink box and advance"""
    gs=gset(w,wt);g=gs[CM[ord(ch)]];p=SP(gs);g.draw(p);m=skia.Matrix();m.setScale(1/CAP,1/CAP);p.p.transform(m);p.p=skia.Simplify(p.p) or p.p
    return p.p,p.p.getBounds() if ch!=' ' else None,g.width/CAP
q=lambda w:round(w*2)/2
KERN={'TA':.13,'AT':.13,'TY':.03,'XT':.05,'AV':.12,'FA':.08,'LT':.08,'AY':.1}
def layout(txt,w,k=1.,thin=0.,widths=None):
    """[(path,x)], ink width; cap height 1"""
    x=0;o=[]
    for i,ch in enumerate(txt):
        ww=q(clamp(widths[i] if widths else w,25,151));wt=round(lerp(heavy(ww),250,thin)/10)*10
        p,b,a=glyph(ch,ww,wt)
        if ch==' ': x+=.20+.10*(ww-25)/126;continue
        pad=lerp(.034,.05,(ww-25)/126)
        x-=KERN.get(txt[i-1:i+1],0)*lerp(.35,1,(ww-25)/126) if i else 0
        o.append((p,x-b.left()));x+=b.width()+pad
    return o,max(.01,x-pad)
@lru_cache(None)
def table(txt): return [(w,layout(txt,w)[1]) for w in range(25,152,6)]
def fit(txt,ratio):
    t=table(txt);return float(np.interp(ratio,[r for _,r in t],[w for w,_ in t]))
def word(txt,x,y,w,h,thin=0.,widths=None):
    """path of a word whose letters are stretched so it fills the box exactly"""
    ax=fit(txt,w/h) if widths is None else None
    o,iw=layout(txt,ax,thin=thin,widths=widths);sx=w/iw if widths is None else h
    P=skia.Path()
    for p,px in o:
        m=skia.Matrix();m.setScale(sx,h);m.postTranslate(x+px*sx,y+h);P.addPath(p,m)
    return P
# ---- light
rng=np.random.default_rng(3)
_n=rng.integers(0,256,(540,960),np.uint8);_n=np.repeat(np.repeat(_n,2,0),2,1)
GRAIN=skia.Image.fromarray(np.dstack([_n,_n,_n,np.full_like(_n,255)]).copy(),colorType=skia.kRGBA_8888_ColorType)
g8=lambda v:skia.ColorSetRGB(*[int(clamp(v)*255)]*3)
def steel(c,path,pos,lo=.52,hi=.99,ang=12,wide=1050,edge=True):
    """brushed-steel light: a pool of white that slides over mid-grey metal. pos: 0..1 across the frame"""
    a=math.radians(ang);dx,dy=math.cos(a),math.sin(a);cx=lerp(-300,W+300,pos);p0=(cx-dx*wide,H/2-dy*wide);p1=(cx+dx*wide,H/2+dy*wide)
    cols=[g8(lo),g8(lerp(lo,hi,.30)),g8(hi),g8(hi),g8(lerp(lo,hi,.30)),g8(lo)]
    sh=skia.GradientShader.MakeLinear([p0,p1],cols,[0,.24,.44,.56,.76,1.],skia.TileMode.kRepeat)
    c.saveLayer(None,None);c.drawPath(path,skia.Paint(AntiAlias=True,Shader=sh))
    if edge: # letters are solid metal: thin shade just inside every edge
        c.drawPath(path,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,Color=skia.ColorSetARGB(70,0,0,0),BlendMode=skia.BlendMode.kSrcATop,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,4)))
    pt=skia.Paint(BlendMode=skia.BlendMode.kSrcATop,Alphaf=.035);c.drawImage(GRAIN,0,0,skia.SamplingOptions(),pt);c.restore()
def glow(c,path,a,sig=26,col=(255,255,255)):
    if a>0.01: c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(255*a),*col),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sig)))
@lru_cache(160)
def img(n,i): return skia.Image.open(f'{R}/{n}/{i:03d}.png')
TBOX=None
def tbox():
    """ink box of the product in the turn renders (same in every frame)"""
    global TBOX
    if TBOX is None:
        a=np.asarray(img('turn',0).toarray())[...,3]>40;ys,xs=np.where(a);TBOX=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    return TBOX
def product(c,deg,x,y,h,alpha=1.,dim=1.):
    """the grinder, turned by deg, its ink box at x,y with height h; returns the width"""
    i=int(round(deg/5))%72;l,t,r,b=tbox();k=h/(b-t);w=(r-l)*k
    p=skia.Paint(AntiAlias=True,Alphaf=alpha)
    if dim<1: p.setColorFilter(skia.ColorFilters.Matrix([dim,0,0,0,0,0,dim,0,0,0,0,0,dim,0,0,0,0,0,1,0]))
    pad=8;im=img('turn',i)
    c.drawImageRect(im,skia.Rect.MakeLTRB(l-pad,t-pad,min(r+pad,im.width()),min(b+pad,im.height())),skia.Rect.MakeXYWH(x-pad*k,y-pad*k,w+2*pad*k,h+2*pad*k),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p);return w
def pw(h): l,t,r,b=tbox();return (r-l)/(b-t)*h
IW,IH=W-2*M,H-2*M
V,BL,PK,PE=(112,58,255),(62,84,255),(214,120,214),(255,196,160)
# ---- 1. stretch: every new word squeezes the others, letters widen to keep both edges
def stretch(c,t):
    b=t/B;full=IH
    # row weights per state; heights always add up to the frame
    st=[(0,[1,0,0]),(1,[.5,.5,0]),(2,[.30,.36,.34]),(5,[.52,.24,.24]),(6,[.20,.24,.56])]
    cur=st[0][1]
    for t0,s in st[1:]:
        k=snap((b-t0)*B/.55) if b>=t0 else 0;cur=[lerp(x,y,k) for x,y in zip(cur,s)]
    live=sum(1 for x in cur if x>.004);gaps=sum(min(1,x*12) for x in cur[1:])*G
    hs=[max(0,x)*(full-gaps) for x in cur];y=M;P=skia.Path();Q=skia.Path()
    th0=(1-out(t/.22))*.6
    if hs[0]>6: P.addPath(word('SIXTY',M,y,IW,hs[0],thin=th0));y+=hs[0]+G*min(1,cur[1]*12)
    if hs[1]>6: P.addPath(word('GRINDS',M,y,IW,hs[1],thin=(1-out((t-B)/.25))*.6));y+=hs[1]+G*min(1,cur[2]*12)
    if hs[2]>6:
        h=hs[2];sw=lerp(330,470,smooth((b-6)*1.5));hh=(h-16)/2;tn=(1-out((t-2*B)/.25))*.6
        if hh>4:
            Q.addPath(word('ON',M,y,sw,hh,thin=tn));Q.addPath(word('ONE',M,y+hh+16,sw,hh,thin=tn))
        Q.addPath(word('DIAL',M+sw+26,y,IW-sw-26,h,thin=tn))
    p=.15+t*.62
    steel(c,P,p-.1);steel(c,Q,1.15-p*.8)
# ---- 2. macro
def macro(c,t):
    i=int(clamp(round(t/(6*B-1/FPS)*71),0,71));c.drawImageRect(img('macro',i),skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
# ---- 3. two beat words, then the burr set drawn in light
RINGS=[(120,205,10,0),(222,318,18,1),(352,452,40,1),(470,515,60,0)]
def schematic(c,t):
    if t<B: return steel(c,word('CUT',M,M,IW,IH,thin=(1-out(t/.2))*.6),.1+t*1.6)
    if t<2*B:
        u=t-B;h=IH*.5-12;P=word('BY',M,M,560,IH,thin=(1-out(u/.2))*.6);P.addPath(word('FORTY',M+590,M,IW-590,h,thin=(1-out(u/.2))*.6));P.addPath(word('EDGES',M+590,M+h+24,IW-590,h,thin=(1-out(u/.2))*.6))
        return steel(c,P,.9-u*1.4)
    t-=2*B;z=lerp(1.42,1.0,out(t/2.6));tilt=lerp(56,30,smooth(t/2.8));rot=t*9
    c.save();m=skia.M44();m.setIdentity()
    c.translate(W/2,H/2-46)
    ca,sa=math.cos(math.radians(tilt)),math.sin(math.radians(tilt));d=1900.
    c.concat(skia.Matrix.MakeAll(1,0,0, 0,ca,0, 0,-sa/d,1));c.scale(z*1.04,z*1.04);c.rotate(rot-30)
    add=skia.BlendMode.kPlus;lead=t*300-40;fade=smooth(t/.25)
    # backdrop hairlines
    hp=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.3,Color=skia.ColorSetARGB(int(70*fade),90,70,190))
    for r in (560,600,690,820,1000): c.drawCircle(0,0,r,hp)
    for k in range(24):
        a=k*15*math.pi/180;r0=600 if k%2 else 690;c.drawLine(r0*math.cos(a),r0*math.sin(a),1000*math.cos(a),1000*math.sin(a),hp)
    for L in (0,1):  # soft pass, sharp pass
        for ri,(r0,r1,n,hat) in enumerate(RINGS):
            dirn=1 if ri%2==0 else -1
            for k in range(n):
                sp=360/n;a0=k*sp+sp*.045;sw=sp*.91
                # each cell flashes as the sweep passes, then stays faintly on
                pos=(k*sp*dirn)%360;age=(lead*(1+.25*ri)-pos)/300
                e=0 if age<0 else math.exp(-age*3.1);on=.0 if age<0 else .34
                for q0 in (1.15,1.6,2.05):   # later flickers, a few cells at a time
                    if age>=q0 and (k*7+ri*3+int(q0*20))%4==0: e=max(e,.85*math.exp(-(age-q0)*3.6))
                u=((pos/360)+.12*ri)%1;col=[lerp(x,y,abs(2*u-1)) for x,y in zip(V,BL)]
                if (k+ri)%4==0: col=[lerp(x,y,.75) for x,y in zip(col,PE if ri%2 else PK)]
                hot=[lerp(x,255,.35*e) for x in col];P=skia.Path()
                tw=math.radians(7*dirn*(1 if hat else 0))
                P.arcTo(skia.Rect.MakeLTRB(-r1,-r1,r1,r1),a0,sw,True)
                P.arcTo(skia.Rect.MakeLTRB(-r0,-r0,r0,r0),a0+sw+math.degrees(tw),-sw,False);P.close()
                if L==0:
                    if e>.03: c.drawPath(P,skia.Paint(AntiAlias=True,BlendMode=add,Color=skia.ColorSetARGB(int(150*e),*map(int,hot)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,30)))
                else:
                    if e>.01: c.drawPath(P,skia.Paint(AntiAlias=True,BlendMode=add,Color=skia.ColorSetARGB(int(215*e),*map(int,hot))))
                    ln=skia.Paint(AntiAlias=True,BlendMode=add,Style=skia.Paint.kStroke_Style,StrokeWidth=1.8,Color=skia.ColorSetARGB(int(248*(.15*fade+.85*(on>0)*max(.62,math.exp(-max(0,age-.6)*.9)))),*[int(lerp(x,255,.25)) for x in col]))
                    c.drawPath(P,ln)
                    if hat:   # tooth lines inside the cell
                        ln.setStrokeWidth(1.1);ln.setAlphaf(min(1,.10*fade+on*1.7))
                        for s in range(1,6):
                            a=math.radians(a0+sw*s/6);aa=a+tw;rs=lerp(r0,r1,.12+.13*(s%3))
                            c.drawLine(rs*math.cos(lerp(aa,a,.2)),rs*math.sin(lerp(aa,a,.2)),(r1-7)*math.cos(a),(r1-7)*math.sin(a),ln)
    for r,al in ((96,.9),(60,.5),(24,.9)): c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,BlendMode=add,Style=skia.Paint.kStroke_Style,StrokeWidth=2,Color=skia.ColorSetARGB(int(190*al*fade),170,140,255)))
    c.restore()
# ---- 4. a colour verb, then the thing it does
MONO=skia.FontMgr.New_Custom_Empty().makeFromFile(HERE+'/fonts/RobotoMono.ttf') if hasattr(skia.FontMgr,'New_Custom_Empty') else skia.Typeface.MakeFromFile(HERE+'/fonts/RobotoMono.ttf')
NOTE='Light roast from Kenya.\n18 g in, 36 g out,\n27 seconds. Start at 14.\nGo finer if it runs fast.'
KEYS=('18 g','36 g','27 seconds','14','finer')
def colour(c,path,t):
    s=t*900;pal=[BL,V,PK,PE,PK,BL,(40,48,170),BL];cols=[skia.ColorSetRGB(*x) for x in pal]
    sh=skia.GradientShader.MakeLinear([(-700+s,0),(700+s,520)],cols,None,skia.TileMode.kRepeat)
    glow(c,path,.28,38,V);c.saveLayer(None,None);c.drawPath(path,skia.Paint(AntiAlias=True,Shader=sh))
    c.drawPath(path,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12,Color=skia.ColorSetARGB(110,255,225,240),BlendMode=skia.BlendMode.kSrcATop,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6)));c.restore()
def dial(c,t):
    T0=2.5*B
    if t<T0:
        k=snap(t/.6);w=lerp(1500,1120,k);h=lerp(430,660,k)
        return colour(c,word('TUNE',(W-w)/2,(H-h)/2,w,h,thin=(1-out(t/.25))*.5),t)
    t-=T0;cx,cy,r=420,H/2+10,455;val=lerp(41,14,out(t/1.5));a=smooth(t/.2)
    ang=-val*6
    for k in range(60):
        g=math.radians(k*6+ang-90);d=abs(((k-val+30)%60)-30);lit=math.exp(-(d/7)**2);big=k%5==0
        r1=r;r0=r-(62 if big else 34)
        c.drawLine(cx+r0*math.cos(g),cy+r0*math.sin(g),cx+r1*math.cos(g),cy+r1*math.sin(g),skia.Paint(AntiAlias=True,StrokeWidth=7 if big else 4,StrokeCap=skia.Paint.kRound_Cap,Color=skia.ColorSetARGB(int(255*a*(.42+.58*lit)),*[int(lerp(150,x,lit)) for x in (226,214,255)])))
    for rr,wd,al in ((r+24,3.5,1),(r-96,2,.6)):
        sh=skia.GradientShader.MakeSweep(cx,cy,[skia.ColorSetARGB(int(255*al*a),*x) for x in ((95,92,112),(95,92,112),(255,255,255),(95,92,112),(95,92,112))],[0,.55,.75,.95,1])
        c.drawCircle(cx,cy,rr,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Shader=sh))
    ptr=skia.Path();ptr.moveTo(cx,cy-r+78);ptr.lineTo(cx-17,cy-r+108);ptr.lineTo(cx+17,cy-r+108);ptr.close();c.drawPath(ptr,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(255*a),*PE)))
    s=str(int(round(val)));colour(c,word(s,cx-225,cy-158,450,316),t+.6)
    f=skia.Font(MONO,53);n=int(max(0,t-.12)*62);shown=NOTE[:n];y=cy-112;i=0;x0=1040
    for line in NOTE.split('\n'):
        x=x0
        for j,ch in enumerate(line):
            if i>=n: break
            hit=any(line.find(k)<=j<line.find(k)+len(k) for k in KEYS if k in line)
            c.drawString(ch,x,y,f,skia.Paint(AntiAlias=True,Color=0xFFF4F0FF if hit else 0xFF8D8A99));x+=f.measureText(ch);i+=1
        if n<=i or i>=len(NOTE)-NOTE.count('\n') and line==NOTE.split('\n')[-1]:
            if int(t*5)%2==0 or n<len(NOTE): c.drawRect(skia.Rect.MakeXYWH(x+5,y-43,5,55),skia.Paint(Color=skia.ColorSetRGB(150,110,255)))
            break
        i+=1;y+=86
# ---- 5. light-speed tunnel, the product arrives from the far point
rs=random.Random(8);STR=[(rs.random()*6.2832,rs.uniform(.75,2.6),rs.random(),rs.choice([V,V,BL,BL,PK,PE,(120,140,255)]),rs.random()) for _ in range(900)]
def warp(c,t):
    T=8*B;arr=clamp((t-1.05)/1.0);spd=lerp(1,.10,out(max(0,t-1.0)/1.0));dist=min(t,1.0)*1.9+ (0 if t<1 else sum(lerp(1,.10,out(s/24)) for s in range(int((t-1)*24)))/24*1.9)
    inn=smooth(t/.18);c.save();c.translate(W/2,H*.5);c.rotate(-8+t*5)
    lum=lerp(1,.34,smooth(arr*1.1))
    for L in (0,1):
        for a,r,z0,col,k in STR:
            wide=k>.66
            if wide!=(L==0): continue
            z=((z0*6-dist*(1+.4*k))%6)+.25;ln=(.95 if wide else .55)*max(spd,.42)*(.5+k);z2=z+ln*1.7
            x1,y1=r*math.cos(a),r*math.sin(a);s1,s2=560/z,560/z2
            al=clamp((6.2-z)/3)*clamp((z-.22)/.25)*inn*(lum if not wide else lerp(1,.10,smooth(arr*1.25)))
            sz=(70 if wide else 5.5)*(.4+k)/max(z,.4)
            col2=col if wide else [int(lerp(v,255,.45*k)) for v in col]
            pt=[(x1*s2,y1*s2),(x1*s1,y1*s1)]
            if abs(pt[1][0]-pt[0][0])+abs(pt[1][1]-pt[0][1])<1: continue
            sh=skia.GradientShader.MakeLinear(pt,[skia.ColorSetARGB(0,*col2),skia.ColorSetARGB(int(255*al*(.62 if wide else 1.)),*col2)])
            # wedge: thin at the far end, wide near the camera
            nx,ny=-math.sin(a),math.cos(a);w1,w2=sz/2,sz/2*z/z2*.6;P=skia.Path();P.moveTo(pt[0][0]+nx*w2,pt[0][1]+ny*w2);P.lineTo(pt[1][0]+nx*w1,pt[1][1]+ny*w1);P.lineTo(pt[1][0]-nx*w1,pt[1][1]-ny*w1);P.lineTo(pt[0][0]-nx*w2,pt[0][1]-ny*w2);P.close()
            p=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=sh)
            if wide: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(3,sz*.30)))
            c.drawPath(P,p)
    c.restore()
    c.drawCircle(W/2,H/2,300,skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,H/2),300,[skia.ColorSetARGB(220,0,0,0),skia.ColorSetARGB(0,0,0,0)])))
    if t>1.0:
        u=clamp((t-1.0)/.85);z=lerp(26,1,1-(1-u)**3.2);h=760/z*(1+.02*max(0,t-1.85))
        if u>=1: h=760*(1+.02*(t-1.85))
        w=pw(h);product(c,lerp(230,0,out(u*.96)) if u<1 else 0,(W-w)/2,(H-h)/2,h,alpha=smooth((t-1.0)/.12))
# ---- 6. roll: letters flip through the alphabet wide, land condensed; the product is one of the words
AL='AEKMNRSTVXZ2468'
def rollword(c_path,txt,x,y,h,t,right=False,each=.042,flip=.30,xr=None):
    """letters slide in from the right, wide and wrong, and settle narrow and right"""
    n=len(txt);wf=fit(txt,(xr-x)/h);ws=[];tx='';live=[]
    for i,ch in enumerate(txt):
        u=(t-i*each)/flip
        if u<=0: break
        k=out(u);ws.append(lerp(151,wf,k));r=random.Random(i*97+int(t*FPS)//1*13)
        tx+=ch if (u>.62 or ch==' ') else r.choice(AL);live.append(u)
    if not tx: return
    o,iw=layout(tx,0,widths=ws);u0=(t-(len(tx)-1)*each)/flip;done=len(tx)==n and u0>=1
    if done: c_path.addPath(word(txt,x,y,xr-x,h));return
    for j,(p,px) in enumerate(o):
        m=skia.Matrix();m.setScale(h,h);m.postTranslate(x+px*h+(1-out(live[j]))*160,y+h);c_path.addPath(p,m)
def roll(c,t):
    """two rows; the product is the middle word of the second one and makes one full turn"""
    rh=(IH-G)/2;w=pw(rh);y2=M+rh+G;sv=300;x1=M+sv+44;x2=x1+w+44;A,Q=skia.Path(),skia.Path()
    rollword(A,'FRESH',M,M,rh,t,xr=W-M)
    rollword(Q,'7',M,y2,rh,t-2*B,xr=M+sv)
    if t>2.6*B:
        k=out((t-2.6*B)/.5);turn=360*smooth((t-5*B)/(3.2*B))
        product(c,lerp(-150,0,k)+turn,x1,y2+(1-k)*620,rh)
    rollword(Q,'AM',x2,y2,rh,t-3*B,xr=W-M)
    p=t*.42;steel(c,A,p-.1,lo=.55,hi=.92);steel(c,Q,1.1-p,lo=.55,hi=.92)
# ---- 7. wall: facts rise from below in reading order, every line stretched to both edges
WALL=['SIXTY GRINDS ON ONE DIAL.','FORTY HARDENED STEEL EDGES.','18 GRAMS IN NINE SECONDS.','NO STALE GROUNDS LEFT INSIDE.','QUIETER THAN THE KETTLE.','ONE BLOCK OF MILLED STEEL.','OPENS WITH A QUARTER TURN.']
def wall(c,t):
    lh=(IH+30)/len(WALL);hh=lh-30;P=skia.Path()
    for i,s in enumerate(WALL):
        u=t-i*B/2
        if u<0: break
        P.addPath(word(s,M,M+i*lh+(1-out(u/.38))*(H-M-i*lh),IW,hh,thin=(1-out(u/.4))*.7))
    steel(c,P,-.1+t*.55,lo=.56,hi=.95,edge=False)
# ---- 8. end: from above to the front, then the name stretches out
def end(c,t):
    fr=clamp(t/1.75);i=int(round(fr*47));u=smooth((t-1.55)/.55);im=img('tilt',i);k=lerp(1.18,.70,u);w,h=im.width()*k,im.height()*k
    if t<.12: pass
    cx,cy=W/2,lerp(H/2,H/2-150,u);c.drawImageRect(im,skia.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(Alphaf=smooth(t/.12)))
    if t>1.85:
        v=t-1.85;s=snap(v/.7);ww=lerp(260,1180,s);P=word('TAMSEL',(W-ww)/2,800,ww,150,thin=(1-out(v/.3))*.5);steel(c,P,-.05+v*.5,lo=.55)
        if v>.9:
            f=skia.Font(MONO,34);s='Grind like you mean it.';c.drawString(s,(W-f.measureText(s))/2,1022,f,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(150*smooth((v-.9)/.4)),255,255,255)))
SC=dict(stretch=(stretch,8),macro=(macro,6),schematic=(schematic,10),dial=(dial,9),warp=(warp,8),roll=(roll,10),wall=(wall,6),end=(end,12))
def frame(name,t,surf):
    c=surf.getCanvas();c.clear(0xFF000000);SC[name][0](c,t);return surf.makeImageSnapshot()
if __name__=='__main__':
    n,o=sys.argv[1:3];s=skia.Surface(W,H)
    if len(sys.argv)>3:
        ts=[float(x) for x in sys.argv[3:]];sh=skia.Surface(640*3,360*((len(ts)+2)//3));c=sh.getCanvas();c.clear(0xFF303030)
        for i,t in enumerate(ts): c.drawImageRect(frame(n,t,s),skia.Rect.MakeXYWH(i%3*640+2,i//3*360+2,636,356),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        sh.makeImageSnapshot().save(o,skia.kJPEG,88)
    else:
        os.makedirs(o,exist_ok=True)
        for i in range(round(SC[n][1]*B*FPS)): frame(n,i/FPS,s).save(f'{o}/{i:04d}.jpg',skia.kJPEG,96)
