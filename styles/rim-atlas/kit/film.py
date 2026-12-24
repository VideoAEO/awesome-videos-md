# Cuts the plates into the film. The rim never moves; only the world under it does.
import sys,numpy as np,cv2,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from noise import *; import flat
W,H,FPS=1280,720,30; PX=W/12.8; AP,RC=flat.AP,flat.RC; PL='../pl/'; FONT=os.path.expanduser('~/.fonts/SourceSerif4.ttf')
rg=np.random.default_rng(5); K=1.1; pw,ph=1408,792
X,Y,D_,U_=flat.stage(pw)
def bg(kind):
    z=np.maximum(-D_,0)
    if kind=='dune': return ramp(z/3.6,[(0,'e8a07a'),(.10,'b0708a'),(.35,'3f4f86'),(1,'101c40')])
    if kind=='moss': return ramp(z/3.6+fbm(X*.25,Y*.25,3,4)*.25,[(0,'e9edd6'),(.5,'cfdcc6'),(1,'a9c0b2')])
    if kind=='honey':
        b=ramp(z/3.6,[(0,'3a1c06'),(1,'120803')])
        for i in range(26): x,y,r,a=rg.uniform(-7,7),rg.uniform(.2,3.8),rg.uniform(.12,.42),rg.uniform(.05,.20); b=b+(cv2.GaussianBlur(np.clip((r-np.hypot(X-x,Y-y))/.05,0,1),(0,0),2)*a)[...,None]*hexc('ffa63a')
        return b
    if kind=='yarn': return flat.paper(X,Y,'f2c6bd',.02)
    if kind=='coral': return ramp(z/3.6,[(0,'1b6f93'),(.4,'0b3f66'),(1,'04182e')])*(1+.35*np.clip(fbm(X*.9-Y*.35,Y*.05,3,3),0,1))[...,None]
    if kind=='kintsugi': return ramp(z/3.6,[(0,'1a1b1f'),(1,'0b0b0d')])
    if kind=='lava':
        b=ramp(z/3.0,[(0,'3a0d04'),(.25,'1a0604'),(1,'060304')])
        for i in range(90): x=rg.uniform(-7,7); y=rg.uniform(-.5,3.9); r=rg.uniform(.006,.022); b=b+(cv2.GaussianBlur(np.clip((r-np.hypot(X-x,Y-y))/.01+.5,0,1),(0,0),.8)*rg.uniform(.3,1.6))[...,None]*hexc('ff8a2a')
        return b
    if kind=='scales': return flat.paper(X,Y,'f0c22e',.02)
    if kind=='mosaic': return flat.paper(X,Y,'c8795a',.05,3)
    if kind=='crystal': return ramp(z/3.6+fbm(X*.4,Y*.4,3,2)*.2,[(0,'4a2a78'),(.4,'1e1140'),(1,'0a0618')])
    if kind=='marble': return flat.paper(X,Y,'ece7f0',.012)
    if kind=='knit': return flat.paper(X,Y,'dd9b34',.03)
    if kind=='pappus': return ramp(z/3.6,[(0,'e6b98a'),(.18,'9c9a93'),(.5,'3f6d7c'),(1,'14313f')])
SOLID={'dune','moss','honey','yarn','coral','kintsugi','lava','scales','mosaic','crystal','marble','knit','pappus'}
_c={}; BUMP={}; SPIKY={'moss','pappus','crystal'}
def settle(n,a):
    # nudge a rendered world so its average outline lies exactly on the arc, and note how far bumps rise under the word
    top=np.argmax(a[...,3]>.5,0); col=np.arange(pw); x=(col+.5-pw/2)/PX; arc=ph/2-(AP-RC+np.sqrt(RC*RC-x*x))*PX; off=arc-top; dy=float(np.median(off[80:-80]))-(10 if n in SPIKY else 0)
    a=cv2.warpAffine(a,np.float32([[1,0,0],[0,1,dy]]),(pw,ph),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); BUMP[n]=(-8 if n in SPIKY else 0)+float(np.percentile(off[abs(x)<.9]-dy,85)); print(n,'shift',round(dy,1),'bump',round(BUMP[n],1)); return a
