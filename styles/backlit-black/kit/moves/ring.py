"""ring: a line of light turns out to be a ring seen from the side. It opens towards us, breathes in four colours, then closes to a spark."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lit import *
DUR=3.6; N=64; K=300
TH=np.linspace(0,2*np.pi,K+1)
#        colour (linear light)   waves  phase  speed  depth  width
SHEETS=[((.02,.16,1.00),2,0.0, 1.9,.17,.26),
        ((1.0,.12,.015),2,2.1,-1.5,.15,.24),
        ((1.0,.07,.38), 3,4.0, 1.3,.12,.20),
        ((.01,.62,.80), 3,1.0,-1.9,.11,.18)]
def render(t):
    grow=out(0,.75,t,3); op=io(.55,1.55,t,2.6); cl=io(2.72,3.5,t,3)
    tilt=math.radians(lerp(88.5,24,op)); tilt=lerp(tilt,math.radians(89),cl)      # 90 = seen from the side
    roll=math.radians(lerp(-4,-16,op)); spin=t*.55
    R=330*lerp(.12,1,grow)*lerp(1,.02,cl); amp=lerp(.35,1,op)*(1+.18*math.sin(t*5.2))
    acc=np.zeros((H,W,3),np.float32)
    for col,k,ph,sp,dep,wd in SHEETS:
        sf=skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.ColorType.kRGBA_F16_ColorType,skia.AlphaType.kPremul_AlphaType)); c=sf.getCanvas(); c.clear(skia.Color4f(0,0,0,1))
        w1=np.sin(k*TH+ph+sp*t); w2=np.sin((k+1)*TH-ph*1.7-sp*.7*t)
        ra=1+dep*amp*w1; rb=1-wd*.55*amp*w2*w1-.02; za=.30*amp*np.sin(k*TH+ph*2+sp*t*.8); zb=.12*amp*w2
        for j in range(N):
            u=j/(N-1); r=R*(ra+(rb-ra)*u); z=R*(za+(zb-za)*u)
            x=r*np.cos(TH+spin); y=r*np.sin(TH+spin)
            yy=y*math.cos(tilt)-z*math.sin(tilt); zz=y*math.sin(tilt)+z*math.cos(tilt)
            f=1500/(1500+zz); px=x*f; py=yy*f
            sx=W/2+px*math.cos(roll)-py*math.sin(roll); sy=H/2+px*math.sin(roll)+py*math.cos(roll)
            p=skia.Path(); p.addPoly([skia.Point(float(a),float(b)) for a,b in zip(sx[:-1],sy[:-1])],True)
            al=(.50 if j==0 else .05+.13*(1-u)**2.2)*lerp(1.,.8,op)
            g=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(1.4,R*wd/N*1.7) if j else 2.0,BlendMode=skia.BlendMode.kPlus)
            g.setColor4f(skia.Color4f(al,al,al,1)); c.drawPath(p,g)
        m=sf.toarray(colorType=skia.ColorType.kRGBA_F16_ColorType)[:,:,0].astype(np.float32)
        acc+=m[...,None]*np.array(col,np.float32)
    # where colours cross they burn towards white
    lum=acc.min(2,keepdims=True)+.35*np.median(acc,axis=2,keepdims=True); acc=acc+lum*.45
    q=cv2.resize(acc,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gl=.30*cv2.GaussianBlur(q,(0,0),3)+.24*cv2.GaussianBlur(q,(0,0),12)+.10*cv2.GaussianBlur(q,(0,0),36)
    a=acc*1.25+cv2.resize(gl,(W,H),interpolation=cv2.INTER_CUBIC)
    a=np.clip(a,0,None)**(1/1.9)*1.08; a=np.clip(a-.05,0,None)
    return tone(a*(1-ss(3.46,3.56,t)))
if __name__=='__main__': run(render,DUR,sys.argv)
