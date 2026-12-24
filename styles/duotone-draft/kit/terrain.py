"""Mountain gorge for the viaduct: height, colour and tree spots. 1 unit = 10 m, 260 x 260.  python terrain.py texdir"""
import numpy as np, numba as nb, cv2, sys
from noise import *
N=1500; S=260.
def deck_x(y): return 5.5*np.sin(y*.026+.5)                                       # the line bends gently
@nb.njit(parallel=True,fastmath=True)
def base(N,S):
    h=np.zeros((N,N),np.float64)
    for j in nb.prange(N):
        for i in range(N):
            x=(i/(N-1)-.5)*S; y=(j/(N-1)-.5)*S; dx=x-5.5*np.sin(y*.026+.5)
            w=5*fbm(x*.03,y*.03,2.,4)*2
            end=min(max((abs(y-6+w)-46)/26.,0.),1.); end=end*end*(3-2*end)                       # the valley closes at both ends
            side=min(max((abs(dx+w)-15.)/48.,0.),1.); side=side**1.25
            r=ridge(x*.0135+7.3,y*.0135+2.,4.5,9,.53); f=fbm(x*.045,y*.045,9.,8)
            river=min(abs(x*.35+y*.94-4+w*1.3)/9.,1.)
            z=-15.5+2.5*river+f*3.2*river+side*(10+64*r)+end*(13+30*r*min(abs(dx)/16,1.))
            z=z+f*7*max(side,end)
            crag=ridge(x*.05,y*.05,1.2,6,.55); z+=side*(crag-.45)*11
            near=np.exp(-(dx/3.6)**2); z=min(z,z*(1-near)-1.2*near) if z>-1.2 else z             # cut the line through the hill
            h[j,i]=z
    return h
if __name__=='__main__':
    T=sys.argv[1]; h=base(N,S); src=open(__file__.replace('terrain.py','erode.py')).read(); exec(src); erode(h,700000,5); h=cv2.GaussianBlur(h,(0,0),.5); np.save(T+'/h.npy',h.astype(np.float32))
    d=S/(N-1); gy,gx=np.gradient(h,d); sl=np.hypot(gx,gy); cav=h-cv2.GaussianBlur(h,(0,0),8)
    @nb.njit(parallel=True,fastmath=True)
    def nz(N,S):
        a=np.zeros((N,N),np.float32);b=np.zeros((N,N),np.float32)
        for j in nb.prange(N):
            for i in range(N): x=i/N*S;y=j/N*S; a[j,i]=fbm(x*.05,y*.05,3.,6);b[j,i]=fbm(x*.6,y*.6,8.,6,.6)
        return a,b
    a,b=nz(N,S); st=lambda x,lo,hi:(lambda t:t*t*(3-2*t))(np.clip((x-lo)/(hi-lo),0,1))[...,None]; C=lambda *c:np.array(c)
    col=C(.095,.150,.030)*(1+.6*b[...,None])+C(.10,.055,.006)*st(a,-.05,.45); rock=C(.19,.178,.162)*(1+.9*b[...,None])*(1+.28*np.sin(h*2.3+a*8))[...,None]
    rk=np.maximum(st(sl+b*.5,.95,1.55),st(h+a*18,20,32)); wood=(1-st(sl+b*.4,.95,1.5))*(1-st(h+a*22+b*5,14,26))*st(h,-13.8,-12.2)*st(a+b*.4,-.28,.02); col=col+(C(.014,.030,.012)-col)*wood; col=col+(rock-col)*rk
    snow=st(h+a*16+b*5-sl*3.2-cav*1.2,19,27); col=col+(C(.80,.85,.93)-col)*snow; sand=1-st(h,-14.6,-13.7); col=col+(C(.16,.15,.13)*(1+.5*b[...,None])-col)*sand
    np.save(T+'/col.npy',np.clip(col,0,1).astype(np.float32)); np.save(T+'/patch.npy',a)
    r=np.random.default_rng(9); n=420000; x=r.integers(0,N,n);y=r.integers(0,N,n); X=(x/(N-1)-.5)*S; Y=(y/(N-1)-.5)*S; k=(r.random(n)<wood[y,x,0]*(1-rk[y,x,0]))&(np.abs(X-deck_x(Y))>3.4)&(np.hypot(X,Y)<112); np.save(T+'/trees.npy',np.c_[X[k],Y[k],h[y,x][k],.55+.75*r.random(k.sum()),r.random(k.sum())*6.28].astype(np.float32)); print('trees',k.sum(),h.min(),h.max())