def plate(n):
    if n not in _c:
        if n in SOLID:
            a=cv2.imread(PL+n+'.png',-1).astype(np.float32)/65535; a=settle(n,cv2.resize(a,(pw,ph),interpolation=cv2.INTER_AREA)); c=a[...,2::-1]; al=a[...,3:]; pm=c*al
            if n in('lava','honey','crystal'): lum=np.clip(pm-.55,0,None); pm=pm+0; _c[n]=(bg(n)+cv2.GaussianBlur(lum,(0,0),26)*2.0*(1-al),np.concatenate([pm+cv2.GaussianBlur(lum,(0,0),12)*.5*al,al],2))
            else: _c[n]=(bg(n),np.concatenate([pm,al],2))
        else: a=cv2.imread(PL+n+'.png')[...,::-1].astype(np.float32)/255; _c[n]=(cv2.resize(a,(pw,ph),interpolation=cv2.INTER_AREA),None)
    return _c[n]
def warp(img,roll=0.,zoom=1.,flip=False):
    # roll: degrees about the ball's centre; zoom about the top of the rim
    cx,cy=W/2,H/2-(AP-RC)*PX; ax,ay=W/2,H/2-AP*PX; a=np.radians(roll); c,s=np.cos(a),np.sin(a); R=np.array([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy],[0,0,1]]); Z=np.array([[zoom,0,ax-zoom*ax],[0,zoom,ay-zoom*ay],[0,0,1]]); T=np.array([[1,0,-(pw-W)/2],[0,1,-(ph-H)/2],[0,0,1.]])
    F=np.array([[-1,0,W],[0,1,0],[0,0,1.]]) if flip else np.eye(3)
    return cv2.warpAffine(img.astype(np.float32),(Z@R@F@T)[:2],(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
_t={}
def word(txt,size,gap,wt=400):
    # the word bent along the rim, one glyph at a time; returns an alpha layer
    k=(txt,size,gap,wt)
    if k in _t: return _t[k]
    S=3; f=ImageFont.truetype(FONT,int(size*S)); L=np.zeros((H*S,W*S),np.float32); adv=f.getlength(txt); r=(RC*PX+gap)*S; cx,cy=W*S/2,(H/2-(AP-RC)*PX)*S; asc=int(size*S*1.5); im=Image.new('L',(W*S,H*S))
    for i,ch in enumerate(txt):
        x0=f.getlength(txt[:i]); wd=f.getlength(txt[:i+1])-x0; th=(x0+wd/2-adv/2)/r; b=int(size*S*2.4)//2*2; g=Image.new('L',(b,b)); ImageDraw.Draw(g).text((b/2-wd/2,b/2),ch,font=f,fill=255,anchor='ls'); g=g.rotate(-np.degrees(th),resample=Image.BICUBIC); px,py=cx+r*np.sin(th),cy-r*np.cos(th); im.paste(255,(int(round(px-b/2)),int(round(py-b/2))),g)
    _t[k]=np.asarray(im.resize((W,H),Image.BOX),np.float32)/255; return _t[k]
# how the word is printed on each world: colour, strength, gap above the rim, treatment
INK={'citrus':('fff3e6',.96,16,''),'contour':('f4e3b6',.95,17,''),'pappus':('fffaf0',.95,20,'soft'),'crystal':('f4e9ff',.95,20,'glow'),'rings':('17324d',.95,17,'worn'),'honey':('ffd58a',.95,17,'glow'),'lava':('ffcf9a',.95,20,'glow'),'vinyl':('1a1208',.93,16,''),'wash':('173560',.98,18,'wet'),'scales':('17103a',.95,20,''),'knit':('fdf3df',.95,18,''),'glass':('fff1cf',.95,18,'glow'),'marble':('2a1660',.92,17,''),'halftone':('1c1a22',.92,17,'worn'),'coral':('e9fbff',.95,24,'soft'),'yarn':('6e1230',.93,18,''),'chalk':('f7f4ea',.95,18,'chalk'),'mosaic':('fff2dc',.95,18,''),'dune':('fff0de',.95,17,''),'kintsugi':('f1d9a0',.95,17,'glow'),'moss':('2c3d16',.92,20,''),'planet':('ffffff',.95,17,'')}
xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); GR=fbm(xx/2.1,yy/2.1,2,3); WET=fbm(xx/26,yy/26,3,4)
def put(img,n,txt,size):
    c,a,gap,tr=INK[n]; gap=max(gap,.30*size)+max(0,BUMP.get(n,0)); m=word(txt,size,gap)
    if tr=='worn': m=m*ss(-.62,-.25,GR)
    if tr=='chalk': m=m*ss(-.42,.10,GR)*1.05
    if tr=='soft': m=cv2.GaussianBlur(m,(0,0),1.1)
    if tr=='wet': m=np.clip(cv2.GaussianBlur(m,(0,0),1.0)*(.88+.35*WET),0,1)
    if tr=='glow': img=img+(cv2.GaussianBlur(m,(0,0),11)*.45)[...,None]*hexc(c)
    m=np.clip(m*a,0,1)[...,None]; return img*(1-m)+hexc(c)*m
def shot(n,t,dur,txt=None,size=74,roll=(-.35,.35),flip=False):
    b,f=plate(n); k=t/max(dur,1e-3); r=roll[0]+(roll[1]-roll[0])*k; z=1.0+.012*t
    if f is None:
        o=warp(b,r*.0,z,flip)
        return put(o,n,txt,size) if txt else o
    o=warp(b,0,1,flip)
    if txt: o=put(o,n,txt,size)      # the word stands behind the world, so tufts and points overlap it
    F=warp(f,r,z,flip); return o*(1-np.clip(F[...,3:],0,1))+F[...,:3]
SX=(xx+.5-W/2)/PX; SY=-(yy+.5-H/2)/PX; ST=np.zeros((H,W),np.float32); q=rg.random((260,3))
for a,b,c in q: ST[int(b*H*.98),int(a*W)]=.25+c**3
ST=cv2.GaussianBlur(ST,(0,0),.75)*2.6
AIR=[(0,'fff0d0'),(.022,'ffc58a'),(.06,'ff7a5c'),(.13,'cf4a72'),(.25,'74508f'),(.40,'3f739c'),(.60,'1a4a66'),(.82,'0a1c30'),(1,'05070c')]
def planet(cx,cy,R,sun,thick,core=1.):
    r=np.hypot(SX-cx,SY-cy); z=r-R; px=1/PX; a=np.arctan2(SX-cx,SY-cy); s=.5+.5*np.cos(a-sun); s=s**(75*min(1,R/15)+.6); lane=(np.sin(z/thick*34+np.sin(a*9)*1.3)*.012+np.sin(z/thick*19+1.7)*.012)*np.exp(-z.clip(0)/thick*2); c=ramp(np.clip(z,0,None)/thick+lane,AIR)*(.52+.62*s)[...,None]; dk=np.exp(-np.clip(-z,0,None)*9/max(thick/2.9,.05)); g=hexc('07060a')*core+(dk*(.10+.55*s)*.55)[...,None]*hexc('b8303a'); m=np.clip(z/max(.05*thick/2.9,px*1.2)+.5,0,1)[...,None]; o=g*(1-m)+c*m; return o+(ST*ss(.75,1.15,z/thick))[...,None]
def finish(o,i):
    v=1-.16*((SX/6.4)**2*.6+(SY/3.6)**2*.4); o=np.clip(o*v[...,None],0,1); g=np.random.default_rng(1000+i).normal(0,.013,(H//1,W//1)).astype(np.float32); return (np.clip(o+g[...,None],0,1)*255+.5).astype(np.uint8)
# ---- the cut list: start (s), world, word, size, start roll, mirrored
M=.3193; T0=8.92
CUTS=[(0,'planet',None,0,0,0),(2.555,'kintsugi',None,0,0,0),(3.83,'moss',None,0,0,0)]
for i,n in enumerate(['citrus','contour','pappus','crystal','rings','honey']): CUTS.append((5.11+i*.6367,n,'Every',70,0,0))
for i,n in enumerate(['lava','vinyl','wash','scales','glass','knit','coral']): CUTS.append((T0+i*M,n,'edge',74,0,0))
for i,n in enumerate(['halftone','yarn','dune','marble','mosaic','chalk','kintsugi','citrus','pappus']): CUTS.append((T0+(7+i)*M,n,'opens',78+i*3.2,.5 if i>5 else 0,i>5))
for i,n in enumerate(['crystal','lava','glass','honey','coral','dune']): CUTS.append((T0+16*M+i*M/2,n,'opens',108+i*3.2,-.5,1))
END=T0+19*M; BACK=END+4.75; DUR=BACK+1.65
def ease(k): return k*k*k*(k*(6*k-15)+10)
MR=.30; MX=-1.82; MY=.0
def close(t):
    # the rim closes into a ring, the ring becomes the mark, then opens back onto the first shot
    d=1.95; k=ease(min(1,max(0,t/d))) if t<BACK-END else 1-ease(min(1,(t-(BACK-END))/1.62)); lr=np.log(RC)+(np.log(MR)-np.log(RC))*k; R=np.exp(lr); apx=AP+(MY+MR-AP)*k; cx=MX*ss(.62,1.,k); cy=apx-R; th=2.9*(R/RC)**.62; o=planet(cx,cy,R,(-.30-.45*k if t<BACK-END else -.36-.39*k),th); w=ss(d-.35,d+.45,t)*(1-ss(BACK-END-.12,BACK-END+.30,t))
    if w>0:
        f=ImageFont.truetype(FONT,84*3); im=Image.new('L',(W*3,H*3)); ImageDraw.Draw(im).text(((W/2+(MX+.62)*PX)*3,(H/2+28)*3),'Tarnfield',font=f,fill=255,anchor='ls'); m=np.asarray(im.resize((W,H),Image.BOX),np.float32)/255; m=cv2.GaussianBlur(m,(0,0),max(.01,(1-w)*7)) if w<.99 else m; o=o*(1-(m*w)[...,None])+hexc('fbf4ea')*(m*w)[...,None]
    return o
def frame(t):
    if t>=END-1e-6: return close(t-END)
    j=max(i for i,c in enumerate(CUTS) if t>=c[0]-1e-6); s,n,tx,sz,r0,fl=CUTS[j]; e=CUTS[j+1][0] if j+1<len(CUTS) else END
    if n=='planet': return planet(0,AP-RC,RC,-.36+.06*ease(min(1,t/2.555)),2.9)
    return shot(n,t-s,e-s,tx,sz,(r0-.30*(e-s),r0+.30*(e-s)),bool(fl))
def write(path,ts,crf=17):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf',str(crf),'-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE)
    for i,t in enumerate(ts): p.stdin.write(finish(frame(t),i).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    if sys.argv[1]=='stills': 
        for t in map(float,sys.argv[2:]): Image.fromarray(finish(frame(t),0)).save(f'../t/f{t:05.2f}.png')
    else:
        # python film.py part <k> <n> : render one slice so slices can run side by side
        k,n=int(sys.argv[2]),int(sys.argv[3]); N=round(DUR*FPS); r=range(N*k//n,N*(k+1)//n); write(f'../out/part{k}.mp4',[i/FPS for i in r],12)
