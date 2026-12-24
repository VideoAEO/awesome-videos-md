"""Puts the sky behind every shot, lights the cells, joins the film on the beat and adds the closing words.
python3 film.py <frames root> <out dir> [film frames as 0,30,60]      frames root holds flight, land, turn, dial, splash, shut, cells, edge, close"""
import sys,os,math,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); FPS=30; W,H=1280,720; BEAT=.4375; T0=2.85
C=[0]+[T0+BEAT*k for k in(5,11,16,22,28,33,41)]; END=C[-1]+1.75; N=round(END*FPS)
CUT=dict(turn=C[1],edge=C[2],cells=C[3],dial=C[4],splash=C[5],close=C[6],mark=C[7])
def smooth(x): x=min(max(x,0),1); return x*x*(3-2*x)
def out(x,p=3): x=min(max(x,0),1); return 1-(1-x)**p
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); U,V=xx/W,yy/H
def grad(top,bot,p=1.): v=(V**p)[...,None]; return np.array(top,np.float32)*(1-v)+np.array(bot,np.float32)*v
def rad(cx,cy,r): return np.clip(1-np.hypot((U-cx)*W/H,V-cy)/r,0,1)[...,None]
SOFT=None
def soft():
    global SOFT
    if SOFT is None: SOFT=np.asarray(Image.open(HERE+'/soft.png').convert('L'),np.float32)/255
    return SOFT
def clouds(bg,x,k,y=0):
    s=soft(); o=int(x); a=s[y:y+H,o:o+W]; f=x-o; b=s[y:y+H,o+1:o+1+W]; m=(a*(1-f)+b*f)[...,None]*k; return bg*(1-m)+np.array([.975,.985,1],np.float32)*m
def stage(shot,t):
    if shot=='land': return clouds(grad((.56,.76,.94),(.88,.94,.99)),60+9*t,.75)
    if shot=='turn': return stage('land',t+C[1]-T0+.27)     # the same sky, still drifting, so the landing runs straight into the turn
    if shot=='dial': b=grad((.66,.79,.93),(.86,.92,.98)); return b+(np.array([.95,.97,1],np.float32)-b)*rad(.05,.1,1.3)*.6
    if shot=='edge': b=grad((.72,.83,.95),(.90,.95,.99)); return b+(np.array([.62,.77,.93],np.float32)-b)*rad(1.0,.75,1.2)*.8
    if shot in('cells','shut'): b=grad((.74,.84,.94),(.88,.93,.98)); return b+(np.array([.975,.985,1],np.float32)-b)*rad(.5,.42,.95)*.9
    if shot=='splash': b=grad((.52,.68,.86),(.22,.43,.74)); g=rad(.66,.42,1.12)**.75; b=b+(np.array([.975,.985,.99],np.float32)-b)*np.clip(g*1.12,0,1); return clouds(b,240+40*t,.22,60)
def load(shot,f):
    n=len(glob.glob(f'{ROOT}/{shot}/*.png')); p=f'{ROOT}/{shot}/{f:04d}.png'
    while not os.path.exists(p) and f>0: f-=1; p=f'{ROOT}/{shot}/{f:04d}.png'
    im=Image.open(p).convert('RGBA')
    if im.size!=(W,H):                                   # premultiply before scaling so edges stay clean
        a=np.asarray(im,np.float32); a[...,:3]*=a[...,3:]/255; im=np.stack([np.asarray(Image.fromarray(a[...,i]).resize((W,H),Image.LANCZOS)) for i in range(4)],-1)/255; return np.clip(im[...,:3],0,1),np.clip(im[...,3:],0,1)
    a=np.asarray(im,np.float32)/255; return a[...,:3]*a[...,3:],a[...,3:]
