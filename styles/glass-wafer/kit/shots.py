"""Light, traces and words over the Blender frames: launch, inside, pose, dawn.   python shots.py <shot> [frames,comma]"""
import sys,os; from fx import *
from frost import frost
R=np.random.default_rng(21)
def fr(d,i,last=None):
    i=min(i,last) if last is not None else i; p=f'fr/{d}/{i:04d}.png'
    if os.path.exists(p): return rd(p)
    a,b=rd(f'fr/{d}/{i-1:04d}.png'),rd(f'fr/{d}/{i+1:04d}.png'); g=[(over(np.ones((H,W,3),np.float32)*.8,x).mean(2) if x.shape[2]==4 else x.mean(2)) for x in (a,b)]; g=[(x*255).clip(0,255).astype(np.uint8) for x in g]      # in-between frame from optical flow
    D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f,h=D.calc(g[0],g[1],None),D.calc(g[1],g[0],None)
    return (cv2.remap(a,X-f[...,0]*.5,Y-f[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)+cv2.remap(b,X-h[...,0]*.5,Y-h[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)).clip(0,2)/2
_C={}
def P(d,i):
    if d not in _C: _C[d]=cams(f'fr/{d}')
    J=_C[d]
    if i in J: return np.array(J[i])
    k=sorted(J); lo=max([x for x in k if x<=i],default=k[0]); hi=min([x for x in k if x>=i],default=k[-1]); f=0 if hi==lo else (i-lo)/(hi-lo); return np.array(J[lo])*(1-f)+np.array(J[hi])*f
# --- launch
def rays():
    o=[]
    for s in range(4):
        for i in range(15):
            a=-.93+i*.133+R.uniform(-.02,.02); L1,j,L2=R.uniform(.12,.7),R.uniform(.05,.35)*(1 if a>0 else -1)*(abs(a)>.25),R.uniform(.5,2.0); p=[(a,1.0),(a,1+L1),(a+j,1+L1+abs(j)),(a+j,1+L1+abs(j)+L2)]
            o.append(fine([((x,y),(y,x),(x,-y),(-y,x))[s]+(.03,) for x,y in p]))
    return o
RY=rays(); RS=R.random((len(RY),4)); PT=R.random((420,5))
def launch(t):
    i=int(round(t*30)); a=fr('launch',i,119); M=P('launch',i); img=sky(t+13.4)
    b=win(1.55,1.95,2.2,3.4,t); cy=proj(M,[(0,0,0)])[0,1]; img=screen(img,(np.exp(-((Y-cy)/(70+90*b))**2)*b*.9)[...,None]*np.array([1,.82,.62],np.float32)); img=screen(img,np.exp(-((Y-cy-20)/150)**2)[...,None]*ss(1.7,2.4,t)*.24*np.array([1,.84,.68],np.float32))
    if t>1.6:
        def br(k,s):
            g=1.15*out(1.68+.28*RS[k,0],2.5+.4*RS[k,1],t,2); on=(s<g); dash=.5+.5*np.sign(np.sin(s*(26+18*RS[k,2])-t*13+k*9)); q=ss(2.6,3.5,t); return on*((1-q)+q*dash*(1-.55*s))*(1-.35*s)
        m=trails(M,RY,br,3); img=light(img,m,WHITE,np.array([1,.66,.36],np.float32),1,4,20,.95,1.0)
    z=(t-1.66)/.75
    if 0<z<1:                             # dust kicked out at the burst
        an=PT[:,0]*2*np.pi; rad=1.05+2.6*PT[:,1]*(1-(1-z)**2.5); q=proj(M,np.c_[np.cos(an)*rad*1.2,np.sin(an)*rad,(PT[:,2]-.3)*.9*z]); s=np.zeros((H,W),np.float32); dots(s,q,1.3,(1-z)*(.4+.6*PT[:,3])); img=light(img,s,k=1,s1=2,s2=9,a1=.8,a2=.6)
    warm=win(1.5,1.95,2.2,3.6,t); a=a.copy(); a[...,:3]=screen(a[...,:3],(.30*warm)*np.array([1,.62,.34],np.float32)*np.ones((H,W,1),np.float32)); img=over(img,a)
    g=ss(.95,1.6,t)*(1-.45*ss(2.3,3.2,t)); m=np.zeros((H,W),np.uint8)       # hot underside edge
    c=proj(M,[(-1,-1,0),(1,-1,0),(1,1,0)]); cv2.line(m,tuple(int(v*16) for v in c[0]),tuple(int(v*16) for v in c[1]),255,3,cv2.LINE_AA,4); m=m.astype(np.float32)/255
    mid=(c[0]+c[1])/2; m*=np.exp(-((X-mid[0])/(120+330*ss(1.1,1.8,t)))**2); img=light(img,m*g,k=1,s1=7,s2=40,a1=1.4,a2=1.5)
    f=win(1.6,1.78,1.8,2.15,t); img=screen(img,ss(3.66,3.97,t)*np.ones((H,W,1),np.float32)*WHITE); return screen(img,(f*.95*np.exp(-((X-mid[0])/560)**2-((Y-mid[1])/170)**2))[...,None]*np.array([1,.93,.82],np.float32))
# --- inside: roots of light over the clear body, then the skin grows across
def roots(c,h,z,n,lim,seed,Ls=(.10,.42)):
    r=np.random.default_rng(seed); o=[]
    for k in range(n):
        s=k%4; a=r.uniform(-h,h)*.9; p=np.array([(a,h),(h,a),(a,-h),(-h,a)][s],float); an=[90,0,-90,180][s]; q=[p]
        for j in range(r.integers(4,8)): L=r.uniform(*Ls); p=p+L*np.array([np.cos(np.radians(an)),np.sin(np.radians(an))]); q.append(np.clip(p,(-lim[0],-lim[1]-c[1]),(lim[0],lim[1]-c[1]))); an+=r.choice([-45,45,-30,30,0])
        o.append(fine([(x+c[0],y+c[1],z) for x,y in q],80))
    return o
RT=roots((0,.18),.22,.10,52,(1.5,.95),3); RQ=R.random((len(RT),4)); IR=[np.array(c,np.float32) for c in ((1,.80,.62),(1,.72,.88),(.72,.95,.90),(.86,.80,1))]; IC=[np.array(c,np.float32) for c in ((1,.62,.40),(1,.48,.80),(.38,.92,.82),(.66,.55,1))]; _S={}
def skinfield():
    if _S: return _S['T'],_S['f']
    q=proj(P('glass',118),[(0,.18,.15)])[0]; g=np.zeros((270,480),bool); g[int(q[1]*.375)-2:int(q[1]*.375)+3,int(q[0]*.375)-3:int(q[0]*.375)+4]=1; T,f=frost(g,5,1.15,3.2); T=cv2.GaussianBlur(cv2.resize(T,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),1.5); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC); T=flatten(tidy(T)); m=body(fr('solid',118,165))>.5; T=T/np.percentile(T[m],99.7); _S.update(T=T,f=f); return T,f
def tidy(a): return cv2.GaussianBlur(cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(21,21))),(0,0),1.5)       # drop small islands that would arrive late
def glass(i):
    if i<=118: return fr('glass',i)[...,:3]
    q=[(-1.5,-1,0),(1.5,-1,0),(1.5,1,0),(-1.5,1,0)]; h=cv2.getPerspectiveTransform(np.float32(proj(P('solid',118),q)),np.float32(proj(P('solid',i),q))); return cv2.warpPerspective(fr('glass',118)[...,:3],h,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)      # the camera has nearly stopped, so the last clear frame is carried along
