"""The opening flight, the clouds printed on the product, and the soft skies behind it.
python3 skyfilm.py flight <out> [frames] | print <out.png> | bed <out> <n frames>"""
import sys,os,time,numpy as np; from PIL import Image,ImageFilter; from sky import *
def field(seed=11):
    rng=np.random.default_rng(seed); C=[(3.4,10,0,2.3,2.6),(-3.9,11,-.1,2.1,2.0),(8,15,0,2.8,2.2),(-8.5,17,0,3,2.6),(.6,19,0,2.6,1.4),(.1,7.3,-.9,2.5,.9),(5.2,5.8,-.7,1.3,.6),(-5.0,6.0,-.6,1.5,.9),(1.9,4.3,-.2,.75,.5),(-2.5,4.6,.2,.6,.4)]
    for i in range(26): C.append((rng.uniform(-22,22),rng.uniform(21,38),0,rng.uniform(1.4,3.2),rng.uniform(.8,2.6)))
    return Sky(C,(-25,0,-1.4),(50,42,8.2))
def save(a,p): Image.fromarray((np.clip(tone(a),0,1)*255+.5).astype('uint8')).save(p,compress_level=1)
def smooth(x): x=min(max(x,0),1); return x*x*(3-2*x)
FPS=30; FL=3.4
def cam(t):
    u=t/FL; e=smooth(u*.92)**1.15                    # a slow drift that turns into a drop
    y=.4+1.6*u+4.7*e; z=1.95+.35*smooth(u/.5)-2.25*smooth((u-.40)/.60); p=(-.15-.75*smooth((u-.4)/.5),y,z)
    pitch=.10-.30*smooth((u-.1)/.55)-.95*smooth((u-.38)/.6); return p,(p[0]+.10*(1-u)-.12*smooth((u-.4)/.5),p[1]+math.cos(pitch),p[2]+math.sin(pitch))
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='flight':
        os.makedirs(o,exist_ok=True); s=field(); fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(round(FL*FPS))
        for f in fs:
            c,l=cam(f/FPS); a=s.view(c,l,fov=66,w=1920,h=1080,roll=-.05*smooth(f/FPS/FL)); im=Image.fromarray((np.clip(tone(a),0,1)*255+.5).astype('uint8')).resize((1280,720),Image.LANCZOS); im.save(f'{o}/{f:04d}.png',compress_level=1)
    if m=='print':
        rng=np.random.default_rng(5); C=[(rng.uniform(-13,13),rng.uniform(7,30),rng.choice([-1.2,0,1.6,3.4],p=[.3,.35,.2,.15])*rng.uniform(.8,1.1),rng.uniform(1.0,2.8),rng.uniform(.25,1.0)) for _ in range(30)]
        s=Sky(C,(-17,4,-2.2),(34,30,8.6),seed=8); a=tone(s.view((0,0,1.6),(0,10,1.9),fov=50,w=1400,h=2048,haze=.03)); im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
        im=im.resize((3000,2048),Image.LANCZOS).crop((476,0,2524,2048)); b=np.asarray(im.filter(ImageFilter.GaussianBlur(9)),np.float32)/255; c=np.asarray(im.filter(ImageFilter.GaussianBlur(70)),np.float32)/255
        g=(.62*b+.38*c); k=np.clip((g[...,:1]-.34)/.58,0,1); y=np.linspace(0,1,2048)[:,None,None]
        lo=np.array([.70,.83,.94])*(1-y)+np.array([.50,.70,.89])*y; hi=np.array([.93,.96,.99]); out=lo*(1-k)+hi*k; Image.fromarray((np.clip(out,0,1)*255).astype('uint8')).save(o)
    if m=='soft':                                        # far-off clouds, out of focus, for behind the product
        rng=np.random.default_rng(21); C=[(rng.uniform(-24,24),rng.uniform(16,30),rng.choice([-2.6,-1.2,.6,2.4],p=[.4,.3,.2,.1]),rng.uniform(1.6,3.4),rng.uniform(.4,1.4)) for _ in range(26)]
        s=Sky(C,(-28,8,-3.6),(56,26,9.5),seed=4); a=tone(s.view((0,0,.8),(0,10,.9),fov=84,w=1800,h=900,haze=.02)); g=a[...,0]; g=np.clip((g-.60)/.36,0,1); yy=np.linspace(0,1,900)[:,None]; g=g*np.clip(yy*1.6,.15,1)
        im=Image.fromarray((g*255).astype('uint8')); im=Image.blend(im.filter(ImageFilter.GaussianBlur(14)),im.filter(ImageFilter.GaussianBlur(44)),.45); im.save(o)
    if m=='bed':                                         # the bank of cloud the product hangs over at the end
        os.makedirs(o,exist_ok=True); rng=np.random.default_rng(31); C=[(rng.uniform(-15,15),rng.uniform(4,34),rng.uniform(-.25,.1),rng.uniform(1.8,3.4),rng.uniform(.3,1.1)) for _ in range(46)]
        s=Sky(C,(-20,0,-1.2),(40,40,5.0),seed=6); fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(118)
        for f in fs:
            t=f/FPS; y=.5+.42*t; z=3.15-.10*t; a=s.view((0,y,z),(0,y+10,z-.75),fov=58,w=1280,h=720,haze=.05); b=Image.fromarray((np.clip(tone(a),0,1)*255+.5).astype('uint8')); g=np.asarray(b.filter(ImageFilter.GaussianBlur(2.2)),np.float32)/255; v=np.linspace(0,1,720)[:,None,None]; k=np.clip((v-.62)/.38,0,1)*.62; g=g*(1-k)+k*np.array([.95,.975,1]); g=g*.86+.14*np.array([.86,.93,1.0]); Image.fromarray((np.clip(g,0,1)*255+.5).astype('uint8')).save(f'{o}/{f:04d}.png',compress_level=1)
