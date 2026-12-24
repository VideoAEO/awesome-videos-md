"""Pen and ink from a Blender frame's picture, depth and normals. python ink.py <in.exr> <out.png> <seed>"""
import sys,cv2,numpy as np,OpenEXR
src,out,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]); C={}
for p in OpenEXR.File(src).parts:
    for k,v in p.channels.items(): C[k.split('.',1)[1]]=np.asarray(v.pixels,np.float32)
rgb=np.clip(C['Combined'][...,:3],0,4); z=np.minimum(C['Depth.Z'],400); n=np.stack([C['Normal.'+a] for a in 'XYZ'],-1); H,W=z.shape; rng=np.random.default_rng(seed)
def noise(s,amp): g=rng.normal(0,1,(H//s+3,W//s+3)).astype(np.float32); return cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)*amp
S=2; up=lambda a,i=cv2.INTER_LINEAR: cv2.resize(a,(W*S,H*S),interpolation=i)
rgb_=cv2.GaussianBlur(rgb,(0,0),1.2); lum=np.clip(rgb_@np.float32([.25,.6,.15]),0,3); lum=lum/(lum+.35)*1.35
gx=lambda a:cv2.magnitude(cv2.Sobel(a,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(a,cv2.CV_32F,0,1,ksize=3))
nn=cv2.GaussianBlur(n,(0,0),.8); en=sum(gx(nn[...,i]) for i in range(3)); ed=gx(np.log(z+.1)); fr=int(sys.argv[4]) if len(sys.argv)>4 else 189; u_=fr/30/8.5; ch=2.3+.5*u_; pt=np.arctan2(4.75+.05*u_-ch,18.4-3.4*u_); dz=-(np.arange(H)[:,None]-H/2)/(W*30/36)*np.cos(pt)+np.sin(pt); hor=int((dz>0).sum())
exp=np.where(dz<-1e-4,ch/np.maximum(-dz,1e-4),1e9); sea=(np.arange(H)[:,None]>=hor)&(abs(np.minimum(exp,400)-z)<.05*z+.1); sea=cv2.morphologyEx(sea.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0
line=np.clip((en-1.15)/1.3,0,1)*~(z>30); line=np.maximum(line,np.clip((ed-.10)/.12,0,1)); 
line[cv2.erode(sea.astype(np.uint8),np.ones((3,3)))>0]=0; line[hor:hor+2][z[hor:hor+2]>60]=.9
red=((rgb_[...,0]>2.6*rgb_[...,1])&(z<24)&(~sea)&(np.arange(H)[:,None]<hor-30)).astype(np.float32); red=cv2.GaussianBlur(red,(0,0),1.5); line=np.maximum(line,np.clip(gx(red)*.75-.35,0,1)*(z<24))
L=up(line.astype(np.float32)); lu=up(lum.astype(np.float32)); zz=up(z.astype(np.float32)); rd=up(red); yy,xx=np.mgrid[0:H*S,0:W*S].astype(np.float32)
wx,wy=up(noise(46,1.7)),up(noise(46,1.7)); L=cv2.remap(L,xx+wx*1.6,yy+wy*1.6,cv2.INTER_LINEAR); L=np.clip(L*1.5,0,1)
def hatch(ang,gap,th,on):
    a=np.radians(ang); d=(xx*np.cos(a)+yy*np.sin(a)+wx*2.2)%gap; w=np.clip((on-lu)/on,0,1)*gap*th; return np.clip(w-abs(d-gap/2)+.6,0,1)
sm=up(sea.astype(np.float32))>.5; near=(zz<30)&~sm; sky=(zz>200)&~sm; hz=np.zeros_like(lu)
hz=np.maximum(hatch(38,9,.42,.52),hatch(-32,10,.40,.30))*near
# water: short level strokes that open up towards the horizon
sy=(yy/S-hor)/(H-hor); wat=sm; per=5+17*np.clip(sy,0,1); ph=(yy+wx*3+3*np.sin(xx*.012+yy*.05))%per; brk=up(noise(14,1.0))+np.sin(xx*.021+yy*.33)*.6; wl=np.clip(1.25-abs(ph-per/2),0,1)*(brk>.15)*wat
wn=sm&False; ph2=(yy+wx*3+4*np.sin(xx*.012+yy*.05))%22; wl2=np.clip(1.5-abs(ph2-11),0,1)*(brk>.1)*wn; hz=np.where(wn,0,hz)
cy=up(noise(120,1.0)); cl=np.clip(1.1-abs(((yy*.9+cy*46+up(noise(300,1))*30)%58)-29),0,1)*(up(noise(60,1))>.35)*sky*.55*(yy<H*S*.62)
ink=np.maximum.reduce([L,hz*.9,wl*.85,wl2*.85,cl]); grain=.90+.10*up(noise(2,.6)); ink=np.clip(ink*grain,0,1)[...,None]
paper=np.float32([246,240,226])/255*(1+.012*up(noise(1,1))[...,None]+.008*up(noise(5,1))[...,None]); pic=paper*(1-ink)+np.float32([24,30,66])/255*ink
r=np.clip(rd,0,1)[...,None]*(.80+.10*up(noise(24,1))[...,None]); pic=pic*(1-r*.86)+pic*np.float32([1.0,.36,.30])*r*.86
beamy=0; pic=cv2.resize(np.clip(pic,0,1),(W,H),interpolation=cv2.INTER_AREA); cv2.imwrite(out,(pic[...,::-1]*255).round().astype(np.uint8))