def body(a):
    m=(a[...,:3].min(2)<.70).astype(np.uint8); c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); m[:]=0; cv2.drawContours(m,[c],-1,1,-1); return cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.5)
def inside(t):
    i=int(round(t*30)); r=1.12*io(2.65,5.25,t,1.25)-.06; sol=i>=82; gl=i<=160
    if sol: T,f=skinfield()
    if gl:
        M=P('glass',i) if i<=118 else P('solid',i); img=glass(i); img=np.clip(img*1.05+.02,0,1); q=proj(M,[(0,.18,.1)])[0]; hz=np.exp(-((X-q[0])/430)**2-((Y-q[1])/300)**2); fade=1-ss(3.4,3.9,t)
        for k,c in enumerate(IR): qx,qy=q[0]+320*np.cos(k*1.7+t*.4),q[1]+170*np.sin(k*1.7+t*.3); img=screen(img,(np.exp(-((X-qx)/260)**2-((Y-qy)/170)**2)*.20)[...,None]*c)
        img=screen(img,(hz*.18)[...,None]*WHITE); 
        for j in range(4):
            def br(k,s,j=j):
                k=k*4+j
                if k>=len(RT): return np.zeros_like(s)
                g=1.1*out(-.15+.5*RQ[k,0],1.3+.9*RQ[k,1],t,1.8); sp=np.exp(-(((s*2.2-t*(.9+RQ[k,2])+RQ[k,3])%1-.5)/.10)**2); return (s<g)*((.30+.70*sp)*(1-.45*s)+np.exp(-((s-g)/.05)**2))*fade
            m=trails(M,RT[j::4],br,2.1-.7*ss(.5,3,t)); img=light(img,m*.95,WHITE,IC[j],1,3.5,13,.7,1.9)
        c=proj(M,[(x*.22,.18+y*.22,.105) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]); mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[c.astype(np.int32)],255); mk=blur(mk.astype(np.float32)/255,1.2); base=glass(i); img=img*(1-mk[...,None]*.9)+np.clip(base*1.08,0,1)*mk[...,None]*.9
        e=cv2.dilate(mk,np.ones((5,5)))-mk; img=light(img,np.clip(e,0,1)*.7,WHITE,GOLD,1,4,16,.8,.8)
    if sol:
        sd=fr('solid',i,165); s=over(sky(t),sd); pa=body(sd)
        if gl: al=np.clip((r-T)*22,0,1); al=(al*pa+ss(2.85,4.9,t)*(1-pa))[...,None]; img=img*(1-al)+s*al
        else: img=s if r>1.25 else s
        if t<5.3:
            on=1-ss(4.85,5.3,t); e=np.exp(-((r-T)/.016)**2)*(r>0); v=f*np.exp(-np.clip(r-T,0,None)/.10)*(r>T); m=np.clip(e*.8+v,0,1)*on*pa; img=light(img,m,WHITE,GOLD,1,2.5,13,.7,.75)
    k=max(1-ss(0,.35,t),ss(5.24,5.48,t)); return screen(img,k*np.ones((H,W,3),np.float32))
