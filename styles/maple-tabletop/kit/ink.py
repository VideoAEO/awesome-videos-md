# Marker ink: Patrick Hand SC turned into pen strokes, drawn stroke by stroke on a page picture.
import json,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__)); GL=json.load(open(D+'/glyphs.json'))
def text(s,x,y,em,track=0,align='l',slant=0,seed=1):
    """strokes for a line of text; x,y = baseline start in page pixels"""
    r=np.random.default_rng(seed+len(s)); w=0
    for c in s: w+=(.27 if c==' ' else GL[c]['a']+track)*em
    if align=='c': x-=w/2
    if align=='r': x-=w
    out=[]
    for c in s:
        if c==' ': x+=.27*em; continue
        g=GL[c]; dy,rot=r.normal(0,.012)*em,r.normal(0,.018)
        for st in g['s']:
            p=np.array(st)*em; p=np.c_[p[:,0]*math.cos(rot)-p[:,1]*math.sin(rot)-p[:,1]*slant,p[:,0]*math.sin(rot)+p[:,1]*math.cos(rot)]
            out.append(p+[x,y+dy])
        x+=(g['a']+track)*em
    return out
def line(*pts,bow=0,seed=3):
    """a hand-drawn line through the points, with a slight bow"""
    r=np.random.default_rng(seed+int(pts[0][0])); P=[]
    for a,b in zip(pts,pts[1:]):
        a,b=np.array(a,float),np.array(b,float); n=max(3,int(np.hypot(*(b-a))/14)); t=np.linspace(0,1,n)[:,None]
        nrm=np.array([-(b-a)[1],(b-a)[0]])/max(1,np.hypot(*(b-a)))
        P.append(a+(b-a)*t+nrm*np.sin(np.pi*t)*(bow+r.normal(0,1.6)))
    return [np.vstack(P)]
def arc(cx,cy,rx,ry,a0,a1,n=40): t=np.radians(np.linspace(a0,a1,n)); return [np.c_[cx+rx*np.cos(t),cy+ry*np.sin(t)]]
class Ink:
    """a list of strokes with start times. add(strokes,colour,width,t0,speed px/s) returns the end time"""
    LIFT=.03; JUMP=2800                         # pen up between strokes (s); speed of longer jumps (px/s)
    def __init__(s): s.S=[]
    def add(s,strokes,col,w,t0,speed):
        for p in strokes:
            if s.S and t0>=s.S[-1][5]>0 and t0-s.S[-1][5]<.2:   # a long jump takes longer, so the pen never blurs away
                g=float(np.hypot(*(p[0]-s.S[-1][0][-1]))); t0=max(t0,s.S[-1][5]+(g/s.JUMP if g>160 else 0))
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; d=max(.03,L[-1]/speed); s.S.append((p,L,col,w,t0,t0+d)); t0+=d+s.LIFT
        return t0
    def tip(s,t):
        """pen position at t: (x,y,height 0..1) or None before the first stroke"""
        pr=None
        for p,L,c,w,a,b in s.S:
            if a<=t<=b: k=(t-a)/(b-a)*L[-1]; return np.interp(k,L,p[:,0]),np.interp(k,L,p[:,1]),0.
            if t<a:
                if pr is None: return None
                q,bb=pr; k=(t-bb)/max(1e-6,a-bb); k=k*k*(3-2*k); x=q[-1]+(p[0]-q[-1])*k; return x[0],x[1],math.sin(math.pi*k)*min(1,(a-bb)*2+.12)
            pr=(p,b)
        return pr[0][-1][0],pr[0][-1][1],0.
    def draw(s,base,t,ss=1,mult=False):
        """base = RGB PIL page; returns the page with the ink laid down up to t"""
        lay={}
        for p,L,c,w,a,b in s.S:
            if t<=a: continue
            k=min(1,(t-a)/(b-a))*L[-1]; q=p[L<=k]; q=np.vstack([q,[np.interp(k,L,p[:,0]),np.interp(k,L,p[:,1])]])
            if (c,w) not in lay: m=Image.new('L',base.size,0); lay[c,w]=(m,ImageDraw.Draw(m))
            dr=lay[c,w][1]; ph=np.arange(len(q))
            q=q[np.r_[True,np.hypot(*np.diff(q,axis=0).T)>.5]] if len(q)>1 else q
            if mult:                       # chisel tip: a flat band
                for u,v in zip(q,q[1:]): dr.rectangle([min(u[0],v[0]),u[1]-w/2,max(u[0],v[0]),u[1]+w/2],fill=255)
                continue
            dr.line([tuple(z) for z in q],fill=255,width=int(round(w)),joint='curve')
            for i,z in enumerate(q):
                rr=w/2*(1.0 if i%7 else 1.025); dr.ellipse([z[0]-rr,z[1]-rr,z[0]+rr,z[1]+rr],fill=255)
        im=np.asarray(base).astype('f4')
        for (c,w),(m,_) in lay.items():
            from PIL import ImageFilter
            a=np.asarray(m.filter(ImageFilter.GaussianBlur(.9))).astype('f4')[...,None]/255
            col=np.array(c,'f4'); im=im*(1-a+a*col/255) if mult else im*(1-a*.97)+col*a*.97
        return Image.fromarray(im.clip(0,255).astype('u1'))
    @property
    def end(s): return s.S[-1][5]
BLACK,RED,BLUE,YEL=(24,24,28),(200,22,44),(24,58,176),(226,255,38)
