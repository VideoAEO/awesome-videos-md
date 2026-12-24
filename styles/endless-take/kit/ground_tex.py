"""Colour of the valley: meadow, forest, rock, snow, shore. 4096 px."""
import numpy as np, cv2, sys; sys.path.insert(0,'tools'); from noise import *; import numba as nb
h=np.load('tex/height.npy'); M=4096; S=160.; H=cv2.resize(h,(M,M),interpolation=cv2.INTER_CUBIC); gy,gx=np.gradient(H,S/(M-1)); sl=np.hypot(gx,gy)
@nb.njit(parallel=True,fastmath=True)
def nz(M):
    a=np.zeros((M,M),np.float32);b=np.zeros((M,M),np.float32)
    for j in nb.prange(M):
        for i in range(M): x=i/M*160;y=j/M*160; a[j,i]=fbm(x*.16,y*.16,3.,6);b[j,i]=fbm(x*1.7,y*1.7,8.,6,.6)
    return a,b
a,b=nz(M); st=lambda x,lo,hi:(lambda t:t*t*(3-2*t))(np.clip((x-lo)/(hi-lo),0,1)).astype(np.float32)[...,None]; C=lambda *c:np.array(c,np.float32)
cav=H-cv2.GaussianBlur(H,(0,0),9)
col=C(.085,.115,.030)*(1+.55*b[...,None])+C(.07,.045,.008)*st(a,-.1,.5)
rock=C(.155,.140,.125)*(1+.9*b[...,None])*(1+.25*np.sin(H*9+a*8))[...,None]
forest=1-st(sl+b*.5,.85,1.35); forest*=(1-st(H+a*4+b*2,6.2,8.6))*st(H,.5,.95)*st(a+b*.45,-.30,-.06)
col=col+(C(.018,.036,.013)*(1+.9*b[...,None])-col)*forest
rk=np.maximum(st(sl+b*.35,.95,1.5),st(H+a*4,8.5,11.5)); col=col+(rock-col)*rk
snow=st(H+a*3.2+b*1.4-sl*1.9-cav*2,9.2,11.0); col=col+(C(.80,.84,.92)-col)*snow
shore=1-st(H,.42,.62); col=col+(C(.20,.18,.14)*(1+.6*b[...,None])-col)*shore
cv2.imwrite('tex/ground.png',(np.clip(col,0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8))
# trees: random spots inside the forest, thinner on meadows
rng=np.random.default_rng(9); n=900000; x=rng.integers(0,M,n);y=rng.integers(0,M,n); y0=(y/M-.5)*160; X=(x/M-.5)*160; cx=9*np.sin(y0*.04+.4)+4*np.sin(y0*.093)
p=forest[y,x,0]*1.0+.03*(1-forest[y,x,0])*(1-rk[y,x,0])*(H[y,x]>.55); keep=(rng.random(n)<p)&(np.abs(X-cx)<34)&(y0>-72)&(y0<50); keep&=rng.random(n)<np.clip(1.25-np.abs(X-cx)/36,.15,1)
np.save('tex/trees.npy',np.c_[X[keep],y0[keep],H[y,x][keep],rng.random(keep.sum())*.11+.10,rng.random(keep.sum())*6.28].astype(np.float32)); print('trees',keep.sum())
