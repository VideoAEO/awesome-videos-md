"""Puts the renders on the stage and adds the light bloom, the typed captions and the end card.
python comp.py <renders dir> <out dir> <shot> [frame]     (shot 'close' needs no renders)"""
import sys,os,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); FPS=25; W_,H_=1280,720; STAGE=(243,243,243); INK=(26,26,28)
F=lambda n,s:ImageFont.truetype(f'{H}/fonts/{n}.ttf',s)
cl=lambda x:max(0.,min(1.,x)); out3=lambda x:1-(1-cl(x))**3
def io(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
Q=4; CAP=F('CutiveMono',26*Q)
def typed(im,s,x,y,t,t0,col=INK,cps=20,align='l'):
    """Letters land one at a time; the line's final width sets its place, so nothing shifts while it types."""
    k=int((t-t0)*cps); 
    if k<=0: return
    w=CAP.getlength(s)/Q; x0=x-(w/2 if align=='c' else w if align=='r' else 0)
    X,Y=int(math.floor(x0)),int(math.floor(y)); m=Image.new('L',((int(w)+8)*Q,34*Q),0)
    ImageDraw.Draw(m).text(((x0-X+2)*Q,(y-Y+2)*Q),s[:k],font=CAP,fill=255); m=m.resize((int(w)+8,34),Image.BOX)
    im.paste(Image.new('RGB',m.size,col),(X-2,Y-2),m)

def clean_edge(a):
    """Blender cleans up the colour but not the cut-out, so its edge is grainy. Smooth only that edge, wider where it is motion blurred."""
    A=a.getchannel('A'); G=lambda im,r:np.asarray(im.filter(ImageFilter.GaussianBlur(r)),np.float32)/255
    w=G(A,3); band=(w>.004)&(w<.996)
    if not band.any(): return a
    P=[Image.composite(c,Image.new('L',a.size,0),A) for c in a.split()[:3]]     # colour times cut-out
    n,m=G(A,.9),G(A,4); k=np.clip((.30-abs(np.gradient(w,axis=0))*4-abs(np.gradient(w,axis=1))*4)/.12,0,1)*np.clip((G(A.point(lambda v:255 if 12<v<243 else 0),4)-.45)/.2,0,1)
    al=np.where(band,n*(1-k)+m*k,np.asarray(A,np.float32)/255); o=np.asarray(a).copy()
    for i in range(3):
        q=(G(P[i],.9)*(1-k)+G(P[i],4)*k)/np.maximum(n*(1-k)+m*k,1e-3); o[...,i]=np.where(band&(al<.996),np.clip(q*255,0,255),o[...,i]).astype(np.uint8)
    o[...,3]=np.clip(al*255+.5,0,255).astype(np.uint8); return Image.fromarray(o,'RGBA')

def glow(rgb,meta):
    """Bloom only from the pixel window and the lamp, at quarter size."""
    a=np.asarray(rgb,np.uint8)
    m=Image.new('L',(W_,H_),0); d=ImageDraw.Draw(m); l=Image.new('L',(W_,H_),0); e=ImageDraw.Draw(l)
    for u in meta:
        d.polygon([tuple(p) for p in u['win']],fill=255); e.polygon([tuple(p) for p in u['lamp']],fill=255)
    lit=np.where((a.min(2)>150)&(np.asarray(m)>0),a.min(2),0).astype(np.uint8)
    lam=np.asarray(l)>0; r=np.where(lam&(a[...,0]>190)&(a[...,2]<120),255,0).astype(np.uint8)
    sz=max(math.dist(u['win'][0],u['win'][24]) for u in meta)/W_
    s=Image.fromarray(lit).resize((320,180),Image.BOX); g=np.zeros((180,320),np.float32)
    for rad,k in ((1.2,.30),(4,.24),(12,.20)): g+=np.asarray(s.filter(ImageFilter.GaussianBlur(max(.4,rad*sz*4))),np.float32)*k
    o=np.asarray(Image.fromarray(r).resize((320,180),Image.BOX).filter(ImageFilter.GaussianBlur(max(.5,16*sz))),np.float32)*.42
    ga=np.asarray(Image.fromarray(np.clip(g,0,255).astype(np.uint8)).resize((W_,H_),Image.BICUBIC),np.uint16)
    oa=np.asarray(Image.fromarray(np.clip(o,0,255).astype(np.uint8)).resize((W_,H_),Image.BICUBIC),np.uint16)
    b=255-((255-a.astype(np.uint16))*(255-ga)[...,None]//255)
    for c,k in ((0,255),(1,105),(2,20)): b[...,c]=255-(255-b[...,c])*(255-oa*k//255)//255
    return Image.fromarray(b.astype(np.uint8))

def stage(shot,t):
    if shot=='capsule': return (0,0,0)
    if shot=='light': v=int(round(243*io((t-.35)/1.75)**1.1)); return (v,v,v)
    return STAGE
def words(im,shot,t):
    if shot=='window': typed(im,'It shows sound',1003,84-3*t,t,1.0)
    if shot=='key': typed(im,'Small on purpose',130,606,t,.12,cps=26)
    if shot=='capsule': typed(im,'A gold disc that catches whispers',640,652,t,.7,(236,236,236),align='c')
    if shot=='light':
        q=out3((t-2.0)/1.4); typed(im,'One turn.',400-14*q,348,t,2.05,align='r'); typed(im,"That's all.",880+14*q,348,t,2.35)
    if shot=='thin':
        k=1-(1-cl(t/1.35))**5; typed(im,'Thin enough',640,350-120-70*(1-k)+4*cl(t/3),t,.30,align='c'); typed(im,'to lose in a coat',640,350+92+70*(1-k)-4*cl(t/3),t,.95,align='c')
    if shot=='trio': typed(im,'Three finishes',640,92,t,1.25,align='c')

# ---- end card -----------------------------------------------------------------------------------
def disc_layer(pts,col,bg):
    m=Image.new('L',(W_*2,H_*2),0); d=ImageDraw.Draw(m)
    for x,y,r in pts:
        if r>.05: d.ellipse(((x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2),fill=255)
    m=m.resize((W_,H_),Image.BOX); im=Image.new('RGB',(W_,H_),bg); im.paste(Image.new('RGB',(W_,H_),col),(0,0),m); return im
# our own 5x7-ish dot letters for the wordmark (x-height 5, ascender 7)
L={'c':[".###.","#...#","#....","#...#",".###."],'h':["#....","#....","####.","#...#","#...#","#...#","#...#"],'i':["#","","#","#","#","#","#"],
   'r':["#.##","##..","#...","#...","#..."],'u':["#...#","#...#","#...#","#..##",".##.#"],'k':["#....","#....","#..#.","#.#..","##...","#.#..","#..#."]}
def word_cells(s):
    x=0; o=[]
    for ch in s:
        g=L[ch]; h=len(g)
        for j,row in enumerate(g):
            for i,c in enumerate(row):
                if c=='#': o.append((x+i,j-h))
        x+=max(map(len,g))+1
    return o,x-1
def close(t):
    """The closing line first, then the name in dots, then the address typed under it."""
    bg=(253,253,253)
    if t<1.28:
        im=Image.new('RGB',(W_,H_),bg); s='Small sounds, kept.'
        m=Image.new('L',(W_*2,90*2),0); g=F('Besley',46*2); g.set_variation_by_axes([400]); ImageDraw.Draw(m).text((W_,90),s,font=g,fill=255,anchor='mm'); m=m.resize((W_,90),Image.BOX)
        im.paste(Image.new('RGB',m.size,INK),(0,315),m); return im
    t-=1.28; P=11; cells,w=word_cells('chirruck'); on=set(cells)
    ox=640-(w-1)*P/2; oy=360+3*P; pale=[]; ink=[]
    for gx in range(-int(ox//P)-1,int((W_-ox)//P)+2):
        for gy in range(-int(oy//P)-1,int((H_-oy)//P)+2):
            x,y=ox+gx*P,oy+gy*P; d=math.hypot(x-640,(y-360)*1.25); k=cl((t*1500-d)/170); q=cl((t*1500-d-330)/260)
            if (gx,gy) in on:
                p=cl((t*1500-d)/170); r=1.3*p+3.15*(out3((t*1500-d-90)/260)); ink.append((x,y,min(4.45,r)))
            else: pale.append((x,y,1.5*k*(1-q)))
    im=disc_layer(pale,(196,197,200),bg); o=disc_layer(ink,INK,(255,255,255)); im=Image.composite(im,Image.new('RGB',(W_,H_),INK),o.convert('L').point(lambda v:0 if v<27 else int((v-26)*255/229)))
    typed(im,'chirruck.example',640,436,t,.85,align='c'); return im

LEN={'window':91,'dial':26,'grille':19,'key':45,'capsule':104,'light':91,'thin':78,'trio':77,'close':94}
def frame(src,shot,f):
    t=f/FPS
    if shot=='close': return close(t)
    a=clean_edge(Image.open(f'{src}/{shot}/{f:04d}.png')); im=Image.new('RGB',(W_,H_),stage(shot,t)); im.paste(a,(0,0),a)
    if shot!='capsule': im=glow(im,META[str(f)])
    words(im,shot,t); return im
if __name__=='__main__':
    src,out,shot=sys.argv[1:4]; os.makedirs(f'{out}/{shot}',exist_ok=True)
    mp=f'{src}/{shot}/meta.json'; META=json.load(open(mp)) if os.path.exists(mp) else {}
    for f in ([int(x) for x in sys.argv[4:]] or range(LEN[shot])): frame(src,shot,f).save(f'{out}/{shot}/{f:04d}.jpg',quality=96,subsampling=0)
