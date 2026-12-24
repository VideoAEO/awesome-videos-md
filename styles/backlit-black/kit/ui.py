"""The made-up phone's screens, drawn as vectors in screen units (1310 x 2880) through whatever matrix the camera gives,
so text is sharp in every shot. The assistant is invented ("Ovenna"); its mark is a small ring of light."""
from lit import *
UW,UH,UR=1310,2880,176
WHITE=skia.Color4f(1,1,1,1)
def rgb(r,g,b,a=1.): return skia.Color4f(r/255,g/255,b/255,a)
def pt(c,**k): p=skia.Paint(AntiAlias=True,**k); p.setColor4f(c); return p
def rrect(x,y,w,h,r): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
def text(c,s,x,y,name,size,col,align=0,track=0.):
    f=font(name,size)
    if track:
        g=f.textToGlyphs(s); w=f.getWidths(g); x-=align*(sum(w)+track*(len(g)-1))/2
        for ch,wi in zip(s,w): c.drawString(ch,x,y,f,pt(col)); x+=wi+track
        return x
    w=f.measureText(s); c.drawString(s,x-align*w/2,y,f,pt(col)); return x+w
def lin(x0,y0,x1,y1,cols): return skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[skia.Color(*k) for k in cols])

_imgs={}
def _wall():
    """Layered folds of dark paper, each edge catching a coloured light."""
    w,h=UW//2,UH//2; y,x=np.mgrid[0:h,0:w].astype(np.float32); u=x/w; v=y/h
    a=np.zeros((h,w,3),np.float32)+np.array([7,9,16],np.float32)
    folds=[(.30,.16,.9,0.2,(18,34,92),(70,120,255)),(.44,.13,1.1,1.5,(28,24,96),(150,90,255)),(.57,.12,1.0,2.9,(92,22,72),(255,80,150)),(.70,.10,1.2,4.1,(120,38,18),(255,130,60)),(.84,.08,.9,5.2,(10,60,78),(60,205,225))]
    for y0,am,fr,ph,body,edge in folds:
        line=y0+am*np.sin((u*fr+.1)*np.pi*1.5+ph)-.16*(u-.5); d=(v-line)
        m=np.clip(d*h/1.5+.5,0,1)[...,None]
        shade=np.exp(-np.clip(d,0,None)*7.5)[...,None]; rim=np.exp(-np.clip(d,0,None)*95)[...,None]
        sh=np.exp(-np.clip(-d,0,None)*26)[...,None]                     # soft shadow on the fold behind
        a=a*(1-.55*sh*(1-m)); lay=np.array(body,np.float32)*(.12+.95*shade)+np.array(edge,np.float32)*(.22*shade**2+.35*rim)
        a=a*(1-m)+lay*m
    a+=_rng_wall.normal(0,1.1,a.shape); return np.clip(a,0,255).astype(np.uint8)
_rng_wall=np.random.default_rng(5)
def img(a): return skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]).copy(),colorType=skia.ColorType.kRGBA_8888_ColorType)
def _build():
    w=_wall(); _imgs['wall']=img(w)
    b=cv2.GaussianBlur(w,(0,0),34); _imgs['glass']=img(np.clip(b*.72+26,0,255).astype(np.uint8))
    s=skia.Surface(UW//2,UH//2); c=s.getCanvas(); c.scale(.5,.5); home(c)
    h=s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[:,:,:3]
    _imgs['soft']=img((cv2.GaussianBlur(h,(0,0),26)*.42).astype(np.uint8))
SMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def pic(c,n,a=1.):
    p=skia.Paint(AntiAlias=True); p.setAlphaf(a); c.drawImageRect(_imgs[n],skia.Rect.MakeWH(UW,UH),SMP,p)
def glass(c,x,y,w,h,r,dark=0.,a=1.):
    rr=rrect(x,y,w,h,r); c.save(); c.clipRRect(rr,True); pic(c,'glass',a); c.drawPaint(pt(rgb(10,12,18,dark*a))); c.restore()
    e=pt(WHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=2.5); e.setShader(lin(x,y,x,y+h,[(255,255,255,int(105*a)),(255,255,255,int(18*a))])); c.drawRRect(rrect(x+1.2,y+1.2,w-2.4,h-2.4,r-1),e)

RC=[(.16,.36,1.,2,0.,1.9),(1.,.30,.10,2,2.1,-1.5),(1.,.24,.56,3,4.,1.3),(.10,.80,.92,3,1.,-1.9)]
def mini(c,x,y,r,t,busy=0.,a=1.):
    """Small ring of light: the assistant's mark."""
    th=np.linspace(0,2*np.pi,90,endpoint=False)
    c.saveLayer(skia.Rect.MakeLTRB(x-2*r,y-2*r,x+2*r,y+2*r),None)
    for lw,al in((r*.34,.22),(r*.13,.95)):
        for R,G,B,k,ph,sp in RC:
            w=1+(.10+.10*busy)*np.sin(k*th+ph+sp*t*1.6); p=skia.Path(); p.addPoly([skia.Point(float(x+r*q*math.cos(h)),float(y+r*q*math.sin(h))) for q,h in zip(w,th)],True)
            q=pt(skia.Color4f(R*al*a+.10*al,G*al*a+.10*al,B*al*a+.10*al,1.*al),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,BlendMode=skia.BlendMode.kPlus)
            if lw>r*.2: q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.12))
            c.drawPath(p,q)
    c.restore()

