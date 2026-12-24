"""close: a two-line backlit stack, then the made-up mark lights up from its edge and the name appears under it."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lit import *
DUR=5.8; CUT=2.0; LAND=.17
ST=words(['ONE VOICE','EVERY APP'],lead=1.13,size=300); B=ST.computeTightBounds(); S1=860/B.height()
def mark():
    """A round O whose hole is a tilted oval: thick, thin, thick, thin, so the light has somewhere to travel."""
    p=skia.Path(); p.addCircle(0,0,150); h=skia.Path(); h.addOval(skia.Rect.MakeLTRB(-122,-70,122,70)); h.transform(skia.Matrix.RotateDeg(-38))
    return skia.Op(p,h,skia.PathOp.kDifference_PathOp)
MK=mark(); NM=words(['Ovenna'],name='Inter-SemiBold.otf',size=104,track=-.02)
def render(t):
    if t<CUT:
        k=out(0,LAND,t,2.2); near=1-k; s=S1*math.exp(math.log(11)*(1-k)) if t<LAND else S1*lerp(1,.82,((t-LAND)/(CUT-LAND))**.85)
        v=t/CUT; lx=W/2+lerp(-.34,.30,out(0,1,v,1.4))*B.width()*min(s,S1); ly=H/2+lerp(-.26,.27,io(.15,1.6,t,1.6))*B.height()*min(s,S1)
        fd=1-ss(CUT-.16,CUT,t); return tone(lit(ST,s,W/2,H/2,lx,ly,360,300,lerp(.25,1,ss(.03,.24,t))*fd,edge=near*1.2,base=.15,rays=1+.8*near,fade=fd))
    u=t-CUT; s=lerp(1.35,1.05,out(0,1.5,u,3)); a=math.radians(lerp(150,395,io(.0,1.7,u,1.6))); on=ss(0,.35,u); r=lerp(120,86,ss(.2,1.6,u))
    settle=ss(1.2,2.0,u); cy=H/2-62
    f=lit(MK,s,W/2,cy,W/2+math.cos(a)*r,cy+math.sin(a)*r,lerp(130,250,settle),lerp(130,250,settle),on*lerp(1.05,1.0,settle),edge=.7*(1-settle)*on,base=.12,rays=1.1*(1-.45*settle),fade=on)
    n=out(1.0,1.6,u,3)
    if n>0:
        m=raster(NM,1,W/2,cy+262+22*(1-n)); f=f+(m*ss(1.0,1.45,u)*.94)[...,None]
    return tone(f)
if __name__=='__main__': run(render,DUR,sys.argv)
