"""Backlit Black: shared drawing code. Dark letters with a pool of white light travelling behind them.
Everything is drawn at 1920x1080 from vector outlines, so slow moves stay smooth."""
import math, os, numpy as np, cv2, skia
HERE=os.path.dirname(os.path.abspath(__file__)); W,H,FPS=1920,1080,30
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
_rng=np.random.default_rng(3)
# brushed grain on the letter faces, fixed to the frame
GRAIN=cv2.GaussianBlur(_rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)*.9

def clamp(x,a=0.,b=1.): return min(max(x,a),b)
def ss(a,b,t): x=clamp((t-a)/(b-a)); return x*x*(3-2*x)
def out(a,b,t,p=3): x=clamp((t-a)/(b-a)); return 1-(1-x)**p
def io(a,b,t,p=3):
    x=clamp((t-a)/(b-a)); return .5*(2*x)**p if x<.5 else 1-.5*(2-2*x)**p
def lerp(a,b,x): return a+(b-a)*x
_faces={}
def face(name):
    if name not in _faces: _faces[name]=skia.Typeface.MakeFromFile(f'{HERE}/fonts/{name}')
    return _faces[name]
def font(name,size):
    f=skia.Font(face(name),size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); f.setHinting(skia.FontHinting.kNone); return f
def words(lines,name='Anton.ttf',size=300,track=0.,lead=1.0):
    """Outline of one or more centred lines, centred on 0,0."""
    p=skia.Path(); f=font(name,size)
    for i,ln in enumerate(lines):
        g=f.textToGlyphs(ln); w=f.getWidths(g); tot=sum(w)+track*size*(len(g)-1); x=-tot/2
        for gi,wi in zip(g,w):
            q=f.getPath(gi)
            if q: q.offset(x,i*size*lead); p.addPath(q)
            x+=wi+track*size
    b=p.computeTightBounds(); p.offset(-b.centerX(),-b.centerY()); return p
def raster(path,s,cx,cy,stroke=0.,rot=0.):
    sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(skia.ColorBLACK); c.translate(cx,cy); c.rotate(rot); c.scale(s,s)
    pt=skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)
    if stroke: pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(stroke/s); pt.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(path,pt); return sf.toarray()[:,:,0].astype(np.float32)/255
def _shift(a,dy): return cv2.warpAffine(a,np.float32([[1,0,0],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)
def lit(path,s,cx,cy,lx,ly,rx,ry,power=1.,edge=0.,base=.16,rays=1.,fade=1.,rimk=1.):
    """One lit frame, float RGB 0..1+. lx,ly: middle of the light; rx,ry: its size; edge: extra white on the outlines; rimk: thinner rims for small words."""
    M=raster(path,s,cx,cy); E=raster(path,s,cx,cy,max(.8,(2.2+4.5*min(edge,1))*rimk))*(.35+.65*rimk)
    d=((X-lx)/rx)**2+((Y-ly)/ry)**2
    pool=np.exp(-d); wide=np.exp(-d*.22)
    tone=(base*(.55+.45*wide)+power*(.98*pool+.10*wide))*(1+(.05+.035*pool)*GRAIN)
    faceL=M*tone*(1-.45*min(edge,1))
    rim=E*(.10+power*(.75*wide+edge*2.2*wide))
    # light that spills round the letters: soft bloom and rays, worked out at quarter size
    q=(W//4,H//4); src=cv2.resize(M*pool*power,q,interpolation=cv2.INTER_AREA)
    rq=cv2.resize(rim*(.25+edge),q,interpolation=cv2.INTER_AREA); src2=src+rq*.5
    b1=cv2.GaussianBlur(src2,(0,0),2.5); b2=cv2.GaussianBlur(src2,(0,0),9); b3=cv2.GaussianBlur(src2,(0,0),30)
    glow=.42*b1+.34*b2+.42*b3
    ray=np.zeros_like(src); a=cv2.GaussianBlur(src,(0,0),1.); px,py=lx/4,ly/4; wt=0
    if rays>0:
        for k in range(26):
            z=1+.075*k; w=.9**k; ray+=w*cv2.warpAffine(a,np.float32([[z,0,px*(1-z)],[0,z*1.12,py*(1-z*1.12)]]),q); wt+=w
        ray=cv2.GaussianBlur(ray/wt,(0,0),1.6)*.42*rays
    sp=glow+ray
    up=lambda z:cv2.resize(z,(W,H),interpolation=cv2.INTER_CUBIC)
    # cool light escapes over the top, warm light underneath
    r=up(_shift(sp,1.6)); g=up(sp); b=up(_shift(sp,-2.2))
    core=faceL+rim; body=1-.55*M
    R=core+_shift(rim,.9)*.16+r*body*1.00; G=core+g*body*.985; B=core*1.015+_shift(rim,-.9)*.3+b*body*1.03
    return np.dstack([R,G,B])*fade
def tone(a):
    """Soft shoulder so the hottest parts roll off to white, plus fine dither against banding."""
    a=np.clip(a,0,None); a=np.where(a<.78,a,.78+.22*(1-np.exp(-(a-.78)/.22)))
    return np.clip(a*255+_rng.random((H,W,1),dtype=np.float32)+_rng.random((H,W,1),dtype=np.float32)*1.2-.6,0,255).astype(np.uint8)
def save(a,p): cv2.imwrite(p,cv2.cvtColor(a,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,96])
def run(render,dur,argv):
    """python3 move.py outdir [frame,frame,...]"""
    o=argv[1]; os.makedirs(o,exist_ok=True)
    fs=[int(v) for v in argv[2].split(',')] if len(argv)>2 else range(round(dur*FPS))
    for f in fs: save(render(f/FPS),f'{o}/{f:04d}.jpg')