def blur(a,r):
    s=4; im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((W//s,H//s),Image.BOX).filter(ImageFilter.GaussianBlur(r/s)).resize((W,H),Image.BILINEAR); return np.asarray(im,np.float32)/255
def clear(c,a):
    """water lets the sky through: dark grey streaks in the drops become pale blue, and the dial's hot spot keeps some colour"""
    q=c/np.maximum(a,.02); lo,hi=q.min(-1,keepdims=True),q.max(-1,keepdims=True); m=np.clip((.80-hi)/.22,0,1)*np.clip((.20-(hi-lo))/.10,0,1)
    m=np.asarray(Image.fromarray((m[...,0]*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2)),np.float32)[...,None]/255
    s=np.stack([np.asarray(Image.fromarray((np.clip(c[...,i],0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.2)),np.float32) for i in range(3)],-1)/255
    c=c*(1-m)+(s*.25+a*np.array([.70,.82,.95],np.float32)*.75)*m; a2=a*(1-.35*m); c=c*(a2/np.maximum(a,.001)); h=np.clip((lo-.86)/.14,0,1)*np.clip((a-.5)/.5,0,1); return c*(1-h*np.array([.13,.075,.01],np.float32)),a2
def comp(shot,t,bg=None):
    f=int(round(t*FPS)); c,a=load(shot,f)
    if shot=='splash': c,a=clear(c,a)
    b=stage(shot,t) if bg is None else bg; r=b*(1-a)+c
    k=.10 if shot!='splash' else .16; g=blur(np.clip((r-.80)/.2,0,1),26); return 1-(1-np.clip(r,0,1))*(1-g*k)
def rain(a,t,seed=5):
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); f=int(t*FPS); r=np.random.default_rng(seed*1000+f)
    for _ in range(34):
        x,y,l=r.uniform(-50,W+50),r.uniform(-50,H+50),r.uniform(16,74); q=r.integers(70,210); d.line((x,y,x+l,y+l*.46),fill=int(q),width=int(r.choice([1,1,2])))
    m=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),np.float32)[...,None]/255*.75; return a*(1-m)+m
def flight(t): return np.asarray(Image.open(f'{ROOT}/flight/{min(int(round(t*FPS)),len(glob.glob(ROOT+"/flight/*.png"))-1):04d}.png').convert('RGB'),np.float32)/255
font=lambda s:ImageFont.truetype(HERE+'/Sora-SemiBold.ttf',s)
def word(a,txt,size,cx,cy,col,al,track=0):
    s=2; f=font(size*s); im=Image.new('L',(W*s,H*s)); d=ImageDraw.Draw(im); w=sum(d.textlength(c,font=f)+track*s for c in txt)-track*s; x=cx*s-w/2
    for c in txt: d.text((x,cy*s),c,font=f,fill=255,anchor='ls'); x+=d.textlength(c,font=f)+track*s
    m=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)[...,None]/255*al; return a*(1-m)+np.array(col,np.float32)*m
