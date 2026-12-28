# the marker drawing, stroke by stroke, and the printed chart card (PIL)
import json,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__)); G=json.loads(open(D+'/glyphs.js').read().split('GLYPHS=',1)[1].rstrip().rstrip(';')); W,H=2560,1440; BG=(233,234,235)
ITEMS=dict(box=(.17,.27),train=(.80,.25),peg=(.855,.74),house=(.155,.76)); BLUE=(38,40,170); RED=(205,28,34)
def blank():
    p='/tmp/blank_ink.png'; Image.new('RGB',(W,H),BG).save(p); return p
def bez(a,b,c,n=60): t=np.linspace(0,1,n)[:,None]; a,b,c=map(np.array,(a,b,c)); return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def arrow(a,b,c):
    p=bez(a,b,c)*(W,H); d=p[-1]-p[-6]; d/=np.linalg.norm(d); n=np.array([-d[1],d[0]]); e=p[-1]; L=62; return [p,np.array([e-d*L+n*L*.55,e]),np.array([e,e-d*L-n*L*.55])]
def text(s,cx,cy,size,rot=0):
    w=sum(G.get(c,dict(a=.27))['a'] for c in s)*size; x=-w/2; out=[]; c,q=math.cos(rot),math.sin(rot)
    for ch in s:
        g=G.get(ch)
        if g and ch!=' ':
            for st in g['s']: p=np.array(st)*size+(x,size*.3); out.append(np.c_[p[:,0]*c-p[:,1]*q+cx*W,p[:,0]*q+p[:,1]*c+cy*H])
        x+=(g['a'] if g else .27)*size
    return out
AR=[arrow((.29,.21),(.48,.115),(.655,.205)),arrow((.895,.36),(.945,.49),(.90,.585)),arrow((.70,.80),(.48,.905),(.275,.80)),arrow((.075,.60),(.03,.50),(.085,.405))]
TX=[text('packed by eight',.475,.275,138,-.02),text('sorted by two',.735,.495,138,0),text('home by seven',.485,.725,138,.02),text('send another',.255,.505,138,0)]
def seq(groups,t0,dur,gap):
    """[(stroke, start, end)] with the time shared out by length"""
    o=[]
    for i,g in enumerate(groups):
        L=[max(40,np.linalg.norm(np.diff(s,axis=0),axis=1).sum()) for s in g]; k=len(g)-1; lift=.018; f=(dur-lift*k)/sum(L); t=t0+i*(dur+gap)
        for s,l in zip(g,L): o.append((s,t,t+l*f)); t+=l*f+lift
    return o
SB=seq(AR,.25,.62,.50); SR=seq(TX,.62,.95,.17)
def tip(S,t,rest):
    """where the pen is: on a stroke, lifted between strokes, or parked"""
    q=lambda p,z:(p[0]/W,p[1]/H,z)
    if t<=S[0][1]: k=max(0,1-(S[0][1]-t)/.25); k=k*k*(3-2*k); a=np.array(rest)*(W,H); return q(a+(S[0][0][0]-a)*k,.02+2.2*(1-k))
    for i,(s,a,b) in enumerate(S):
        if t<=b and t>=a: return q(at(s,(t-a)/(b-a)),.02)
        if i+1<len(S) and b<t<S[i+1][1]: k=(t-b)/(S[i+1][1]-b); g=S[i+1][1]-b; e=k*k*(3-2*k); return q(s[-1]+(S[i+1][0][0]-s[-1])*e,.02+(5.0*math.sin(math.pi*k)**.6 if g>.3 and S is SB else min(1.3,g*3.)*math.sin(math.pi*k)))
    k=min(1,(t-S[-1][2])/.4); k=k*k*(3-2*k); a=S[-1][0][-1]; return q(a+(np.array(rest)*(W,H)-a)*k,.02+2.5*k)
def cut(s,k):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s,axis=0),axis=1))]; L=d[-1]*k; i=np.searchsorted(d,L,'right'); e=np.array([np.interp(L,d,s[:,0]),np.interp(L,d,s[:,1])]); return np.r_[s[:i],[e]]
at=lambda s,k:cut(s,k)[-1]
def frame(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for S,c,w in((SB,BLUE,11),(SR,RED,13)):
        for s,a,b in S:
            if t<=a: break
            p=cut(s,min(1,(t-a)/(b-a)))
            q=[tuple(x) for x in p]; d.line(q,fill=c,width=w,joint='curve'); [d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=c) for x,y in(q[0],q[-1])]
    return im,(tip(SB,t,(.55,1.35)),tip(SR,t,(.62,-.35)))
def chart():
    w,h=1720,1200; im=Image.new('RGB',(w,h),(240,238,231)); d=ImageDraw.Draw(im); F=lambda n,s:ImageFont.truetype(f'{D}/fonts/{n}.ttf',s)
    for i in range(10):
        x,y=110+(i%5)*302,110+(i//5)*262; on=i<9; c=(20,122,116) if on else (203,199,188); e=(238,132,38) if on else (184,180,168); d.rounded_rectangle([x,y,x+262,y+212],18,fill=c); d.rectangle([x+110,y,x+150,y+212],fill=e); d.rectangle([x+172,y+122,x+238,y+178],fill=(240,238,231)); d.line([x+182,y+142,x+226,y+142],fill=c,width=7); d.line([x+182,y+160,x+214,y+160],fill=c,width=7)
    d.text((104,640),'9 in 10',font=F('Urbanist-XBold',310),fill=(14,34,40)); d.text((112,958),'home before breakfast',font=F('Urbanist-Bold',118),fill=(14,34,40)); d.text((114,1092),'Nettlepost, made-up numbers',font=F('Urbanist-Semi',68),fill=(110,112,108))
    p='/tmp/chart_card.png'; im.save(p); return p
if __name__=='__main__': frame(9)[0].resize((1280,720)).save('ink-test.png'); print(SB[-1][2],SR[-1][2]); chart()