def status(c):
    text(c,'10:24',104,128,'Inter-SemiBold.otf',52,WHITE)
    c.drawCircle(UW/2,108,27,pt(rgb(0,0,0))); c.drawCircle(UW/2,108,11,pt(rgb(20,26,48)))
    for i in range(4): c.drawRRect(rrect(1030+i*19,126-14-i*8,12,14+i*8,4),pt(WHITE))
    c.drawRRect(rrect(1130,88,76,40,13),pt(rgb(255,255,255,.55),Style=skia.Paint.kStroke_Style,StrokeWidth=4)); c.drawRRect(rrect(1138,96,46,24,7),pt(WHITE))
def glyph(c,k,x,y,s):
    p=pt(WHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=s*.085,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); f=pt(WHITE); r=s*.23
    if k==0: c.drawCircle(x,y,r,p); c.drawCircle(x,y,r*.32,f)
    elif k==1:
        for i,w in enumerate((1,.62,.82)): c.drawLine(x-r,y+(i-1)*r*.8,x-r+2*r*w,y+(i-1)*r*.8,p)
    elif k==2:
        q=skia.Path(); q.moveTo(x-r*1.1,y+r*.8); q.lineTo(x-r*.25,y-r*.75); q.lineTo(x+r*.35,y+r*.25); q.lineTo(x+r*.65,y-r*.2); q.lineTo(x+r*1.1,y+r*.8); q.close(); c.drawPath(q,p)
    elif k==3:
        for i,h in enumerate((.5,1.1,.75,.35)): c.drawLine(x+(i-1.5)*r*.6,y-r*h,x+(i-1.5)*r*.6,y+r*h,p)
    elif k==4: c.drawRRect(rrect(x-r,y-r,2*r,2*r,r*.5),p); c.drawLine(x-r*.35,y+r*.02,x+r*.4,y+r*.02,p)
    elif k==5: q=skia.Path(); q.moveTo(x,y-r*1.1); q.quadTo(x+r*1.5,y+r*.4,x,y+r); q.quadTo(x-r*1.5,y+r*.4,x,y-r*1.1); c.drawPath(q,p)
    elif k==6: c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-50,290,False,p)
    elif k==7: c.drawLine(x,y-r,x,y+r,p); c.drawLine(x-r,y,x+r,y,p)
    elif k==8: c.drawCircle(x-r*.4,y,r*.62,p); c.drawCircle(x+r*.4,y,r*.62,p)
    elif k==9: q=skia.Path(); q.moveTo(x-r*.55,y-r*.95); q.lineTo(x+r,y); q.lineTo(x-r*.55,y+r*.95); q.close(); c.drawPath(q,p)
    elif k==10: q=skia.Path(); q.moveTo(x-r*1.1,y); q.cubicTo(x-r*.4,y-r*1.5,x+r*.4,y+r*1.5,x+r*1.1,y); c.drawPath(q,p)
    else: c.drawCircle(x,y-r*.35,r*.5,p); c.drawArc(skia.Rect.MakeLTRB(x-r,y+r*.35,x+r,y+r*2.1),200,140,False,p)
NAMES=['Focus','Lists','Trails','Studio','Desk','Rain','Loops','Add','Links','Clips','Waves','People']
HUES=[((58,92,240),(24,38,130)),((238,96,60),(140,38,24)),((36,160,170),(12,72,92)),((214,64,128),(110,22,76)),((92,80,220),(42,32,120)),((44,132,220),(14,58,120)),
      ((232,130,52),(140,60,18)),((74,82,104),(34,38,54)),((36,150,190),(14,62,104)),((224,70,84),(120,24,44)),((66,110,240),(28,44,140)),((168,72,214),(78,26,118))]
