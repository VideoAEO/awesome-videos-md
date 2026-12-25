# flat artwork -> photographed paper: fibre grain, uneven ink, crease, soft edges
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
import os
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/art/';rng=np.random.default_rng(3)
def noise(h,w,s):
    n=rng.integers(0,256,(h//s+2,w//s+2),np.uint8);return np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC),np.float32)/255-.5
def fibre(h,w): return noise(h,w,2)*.5+noise(h,w,5)*.35+noise(h,w,60)*.5+noise(h,w,400)*.7
def ink(raw,paper,inkc,name,amt=11,soft=.9,wear=.16,crease=()):
    im=Image.open(A+raw).convert('RGB').filter(ImageFilter.GaussianBlur(soft));a=np.asarray(im,np.float32)/255;h,w=a.shape[:2]
    f=fibre(h,w);cov=np.clip((1-a)*(1-wear*(noise(h,w,3)+.5)-.1*(noise(h,w,40)+.5))[...,None],0,1)
    p=np.array(paper,np.float32);k=np.array(inkc,np.float32);o=p+f[...,None]*amt
    for ax,pos in crease:
        g=np.arange(w if ax=='x' else h,dtype=np.float32)-pos;c=-20*np.exp(-(g/5)**2)+11*np.exp(-((g-13)/9)**2)-7*np.exp(-(np.abs(g)/90));o+= (c[None,:,None] if ax=='x' else c[:,None,None])
    o=o*(1-cov)+(k+f[...,None]*9)*cov
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(A+name,quality=95)
ink('news-raw.png',(205,203,193),(44,43,41),'news.jpg',crease=[('y',1290),('x',1722)])
ink('note-raw.png',(214,211,200),(40,40,48),'note.jpg',crease=[('y',1130)])
# scanned page: whiter, speckled, keeps yellow search hits
a=np.asarray(Image.open(A+'arch-raw.png').convert('RGB').filter(ImageFilter.GaussianBlur(.8)),np.float32);h,w=a.shape[:2]
o=a*.90+14+fibre(h,w)[...,None]*13;sp=(rng.random((h,w))>.9993).astype(np.uint8)*255;sp=np.asarray(Image.fromarray(sp).filter(ImageFilter.GaussianBlur(1.1)),np.float32)[...,None];o-=sp*2.2
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(A+'arch.jpg',quality=94)
# manila folder, keeps alpha
im=Image.open(A+'folder-raw.png').convert('RGBA');a=np.asarray(im,np.float32);h,w=a.shape[:2];f=fibre(h,w);sh=np.linspace(6,-8,h)[:,None]
rgb=a[...,:3]+(f*20+sh)[...,None];d=np.abs(np.arange(h)-1330.);rgb-=(9*np.exp(-(d/4)**2))[:,None,None]
Image.fromarray(np.dstack([np.clip(rgb,0,255),a[...,3]]).astype(np.uint8)).save(A+'folder.png')
# ruled notebook sheet on a pale desk (3000 x 2200): gutter left, page edge right
W,H=3000,2200;P=2560
o=np.zeros((H,W,3),np.float32)+np.array((214,212,204));o+=fibre(H,W)[...,None]*9
im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
for y in range(210,H,92): d.line([(0,y),(P,y)],fill=150,width=3)
l=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),np.float32)/255*(.75+.5*(noise(H,W,6)+.5));o=o*(1-l[...,None])+np.array((112,150,176))*l[...,None]
im=Image.new('L',(W,H),0);ImageDraw.Draw(im).line([(330,0),(330,H)],fill=130,width=3);l=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),np.float32)/255;o=o*(1-l[...,None])+np.array((205,120,120))*l[...,None]
x=np.arange(W,dtype=np.float32);o*=(1-.38*np.exp(-x/70))[None,:,None]
desk=np.zeros((H,W,3),np.float32)+np.array((205,208,202))+noise(H,W,300)[...,None]*8+noise(H,W,2)[...,None]*4
e=P+noise(H,W,500)[:,0]*10;m=np.clip(x[None,:]-e[:,None],0,1)[...,None];s=(1-.42*np.exp(-np.clip(x[None,:]-e[:,None],0,None)/26))[...,None]
o=o*(1-m)+desk*s*m
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(A+'book.jpg',quality=94)
D=np.zeros((1200,2000,3),np.float32)+np.array((207,210,203))+noise(1200,2000,400)[...,None]*14+noise(1200,2000,2)[...,None]*5
Image.fromarray(np.clip(D,0,255).astype(np.uint8)).save(A+'desk.jpg',quality=93)
