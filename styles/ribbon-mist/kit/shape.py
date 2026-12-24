"""The car as one smooth implicit surface: lofted pods blended together, meshed, then snapped to the exact surface.
python shape.py <voxel m> <out.npz>     x = forward, y = left, z = up, metres"""
import numpy as np, sys
from scipy.interpolate import PchipInterpolator as P
from scipy.ndimage import gaussian_filter1d
from skimage.measure import marching_cubes
GX=np.linspace(-3.2,3.0,3101)
def curve(pts,s=.07):
    x,v=np.array(sorted(pts)).T; g=P(x,v,extrapolate=False)(np.clip(GX,x[0],x[-1])); return gaussian_filter1d(g,s/(GX[1]-GX[0]),mode='nearest')
def ends(a,b,ra,rb):
    """1 in the middle, falling to 0 at both ends like a rounded tip"""
    t=np.clip((GX-a)/ra,0,1); u=np.clip((b-GX)/rb,0,1); return np.sqrt(np.clip(1-(1-t)**2.4,0,1))*np.sqrt(np.clip(1-(1-u)**2.4,0,1))
class Loft:
    def __init__(s,W,Zt,Zb,cap,yc=0,n=2.6,nt=None): s.W,s.T,s.B,s.c=curve(W),curve(Zt),curve(Zb),ends(*cap); s.yc=curve(yc) if isinstance(yc,list) else np.full_like(GX,yc); s.n=n; s.a,s.b=cap[:2]
    def __call__(s,x,y,z):
        i=lambda a:np.interp(x,GX,a); W,T,B,c,yc=map(i,(s.W,s.T,s.B,s.c,s.yc)); H=(T-B)/2; m=(T+B)/2; c=np.maximum(c,1e-3); W=W*c; H=H*c
        q=((np.abs(y-yc)/W)**s.n+(np.abs(z-m)/H)**s.n+1e-12)**(1/s.n); return np.maximum((q-1)*np.minimum(W,H)*1.15,np.maximum(s.a-x,x-s.b))
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k/6
def smax(a,b,k): return -smin(-a,-b,k)
AX_F,AX_R,RW,YW=1.46,-1.50,.345,.80
tub=Loft([(-2.75,.50),(-1.9,.62),(-.9,.72),(0,.70),(.8,.66),(1.6,.66),(2.45,.52)],[(-2.75,.60),(-2,.70),(-1,.74),(0,.70),(.7,.66),(1.4,.575),(2.0,.46),(2.45,.36)],[(-2.75,.40),(-2.0,.20),(-1.4,.13),(1.6,.12),(2.45,.17)],(-2.76,2.46,.16,.42),n=3.0)
front=Loft([(-.55,.06),(.35,.13),(.9,.185),(1.46,.205),(2.0,.18),(2.42,.12)],[(.35,.50),(.9,.70),(1.36,.785),(1.8,.71),(2.15,.56),(2.42,.40)],[(-.55,.30),(.35,.25),(.9,.16),(1.46,.13),(2.42,.18)],(-.55,2.44,1.7,.42),yc=[(-.55,.60),(.35,.67),(1.0,.765),(1.6,.775),(2.42,.70)],n=2.5)
rear=Loft([(-2.86,.10),(-2.2,.18),(-1.5,.225),(-.8,.17),(-.1,.10),(.95,.05)],[(-2.86,.58),(-2.2,.735),(-1.55,.835),(-1.0,.80),(-.5,.69),(-.1,.58),(.95,.42)],[(-2.86,.46),(-2.2,.26),(-1.5,.12),(-.8,.14),(-.1,.24),(.95,.30)],(-2.90,.95,.55,1.8),yc=[(-2.86,.66),(-2,.745),(-1.4,.775),(-.7,.735),(-.1,.67),(.95,.60)],n=2.5)
sill=Loft([(-1.6,.70),(-.6,.80),(.4,.80),(1.3,.70)],[(-1.6,.20),(-.6,.225),(.4,.225),(1.3,.19)],[(-1.6,.10),(1.3,.10)],(-1.7,1.4,.4,.4),n=4)
split=Loft([(1.5,.90),(2.0,.92),(2.5,.80)],[(1.5,.135),(2.0,.135),(2.5,.15)],[(1.5,.09),(2.0,.09),(2.5,.115)],(1.2,2.56,.2,.55),n=4)
cano=Loft([(-2.3,.10),(-1.6,.27),(-.9,.42),(-.2,.50),(.5,.47),(1.0,.34),(1.35,.20)],[(-2.3,.74),(-1.6,.88),(-.9,1.02),(-.25,1.075),(.35,.985),(.85,.79),(1.35,.56)],[(-2.3,.45),(-.9,.45),(1.35,.40)],(-2.35,1.40,.8,.6),n=2.35)
def fin(x,y,z):
    top=np.interp(x,GX,FT); base=.5; th=.017+.012*np.clip((1.0-z)/.4,0,1); d1=np.abs(y)-th; d2=z-top; d3=np.maximum(-2.92+(1.06-z)*-.0-x+ (z-.6)*-.25,x+.55); return smax(smax(d1,d2,.03),d3,.03)
