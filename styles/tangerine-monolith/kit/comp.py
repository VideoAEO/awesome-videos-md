"""Finish the rendered frames: grade, dust, titles.  python comp.py <render dir> <out dir>"""
import sys,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor
from config import *
HERE=os.path.dirname(os.path.abspath(__file__)); U=W/1280      # every size below is for a 1280 wide frame, times U
ORANGE=(255,126,34); WHITE=(255,255,255)
# title clock, seconds into 'topple'
LINE=(2.60,4.40); WORDS=[(NAME[0],4.40),(NAME[1],4.60)]; TO_WHITE=(4.92,5.00); WALK=6.20; HOP=.17
CX,CY=590,268; LINE_PX,NAME_PX=47,58
cl=lambda x:max(0.,min(1.,x)); io=lambda x:cl(x)**2*(3-2*cl(x))
def font(s,w=600): f=ImageFont.truetype(HERE+'/fonts/HankenGrotesk.ttf',int(s)); f.set_variation_by_axes([w]); return f
PENG=["...OOO...","..OOOOO..","..OWOWO..","..OOYOO..",".OOWWWOO.","OOWWWWWOO","O.WWWWW.O","..WWWWW..","..OWWWO..","..YY.YY.."]
def icon(px):
    im=Image.new('RGBA',(9*px,10*px)); d=ImageDraw.Draw(im); C=dict(O=ORANGE,W=(255,247,236),Y=(255,190,60))
    for j,r in enumerate(PENG):
        for i,c in enumerate(r):
            if c in C: d.rectangle((i*px,j*px,i*px+px-1,j*px+px-1),fill=C[c]+(255,))
    return im
