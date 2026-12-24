"""glide: the phone rises out of the dark, turns to face us, its screen wakes, then the camera drops to the ask bar."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cam import *
DUR=3.0; LAST=45
def shot(t):
    p=io(1.5,2.55,t,3.2); vh=math.exp(lerp(math.log(FAR[0]),math.log(NEAR[0]),p)); k=(FAR[0]-vh)/(FAR[0]-NEAR[0]); return vh,lerp(FAR[1],NEAR[1],k)
def render(t):
    ready(); wake=ss(.35,.95,t); d=lambda c:home(c,t,True); f=round(t*FPS)
    if f<=LAST: a=turn(f,d,wake)*ss(-.03,.16,t)
    else:
        v0,v1=shot(t-.275/FPS),shot(t+.275/FPS); n=int(clamp(abs(math.log(v0[0]/v1[0]))*560,1,40)); a=0       # more samples the faster it moves
        for i in range(n): a=a+close(*shot(t+(i/n-.5)*.55/FPS*(n>1)),d)/n
    return tone(a)
if __name__=='__main__': run(render,DUR,sys.argv)
