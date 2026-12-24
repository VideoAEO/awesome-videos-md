"""Shots made in 2D from the drawn dies: fuse, spot, shell.   python flat.py <shot> [frames,comma]"""
import sys,os; from fx import *
D=cv2.imread('tex/die.png')[...,::-1]; S=1200; QS=440
Q=[cv2.resize(D[y:y+S,x:x+S],(QS,QS),interpolation=cv2.INTER_AREA).astype(np.float32)/255 for y,x in ((0,0),(0,S),(S,0),(S,S))]; SG=[(-1,-1),(1,-1),(-1,1),(1,1)]
def quads(bg,cx,cy,q,g,sc=None,shade=1):
    """four dies round (cx,cy), size q, gap g. sc: per die (dx,dy,rot)"""
    A=np.zeros((H*2,W*2,4),np.float32)
    for i,(sx,sy) in enumerate(SG):
        dx,dy,r=sc[i] if sc else (0,0,0); x=(cx+sx*(q+g)/2+dx)*2; y=(cy+sy*(q+g)/2+dy)*2; k=2*q/QS; c,s=np.cos(r)*k,np.sin(r)*k
        for ox,oy,dark in ((3,5,1),(0,0,0)):
            M=np.float32([[c,-s,x+ox-(c-s)*QS/2],[s,c,y+oy-(s+c)*QS/2]]); src=np.dstack([Q[i]*0+np.array([.05,.08,.16],np.float32) if dark else Q[i],np.ones((QS,QS),np.float32)]); cv2.warpAffine(src,M,(W*2,H*2),dst=A,borderMode=cv2.BORDER_TRANSPARENT,flags=cv2.INTER_LINEAR)
    A=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA); sh=blur(A[...,3],16); bg=bg*(1-.10*np.vstack([sh[:1].repeat(14,0),sh[:-14]])[...,None]*np.array([1,.8,.45],np.float32)); A[...,:3]/=np.maximum(A[...,3:],1e-3); return over(bg,A),A[...,3]
