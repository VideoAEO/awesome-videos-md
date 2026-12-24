"""Titles, gold leaves, word roll and end card on top of the 3D frames. python film.py <3D frames dir> <out dir> [start end step]
Writes the finished film as numbered PNG frames at 24 fps."""
import sys, os, math, functools
import numpy as np, skia
HERE=os.path.dirname(os.path.abspath(__file__)); FR,OUT=sys.argv[1:3]; W,H,FPS=1280,720,24; FONTS=os.path.join(HERE,'..','fonts')
u=lambda t,a,b:max(0.,min(1.,(t-a)/(b-a))); io=lambda x:x*x*x*(x*(6*x-15)+10); out=lambda x,p=3:1-(1-x)**p; mix=lambda a,b,x:a+(b-a)*x
SEQ=[('coil',2.2),('pins',2.0),('cell',2.2),('rim',1.8),('turn',5.4),('burst',3.0),('seat',3.7),('front',4.7),('push',1.3),('sea',2.4),('roll',4.0),('name',2.5)]
ST={}; T=0
for n,d in SEQ: ST[n]=round(T*FPS); T+=round(d*FPS)/FPS
TOTAL=round(T*FPS)
face=functools.lru_cache(None)(lambda w:skia.Typeface.MakeFromFile(f'{FONTS}/OpenSans-{w}.ttf'))
def font(sz,w=500): f=skia.Font(face(w),sz); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
img=functools.lru_cache(8)(lambda p:skia.Image.open(p))
def base(c,shot,i,a=1):
    d=f'{FR}/{shot}'; n=len(os.listdir(d)) if os.path.isdir(d) else 0
    p=f'{d}/{min(i,max(n-1,0)):04d}.png'
    if os.path.exists(p): c.drawImageRect(img(p),skia.Rect(0,0,W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=a))
def say(c,s,x,y,a,sz=31,w=400,align='l',col=(255,255,255),shade=0):
    if a<=0: return
    f=font(sz,w); x-={'l':0,'c':.5,'r':1}[align]*f.measureText(s)
    if shade: c.drawString(s,x,y,f,skia.Paint(Color=skia.Color(0,0,0,int(255*shade*a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))
    c.drawString(s,x,y,f,skia.Paint(Color=skia.Color(*col,int(255*a)),AntiAlias=True))
fade=lambda t,a,b=99,i=.42,o=.30:io(u(t,a,a+i))*(1-io(u(t,b-o,b)))
# ---- gold leaves ----
GOLD=[(0xF3,0xE3,0xA6),(0xDD,0xBF,0x72),(0xB8,0x90,0x48)]; BLUSH=[(0xEE,0xD3,0xCC),(0xD9,0xB2,0xAB),(0xB9,0x8C,0x88)]
def paint(cols,r,ang=0): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(-r*math.cos(ang+.9),-r*math.sin(ang+.9)),skia.Point(r*math.cos(ang+.9),r*math.sin(ang+.9))],[skia.Color(*q) for q in cols]))
def poly(pts): p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts],True); return p
P=lambda r,a:(r*math.cos(a),r*math.sin(a))
def leaf(r0,r1,w,a): """a long four-sided leaf from r0 to r1, widest at 62%"""; m=r0+(r1-r0)*.62; return poly([P(r0,a),P(m,a-w),P(r1,a),P(m,a+w)])
def ngon(r,n=8,a=math.pi/8): return poly([P(r,a+i*2*math.pi/n) for i in range(n)])
def slab(c,path,cols,r,ang=0,sh=18,alpha=1):
    c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.Color(10,6,0,int(130*alpha)),ImageFilter=skia.ImageFilters.DropShadowOnly(0,sh*.5,sh,sh,skia.Color(12,7,0,190))))
    c.drawPath(path,paint(cols,r,ang)); c.drawPath(path,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.3,Color=skia.Color(255,244,205,150)))
