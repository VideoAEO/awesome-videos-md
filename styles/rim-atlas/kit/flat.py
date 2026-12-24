# Flat plates: paper, ink, chalk, glass and light, drawn on the same arc. python flat.py <name> <out.png> [width]
import sys,numpy as np
from scipy.ndimage import gaussian_filter as gf, map_coordinates
from noise import *
from PIL import Image,ImageDraw
AP=-.100; RC=15.09   # top of the arc and its radius in frame units (12.8 wide), measured from the camera in rim.py
rg=np.random.default_rng(11)
def stage(w=1920,k=1.1):
    h=w*9//16; x=((np.arange(w)+.5)/w-.5)*12.8*k; y=-((np.arange(h)+.5)/h-.5)*7.2*k; X,Y=np.meshgrid(x.astype(np.float32),y.astype(np.float32)); r=np.hypot(X,Y-(AP-RC)); a=np.arctan2(X,Y-(AP-RC)); return X,Y,RC-r,a*RC   # x, y, depth below the rim, length along the rim
def aa(d,px): return np.clip(d/px+.5,0,1)
def paper(X,Y,base,k=.05,seed=1): 
    n=fbm(X*1.2,Y*1.2,4,seed)*.7+fbm(X*22,Y*9,2,seed+3)*.35+rg.normal(0,.18,X.shape); return hexc(base)+ (n*k)[...,None]
def over(b,c,m): return b+(np.asarray(c,np.float32)-b)*np.asarray(m)[...,None]
def planet(X,Y,d,u,px,hue=0,up=1.):
    # dawn on the limb: thin hot line, then rose, violet and teal air above
    z=-d; n=fbm(u*.25,z*3,3,4)*.05*ss(0,1,z); zz=np.maximum(z+n*z,0); sun=np.exp(-((u+1.6)/6.5)**2); c=ramp(zz/2.9,[(0,'fff0d0'),(.022,'ffc58a'),(.06,'ff7a5c'),(.13,'cf4a72'),(.25,'74508f'),(.40,'3f739c'),(.60,'1a4a66'),(.82,'0a1c30'),(1,'05070c')]); c=c*(.62+.5*sun)[...,None]
    g=ramp(np.clip(d/5,0,1),[(0,'1a0b12'),(.2,'0c080e'),(1,'060509')])+(fbm(u*1.2,d*2.2,5,8)*.05*ss(0,.8,d)*np.exp(-d*.5))[...,None]*np.array([1,.6,.7]); g=g+np.exp(-np.maximum(d,0)*9)[...,None]*hexc('b8303a')*.55*(.4+.8*sun)[...,None]
    lum=over(c,g,ss(-.012,.045,d)); st=(rg.random(X.shape)>.99985)*ss(2.2,3.2,z)*.7; return lum+gf(st,.7*X.shape[1]/1920)[...,None]*2.2
def citrus(X,Y,d,u,px):
    b=over(paper(X,Y,'0f3b3a',.012),(0,0,0),.35*np.exp(-np.maximum(-d,0)*1.6)*(d<0)); rough=fbm(u*2.2,d*0,3,2)*.03; D=d+rough; pores=fbm(u*13,d*13,2,6)
    rind=ramp(np.clip(D/.34,0,1),[(0,'c93a0a'),(.45,'f0701a'),(.75,'f7b27a'),(1,'fbe7d2')])*(1+pores*.30*(1-ss(.1,.3,D)))[...,None]; pith=ramp(np.clip((D-.34)/.30,0,1),[(0,'fdeedd'),(1,'f8d3c0')])+(fbm(u*6,d*9,3,3)*.05)[...,None]
    seg=2.9; k=np.floor((u*RC/(RC-0)+.9)/seg); s=((u+.9)/seg)%1; wall=np.minimum(s,1-s)*seg*(1-d/RC); ins=np.minimum(D-.62-.10*np.exp(-wall*3.2),wall-.045)
    rr=.34; gx=u*1.0+fbm(u*.5,d*.5,2,7)*.3; gy=d*.36+(k%2)*.4; pt=poisson((-9,9),(-1,4),.27,9); e,i=edge(gx,gy,pt); tn=rg.random(len(pt))[i]; body=ss(0,.075,e); hl=np.exp(-((e-.085)/.035)**2)
    pulp=ramp(np.clip(.30+.45*tn+.28*body+fbm(u*.8,d*.6,3,5)*.35-.05*d,0,1),[(0,'4a0412'),(.35,'9d0f22'),(.65,'e0402a'),(1,'ffa45e')])*(.68+.42*body+.20*hl)[...,None]; pulp=pulp+(np.exp(-np.maximum(ins,0)*5)*.16)[...,None]*hexc('ffb27a')
    c=over(over(rind,pith,ss(.30,.40,D)),pulp,ss(-.02,.035,ins)); return over(b,c,aa(D,px))