INK=(.075,.16,.29)
def cloudmark(a,cx,cy,s,al,turn):
    """the maker's sign: a dial with a little cloud cut across it"""
    k=4; R=int(s*k); im=Image.new('L',(2*R+8*k,2*R+8*k)); d=ImageDraw.Draw(im); o=R+4*k; d.ellipse((o-R,o-R,o+R,o+R),fill=255); d.ellipse((o-R*.80,o-R*.80,o+R*.80,o+R*.80),fill=0)
    for x,y,r in((-.34,.20,.24),(-.02,.04,.34),(.34,.18,.26)): d.ellipse((o+(x-r)*R,o+(y-r)*R,o+(x+r)*R,o+(y+r)*R),fill=255)
    d.rounded_rectangle((o-.58*R,o+.14*R,o+.60*R,o+.44*R),.15*R,fill=255); q=math.radians(-90+turn); d.line((o+math.cos(q)*R*.72,o+math.sin(q)*R*.72,o+math.cos(q)*R*1.0,o+math.sin(q)*R*1.0),fill=0,width=int(R*.12))
    im=im.resize((im.width//k,im.height//k),Image.LANCZOS); m=np.zeros((H,W),np.float32); x,y=int(cx-im.width/2),int(cy-im.height/2); m[y:y+im.height,x:x+im.width]=np.asarray(im,np.float32)/255; m=m[...,None]*al; return a*(1-m)+np.array((.13,.42,.86),np.float32)*m
def frame(i):
    t=i/FPS
    if t<C[1]:
        s=T0-.27
        fog=lambda r:r+(np.array([.93,.955,.985],np.float32)-r)*smooth((t-s+.5)/.5)*.94     # the cloud closes in until nothing else shows
        if t<s: r=fog(flight(t))
        else:
            u=smooth((t-s)/.42); r=comp('land',max(0,t-s))
            if u<1: r=fog(flight(t))*(1-u)+r*u
    elif t<C[2]: r=comp('turn',t-C[1])
    elif t<C[3]: r=comp('edge',t-C[2])
    elif t<C[4]:
        q=t-C[3]; k=(q-.12)/.42
        if k>=1: r=comp('cells',q)
        else:
            r=comp('shut',q)
            if k>0:
                b=comp('cells',q); y=(1.12-1.24*smooth(k)); m=np.clip((V-y)/.10+.5,0,1)[...,None]; r=r*(1-m)+b*m; _,a=load('shut',int(round(q*FPS))); g=np.exp(-((V-y)/.022)**2)[...,None]*a; r=1-(1-r)*(1-g*np.array([.45,.75,1],np.float32))
        gl=blur(np.clip((r-r[...,:1])*1.5-.42,0,1)*r,18); r=1-(1-r)*(1-gl*.5)
        e=.8*math.exp(-q*14); r=r*(1-e)+e*np.array([.95,.97,.99],np.float32)
    elif t<C[5]: r=comp('dial',t-C[4])
    elif t<C[6]:
        q=t-C[5]; r=rain(comp('splash',q),q); fl=.95*math.exp(-q*13); r=r*(1-fl)+fl; e=smooth((q-2.0)/.18)*.9; r=r*(1-e)+e*np.array([.95,.97,.99],np.float32)
    elif t<C[7]+.35:
        q=t-C[6]; p=f'{ROOT}/bed/{min(int(round(q*FPS)),len(glob.glob(ROOT+"/bed/*.png"))-1):04d}.png'; bg=np.asarray(Image.open(p).convert('RGB'),np.float32)/255; r=comp('close',q,bg)
        al=smooth((q-.95)/.5); r=word(r,'Cirravel',74,640,600+10*(1-out((q-.95)/.7)),INK,al,.5); al=smooth((q-1.35)/.5); r=word(r,'The sky, turned up.',25,640,646,(.17,.30,.48),al,.3)
        e=.8*math.exp(-q*12); r=r*(1-e)+e*np.array([.95,.97,.99],np.float32)
        e=smooth((t-C[7]+.35)/.55); r=r*(1-e)+e*np.array([.985,.99,1],np.float32)
    else: r=np.full((H,W,3),(.985,.99,1),np.float32)
    if t>C[7]: q=t-C[7]; r=cloudmark(r,640,352+8*(1-out(q/.6)),44,smooth((q-.12)/.35),-120+170*out((q-.15)/.9,3))
    n=np.random.default_rng(i).normal(0,.0022,(H,W,1)).astype(np.float32); return Image.fromarray((np.clip(r+n,0,1)*255+.5).astype('uint8'))
ROOT=OUT=None
def init(a,b): global ROOT,OUT; ROOT,OUT=a,b
def job(i): frame(i).save(f'{OUT}/{i:04d}.png',compress_level=1)
if __name__=='__main__':
    init(*sys.argv[1:3]); os.makedirs(OUT,exist_ok=True); fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(N)
    with ProcessPoolExecutor(int(os.environ.get('JOBS',4)),initializer=init,initargs=(ROOT,OUT)) as ex: list(ex.map(job,fs,chunksize=4))
    print('film',N,'frames',round(END,2),'s; cuts at',[round(c,2) for c in C])