def pill(c,s='',t=0.,busy=0.,cur=True,ph=1.,hot=0.):
    glass(c,60,2560,1190,190,95,.45)
    if hot>0:
        q=pt(WHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=5); q.setShader(skia.GradientShader.MakeSweep(UW/2,2655,[skia.Color(*k) for k in((60,110,255),(255,90,60),(255,80,150),(60,205,225),(60,110,255))],None)); q.setAlphaf(hot); c.drawRRect(rrect(62.5,2562.5,1185,185,92),q)
    mini(c,160,2655,44,t,busy); x=262
    if s: x=text(c,s,250,2677,'Inter-Medium.otf',64,WHITE)+10
    elif ph>0: text(c,'Ask Ovenna anything',262,2676,'Inter-Regular.otf',60,rgb(255,255,255,.62*ph))
    if cur and (s or hot>0) and (s and busy<=0 or int(t*2.4)%2==0): c.drawRRect(rrect(x if s else 246,2618,6,74,3),pt(rgb(120,170,255)))
def home(c,t=0.,with_pill=False):
    pic(c,'wall'); status(c)
    text(c,'10:24',92,520,'Inter-Medium.otf',316,WHITE,track=-14); text(c,'Tuesday, 14 March',106,640,'Inter-Medium.otf',62,rgb(255,255,255,.82))
    glass(c,90,760,1130,430,86,.18)
    text(c,'Next up',150,852,'Inter-Medium.otf',44,rgb(255,255,255,.66)); text(c,'Studio call, 2:30',150,938,'Inter-SemiBold.otf',74,WHITE); text(c,'Bring the samples',1160,852,'Inter-Medium.otf',44,rgb(255,255,255,.66),2)
    for i in range(24):                                     # the day as a row of short bars
        on=i in(13,14,15); c.drawRRect(rrect(150+i*42.6,1030 if on else 1052,28,94 if on else 50,14),pt(rgb(255,150,90) if on else rgb(255,255,255,.42 if i<9 else .20)))
    for k in range(12):
        x=205+(k%4)*300; y=1410+(k//4)*360; a,b=HUES[k]; p=pt(WHITE); p.setShader(lin(x-110,y-115,x+80,y+115,[(*a,255),(*b,255)])); c.drawCircle(x,y,113,p)
        e=pt(rgb(255,255,255,.22),Style=skia.Paint.kStroke_Style,StrokeWidth=2.5); c.drawCircle(x,y,112,e); glyph(c,k,x,y,226); text(c,NAMES[k],x,y+166,'Inter-Medium.otf',36,WHITE,1)
    if with_pill: pill(c,t=t)

# ---- answers ----
ROUTE=[(150,2372),(330,2372),(400,2300),(560,2300),(640,2392),(830,2392),(910,2310),(1130,2310)]
def _route():
    p=skia.Path(); p.moveTo(*ROUTE[0])
    for a,b in zip(ROUTE[1:],ROUTE[2:]): p.arcTo(*a,*b,46)
    p.lineTo(*ROUTE[-1]); return p
def parcel(c,u,t):
    """u: seconds since the card opened."""
    c.save(); c.clipRRect(rrect(100,2200,1110,268,54),True); c.drawPaint(pt(rgb(16,20,30,.92)))
    s=pt(rgb(255,255,255,.085),Style=skia.Paint.kStroke_Style,StrokeWidth=15)
    for x0,y0,x1,y1 in((60,2262,1260,2224),(60,2432,1260,2452),(250,2180,300,2480),(488,2180,470,2480),(730,2180,740,2480),(1000,2180,980,2480),(560,2180,900,2480)): c.drawLine(x0,y0,x1,y1,s)
    c.restore(); p=_route(); m=skia.PathMeasure(p,False); L=m.getLength()
    c.drawPath(p,pt(rgb(255,255,255,.26),Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeCap=skia.Paint.kRound_Cap))
    q=skia.Path(); d=L*lerp(0,.62,io(.25,1.9,u,2.2)); m.getSegment(0,max(d,1),q,True)
    g=pt(WHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeCap=skia.Paint.kRound_Cap); g.setShader(lin(150,0,1000,0,[(70,120,255,255),(255,90,150,255),(255,140,70,255)])); c.drawPath(q,g)
    pos,_=m.getPosTan(L*.82)[:2]; stops=[m.getPosTan(L*k)[0] for k in(.74,.87)]
    for s_ in stops: c.drawCircle(s_.x(),s_.y(),15,pt(rgb(16,20,30))); c.drawCircle(s_.x(),s_.y(),15,pt(rgb(255,255,255,.8),Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    x,y=ROUTE[-1]; pu=(t*1.3)%1; c.drawCircle(x,y,24+38*pu,pt(rgb(255,255,255,.35*(1-pu)),Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawCircle(x,y,24,pt(WHITE)); c.drawCircle(x,y,10,pt(rgb(16,20,30)))
    h=m.getPosTan(d)[0]; gl=pt(rgb(255,130,90,.55)); gl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)); c.drawCircle(h.x(),h.y(),36,gl); c.drawCircle(h.x(),h.y(),25,pt(WHITE)); c.drawCircle(h.x(),h.y(),14,pt(rgb(255,110,80)))
ROAD=[.62,.78,.95,1.,.92,.70,.24,.18,.15,.14,.12,.10]
def leave(c,u,t):
    """How busy the road is through the evening; the first quiet slot lights up."""
    for i,v in enumerate(ROAD):
        x=106+i*92.6; k=out(.18+i*.04,.76+i*.04,u,3); h=26+176*v*k; best=i==6; p=pt(rgb(255,255,255,.30 if v>.5 else .18))
        if best:
            g=ss(.75,1.05,u); q=pt(WHITE); q.setShader(lin(0,2402-h,0,2402,[(255,178,90,255),(255,96,70,255)])); c.drawRRect(rrect(x,2402-h,62,h,24),p); q.setAlphaf(g); c.drawRRect(rrect(x,2402-h,62,h,24),q)
        else: c.drawRRect(rrect(x,2402-h,62,h,24),p)
        if i%2==0: text(c,('4:00','4:40','5:20','6:00','6:40','7:20')[i//2],x+31,2458,'Inter-Medium.otf',36,rgb(255,255,255,1. if best else .55),1)
def card(c,kind,u,t,gone=0.):
    """The answer grows up out of the pill."""
    g=out(0,.46,u,4); a=ss(0,.16,u)*(1-gone); top=lerp(2500,1905,g)-70*gone; h=2510-1905; hh=lerp(150,h,g)
    if a<=0: return
    c.saveLayerAlpha(skia.Rect.MakeLTRB(0,1700,UW,2600),int(255*a))
    ins=lerp(120,0,g); glass(c,60+ins,top,1190-2*ins,hh,84,.62)
    c.save(); c.clipRRect(rrect(60+ins,top,1190-2*ins,hh,84),True); c.translate(0,top-1905)
    L=('Out for delivery.','Two stops before yours.') if kind=='parcel' else ('Leave at 6.','The road clears by then.')
    for i,s in enumerate(L):
        k=out(.12+.09*i,.52+.09*i,u,3); text(c,s,112,2030+i*96+44*(1-k),'Inter-SemiBold.otf',84,rgb(255,255,255,k*(1. if i==0 else .66)))
    k=ss(.2,.5,u); c.saveLayerAlpha(None,int(255*k)); c.translate(0,40*(1-out(.2,.7,u))); (parcel if kind=='parcel' else leave)(c,u,t); c.restore()
    c.restore(); c.restore()
def matrix(q):
    """Screen units to four corners in the frame."""
    m=cv2.getPerspectiveTransform(np.float32([[0,0],[UW,0],[UW,UH],[0,UH]]),np.float32(q)); return skia.Matrix(list(map(float,m.reshape(-1))))
def screen(q,draw,w=W,h=H,ss_=1):
    """Draws a screen onto the frame through its four corners. Returns RGB and its mask, 0..255 float."""
    s=skia.Surface(w,h); c=s.getCanvas(); c.clear(0); c.concat(matrix(q)); c.clipRRect(rrect(0,0,UW,UH,UR),True); draw(c)
    a=s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType,alphaType=skia.AlphaType.kPremul_AlphaType); return a[:,:,:3],a[:,:,3]
_build_done=False
def ready():
    global _build_done
    if not _build_done: _build(); _build_done=True
if __name__=='__main__':
    ready(); s=skia.Surface(UW,UH)
    for n,f in {'home':lambda c:home(c,.4,True),'parcel':lambda c:(pic(c,'soft'),pill(c,"Where's my parcel?",1.,1.),card(c,'parcel',1.7,1.)),'leave':lambda c:(pic(c,'soft'),pill(c,'When should I leave?',1.,1.),card(c,'leave',1.7,1.))}.items():
        c=s.getCanvas(); c.clear(skia.ColorBLACK); f(c); cv2.imwrite(f'/tmp/ui-{n}.png',s.toarray()[:,:,:3])