CX,CY,QZ=640,405,186
START=[(-150,-52,-.20),(172,-30,.15),(-128,58,.13),(150,62,-.17)]
T1=[(640,92,'Meet Ostrel Q4',36,'Bold','mm')]
r=np.random.default_rng(4); LN=r.random((400,2)).astype(np.float32); SPK=r.random((260,4))
def fuse(t):
    k=out(0,2.0,t,3.4); fl=1-k; sc=[(a*fl+4*np.sin(t*1.1+i)*(1-ss(2.6,3.2,t)),b*fl+4*np.cos(t*.9+i*2)*(1-ss(2.6,3.2,t)),c*fl) for i,(a,b,c) in enumerate(START)]
    pull=cl((t-3.45)/.36)**2.6; g=76*(1-pull); s0=sky(t); img,m=quads(s0,CX,CY,QZ,g,sc); ka=ss(-.03,.42,t); img=s0*(1-ka)+img*ka
    f=out(2.1,2.85,t,2)*(1-ss(3.86,4.1,t))
    if f>0 and g>.5:
        x,y=X-CX,Y-CY; ax,ay=np.abs(x),np.abs(y); hg=g/2+1.5; ext=QZ+g/2
        L=np.zeros((H,W),np.float32); E=np.zeros((H,W),np.float32)
        for u,v,au,av in ((x,y,ax,ay),(y,x,ay,ax)):       # threads across the upright gap, then across the level one
            inn=(au<hg)&(av<ext); row=((v+ext)/4.2).astype(int).clip(0,399); grow=(hg-au)<hg*1.02*np.clip(f*1.6-.6*LN[row,0],0,1); ln=np.exp(-(((v+ext)%4.2-2.1)/1.0)**2); wob=.62+.38*np.sin(u*.16+t*9+LN[row,1]*40); L=np.maximum(L,inn*grow*(.34+.62*ln*wob*(.45+.55*np.abs(u)/hg))); E=np.maximum(E,inn*(np.abs(u)/hg)**1.6*(.55+.45*ln))
        E*=np.clip((np.maximum(ax,ay)-hg)/8,0,1); tint=np.array([1,.97,.90],np.float32)*(1-E[...,None])+np.array([1,.74,.36],np.float32)*E[...,None]; img=img*(1-L[...,None]*.95)+tint*L[...,None]*.95
        s=np.zeros((H,W),np.float32); hot=ss(2.9,3.6,t); P=SPK[:int(90+170*hot)]; w=(P[:,2]*2+t*(1.1+P[:,3]))%1; across=(w-.5)*g; along=(P[:,0]*2-1)*ext; up=P[:,1]<.5
        dots(s,np.where(up[:,None],np.c_[CX+across,CY+along],np.c_[CX+along,CY+across]),1.5,np.sin(w*np.pi)*f); img=img*(1-np.clip(blur(s,1.2)*1.4,0,1)[...,None])+np.array([1,.99,.93],np.float32)*np.clip(blur(s,1.2)*1.4,0,1)[...,None]; img=light(img,s,k=1,a1=.9,a2=.7,s1=3,s2=12); img=light(img,L*(.10+.40*hot**3),CREAM,GOLD,1,8,30,.4,.8)
    p=win(3.62,3.84,3.86,4.5,t)
    if p>0:
        d=np.minimum(np.abs(X-CX),np.abs(Y-CY)); e=(np.maximum(np.abs(X-CX),np.abs(Y-CY))<QZ+6); c=np.exp(-(d/(2+5*p))**2)*e*p; star=np.exp(-np.abs(X-CX)/(190*p+1)-np.abs(Y-CY)/9)+np.exp(-np.abs(Y-CY)/(150*p+1)-np.abs(X-CX)/9)
        img=light(img,np.clip(c+star*p*1.1,0,1),k=1,a1=1.5,a2=2.6,s1=11,s2=60); img=screen(img,(np.exp(-((X-CX)**2+(Y-CY)**2)/(2*(95*p+1)**2))*.75*p)[...,None]*np.array([1,.90,.70],np.float32))
    z=cl((t-3.84)/1.0)
    if 0<z<1:                          # hot edges crawl out over the dies
        d=np.minimum(np.abs(X-CX),np.abs(Y-CY))+noise(40,24,3)*16+noise(120,70,5,2)*7; e=blur(((np.maximum(np.abs(X-CX),np.abs(Y-CY))<QZ)).astype(np.float32),1); R=QZ*out(0,1,z,1.7)
        L=np.exp(-((d-R)/2.2)**2)*e*(1-z)**.7; back=np.exp(-np.clip(R-d,0,None)/26)*(d<R)*e*(1-z)*.35; img=light(img,L,CREAM,GOLD,1,3,14,.9,.8); img=screen(img,back[...,None]*GOLD)
    return words(img,T1,win(.25,.6,3.3,3.6,t))
C1=((640,78,'256 Live Voices',36,'Bold','mm'),(520,124,'Every pad at once',24,'Medium','mm'),(766,124,'Under 2 ms delay',24,'Medium','mm'))
C2=((640,78,'Built-In Tape Engine',36,'Bold','mm'),(508,124,'Eight reels, one take',24,'Medium','mm'),(772,124,'32-bit float recording',24,'Medium','mm'))
PK=None
def pkg():
    global PK
    if PK is None: PK=rd('fr/launch/0000.png'); a=PK[...,3]>.5; xs,ys=np.where(a.any(0))[0],np.where(a.any(1))[0]; PK=(PK,xs[0],xs[-1],ys[0],ys[-1])
    return PK
def rr(cx,cy,w,h): dx=np.abs(X-cx)-w/2; dy=np.abs(Y-cy)-h/2; return np.maximum(dx,dy)
def spot(t):
    p,x0,x1,y0,y1=pkg(); k=io(4.35,5.0,t,2.4); q=QZ*(1-k)+(x1-x0)*.485/2*k; cx=CX+((x0+x1)/2-CX)*k; cy=CY+((y0+y1)/2-CY)*k; img,m=quads(sky(t+5),cx,cy,q,0)
    for i,(a,b) in ((0,(.45,1.95)),(1,(2.75,4.15))):
        w=win(a,a+.3,b,b+.35,t)
        if w<=0: continue
        sx,sy=SG[i]; d=rr(cx+sx*q/2,cy+sy*q/2,q,q); ins=(d<0); edge=np.exp(-(d/2.4)**2); img=light(img,edge*w,k=1,a1=1.2,a2=1.2,s1=5,s2=18,halo=np.array([.98,1,.80],np.float32))
        v=(Y-(cy+sy*q/2)+(X-(cx+sx*q/2))*.25)/q; c=-1.0+2.0*ss(a+.05,a+1.5,t); g=np.exp(-((v-c)/.34)**2); lift=(.22+.62*g)*w*ins; lum=img.mean(2,keepdims=True); img=np.clip(img+lift[...,None]*(img*1.5+np.array([.24,.26,.05],np.float32)*(.25+lum)),0,1)
    img=words(img,C1,win(.15,.45,2.15,2.4,t)); return words(img,C2,win(2.5,2.8,4.25,4.5,t))