# --- pose
CP=[('Play It|Like a Drum','16 pads that feel your touch','Two speakers built in','Runs off any phone charger'),('Cut Any Sound','Trim, pitch and flip by touch','Ten hours of recordings'),('Build the Beat','Five tracks, sixteen steps','Undo that never runs out','Exports straight to your laptop')]; TM=[(.3,1.45),(1.85,3.15),(3.55,4.7)]
def pose(t):
    i=int(round(t*30)); img=over(sky(t+3),fr('pose',i,158),1-ss(4.92,5.25,t))
    for c,(a,b) in zip(CP,TM):
        k=win(a,a+.3,b,b+.2,t)
        if k<=0: continue
        it=[]; y=292
        for s in c[0].split('|'): it.append((922,y,s,36,'Bold','lm')); y+=42
        y+=4
        for s in c[1:]: it.append((922,y,s,23,'Medium','lm')); y+=35
        img=words(img,it,k)
    return img
# --- dawn: the layers lift apart in mist; then the end card wipes up
DR=roots((0,.18),.30,0,46,(1.44,.90),9,(.12,.5)); DQ=R.random((len(DR),4)); FG=[cv2.resize(np.clip(np.random.default_rng(k).random((5,9)).astype(np.float32),0,1),(W*2,H),interpolation=cv2.INTER_CUBIC) for k in range(3)]
def mark(s,x,y,a,img):
    m=np.zeros((H*2,W*2),np.uint8); g=.14*s
    cols=[(1,.48,.27),(.31,.55,1),(.31,.55,1),(.04,.06,.11)]
    for (sx,sy),c in zip(((-1,-1),(1,-1),(-1,1),(1,1)),cols):
        m[:]=0; x0,y0=x+sx*(s/4+g/4)-s/4,y+sy*(s/4+g/4)-s/4; cv2.rectangle(m,(int(x0*2),int(y0*2)),(int((x0+s/2-g/2)*2),int((y0+s/2-g/2)*2)),255,-1); k=(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255*a)[...,None]; img=img*(1-k)+np.array(c,np.float32)*k
    return img
