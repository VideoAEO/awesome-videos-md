"""Puts each rendered shot on the lavender stage with its words.  python3 comp.py <shot|all> <3D frames dir> <outdir> [frames]"""
import sys,os,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); W,H=1920,1080; FPS=30; F={}
cl=lambda x:min(max(x,0.),1.)
def out(x,p=3): return 1-(1-cl(x))**p
def io(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def font(s,w):
    k=(int(s),int(w))
    if k not in F: F[k]=ImageFont.truetype(HERE+'/../fonts/Outfit.ttf',k[0]); F[k].set_variation_by_axes([k[1]])
    return F[k]
# ---- the stage: soft lavender, a pool of light, darker towards the edges
STAGE=dict(dusk=((205,190,228),(139,124,164)),day=((216,204,238),(166,150,196)),bright=((242,229,255),(196,180,220)))
_c={}
def stage(a,b=None,m=0,px=.62,py=.36):
    k=(a,b,round(m,2),px,py)
    if k in _c: return _c[k]
    y,x=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((x/W-px)*1.15,(y/H-py)*.95); d=np.clip(d/.80,0,1); d=d*d*(3-2*d)
    c=[np.array(v,np.float32) for v in STAGE[a]]
    if b: c=[p*(1-m)+np.array(q,np.float32)*m for p,q in zip(c,STAGE[b])]
    im=c[0]*(1-d[...,None])+c[1]*d[...,None]; im+=np.random.default_rng(3).uniform(-.9,.9,(H,W,1)).astype(np.float32); _c.clear(); _c[k]=Image.fromarray(np.clip(im,0,255).astype('uint8')); return _c[k]
def put(bg,col,mask,a=1.0):
    if a<=0: return
    if a<1: mask=mask.point(lambda v:int(v*a))
    bg.paste(col,(0,0),mask)
def words(items):
    """items: (text,x,y,size,weight,alpha). y is the baseline"""
    m=Image.new('L',(W,H),0)
    for t,x,y,s,w,a in items:
        if a<=0: continue
        l=Image.new('L',(W,H),0) if a<1 else m; ImageDraw.Draw(l).text((x,y),t,font=font(s,w),fill=255,anchor='ls')
        if a<1: m=ImageChops.lighter(m,l.point(lambda v:int(v*a)))
    return m
def wid(t,s,w): return font(s,w).getlength(t)
def center(t,x,y,s,w,a=1): return(t,x-wid(t,s,w)/2,y,s,w,a)
def glowtext(bg,m,a,col=(255,255,255),r=9):
    if a>0: put(bg,col,m.resize((W//2,H//2)).filter(ImageFilter.GaussianBlur(r)).resize((W,H)).point(lambda v:min(255,int(v*1.6))),a)
GW={}
def giant(t):
    if t not in GW:
        s=600; f=font(s,650); w=f.getlength(t); s=int(s*W*.985/w); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).text((W/2,H/2+s*.35),t,font=font(s,650),fill=255,anchor='ms'); GW[t]=m
    return GW[t]
def bigword(bg,t,a,blur):
    if a<=0: return
    m=giant(t); 
    if blur>.4: m=m.resize((W//4,H//4),4).filter(ImageFilter.GaussianBlur(blur/4)).resize((W,H),3)
    shade=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(235-v*.45)); put(bg,(247,241,255),ImageChops.multiply(m,shade),a)
def dev3(d,f):
    im=Image.open(f'{d}/{f:04d}.png').convert('RGBA'); return im if im.size==(W,H) else im.resize((W,H),Image.LANCZOS)
INK=(28,14,40)
def word(d,f,t):
    bg=stage('dusk',px=.60,py=.30).copy(); bigword(bg,'ROAM',.86*io((t-1.12)/.75),26*(1-out((t-1.12)/1.0))+8)
    im=dev3(d,f); bg.paste(im,(0,0),im); a=cl((t-.05)/.25)*(1-io((t-1.42)/.42)); x=640; put(bg,(255,255,255),words([center('Say hello to',x,528,62,520),center('Tarnly Atlas',x,606,62,520)]),a); return bg
def thin(d,f,t):
    bg=stage('day',px=.5,py=.32).copy(); im=dev3(d,f); bg.paste(im,(0,0),im); s=128; parts=[]; a0=io((t-.80)/.34); fin=io((t-2.45)/.3)*0
    txt='Thinner'; rest=' than a postcard'; W0=wid(txt,s,560); x=W/2-(W0+wid(rest,s,560))/2; y=560
    L=0; ws=[]                                                    # letters go from bold to hairline one after another and lift
    for i,c in enumerate(txt): e=io((t-1.05-i*.075)/.38); ws.append((c,560-430*e,e))
    tot=sum(wid(c,s,w) for c,w,_ in ws); xx=x+(W0-tot)
    m1=[]
    for c,w,e in ws: m1.append((c,xx,y-30*e,s,round(w),1)); xx+=wid(c,s,w)
    m=words(m1); m2=words([(rest,x+W0,y,s,560,1)]); glowtext(bg,m,a0*.75*io((t-1.2)/.6)*(1-.45*io((t-1.95)/.5)),r=8); put(bg,(255,255,255),m,a0); put(bg,(255,255,255),m2,a0); return bg
def unfold(d,f,t):
    b=stage('dusk','day',io((t-1.5)/1),.56,.34).copy(); bigword(b,'ROAM',.86*(1-io((t-1.75)/.5)),9); s=74; e=out((t-2.12)/.62,4)
    if e>0: put(b,(255,255,255),words([('Folds',385-wid('Folds',s,540)+260*(1-e),H/2+26,s,540,1),('open',1538-260*(1-e),H/2+26,s,540,1)]),cl((t-2.1)/.12))
    im=dev3(d,f); b.paste(im,(0,0),im)
    k=json.load(open(d+'/spark.json')).get(str(f))
    if k and k[4]>.02:                                            # the spark: a soft violet ball with a long thin streak down the edge
        q=4; w,h=W//q,H//q; y,x=np.mgrid[0:h,0:w].astype(np.float32); X,Y=k[0]*w,k[1]*h; ux,uy=(k[2]-k[0])*w,(k[3]-k[1])*h; n=math.hypot(ux,uy); ux/=n; uy/=n; u=(x-X)*ux+(y-Y)*uy; v=-(x-X)*uy+(y-Y)*ux
        g1=np.exp(-(u*u+v*v)/(2*9**2)); g2=np.exp(-(v/2.0)**2-np.abs(u)/np.where(u<0,75,14)); g3=np.exp(-(u*u+v*v)/(2*40**2)); g=(g1[...,None]*np.array((255,205,255))*1.0+g2[...,None]*np.array((205,140,255))*.95+g3[...,None]*np.array((150,70,255))*.38)*k[4]
        G=Image.fromarray(np.clip(g,0,255).astype('uint8')).resize((W,H),3); b=ImageChops.screen(b,G)
    return b
def lens(d,f,t):
    b=stage('day',px=.70,py=.30).copy(); im=dev3(d,f); b.paste(im,(0,0),im); s=74; e=out((t-.35)/.85,3); a=cl((t-.35)/.3)*(1-io((t-1.98)/.22)); gap=19+170*(1-e); x=1030; y=935; m=words([('Sees',x-gap/2-wid('Sees',s,540),y,s,540,1),('for miles',x+gap/2,y,s,540,1)]); glowtext(b,m,a*.8*math.sin(math.pi*cl((t-.9)/.9)),r=9); put(b,(255,255,255),m,a); return b
def dive(d,f,t): b=stage('day',px=.70,py=.4).copy(); im=dev3(d,f); b.paste(im,(0,0),im); return b
def valley(d,f,t):
    b=stage('day',px=.52,py=.34).copy(); im=dev3(d,f); b.paste(im,(0,0),im); a=io((t-.62)/1.25); k=(52/13.1)**a*41/(41+25*a); e=io((t-.92)/.28); s=min(230,round(112*3.0/k*.86,0))   # the line shrinks with the device
    if e>0:
        big=112*1.86/k; m=Image.new('L',(W,H),0); f0=font(200,560); tx='The whole valley, open'; w=f0.getlength(tx); l=Image.new('L',(int(w)+40,300),0); ImageDraw.Draw(l).text((20,210),tx,font=f0,fill=255,anchor='ls'); q=big/200; l=l.resize((int(l.width*q),int(l.height*q)),Image.LANCZOS); m.paste(l,(int(W/2-l.width/2),int(H/2+20+1.5*big-l.height*.55))); put(b,(255,255,255),m,e)
    return b
def pair(d,f,t):
    b=stage('bright',px=.36,py=.40).copy(); im=dev3(d,f); b.paste(im,(0,0),im); a=1-io((t-1.35)/.25); c=io((t-1.75)/.35); x=385; put(b,INK,words([center('Two of a kind',x,564,76,560,1)]),cl(t/.12)*a); 
    put(b,(104,62,190),words([center('Tarnly Atlas',x,480,50,560,1)]),c); put(b,INK,words([center('One map.',x,570,86,560,1),center('Two halves.',x,664,86,560,1)]),c)
    if c>0: put(b,(120,98,150),words([center('Out in spring',x,752,36,460,1)]),c)
    return b
def end(d,f,t):
    b=Image.new('RGB',(W,H),(27,13,36)); a=io((t-.08)/.45); s=132; tr=14*(1-.0*a); tx='TARNLY'; tot=sum(wid(c,s,640) for c in tx)+tr*5; x=W/2-tot/2; it=[]
    for c in tx: it.append((c,x,H/2+46,s,640,1)); x+=wid(c,s,640)+tr
    put(b,(255,255,255),words(it),a*(1-io((t-1.35)/.2)*0)); return b
SH=dict(word=78,thin=84,unfold=112,lens=80,dive=36,valley=82,pair=108,end=45)
# a slow push-in, so no shot ever freezes: name -> (starts at second, share a second)
DRIFT=dict(thin=(.6,.011),unfold=(1.3,.013),valley=(.9,.013),pair=(.3,.008))
def drift(im,n,t):
    if n not in DRIFT: return im
    u=max(t-DRIFT[n][0],0); z=1+DRIFT[n][1]*u*u/(u+.4) if u else 1
    return im.transform((W,H),Image.AFFINE,(1/z,0,W/2*(1-1/z),0,1/z,H/2*(1-1/z)),Image.BICUBIC) if z>1 else im
def one(a):
    n,d,o,f=a; drift(globals()[n](f'{d}/{n}',f,f/FPS),n,f/FPS).save(f'{o}/{n}/{f:04d}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    n,d,o=sys.argv[1:4]; ns=list(SH) if n=='all' else n.split(','); jobs=[]
    for n in ns: os.makedirs(f'{o}/{n}',exist_ok=True); jobs+=[(n,d,o,f) for f in ([int(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else range(SH[n]))]
    with Pool(int(os.environ.get('J',4))) as p: p.map(one,jobs,chunksize=6)