FT=curve([(-3.0,.985),(-2.6,.985),(-2.0,.99),(-1.4,1.02),(-.5,1.03)],.1)
def cyl(x,z,cx,cz,r): return np.hypot(x-cx,z-cz)-r
def body(x,y,z):
    y=np.abs(y); d=smin(smin(tub(x,y,z),front(x,y,z),.20),rear(x,y,z),.24)
    d=smin(d,sill(x,y,z),.05)
    # shallow scoop along the flank between the wheels: gives the waist a hard light catch
    sc=Loft_scoop(x,y,z); d=smax(d,sc,.10)
    # front wheel arch, nose mouth, tail cut
    arch=np.maximum(cyl(x,z,AX_F,.345,.405-.36*np.maximum(.80-y,0)),.655-y); d=smax(d,-arch,.022)
    mouth=mouth_(x,y,z); d=smax(d,-mouth,.03)
    d=smax(d,-tail_(x,y,z),.03)
    return smin(d,split(x,y,z),.012)
def Loft_scoop(x,y,z):
    return .5*(y-(.745+.20*((x-.05)/.95)**2+.34*(z-.42)**2)) if 0 else -(-y+.742+.17*np.abs((x-.05)/.95)**2.4+.55*(z-.40)**2)*.8
def mouth_(x,y,z): return np.maximum(np.maximum(np.hypot(np.maximum(np.abs(y)-.40,0),(z-.255))-.075,1.75-x),y-.60)
def tail_(x,y,z): return np.maximum(np.maximum(np.hypot(np.maximum(np.abs(y)-.52,0),(z-.44)/.8)-.105,x+2.55),y-.68)
def canopy(x,y,z): return cano(x,np.abs(y),z)
def blade(x,y,z): return smin(fin(x,y,z),canopy(x,y,z),.10)
def mesh(f,lo,hi,h):
    ax=[np.arange(a,b+h,h,dtype=np.float32) for a,b in zip(lo,hi)]; V=np.empty([len(a) for a in ax],np.float32)
    for i in range(0,len(ax[0]),40):
        X,Y,Z=np.meshgrid(ax[0][i:i+40],ax[1],ax[2],indexing='ij'); V[i:i+40]=f(X,Y,Z)
    v,F,_,_=marching_cubes(V,0,spacing=(h,)*3); v=v.astype(np.float64)+np.array(lo)
    e=h*.5
    def grad(v):
        g=np.stack([f(*(v+np.eye(3)[k]*e).T)-f(*(v-np.eye(3)[k]*e).T) for k in range(3)],1)/(2*e); return g
    for _ in range(4): g=grad(v); d=f(*v.T); n2=np.maximum((g*g).sum(1),.05); v-=np.clip(d/n2,-h,h)[:,None]*g
    g=grad(v); return v.astype(np.float32),F.astype(np.int32),(g/np.linalg.norm(g,axis=1,keepdims=True)).astype(np.float32)
if __name__=='__main__':
    h=float(sys.argv[1]); from concurrent.futures import ProcessPoolExecutor as E
    J=dict(body=(body,(-3.05,-1.12,.03),(2.65,1.12,1.0)),canopy=(blade,(-3.05,-.6,.40),(1.5,.6,1.16)))
    with E(2) as ex: R={k:ex.submit(mesh,*a,h) for k,a in J.items()}; out={}
    for k,r in R.items(): v,F,n=r.result(); out.update({k+'_v':v,k+'_f':F,k+'_n':n}); print(k,v.shape,F.shape,v.min(0),v.max(0))
    v=out['body_v']; a=np.abs(v[:,1]); near=lambda d,w:np.clip(1.5-np.abs(d)/w,0,1)
    out['body_blk']=np.maximum.reduce([near(mouth_(v[:,0],a,v[:,2]),.004),near(tail_(v[:,0],a,v[:,2]),.004),near(np.maximum(cyl(v[:,0],v[:,2],AX_F,.345,.405-.36*np.maximum(.80-a,0)),.655-a),.004)]).astype(np.float32)
    np.savez(sys.argv[2],**out)
