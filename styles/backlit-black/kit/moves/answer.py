"""answer: a question types itself into the bar, the ring spins up, and the answer grows out of it. Then a second one."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cam import *
DUR=6.0
#     question, starts typing, card opens, card leaves
ASK=[("Where's my parcel?",.35,1.45,3.25,'parcel'),('When should I leave?',3.40,4.38,99,'leave')]
def draw(c,t):
    home(c,t) if t<.6 else None
    d=ss(.15,.6,t)
    if d>0: pic(c,'soft',d)
    q=ASK[0] if t<3.33 else ASK[1]; n=int(clamp((t-q[1])*24,0,len(q[0]))); done=q[1]+len(q[0])/24
    clear=ss(3.2,3.33,t) if q is ASK[0] else 0
    busy=ss(done,done+.15,t)*(1-ss(q[2]+.1,q[2]+.5,t)); hot=ss(q[1]-.1,q[1]+.15,t)*(1-.55*ss(q[2]+.2,q[2]+.7,t))
    pill(c,q[0][:n] if clear<.5 else '',t,busy,n<len(q[0]),1,hot)
    for s,_,o,g,k in ASK:
        if o<=t<g+.2: card(c,k,t-o,t,ss(g,g+.18,t))
def render(t):
    ready(); z=t/DUR; return tone(close(lerp(NEAR[0],NEAR[0]-.28,z),NEAR[1]+.04*z,lambda c:draw(c,t)))
if __name__=='__main__': run(render,DUR,sys.argv)
