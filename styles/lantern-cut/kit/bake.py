"""Bakes the paper, tissue and paint textures once: python3 bake.py  -> tex/*.jpg"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
R=np.random.default_rng(11)
def noise(h,w,sy,sx):
    n=R.standard_normal((int(h/sy)+4,int(w/sx)+4)); z=zoom(n,(sy*1.0,sx*1.0),order=3)[:h,:w] if sy*sx<4000 else zoom(n,(sy,sx),order=3)[:h,:w]
    return ((z-z.mean())/z.std()).astype(np.float32)
def fbm(h,w,s,ax=1,o=4):
    a=0;k=1
    for i in range(o): a=a+k*noise(h,w,max(1.01,s/2**i),max(1.01,s*ax/2**i));k*=.55
    return a/a.std()
def crumple(h,w,n,seed,sharp=1.2):
    """folded sheet: many random creases, each side of a crease tilts a little"""
    r=np.random.default_rng(seed);H,W=h//2,w//2;y,x=np.mgrid[0:H,0:W].astype(np.float32);z=np.zeros((H,W),np.float32)
    wx=G(r.standard_normal((H,W)),30)*300;wy=G(r.standard_normal((H,W)),30)*300
    for i in range(n):
        a=r.uniform(0,np.pi);px,py=r.uniform(0,W),r.uniform(0,H);L=r.uniform(60,420)
        d=(x+wx-px)*np.cos(a)+(y+wy-py)*np.sin(a);t=-(x-px)*np.sin(a)+(y-py)*np.cos(a)
        z+=np.abs(d)*np.exp(-(t/L)**2-(d/(L*.6))**2)*r.uniform(-.5,.5)
    gy,gx=np.gradient(z);s=gx*.8+gy*.6;s=np.tanh(s*sharp);s=G(s,.8);return zoom(s,(h/H,w/W),order=1)[:h,:w]
def save(a,n,q=93): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'tex/{n}.jpg',quality=q)
H,W=1080,1920
fib=lambda h,w: G(R.standard_normal((h,w)),.7)*1.2
# grey multipliers, 255 = clear light
for i,(n,k,f) in enumerate([(90,5,3.0),(150,10,3.2),(60,3.5,2.6)]):
    c=crumple(H,W,n,20+i); g=247+c*k+fbm(H,W,160)*2.6+fib(H,W)*f
    save(np.minimum(g,255),f'paper{i+1}')
save(np.minimum(241+crumple(700,700,80,5,2)*10+fbm(700,700,60)*7.5+fib(700,700)*5.5+fbm(700,700,9)*3.7,255),'tissue')
# kraft: speckled fibres
k=fib(H,W)*9+fbm(H,W,5)*4+fbm(H,W,120)*4; sp=(G(R.random((H,W)),.8)>.66)*-22
save(np.minimum(228+k+sp,255),'kraft')
# painted water: long wet strokes
def sea(n,h,w,deep,light,seed):
    global R;R=np.random.default_rng(seed)
    a=fbm(h,w,30,5,4)*.5+fbm(h,w,8,9,3)*.3+fbm(h,w,60,1.8,4)*.75+fbm(h,w,4,2,2)*.22
    y=np.linspace(0,1,h)[:,None]; m=1/(1+np.exp(-(a*1.05+(y-.45)*1.6)));dry=np.clip(fbm(h,w,4,30,3)-1.35,0,1)*.5
    m=np.clip(m-dry,0,1)[...,None]; c=np.array(light)*(1-m)+np.array(deep)*m; c=c*(1+crumple(h,w,50,seed)[...,None]*.05)+fib(h,w)[...,None]*4
    save(c,n)
sea('sea1',620,2500,(38,92,190),(150,196,240),3)
sea('sea2',620,2500,(20,62,150),(74,140,214),4)
sea('sea3',620,2500,(10,34,88),(34,84,160),5)
