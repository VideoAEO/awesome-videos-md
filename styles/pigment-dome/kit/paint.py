"""Paints the watercolour textures and the paper, from noise only. python3 paint.py <outdir>
Each colour gives <name>.png (the paint) and <name>-m.png (R: when the paint arrives, G: where the brush runs dry, B: brush grain)."""
import numpy as np, sys, os
from scipy.ndimage import gaussian_filter as G, map_coordinates as M, zoom
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
S=1400
def fbm(r,n,base,octs=7,gain=.55):
    o=np.zeros((n,n));a=1
    for k in range(octs):
        c=int(base*2**k)+3
        g=zoom(r.random((c,c)),(n/(c-2)),order=3)[:n,:n]; o+=a*g; a*=gain
    o-=o.min(); return o/o.max()
def eq(x):
    f=np.sort(x[::7,::7].ravel()); return np.interp(x,f,np.linspace(0,1,f.size))
def warp(x,u,v,a):
    n=len(x);y,z=np.mgrid[:n,:n]; return M(x,[y+a*(u-.5),z+a*(v-.5)],order=1,mode='reflect')
def paint(a):
    name,cols,seed,out=a; r=np.random.default_rng(seed); n=S
    u,v=fbm(r,n,3),fbm(r,n,3); fu,fv=fbm(r,n,14,6,.7),fbm(r,n,14,6,.7)
    C=[np.array([int(c[i:i+2],16) for i in (1,3,5)],float) for c in cols]
    img=np.ones((n,n,3))*C[0]
    for k,c in enumerate(C[1:]*2):   # flat washes with torn edges, darker where each one dried
        f=eq(warp(warp(fbm(r,n,2.2,6,.5),u,v,420),fu,fv,90))
        t=[.52,.60,.66,.74,.72,.8,.82,.86][k%8]; w=[.012,.05,.012,.09][(k+seed)%4]
        m=np.clip((f-t)/w,0,1); d=np.clip((f-t)/.25,0,1)
        edge=np.exp(-((f-t-.012)/.014)**2)*m
        al=(m*(.55+.4*d))[...,None]
        img=img*(1-al)+c*al; img*=(1-.10*edge)[...,None]
    b=eq(warp(fbm(r,n,2,4),u,v,200)); img+=((b-.5)*26)[...,None]
    gr=G(r.normal(size=(n,n)),.9); img+=(gr/gr.std()*2.2)[...,None]
    dry=eq(warp(fbm(r,n,2,3),u,v,200)); ro=eq(warp(fbm(r,n,40,5,.75),fu,fv,40))
    # arrival time: a few drops land, each spreads outward along torn, feathery fronts
    y,x=np.mgrid[:n,:n]/n; T=np.full((n,n),9.)
    q=.9*(fbm(r,n,4,7,.6)-.5)+.22*(warp(fbm(r,n,30,5,.8),fu,fv,120)-.5)
    for i in range(5):
        an=r.random()*6.28; ra=[.05,.24,.3,.34,.38][i]; px,py=.5+ra*np.cos(an),.5+ra*np.sin(an)
        T=np.minimum(T,np.hypot(x-px,y-py)*[1,1.1,1.2,1.2,1.3][i]+[0,.1,.16,.2,.26][i])
    T=T+q*.55; ins=np.hypot(x-.5,y-.5)<.5; lo=np.percentile(T[ins],.3); hi=T[ins].max(); T=np.clip((T-lo)/(hi-lo),0,1)
    Image.fromarray(np.clip(img,0,255).astype('uint8')).save(f'{out}/{name}.png')
    Image.fromarray((np.dstack([T,dry,ro])*255).astype('uint8')).save(f'{out}/{name}-m.png')
P=[('red',['#E8402F','#D2181A','#F0705C','#E98A1E','#D81E1E'],3),
('blue',['#3D86E8','#6DB9EE','#3F63E6','#8CCDF2','#2F72DE'],8),
('gold',['#F0B31A','#DE8A10','#FBD63A','#D07F12','#F7C61E'],14),
('rose',['#D93A5E','#C21F48','#EE8CA0','#E45575','#F3B3BF'],21),
('green',['#4BA65A','#2F9A5A','#93C85A','#38A878','#B7D86A'],33),
('violet',['#8160C8','#6A4DB8','#A98BDE','#A352C0','#7476DC'],41),
('teal',['#2FA3A6','#1B8B92','#7CCFC4','#2B9ABB','#A3DDCB'],55),
('lemon',['#F2DC1C','#DCC414','#FAEB6A','#E8D030','#F7F0A0'],62),
('ash',['#A9A79F','#8E8D88','#C9C6BC','#9A9CA0','#D8D3C6'],77)]
def paper(out):
    r=np.random.default_rng(5);W,H=2200,1300;n=W
    f=eq(fbm(r,n,3,6,.6));u,v=fbm(r,n,4),fbm(r,n,4)
    s=eq(warp(fbm(r,n,5,6,.65),u,v,300))
    L=249-4*f-9*np.clip((s-.86)/.14,0,1)
    g=G(r.normal(size=(n,n)),1.1);L+=g/g.std()*1.2
    o=np.dstack([L+.5,L,L-4])[:H]
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(out+'/paper.png')
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    with ProcessPoolExecutor(4) as e:
        j=e.submit(paper,out);list(e.map(paint,[(*p,out) for p in P]));j.result()