def vinyl(X,Y,d,u,px):
    b=ramp(np.clip((Y+1)/4.8,0,1),[(0,'f2b23a'),(1,'f7c95c')])+rg.normal(0,.012,X.shape)[...,None]; b=over(b,hexc('6b3608'),.55*np.exp(-np.maximum(-d,0)*3.2)*(d<0)); a=u/RC
    g=np.sin(d*2*np.pi*22+fbm(u*.35,d*.2,2,3)*.8); tr=fbm(d*9+3,d*0+1.1,3,5); band=1-ss(.0,.06,np.abs(((d-.35)%1.55)-.05)-.02); st=lambda c,w:np.exp(-((a-c)/w)**2)
    I=.035+.05*g*0+.55*st(-.13,.045)*(1+.55*g+1.1*tr)+.30*st(.21,.03)*(1+.6*g+tr)+.10*st(.05,.12)*(1+.4*g); hue=(a*9+d*.42)%1; rb=.5+.5*np.cos(2*np.pi*(hue[...,None]+np.array([0,.33,.67]))); c=np.array([.030,.030,.036])+I[...,None]*(hexc('fff4e2')*.62+rb*.55); c=c*(1-.5*band)[...,None]
    lip=ss(0,.05,d)*(1-ss(.13,.20,d)); c=over(c,np.array([.05,.05,.055])+(st(-.13,.09)*.9+st(.21,.06)*.5)[...,None]*hexc('fff4e2'),lip); return over(b,c,aa(d,px))
def glass(X,Y,d,u,px):
    b=np.zeros((*X.shape,3))+hexc('07060a'); rows=[0,.42,1.35,2.6,4.6]; col=np.zeros((*X.shape,3),np.float32); lead=np.full(X.shape,9.,np.float32); pal=[['e8a21a','c8321e'],['1746b8','0f86c4','1fa08a'],['c21f2e','e8641e','f0b429','8a1c5a'],['1c57c4','2fa3a0','6a2fa8','f3d79a']]
    for k in range(4):
        w=[.62,1.5,1.1,2.1][k]; s=(u+k*.37)/w; i=np.floor(s).astype(int); f=(s-i); dv=np.minimum(f,1-f)*w; a,z=rows[k],rows[k+1]; m=(d>=a)&(d<z); 
        if k in(1,3):
            cx=(f-.5)*w; cy=d-(a+z)/2; ci=np.hypot(cx,cy)-min(w,z-a)*.40; dv=np.minimum(dv,np.abs(ci)); j=i*2+(ci<0)
        elif k==2: dg=np.abs((f-.5)*w)-(d-a)/(z-a)*w*.5; dv=np.minimum(dv,np.abs(dg)*.75); j=i*2+(dg<0)
        else: j=i
        h=np.minimum(np.abs(d-a),np.abs(d-z)); r=np.random.default_rng(k+3).integers(0,len(pal[k]),997)[(j*13+k)%997]; cc=np.stack([hexc(q) for q in pal[k]])[r]*(1+.22*(np.random.default_rng(k+9).random(997)[(j*7)%997]-.5))[...,None]; col=np.where(m[...,None],cc,col); lead=np.where(m,np.minimum(dv,h),lead)
    str_=fbm(X*1.6+fbm(X,Y,2,3),Y*5,5,6); bub=fbm(X*7,Y*7,3,2); L=(1.15+.55*str_+.22*bub)*(.55+.75*np.exp(-((X+2)**2+(Y+2.2)**2)/14)); c=np.clip(col*L[...,None]+(np.clip(str_-.25,0,1)*.7)[...,None]*col.max(-1,keepdims=True),0,1.3); c=c*ss(0,.16,lead-.045)[...,None]**.35
    le=np.array([.045,.045,.05])+(ss(.045,.0,np.abs(lead-.012))*.10)[...,None]; c=over(c,le,1-aa(lead-.05,px)); o=over(b,c,aa(d,px)); g=np.stack([gf((o*(d>0)[...,None])[...,q],X.shape[1]/42) for q in range(3)],-1); return o+g*.38*(1-.5*(d>0))[...,None]