def ribs(c,clip,r,step,col=(92,62,20),w=.42):
    c.save(); c.clipPath(clip,True); x=step
    while x<r: c.drawCircle(0,0,x,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=step*w,Color=skia.Color(*col,150))); c.drawCircle(0,0,x+step*w*.6,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(.6,step*.10),Color=skia.Color(255,240,190,140))); x+=step
    c.restore()
def leaves(c,t,sea):
    """t counts from the start of the push; four layers grow out of the centre of the fan, each faster than the one below"""
    q=u(t,0,1.3); w=q**2.4; d=14.1*(1.05/14.1)**w; x=1.45*14.1/13.2*(d/14.1)**1.05*(1-w); cx=W/2-x/d*85/36*W; k=85/36*W/d
    g=lambda a,b,r1,p=2.6:0 if t<=a else r1*(math.exp(p*u(t,a,b))-1)/(math.exp(p)-1)
    if t<.42: return
    c.save(); c.translate(cx,H/2); spin=.55*(1-out(u(t,.42,2.0),2))
    R=g(.42,1.45,1500); 
    if R>2:
        for j in range(8):
            L=leaf(.03*k,R,.19,j*math.pi/4+spin); slab(c,L,GOLD,R,j*math.pi/4,14); ribs(c,L,R,max(5,R*.022))
    R=g(.66,1.62,1500)
    if R>2:
        for j in range(8): slab(c,leaf(.02*k,R,.17,(j+.5)*math.pi/4-spin*.8),BLUSH if j%2 else GOLD,R,j,14)
    R=g(.86,1.76,1350)
    if R>2: o=ngon(R,16,math.pi/16+spin*.5); slab(c,o,GOLD[::-1],R,.4,22); ribs(c,o,R,max(5,R*.030))
    R=g(1.00,1.90,1500)
    if R>2:
        o=ngon(R,8,math.pi/8-spin*.4); hole=ngon(max(.1,R*mix(.28,.86,io(u(t,1.12,1.95)))),8,math.pi/8+spin*.6); ring=skia.Op(o,hole,skia.PathOp.kDifference_PathOp); c.save(); c.clipPath(hole,True); c.translate(-cx,-H/2); sea(c); c.restore()
        c.save(); c.clipPath(hole,True); c.drawPath(ring,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,150),ImageFilter=skia.ImageFilters.Blur(16,16))); c.restore(); slab(c,ring,GOLD,R,0,24)
    c.restore()
WORDS=['harbours.','cables.','reefs.','the whole ocean.']
def roll(c,t):
    f=font(44,600); fb=font(44,700); lead='Built to look after '; a=io(u(t,.05,.55))*(1-io(u(t,3.65,3.98))); pos=0
    for i in range(1,4): pos+=io(u(t,.75+.50*(i-1),.75+.50*(i-1)+.46))
    lw=f.measureText(lead); w0=f.measureText(WORDS[0]); w1=fb.measureText(WORDS[-1]); wide=mix(w0,w1,io(u(t,.4,2.3))); x=W/2-(lw+wide)/2; y=H/2+15; lh=54
    c.drawString(lead,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*a)))); c.saveLayer(skia.Rect(x+lw-6,y-110,W,y+90),None)
    for i,s in enumerate(WORDS):
        yy=y+(i-pos)*lh
        if abs(i-pos)>1.6: continue
        ha=a*(1-io(u(t,1.8,2.15)) if i<3 else 1)*(io(u(t,.70,1.0)) if i==1 else 1)
        if i<3: p=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*ha))); c.drawString(s,x+lw,yy,f,p)
        else:
            sh=mix(-.2,.35,u(t,1.9,4.2)); p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x+lw+w1*(sh-.4),0),skia.Point(x+lw+w1*(sh+1.1),0)],[skia.Color(0xD9,0x94,0x3A),skia.Color(0xF8,0xDE,0x92),skia.Color(0xE0,0xA0,0x48),skia.Color(0xF6,0xD5,0x82)])); c.drawString(s,x+lw,yy,fb,p)
    m=skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-15-62),skia.Point(0,y-15+62)],[0x00000000,0xFF000000,0xFF000000,0x00000000],[0,.30,.70,1])); c.drawPaint(m); c.restore()