def dawn(t):
    i=min(int(round(t*30)),128); img=fr('dawn',i)[...,:3]; img[0],img[-1]=img[1],img[-2]; M=P('dawn',i); u=i/30; k=.10+.90*out(0,2.2,u,3.2); z=-.18*k+.02*np.sin(u*1.5-.54)
    def br(j,s): g=1.1*out(.5+.6*DQ[j,0],1.7+.9*DQ[j,1],t,2); sp=np.exp(-(((s*2-t*(.5+.5*DQ[j,2])+DQ[j,3])%1-.5)/.12)**2); return (s<g)*(.35+.65*sp)*(1-.6*s)
    lo=img.mean(2); pn=blur(np.clip((img[...,2]-img[...,0]-.10)/.05,0,1)*np.clip((.64-lo)/.08,0,1)*(Y<430),2)[...,None]; img=img*(1-pn*.5)+np.array([.80,.84,.92],np.float32)*pn*.5; base=img; D=[p+np.array([0,0,z+.05]) for p in DR]; m=trails(M,D,br,1.7); c=proj(M,[(x*.30,.18+y*.30,z+.115) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]); mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[c.astype(np.int32)],255); m=m*(1-mk/255.)
    img=light(img,m.astype(np.float32),WHITE,np.array([1,.58,.30],np.float32),1,3,18,1.0,1.9); q=proj(M,[(0,.18,z+.1)])[0]; g=ss(.4,1.8,t); img=screen(img,(np.exp(-((X-q[0])/300)**2-((Y-q[1])/95)**2)*.70*g)[...,None]*np.array([1,.66,.42],np.float32))
    cm=proj(M,[(x*.31,.18+y*.31,z+.10) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]); ck=np.zeros((H,W),np.uint8); cv2.fillPoly(ck,[cm.astype(np.int32)],255); ck=blur(ck.astype(np.float32)/255,1.5)[...,None]*.88*ss(0,.5,t); lu=base.mean(2,keepdims=True); img=img*(1-ck)+np.clip((lu+(base-lu)*1.5)*(1+.35*g),0,1)*ck
    for j,(yy,h,a) in enumerate(((700,150,.75),(610,120,.35),(90,130,.18))): n=np.roll(FG[j],int(-t*(14+10*j)),1)[:,:W]; img=screen(img,(np.exp(-((Y-yy)/h)**2)*np.clip(n*1.5-.35,0,1)*a)[...,None]*np.array([.95,.96,1],np.float32))
    for x,y,s,an,h in ((150,215,34,.5,0),(1120,170,26,2.1,1),(1050,560,40,1.0,2),(230,520,24,2.6,1)):    # small rainbow glints
        dx,dy=X-x-t*5,Y-y+t*2; a1=dx*np.cos(an)+dy*np.sin(an); b1=-dx*np.sin(an)+dy*np.cos(an)
        for c,o in (((1,.4,.3),-3),((.4,1,.5),0),((.4,.5,1),3)): img=screen(img,(np.exp(-(a1/s)**2-((b1-o)/2.6)**2)*.35*g)[...,None]*np.array(c,np.float32))
    img=cv2.warpAffine(img.astype(np.float32),np.float32([[.93,0,45],[0,.93,38]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); img=screen(img,(1-ss(0,.4,t))*np.ones((H,W,1),np.float32)*WHITE)
    img=words(img,[(640,72,'Ostrel Field',38,'Bold','mm'),(640,116,'Take the whole band outside',24,'Medium','mm')],ss(1.2,1.6,t))
    e=io(4.15,4.75,t,2.6)
    if e>0:
        y=H+14-(H+60)*e; card=np.ones((H,W,3),np.float32)*np.array([.937,.941,.953],np.float32); a=ss(4.45,4.8,t); card=mark(58,556,360,1,card); card=words(card,[(604,361,'Ostrel',62,'Bold','lm')],1); m=np.clip(Y-y,0,1)[...,None]; img=img*(1-m)+card*m; m=(np.clip(Y-y+14,0,1)*np.clip(y-Y,0,1))[...,None]; img=img*(1-m)+np.array([1,.48,.27],np.float32)*m
    return img
N=dict(launch=120,inside=165,pose=158,dawn=212)
if __name__=='__main__':
    n=sys.argv[1]; os.makedirs(f'cp/{n}',exist_ok=True); fs=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N[n])
    for i in fs: save(globals()[n](i/30),f'cp/{n}/{i:04d}.jpg')