def rings(X,Y,d,u,px):
    b=paper(X,Y,'e9dcc3',.035); D=d+fbm(u*.22,d*.1,3,2)*.20+fbm(u*1.6,d*.3,3,5)*.045; q=D*1.0+fbm(D*1.1,D*0+2,2,3)*.45; ph=(q*5.2)%1; w=.34+.22*fbm(u*.7,d*2,3,8)+.10*fbm(np.floor(q*5.2)*1.7,q*0,2,9); ln=np.minimum(ph,1-ph)*2; ink=1-ss(w-.10,w+.10,ln); ck=np.zeros(X.shape)
    for c0,w0,dp in((-3.7,.05,3.2),(-.9,.035,1.7),(2.3,.06,4),(4.9,.03,1.5)): t=np.abs(u-c0+fbm(d*1.5,d*0+c0,3,4)*.22)/(1); ck=np.maximum(ck,(t<w0*(1-d/dp).clip(0,1)*2.0).astype(float))
    ink=ink*(1-ck); bark=(1-ss(.16,.24,D+fbm(u*4,d*2,3,6)*.10)); ink=np.maximum(ink,bark); worn=ss(-.62,-.15,fbm(X*9,Y*9,4,7)+.12); ink=gf(ink*worn*(D>0),.6)*(D>-.01); return over(b,hexc('17324d'),np.clip(ink,0,1)*.95)
def contour(X,Y,d,u,px):
    b=paper(X,Y,'123c43',.02); H=fbm(X*.20+3,Y*.24,4,12)*5+d*.62; lv=H*4.6; ln=np.abs(lv-np.round(lv)); gy,gx=np.gradient(lv); g=np.hypot(gx,gy)+1e-5; k=np.round(lv).astype(int); w=np.where(k%5==0,1.5,.75)*X.shape[1]/1920; L=np.clip(w+.5-ln/g,0,1); tint=ramp(np.clip(H/4.6,0,1),[(0,'f4e3b6'),(.35,'e9b872'),(.7,'c9713d'),(1,'8d3b2a')])+(fbm(X*3,Y*3,3,3)*.03)[...,None]; tint=over(tint,hexc('5a2a1c'),L*.8)
    sea=np.abs(((-d)*3.0)%1-.5); sg=np.clip(1.1*X.shape[1]/1920+.5-np.abs((-d*3.0)-np.round(-d*3.0))/(3*px),0,1)*np.exp(-np.maximum(-d,0)*.85); o=over(b,hexc('8ad0c4'),sg*.75*(d<0)); D=d+fbm(u*1.3,d*0,4,9)*.12; o=over(o,tint,aa(D,px)); o=over(o,hexc('2a1410'),np.clip(1.6*X.shape[1]/1920+.5-np.abs(D)/px,0,1)); return o
def halftone(X,Y,d,u,px):
    b=paper(X,Y,'f3ead6',.03); o=b
    def dots(v,p,an,c,o,off=(0,0)):
        ca,sa=np.cos(an),np.sin(an); x=((X-off[0])*ca+(Y-off[1])*sa)/p; y=(-(X-off[0])*sa+(Y-off[1])*ca)/p; r=np.hypot(x-np.round(x),y-np.round(y))*p; R=np.sqrt(np.clip(v,0,1))*p*.74; m=aa(R-r,px)*(.90+.12*ss(-.4,.2,fbm(X*11,Y*11,3,4))); return o*(1-m[...,None]*(1-hexc(c)))
    v=np.clip(.98-d*.20+fbm(u*.6,d*.8,3,2)*.35,0,1)*(d>0); o=dots(v,.115,.26,'ff5a3c',o); v2=np.clip(d*.26-.12+fbm(u*.5+4,d*.7,3,6)*.55,0,1)*(d>0); o=dots(v2,.115,1.31,'1f6fd0',o,(.02,.015)); v3=np.clip(.62-(-d)*.34,0,1)*(d<0); o=dots(v3,.115,.0,'ffc93a',o,(-.015,.01)); return o
