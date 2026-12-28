# paper, black board and watercolour textures, all made from noise. python3 tex.py <outdir>
import numpy as np,sys,os
from PIL import Image
from scipy.ndimage import gaussian_filter as G, map_coordinates
o=sys.argv[1];os.makedirs(o,exist_ok=True);R=np.random.default_rng(7)
def nz(h,w,s): 
    k=max(1,int(s/3)); a=G(R.standard_normal((h//k+8,w//k+8)).astype('f4'),s/k,mode='wrap'); a=np.array(Image.fromarray(a[:h//k+2,:w//k+2]).resize((w,h),3)); return (a-a.mean())/a.std()
def fbm(h,w,s,n=5): 
    t=0
    for i in range(n): t=t+nz(h,w,max(.8,s/2**i))*.62**i
    return (t-t.mean())/t.std()
def save(a,n): Image.fromarray(np.clip(a,0,255).astype('u1')).save(f'{o}/{n}')
def mix(stops,v):
    x=[s[0] for s in stops]; return np.stack([np.interp(v,x,[s[1][c] for s in stops]) for c in range(3)],-1)
hx=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
H,W=1240,2200
# sand paper: fine fibres both ways, soft mottling, a few specks
f=nz(H,W,1)*1.5+G(R.standard_normal((H,W)),(.6,7))*7+G(R.standard_normal((H,W)),(7,.6))*5
p=np.array(hx('#DDD5C6'),'f4')[None,None]+(f*1.1+fbm(H,W,120)*2.2)[...,None]*np.array([1,1,1.05])
sp=G((R.random((H,W))>.99993).astype('f4'),.9); p-=(sp*260)[...,None]
save(p,'paper.png')
# black board
b=13+fbm(H,W,160)*2.4+G(R.standard_normal((H,W)),(1.2,60))*14+nz(H,W,1)*.9
save(np.stack([b,b,b*1.02],-1),'black.png')
# watercolour: noise warped by noise, darker where pigment pools, granulation
def wash(name,stops,h=1240,w=2200,s=190,gran=5,seed=1,edge=70,oct=6):
    global R;R=np.random.default_rng(seed)
    y,x=np.mgrid[0:h,0:w].astype('f4'); a,b=fbm(h,w,s*.8)*s*.33,fbm(h,w,s*.8)*s*.33
    v=map_coordinates(fbm(h,w,s,oct),[y+a,x+b],order=1,mode='reflect')
    e=np.abs(np.gradient(G((v>.25).astype('f4'),2.0))).sum(0)+np.abs(np.gradient(G((v>-.7).astype('f4'),2.0))).sum(0)
    t=1/(1+np.exp(-v*1.15)); c=mix(stops,t)+(nz(h,w,1.1)*gran+nz(h,w,3)*gran*.5)[...,None]-(e*edge)[...,None]
    save(c,name)
wash('ink.png',[(0,hx('#050505')),(.5,hx('#141312')),(.8,hx('#2b2927')),(1,hx('#4a4744'))],seed=3,gran=2.5,edge=0,oct=4,s=230)
wash('orange.png',[(0,hx('#F4B24A')),(.35,hx('#F78B3A')),(.65,hx('#F0602F')),(1,hx('#DE3A36'))],seed=4)
wash('yellow.png',[(0,hx('#F2E07E')),(.5,hx('#EBCB57')),(1,hx('#DEAA3C'))],seed=5,s=260)
wash('grey.png',[(0,hx('#C9C3B8')),(.5,hx('#9C978F')),(1,hx('#6B6763'))],seed=6,edge=22,oct=5)
wash('lilac.png',[(0,hx('#D9BFE8')),(.5,hx('#B58BD6')),(1,hx('#8658B4'))],seed=8)

g=235+nz(H,W,1.0)*7+G(R.standard_normal((H,W)),(.6,6))*14+G(R.standard_normal((H,W)),(6,.6))*10
save(np.repeat(g[...,None],3,-1),'grain.png')