def mark(c,x,y,s,g):
    """half a disc on the surface, two strokes going deeper"""
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x-s,y-s),skia.Point(x+s,y+s)],[skia.Color(0xF8,0xE4,0xA4),skia.Color(0xC9,0x9A,0x4C)]))
    q=out(u(g,0,.45)); 
    if q>0: c.save(); c.clipRect(skia.Rect(x-s,y-s,x+s,y)); c.drawCircle(x,y+s*(1-q),s,p); c.restore()
    for i,(w,yy) in enumerate(((.78,.24),(.36,.60))):
        q=out(u(g,.22+.14*i,.62+.14*i)); 
        if q>0: c.drawRoundRect(skia.Rect(x-s*w*q,y+s*(yy-.02),x+s*w*q,y+s*(yy+.20)),s*.11,s*.11,p)
def frame(i):
    sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0xFF000000); shot=[n for n,_ in SEQ if ST[n]<=i][-1]; k=i-ST[shot]; t=k/FPS
    if shot in('roll','name'):
        if shot=='roll': roll(c,t)
        else:
            f=font(52,600); w=f.measureText('Fathrel'); s=25; X=W/2-(w+s*2+22)/2; mark(c,X+s,H/2+2,s,t-.10); q=io(u(t,.45,.95)); say(c,'Fathrel',X+2*s+22-8*(1-q),H/2+18,q,52,600)
        return sf
    if shot=='sea': base(c,'push',99); leaves(c,1.3+t,lambda c:base(c,'ocean',k+11)); 
    elif shot=='turn':       # hold, wind up (whip), then into the first frames of burst
        if k>=124: base(c,'burst',k-124)
        elif k>=104: base(c,'whip',k-104)
        else: base(c,'turn',k); k>=94 and base(c,'whip',0,(k-93)/11)
    else: base(c,shot,max(0,k+{'burst':6,'coil':-5}.get(shot,0)))
    if shot=='sea' and t>.72: base(c,'ocean',k+11)
    if shot=='coil': c.drawColor(skia.Color(0,0,0,int(255*(1-io(u(t,0,.45))))))
    if shot=='turn': say(c,'Say hello to',96,352,fade(t,.45,4.75)); say(c,'Fathrel',96,392,fade(t,2.85,4.75),w=600)
    if shot=='coil': say(c,'Hears a whale 900 km away',W-96,371,fade(t,.45),align='r',shade=.35)
    if shot=='pins': say(c,'A reading every millisecond',104,176,fade(t,.25),shade=.2)
    if shot=='cell':        # the words sit on bright metal here, so the right side is dimmed a little first
        q=.62*io(u(t,.1,.5)); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(1010,240),430,[skia.Color(0,0,0,int(255*q)),skia.Color(0,0,0,int(200*q)),skia.Color(0,0,0,0)],[0,.5,1])))
        say(c,'Two years on one charge',W-96,250,fade(t,.25),align='r',shade=.95)
    if shot=='front':
        for j,q in enumerate(('Drop it in.','Walk away.','Let it listen.')): say(c,q,690,331+40*j,fade(t,.25+.5*j,2.45,.34))      # stacked, one below the other
        say(c,'One sensor hears the whole sea floor',650,371,fade(t,2.52,4.62))
    if shot=='push': leaves(c,t,lambda c:base(c,'ocean',max(0,k-20)))
    return sf
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); a,b,st=(map(int,sys.argv[3:6]) if len(sys.argv)>5 else (0,TOTAL,1)); rng=np.random.default_rng(1)
    dz=rng.random((H,W,1),np.float32)-.5
    from PIL import Image
    for i in range(a,min(b,TOTAL),st):
        x=frame(i).toarray(colorType=skia.kRGB_888x_ColorType)[...,:3]
        Image.fromarray(np.clip(x+(dz*1.6),0,255).astype(np.uint8) if x.max() else x).save(f'{OUT}/{i:04d}.png',compress_level=1)
    print('film',TOTAL,TOTAL/FPS,{k:v/FPS for k,v in ST.items()})