def chalk(X,Y,d,u,px):
    b=np.zeros((*X.shape,3))+hexc('1d2b27'); sm=fbm(X*.5,Y*1.3,5,2); b=b+(np.clip(sm+.1,0,1)*.13)[...,None]+rg.normal(0,.012,X.shape)[...,None]; tooth=fbm(X*26,Y*26,2,5)+rg.normal(0,.22,X.shape); ink=np.zeros(X.shape); o=b
    def st(dist,w,c,o,k=1.): e=np.exp(-(np.maximum(np.abs(dist)-w*.35,0)/(w*.55))**2)*k; m=np.clip((e-.38+tooth*.62)*1.7,0,1)*(e>.05); return over(o,hexc(c),m*.92)
    for z,w,c,sd in((.02,.10,'f7f4ea',1),(.10,.06,'f7f4ea',4),(.62,.13,'ffd46b',2),(1.05,.07,'f7f4ea',3),(1.62,.20,'f58a7e',6),(2.4,.09,'8fd3e8',7)): o=st(d-z+fbm(u*.28,d*0+sd,3,sd)*.13,w,c,o)
    t=np.round(u/.62); o=st(np.where((d>.02)&(d<.62+.12*np.sin(t*2.3)),(u-t*.62)+(d*.08*np.sin(t)),9),.035,'f7f4ea',o,.9); hx=np.where((d>1.1)&(d<1.6),((u+d*.9)%.30)-.15,9); o=st(hx,.026,'ffd46b',o,.8); return o
def wash(X,Y,d,u,px):
    b=paper(X,Y,'f6f1e6',.035,5); ed=fbm(u*.9,d*.9,5,3)*.55*ss(-1,0,d)+fbm(u*5,d*5,3,9)*.05; o=b
    def lay(D,c,k,o,sd): m=ss(0,.05,D); rim=np.exp(-(np.maximum(D,0)/.07)**2)*m; gr=fbm(X*20,Y*20,3,sd)*.22; bl=fbm(X*.7,Y*.7,5,sd+2); den=np.clip((k*(.62+bl*.75)+rim*.5+gr*.28)*m,0,1.5); return o*np.exp(-den[...,None]*(1-hexc(c))*2.3)
    o=lay(d+ed*.35,'2aa7b8',.62,o,4); o=lay(d-.75+fbm(u*.5,d*.8,5,6)*1.3,'5338b8',.70,o,6); o=lay(d-2.0+fbm(u*.6+3,d*.8,5,8)*1.7,'f0407a',.75,o,8); sp=np.zeros(X.shape)
    for i in range(46): x,y,r=rg.uniform(-6.2,6.2),rg.uniform(-.2,1.6),rg.uniform(.008,.045)**1; sp=sp if abs(x)<1.9 and y<1.1 else np.maximum(sp,aa(r-np.hypot(X-x,(Y-y)*1.05),px))
    return o*np.exp(-(sp*.75)[...,None]*(1-hexc('2aa7b8'))*1.8)
def bubble(X,Y,d,u,px):
    b=ramp(np.clip((Y+.5)/4,0,1),[(0,'10182c'),(1,'05060c')]); f=np.sqrt(np.clip(d,0,None)/5.); wx=fbm(u*.28+3,d*.30,4,2); wy=fbm(u*.28,d*.30+7,4,3); T=.35+d*.42+fbm(u*.34+wx*2.0,d*.42+wy*2.0,4,5)*1.35; lam=np.array([.65,.53,.44]); ph=(330+T*420)[...,None]*2*1.33/(lam*1000); I=np.sin(np.pi*ph)**2; fr=.16+1.05*np.exp(-np.maximum(d,0)*1.15)+.10*d*0; c=I*fr[...,None]*np.array([1,.96,1.05]); c=c*.95; hl=np.exp(-((u+3.0)/1.2)**2-((d-1.1+((u+3)**2)*.03)/.30)**2)*ss(-.3,.3,np.sin((u+3)*2.2)+.75); c=c+hl[...,None]*.55; rim=np.exp(-((d-.035)/.035)**2)*.55; c=c+rim[...,None]*hexc('cfe6ff'); return b*(1-aa(d,px)[...,None]*.0)+c*aa(d,px)[...,None]
if __name__=='__main__':
    n,out=sys.argv[1:3]; w=int(sys.argv[3]) if len(sys.argv)>3 else 1920; X,Y,d,u=stage(w); o=globals()[n](X,Y,d,u,12.8*1.1/w); Image.fromarray((np.clip(o,0,1)*255+rg.random(o.shape)*.99).astype(np.uint8)).save(out)
