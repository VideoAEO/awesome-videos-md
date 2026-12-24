"""Draws every paper, charcoal and print texture the film uses (three takes of each, so they can flicker).
python3 textures.py   -> tex/<name>.npy, about 15 seconds"""
import numpy as np, cv2, os, zlib
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('tex',exist_ok=True)
from multiprocessing import Pool
S=1200
PAL=dict(ink='#1d1c1d',char='#2d2c2d',grey='#6f6e6e',plum='#40375a',lilac='#b9b1cb',aub='#3a2f38',rose='#a98d8c',pink='#dccbce',green='#2c3b38',mint='#cbdad7',oat='#dfdbd3',olive='#7b7a6c',brick='#8d5241',white='#f8f7f7',slate='#8d9094')
def rgb(h): h=PAL.get(h,h).lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)
class G:
    def __init__(s,seed): s.r=np.random.default_rng(seed)
    def n(s,k,ky=None):                      # smooth noise, blob size k px, about -1..1
        a=s.r.standard_normal((S//(ky or k)+3,S//k+3)).astype(np.float32)
        return cv2.resize(a,(S,S),interpolation=cv2.INTER_CUBIC)
    def grain(s,b=.7):
        a=cv2.GaussianBlur(s.r.standard_normal((S,S)).astype(np.float32),(0,0),b); return a/a.std()
    def streak(s,L,w=1.1,ang=0):             # pulled strokes of length L
        B=int(S*1.5); a=s.r.standard_normal((B,B)).astype(np.float32)
        a=cv2.blur(a,(L,1)); a=cv2.blur(a,(L//2+1,1)); a=cv2.GaussianBlur(a,(0,0),w)
        a=cv2.warpAffine(a,cv2.getRotationMatrix2D((B/2,B/2),ang,1),(B,B)); o=(B-S)//2; a=a[o:o+S,o:o+S]; return a/a.std()
def mix(bg,fg,m): m=np.clip(m,0,1)[...,None]; return bg*(1-m)+fg*m
def flat(c): return np.broadcast_to(rgb(c),(S,S,3)).copy()
def paper(g,c='#f2f1f1',k=1.):
    a=flat(c); v=g.n(260)*3+g.n(90)*1.6+g.grain(.8)*2.2
    sm=np.clip(g.streak(260,9,g.r.uniform(-50,20))*.8+g.n(260)*.7-1.15,0,2)*-5; v+=cv2.GaussianBlur(sm,(0,0),4)
    fib=np.zeros((S,S),np.float32)
    for _ in range(45):
        p=g.r.uniform(0,S,2); th=g.r.uniform(0,6.3); L=g.r.uniform(20,110); q=[p+np.array([np.cos(th+i*.12),np.sin(th+i*.12)])*L*i/6 for i in range(7)]
        cv2.polylines(fib,[np.int32(np.array(q)*16)],False,1.,1,cv2.LINE_AA,4)
    v-=fib*g.r.uniform(5,12); sp=(g.r.random((S,S))>.999984).astype(np.float32); v-=cv2.GaussianBlur(sp,(0,0),1.1)*420
    return a+(v*k)[...,None]
def charcoal(g,c='char',ang=25,k=1.):
    a=flat(c); st=g.streak(120,1.3,ang); v=g.n(300)*10+g.n(110)*7+g.n(40,90)*2.5+st*3.4+g.streak(40,1,ang+8)*3+g.grain(.7)*4.5
    pits=np.clip(g.grain(1.0)+st*.5-2.3,0,2)*34; return a+((v+pits)*k)[...,None]
def wash(g,c,k=1.,ang=70):
    a=flat(c); v=g.n(240)*8+g.n(70)*4+g.streak(200,2.2,ang)*6+g.grain(.8)*3.5; return a+(v*k)[...,None]
def stipple(g,bg,fg,lo=.1,hi=.8,vert=True,size=1.0):       # grain that thickens towards one end
    y=np.linspace(0,1,S)[:,None] if vert else np.linspace(0,1,S)[None]
    d=lo+(hi-lo)*(y+g.n(200)*.06); m=(g.grain(size)*.32+d-.5)*7+.5
    return mix(flat(bg)+(g.grain()*2)[...,None],rgb(fg),m)+(g.n(120)*3)[...,None]
def crayon(g,bg,fg,ang=30,cover=.5,L=90):
    st=g.streak(L,2.0,ang)*.75+g.grain(1.1)*.55+g.n(160)*.5; m=(st+(cover-.5)*3)*2.6+.5
    return mix(flat(bg)+(g.grain()*2)[...,None],rgb(fg)+(g.grain()*3)[...,None],m*.93)
def hatch(g,bg,fg,ang=80,gap=7,L=260,w=1.4,wob=.05,cover=1.):
    m=np.zeros((S,S),np.float32); a=np.deg2rad(ang); d=np.array([np.cos(a),np.sin(a)]); n=np.array([-d[1],d[0]]); D=S*.75
    for i in np.arange(-D,D,gap):
        s=-D+g.r.uniform(-L,0)
        while s<D:
            l=L*g.r.uniform(.6,1.3)
            if g.r.random()<cover:
                p0=np.array([S/2,S/2])+n*(i+g.r.normal(0,gap*.3))+d*s; b=g.r.normal(0,wob); q=[p0+d*l*t+n*b*l*np.sin(t*3.1) for t in np.linspace(0,1,6)]
                cv2.polylines(m,[np.int32(np.array(q)*16)],False,float(g.r.uniform(.5,1)),max(1,int(round(w+g.r.normal(0,.4)))),cv2.LINE_AA,4)
            s+=l*g.r.uniform(.9,1.05)
    m=cv2.GaussianBlur(m,(0,0),.6)*np.clip(1.05+g.grain(.8)*.28,0,1.2)
    return mix(flat(bg)+(g.grain()*2.5+g.n(200)*3)[...,None],rgb(fg),m)
def bands(g,bg,fg,gap=92,w=.55):                           # wavy printed bands with dry edges
    y=np.arange(S)[:,None].astype(np.float32); ph=y/gap+g.n(300,500)*.12+g.n(60,30)*.03
    v=np.abs((ph%1)-.5)*2; m=((1-v)-(1-w)+g.streak(60,1.3,0)*.07+g.grain(1)*.06)*9+.5
    return mix(flat(bg)+(g.n(150)*4+g.grain()*3)[...,None],rgb(fg)+(g.streak(120,2,0)*5)[...,None],m)
def weave(g,bg,fg,cell=(9,46)):                            # rows of short upright dashes
    m=np.zeros((S,S),np.float32)
    for r,y in enumerate(range(-20,S,cell[1])):
        for x in np.arange(0,S,cell[0]):
            if g.r.random()<.86:
                X=x+g.r.normal(0,1.3); Y=y+g.r.normal(0,4); cv2.line(m,(int(X*16),int(Y*16)),(int((X+g.r.normal(0,1.5))*16),int((Y+cell[1]*g.r.uniform(.5,.92))*16)),float(g.r.uniform(.35,.95)),1+(g.r.random()<.35),cv2.LINE_AA,4)
    return mix(flat(bg)+(g.n(140)*3+g.grain()*3)[...,None],rgb(fg),cv2.GaussianBlur(m,(0,0),.5))
def rays(g,bg,fg):                                         # dry brush strokes from one point
    m=np.zeros((S,S),np.float32); c=np.array([S/2,S/2])
    for i in range(17):
        th=i*6.283/17+g.r.normal(0,.12); wd=g.r.uniform(6,46); 
        for k in range(int(wd*1.5)):
            o=g.r.uniform(-.5,.5)*wd; d=np.array([np.cos(th),np.sin(th)]); n=np.array([-d[1],d[0]]); a,b=sorted(g.r.uniform(.02,.62,2)*S)
            cv2.line(m,tuple(int(v*16) for v in c+d*a+n*o*(.3+a/S)),tuple(int(v*16) for v in c+d*b+n*o*(.4+b/S*1.6)),float(g.r.uniform(.4,1)),2,cv2.LINE_AA,4)
    return mix(charcoal(g,bg,30,.7),rgb(fg),m*np.clip(1+g.grain(1)*.3,0,1))
def grid(g,bg,fg,gap=74):
    m=np.zeros((S,S),np.float32)
    for i in range(0,S,gap):
        for v in (0,1):
            q=[(i+g.r.normal(0,1.2),t) if v else (t,i+g.r.normal(0,1.2)) for t in range(-10,S+60,60)]; cv2.polylines(m,[np.int32(np.array(q)*16)],False,.8,2,cv2.LINE_AA,4)
    return mix(paper(g,bg),rgb(fg),m*np.clip(.85+g.grain(1)*.35,0,1))
def rubbed(g,c):                                           # soft charcoal rubbed over rough paper
    v=g.n(330)*7+g.n(120)*4+g.grain(1.0)*7+g.grain(2.2)*4-np.clip(g.grain(1.5)-1.5,0,2)*26+g.streak(90,2.4,-35)*2.5; return flat(c)+v[...,None]
TEX=dict(
 paper=lambda g:paper(g),white=lambda g:paper(g,'#fbfafa',.8),marble=lambda g:paper(g,'#f7f6f6',1.5)-np.clip(g.streak(160,1.2,60)-1.4,0,2)[...,None]*16,
 char=lambda g:charcoal(g),ink=lambda g:charcoal(g,'ink',60,.8),dark=lambda g:charcoal(g,'#4d4c4c',20,1.),aub=lambda g:charcoal(g,'aub',85,.9),
 greyw=lambda g:wash(g,'#7a7979',1.5,82),slate=lambda g:wash(g,'slate',1.2,40),concrete=lambda g:rubbed(g,'#c4c3c2'),
 concd=lambda g:rubbed(g,'#8d8c8b'),
 plum=lambda g:charcoal(g,'plum',10,.8),green=lambda g:charcoal(g,'green',35,.55),mint=lambda g:wash(g,'mint',.5),lilac=lambda g:wash(g,'lilac',.7),pink=lambda g:wash(g,'pink',.5),oat=lambda g:paper(g,'oat',.8),rose=lambda g:wash(g,'rose',.6),brick=lambda g:charcoal(g,'brick',70,.8),olive=lambda g:stipple(g,'#8c8a7e','#6b695d',.4,.5),
 fade=lambda g:stipple(g,'#d9d3d6','aub',-.05,1.1),fadep=lambda g:stipple(g,'pink','plum',-.1,1.05),faden=lambda g:stipple(g,'white','ink',-.25,1.0),
 crayk=lambda g:crayon(g,'white','ink',32,.6),crayp=lambda g:crayon(g,'pink','aub',60,.55,60),crayg=lambda g:crayon(g,'white','green',12,.7,140),craym=lambda g:crayon(g,'mint','white',50,.4),
 crayb=lambda g:crayon(g,'pink','brick',20,.62,110),pencil=lambda g:crayon(g,'#f1eeee','#b9a9ac',4,.32,120),
 hatchk=lambda g:hatch(g,'white','ink',84,8,240),hatchd=lambda g:hatch(g,'char','#8b8a8a',78,8,200),hatchg=lambda g:hatch(g,'#e9e8e8','#8f8e8e',4,8,160),hatchp=lambda g:hatch(g,'plum','lilac',88,11,200,1.3,.04,.8),hatchr=lambda g:hatch(g,'pink','rose',86,9,120),
 bandp=lambda g:bands(g,'plum','#6a5f8c'),bandk=lambda g:bands(g,'white','#5b5a5a',64,.5),bandg=lambda g:bands(g,'green','#4d615b',110,.5),bandl=lambda g:bands(g,'oat','lilac',120,.5),bandb=lambda g:bands(g,'oat','brick',84,.55),
 weaver=lambda g:weave(g,'rose','pink'),weavek=lambda g:weave(g,'oat','ink',(8,58)),weaveg=lambda g:weave(g,'green','mint'),
 rayk=lambda g:rays(g,'aub','#b7adb3'),rayg=lambda g:rays(g,'green','mint'),grid=lambda g:grid(g,'#f6f5f5','#4a4949'),gridd=lambda g:grid(g,'#40375a','#b9b1cb',88))
def one(k):
    out=[]
    for v in range(3): out.append(np.clip(TEX[k](G(zlib.crc32(k.encode())+v)),0,255).astype(np.uint8)[...,::-1])
    np.save(f'tex/{k}.npy',np.ascontiguousarray(np.stack(out)))
if __name__=='__main__':
    cv2.setNumThreads(1); os.makedirs('tex',exist_ok=True)
    with Pool(4) as p: p.map(one,TEX,chunksize=1)
    ks=list(TEX); sh=np.zeros((((len(ks)+7)//8)*240,8*240,3),np.uint8)
    for i,k in enumerate(ks):
        a=np.load(f'tex/{k}.npy')[0][:480,:480]; a=cv2.resize(a,(236,236),interpolation=cv2.INTER_AREA); cv2.putText(a,k,(6,16),0,.5,(0,0,255),1); y,x=i//8*240,i%8*240; sh[y:y+236,x:x+236]=a
    cv2.imwrite('tex.jpg',sh)
