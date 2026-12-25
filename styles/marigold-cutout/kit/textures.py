# Marigold Cutout textures. python textures.py <props dir> <out dir>
import sys,os,glob
import numpy as np
from PIL import Image,ImageFilter
SRC,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True);W,H=1920,1080
def blur(a,sx,sy):
    im=Image.fromarray(a.astype(np.float32),'F');w,h=im.size
    return np.asarray(im.resize((max(2,int(w/sx)),max(2,int(h/sy))),Image.BOX).resize((w,h),Image.BICUBIC),np.float32)
def norm(a): return (a-a.mean())/(a.std()+1e-6)
def streak(r,ang,l,t):
    n=r.random((2300,2300)).astype(np.float32);n=norm(blur(n,l,t))+.45*norm(blur(r.random((2300,2300)).astype(np.float32),l*.7,2.2))
    a=np.asarray(Image.fromarray(n,'F').rotate(ang,Image.BILINEAR));y,x=(2300-H)//2,(2300-W)//2;return norm(a[y:y+H,x:x+W])
def stage(name,base,light,dark,angs,k=1,n=3):
    r=np.random.default_rng(abs(hash(name))%999 if 0 else sum(map(ord,name)))
    for i in range(n):
        out=np.full((H,W,3),base,np.float32)
        for j,(a,l,t) in enumerate(angs):
            s=streak(r,a+r.uniform(-4,4),l,t);patch=norm(blur(r.integers(0,255,(H,W)).astype(np.float32),260,150))
            m=np.clip((s*.5+patch*1.1-.75)*2.2,0,1)[...,None]*k;c=np.array(light if j%2==0 else dark,np.float32);out=out*(1-m*.55)+c*m*.55
        out+=(norm(r.normal(size=(H,W)))*1.6)[...,None];Image.fromarray(np.uint8(np.clip(out,0,255))).save(f'{OUT}/{name}{i}.jpg',quality=92)
stage('gold',(249,197,33),(255,214,82),(243,180,14),[(82,420,11),(74,520,16),(24,300,9)])
stage('cobalt',(84,82,250),(112,112,255),(66,62,236),[(89,460,14),(3,380,18),(88,300,10)],1.1)
stage('coral',(250,124,112),(255,150,137),(240,104,96),[(20,460,12),(26,380,16)])
stage('chalk',(238,236,231),(244,243,240),(230,227,220),[(30,400,14)],.5,1)
# night: near-black with dusty violet cloud and small stars
r=np.random.default_rng(5);o=np.zeros((H,W,3),np.float32)+np.array([12,10,22]);cl=norm(blur(r.integers(0,255,(H,W)).astype(np.float32),330,210))+.6*norm(blur(r.integers(0,255,(H,W)).astype(np.float32),90,70))
yy=(np.arange(H)[:,None]-540)/420+(np.arange(W)[None]-960)/1500;m=np.clip(cl*.35-yy**2*.5+.35,0,1)[...,None];g=np.random.default_rng(1).random((H,W,1));o=o*(1-m)+m*(np.array([72,52,132])*(.55+.45*(g>.35)));im=Image.fromarray(np.uint8(o))
a=np.asarray(im).astype(np.float32)
for _ in range(620):
    x,y=r.integers(6,W-6),r.integers(6,H-6);s=r.choice([.7,1,1.4,2.2],p=[.5,.3,.15,.05]);R=6;gy,gx=np.mgrid[-R:R+1,-R:R+1];k=np.exp(-(gx**2+gy**2)/(2*s*s))[...,None]*r.uniform(.4,1);a[y-R:y+R+1,x-R:x+R+1]=a[y-R:y+R+1,x-R:x+R+1]*(1-k)+255*k
Image.fromarray(np.uint8(a)).save(f'{OUT}/night0.jpg',quality=93)
# paper: warm card face, and the grey fibre that shows on a torn edge
r=np.random.default_rng(9);S=1400
fine=norm(r.normal(size=(S,S)));soft=norm(blur(r.integers(0,255,(S,S)).astype(np.float32),9,7));big=norm(blur(r.integers(0,255,(S,S)).astype(np.float32),260,220));fib=norm(blur(r.integers(0,255,(S,S)).astype(np.float32),26,3))
v=(fine*2+soft*2.6+big*3+fib*1.6)[...,None];sp=(r.random((S,S,1))>.9985)*-34
Image.fromarray(np.uint8(np.clip(np.array([240,220,203])+v+sp,0,255))).save(f'{OUT}/paper.jpg',quality=93)
Image.fromarray(np.uint8(np.clip(np.array([203,196,187])+(fine*4+soft*7+fib*8+big*5)[...,None],0,255))).save(f'{OUT}/fibre.jpg',quality=93)
# dry brush mask (white where ink lands), used in Dot's clothes
b=norm(blur(r.integers(0,255,(700,700)).astype(np.float32),70,3))+norm(blur(r.integers(0,255,(700,700)).astype(np.float32),14,5))*.7+norm(r.normal(size=(700,700)))*.35
gr=np.linspace(2.4,-2.2,700)[:,None];A=np.uint8(np.clip((b+gr)*160+90,0,255));Image.merge('LA',(Image.new('L',(700,700),0),Image.fromarray(A))).save(f'{OUT}/brush.png')
# props: hard contrast, coarse grain, trimmed
for f in glob.glob(f'{SRC}/*.png'):
    im=Image.open(f).convert('RGBA');im=im.crop(im.getchannel('A').point(lambda x:255*(x>8)).getbbox());a=np.asarray(im,np.float32);l=a[...,:3].mean(2)/255
    l=np.clip((l-.08)/.86,0,1);l=l*l*(3-2*l)*.75+l*.25;h,w=l.shape;rr=np.random.default_rng(3)
    n=np.asarray(Image.fromarray(np.uint8(rr.integers(0,255,(int(h/1.5)+1,int(w/1.5)+1)))).resize((w,h),Image.BICUBIC),np.float32)/255-.5
    l=np.clip(l+n*.42*(1-abs(l-.5)*.9),0,1)*238+8;Image.merge('LA',(Image.fromarray(np.uint8(l)),Image.fromarray(np.uint8(a[...,3])))).save(f'{OUT}/{os.path.basename(f)}')
