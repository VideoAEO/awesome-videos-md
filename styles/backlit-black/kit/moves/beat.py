"""beat: three backlit words. Each flies in from past the camera, lands in four frames, then drifts away while the light slides behind it."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lit import *
#        words            start  end   landed width  light from->to (share of word width)
WORDS=[(['SAY IT'],       0.00, 26/30, 1010, -.42, .28),
       (['ONCE'],         26/30, 51/30, 1500,  .50,-.34),
       (["CONSIDER IT DONE"],51/30, 103/30, 1560, -.46, .42)]
LAND=.17; DRIFT=.80; DUR=103/30
P=[words(w[0]) for w in WORDS]; PW=[p.computeTightBounds().width() for p in P]; PH=[p.computeTightBounds().height() for p in P]
SC=[1]
def one(i,t):
    _,a,b,w,l0,l1=WORDS[i]; u=t-a; s1=w/PW[i]
    if u<LAND: k=out(0,LAND,u,2.2); s=s1*math.exp(math.log(11)*(1-k))        # from 11x to landed
    else: s=s1*lerp(1,DRIFT,((u-LAND)/(b-a-LAND))**.85)
    SC[0]=s; near=clamp(math.log(max(s/s1,1))/math.log(11)); v=u/(b-a)
    ww,hh=PW[i]*s,PH[i]*s; lx=W/2+lerp(l0,l1,out(0,1,v,1.5))*min(ww,W*1.1); ly=H/2+.06*min(hh,H)
    power=lerp(.25,1.,ss(.03,.24,u))*(1-ss(b-a-.12,b-a,u)*.0)
    fd=1-ss(b-.13,b,t) if i==len(P)-1 else 1
    return lit(P[i],s,W/2,H/2,lx,ly,max(230,min(ww,1700)*.24),max(170,min(hh,700)*.85),power*fd,edge=near*1.2,base=.15,rays=1+.8*near,fade=fd)
def render(t):
    i=max(k for k in range(3) if WORDS[k][1]<=t+1e-6); a=one(i,t); keep=SC[0]
    if i and t-WORDS[i][1]<.07:                                            # the old word is still there, tiny, behind the new one
        o=one(i-1,WORDS[i][1]-.01)*(1-(t-WORDS[i][1])/.1)*.6
        a=a+o*(1-raster(P[i],keep,W/2,H/2))[...,None]
    return tone(a)
if __name__=='__main__': run(render,DUR,sys.argv)