def titles(t):
    """RGBA title layer at time t, drawn at 3x for clean edges."""
    if t<LINE[0]: return None
    S=3*U; im=Image.new('RGBA',(W*3,H*3)); d=ImageDraw.Draw(im)
    if t<LINE[1]: d.text((CX*S,CY*S),LINE_TEXT,font=font(LINE_PX*S),fill=WHITE+(255,),anchor='mm'); return im.resize((W,H),Image.LANCZOS)
    f=font(NAME_PX*S); (w0,t0),(w1,t1)=WORDS; sp=d.textlength(' ',font=f)*1.25; l0=d.textlength(w0,font=f); x=CX*S-(l0+sp+d.textlength(w1,font=f))/2; base=CY*S+20*S
    col=lambda k:(WHITE if t>=TO_WHITE[k] else ORANGE)+(255,)
    d.text((x,base),w0,font=f,fill=col(0),anchor='ls')
    # the pixel animal drops onto the first letter, hops from letter to letter and pokes the number
    tops=[(x+d.textlength(w0[:i],font=f)+d.textlength(w0[i],font=f)/2, d.textbbox((0,base),w0[i],font=f,anchor='ls')[1]) for i in range(len(w0))]; g=t-WALK; poke=WALK+.22+HOP*(len(w0)-1)+.30
    if t>=t1:       # the number keels over like the big one, pivoting on its foot
        b=t-poke-.06; a=0 if b<=0 else 64*(cl(b/.26)**2.4) if b<.26 else 64-10*4*((b-.26)/.17)*(1-(b-.26)/.17) if b<.43 else 64
        q=int(150*S); L=Image.new('RGBA',(2*q,2*q)); ImageDraw.Draw(L).text((q,q),w1,font=f,fill=col(1),anchor='ls'); L=L.rotate(-a,Image.BICUBIC,center=(q+13*S,q)); im.alpha_composite(L,(int(x+l0+sp-q),int(base-q)))
    if g>=0:
        k=(g-.22)/HOP; i=int(max(0,min(len(tops)-1,math.floor(k)))); e=cl(k-i) if i<len(tops)-1 else 0; A=tops[i]; B=tops[min(i+1,len(tops)-1)]
        px=A[0]+(B[0]-A[0])*io(e); py=A[1]+(B[1]-A[1])*e-22*S*4*e*(1-e)
        if g<.22: py=A[1]-150*S*(1-(g/.22)**2)
        lean=26*math.exp(-((t-poke-.03)/.07)**2)-6*math.exp(-((t-poke+.12)/.06)**2); I=icon(max(1,round(3.6*S))); q=I.height*2; L=Image.new('RGBA',(q*2,q*2)); L.alpha_composite(I,(q-I.width//2,q-I.height)); L=L.rotate(-lean,Image.BICUBIC,center=(q,q)); im.alpha_composite(L,(int(px-q),max(0,int(py-q))))
    return im.resize((W,H),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=1-.13*np.clip(((xx/W-.5)**2/.30+(yy/H-.5)**2/.32),0,1)[...,None]
_r=np.random.default_rng(8); GR=[_r.normal(0,1,(H,W,1)).astype(np.float32) for _ in range(6)]
PUFF=[(_r.uniform(560,1130),_r.uniform(545,578),_r.uniform(26,58),_r.uniform(-1,1)) for _ in range(46)]      # where the dust starts: along the foot of the fallen number
def dust(t):
    b=t-HIT
    if not 0<b<1.7: return None
    a=np.zeros((H//4,W//4),np.float32); Y,X=np.mgrid[0:H//4,0:W//4]*4./U
    for x,y,r,v in PUFF:
        k=1-math.exp(-b*4.5); cx=x+(x-845)*.16*k+v*26*k; cy=y-16*k*(1+.4*v)+6; rr=r*(.5+1.0*k); a+=np.exp(-(((X-cx)/rr)**2+((Y-cy)/(rr*.42))**2))
    a=np.clip(a*.13,0,.42)*(1-io(b/1.7)); return np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC))[...,None]
def finish(a,n,title=None,d=None):
    x=a.astype(np.float32)/255
    # strong light turns the orange paint pink: pull its blue back down
    r,g,b=x[...,0],x[...,1],x[...,2]; k=np.clip((r-b-.25)*5,0,1)*np.clip((r-.6)*5,0,1)*np.clip((b/(r+1e-3)-.10)*5,0,1); x=np.stack([r,g*(1-.08*k),b*(1-.62*k)],-1)
    o=np.clip((r-b-.22)*5,0,1)*np.clip((r/(g+.02)-1.38)*4,0,1)*np.clip((r-.35)*5,0,1); x=x*np.stack([1+.13*o,1-.13*o,np.ones_like(o)],-1)*np.array([1,.995,1.03],np.float32)      # keep the paint a clean, bright orange
    if d is not None: x=x*(1-d)+np.array([.66,.62,.56],np.float32)*d
    x=np.clip(x,0,1)**.74; g=Image.fromarray((np.clip((x-.62)*2.2,0,1)*255).astype(np.uint8)).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(9*U)).resize((W,H),Image.BICUBIC)
    x=1-(1-x)*(1-.12*np.asarray(g,np.float32)/255); x=x*VIG+GR[n%6]*.0075
    o=Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8))
    if title is not None:
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); al=title.split()[3].filter(ImageFilter.GaussianBlur(8*U)).point(lambda v:int(v*.62)); sh.putalpha(al); o=Image.alpha_composite(o.convert('RGBA'),sh); o=Image.alpha_composite(o,title).convert('RGB')
    return o
fit=lambda m:m if m.size==(W,H) else m.resize((W,H),Image.LANCZOS)
def frame(shot,n,src):
    op=lambda i:np.asarray(fit(Image.open(f'{src}/{shot}/{i:04d}.png').convert('RGB'))); a=op(n)
    if shot!='topple': return finish(a,n)
    if n>STILL and os.path.exists(f'{src}/{shot}/{STILL:04d}.png'):
        b=op(STILL).astype(np.float32); x0,x1,y0,y1=int(BOX[0]*W)+4,int(BOX[1]*W)-4,int((1-BOX[3])*H)+4,int((1-BOX[2])*H)-4
        m=np.zeros((H,W),np.float32); m[y0+8:y1-8,x0+8:x1-8]=1; m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.BoxBlur(7)),np.float32)[...,None]/255; a=b*(1-m)+a*m
    return finish(a,n,titles(n/FPS),dust(n/FPS))
def job(a):
    s,n,src,out=a; os.makedirs(f'{out}/{s}',exist_ok=True); frame(s,n,src).save(f'{out}/{s}/{n:04d}.jpg',quality=96,subsampling=0)
if __name__=='__main__':
    src,out=sys.argv[1:3]; J=[(s,n,src,out) for s in ORDER for n in range(LEN[s]) if os.path.exists(f'{src}/{s}/{n:04d}.png') and not os.path.exists(f'{out}/{s}/{n:04d}.jpg')]
    with ProcessPoolExecutor(4) as e: list(e.map(job,J,chunksize=8))
    print(len(J))
