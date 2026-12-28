# python room_pictures.py <exr dir> <out dir>    turns the Blender renders into the pictures the page uses
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'blender')); from light import load,tone
d,o=sys.argv[1:3]; os.makedirs(o+'/lit',exist_ok=True); J=[1,95]
def glow(x):                                            # soft bloom round the lamps
    s=cv2.resize(np.maximum(x-1.1,0),(480,270),interpolation=cv2.INTER_AREA); s=np.minimum(s,6); return x+cv2.resize(cv2.GaussianBlur(s,(0,0),16)*.10+cv2.GaussianBlur(s,(0,0),5)*.05,(1920,1080))
def save(n,x): cv2.imwrite(f'{o}/{n}.jpg',tone(x)[...,::-1],J)
have=lambda n:os.path.exists(f'{d}/{n}.exr')
for s in('wall','near'):
    if have(s+'-all'): save(s,glow(load(f"{d}/{s}-all.exr"))*.5)
for s,e in(('clock',1.5),('desk',1.05),('chair',2.1)):
    if have(s+'-all'): x=glow(load(f'{d}/{s}-all.exr'))*e; x=np.repeat((x@np.float32([.35,.45,.2]))[...,None],3,2); save(s+'-bw',x)
if have('wide-mask'):
    L={g:load(f'{d}/wide-{g}.exr') for g in('base','desk','shelf','lamp','top')}
    m=np.clip(load(f'{d}/wide-mask.exr')[...,0],0,1); cv2.imwrite(o+'/front.png',np.dstack([np.full(m.shape+(3,),255,np.uint8),(m*255).astype(np.uint8)]))
    ON={'desk':.48,'shelf':1.04,'lamp':1.76,'top':2.32}; last=None        # one lamp per word
    for i in range(110):
        t=i/25; k={g:float(np.clip((t-a+.04)/.16,0,1))**.7*(1+.18*np.exp(-max(0,t-a-.12)*9)*(t>a+.1)) for g,a in ON.items()}; key=tuple(round(v,3) for v in k.values())
        if key!=last: x=L['base']*1.0+sum(L[g]*v for g,v in k.items() if v>0); im=tone(glow(x)); last=key
        cv2.imwrite(f'{o}/lit/{i:04d}.jpg',im[...,::-1],J)