_c={}
def field():
    if _c: return _c
    p,x0,x1,y0,y1=pkg(); w=x1-x0; z=np.load('tex/frost.npz'); M=np.float32([[w/440,0,x0],[0,(y1-y0)/440,y0]]); g=lambda k,b=0:cv2.warpAffine(z[k],M,(W,H),flags=cv2.INTER_LINEAR,borderValue=b)
    on=PK[0][...,3]>.02; tidy=lambda a:cv2.GaussianBlur(cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(11,11))),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5))),(0,0),1.2); keep=lambda a:np.where(on,flatten(np.where(on,tidy(np.where(on,a,1.3)),1.3)),2); _c.update(p=p,cx=(x0+x1)/2,cy=(y0+y1)/2,q=w*.485/2,T=keep(g('T',2)),T2=keep(g('T2',2)),f=g('f'),f2=g('f2'),g=noise(200,110,9,2)); return _c
def shell(t):
    f=field(); p=f['p']; bg=sky(t+10); T,T2=f['T'],f['T2']; img,_=quads(bg,f['cx'],f['cy'],f['q'],0); d=np.maximum(np.abs(X-f['cx']),np.abs(Y-f['cy'])); inn=d<f['q']+1
    b=win(0,.18,.35,1.3,t); band=np.exp(-((Y-f['cy'])/62)**2)*(.6+.4*np.sin(X/210+1)); img=screen(img,(band*b*.8)[...,None]*np.array([1,.87,.70],np.float32))
    ka=ss(.1,.55,t); img=np.where(inn[...,None],img*(1-ka)+p[...,:3]*ka,img); on=(p[...,3]>.02)*(~inn)
    r1=1.3*out(.15,2.1,t,1.15); r2=1.42*io(.8,2.65,t,1.7)
    def grow(T,F,r): age=np.clip((r-T)*9,0,1); tip=np.exp(-((r-T)/.05)**2); return np.clip(np.clip(F*2.1-.25,0,1)*age+cv2.GaussianBlur(np.clip(F-.18,0,1),(0,0),3)*.9*age+tip*.35*(F>.1)+age*.10,0,1)
    wh=np.maximum(grow(T,f['f'],r1),grow(T2,f['f2'],r1*.62))*on*(1-ss(2.5,2.9,t)); dk=np.clip((r2-T)*26,0,1)*on; k0=win(-1,0,2.5,2.9,t)
    img=light(img,wh*(1-dk),WHITE,np.array([1,.84,.86],np.float32),1,2,15,.5,.55)
    al=(dk*p[...,3])[...,None]; img=img*(1-al)+p[...,:3]*al
    ed=np.exp(-((r2-T)/.022)**2)*on*k0*ss(.8,1,t); vein=f['f']*np.exp(-np.clip(r2-T,0,None)/.09)*dk*k0
    e=np.clip(ed+vein,0,1); rgb=np.dstack([np.roll(e,2,1),e,np.roll(e,-2,1)]); img=light(img,e*.85,WHITE,GOLD,1,2.5,12,.6,.6); img=screen(img,np.abs(rgb-e[...,None])*.7)
    s=(X+Y*.6-(-300+2300*ss(2.55,3.35,t)))/70; img=screen(img,(np.exp(-s**2)*.16*p[...,3])[...,None])
    if t>2.9: k=ss(2.9,3.3,t); img=img*(1-k)+over(bg,p)*k
    return img
if __name__=='__main__':
    n=sys.argv[1]; N=dict(fuse=150,spot=150,shell=105)[n]; os.makedirs(f'cp/{n}',exist_ok=True)
    fs=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N)
    for i in fs: save(globals()[n](i/30),f'cp/{n}/{i:04d}.jpg')
