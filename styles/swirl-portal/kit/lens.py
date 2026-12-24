"""The glass window: the tiles meet, a blurred bead of the scene appears, sharpens inside a wobbling glass rim and opens to full frame.
python lens.py <stage dir> <scene dir> <outdir> <first frame of the window> [frame,frame]"""
import sys,os,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
SD,HD,OUT,F0=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); N=45; W,H=1280,720; os.makedirs(OUT,exist_ok=True)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def size(h):
    a=1-(1-min(1,h/27))**4; e=max(0,(h-29)/(N-29))**2.6; w=(150+(840-150)*a+h*1.6)*(1-e)+1420*e; hh=(150+(470-150)*a**1.25+h*.9)*(1-e)+840*e; r=(75+(96-75)*a)*(1-e)+20*e; return w/2,hh/2,r,e
def frame(h):
    img=cv2.imread(f'{HD}/{h:04d}.png').astype(np.float32)/255; sp=f'{SD}/{F0+h:04d}.png'; bg=cv2.imread(sp).astype(np.float32)/255 if os.path.exists(sp) else np.full((H,W,3),.992,np.float32)
    bw,bh,r,e=size(h); q=1-min(1,h/34); t=h/30; cx,cy=W/2,H/2; wob=(3+16*q)*(1-e)
    dx=xx-cx; dy=yy-cy; an=np.arctan2(dy/bh,dx/bw); W1=wob*(np.sin(an*2+t*5)*.6+np.sin(an*3-t*6.5+1)*.45+np.sin(an*5+t*8)*.14)
    qx=abs(dx)-(bw-r); qy=abs(dy)-(bh-r); d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r+W1   # <0 inside
    gx=cv2.Sobel(d,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(d,cv2.CV_32F,0,1,ksize=3); g=np.sqrt(gx*gx+gy*gy)+1e-6; nx,ny=gx/g,gy/g
    rim=(20+16*q)*(1-e)+1e-3; k=np.clip(1+d/rim,0,1); bend=(k**2.2)*rim*2.6          # the picture is squeezed and flipped inside the rim
    s=max(2*bw/W,2*bh/H)*1.02; sig=30*(1-sm(3,27,h))
    if sig>.4: 
        c=1/4 if sig>6 else 1; im=cv2.resize(img,None,fx=c,fy=c,interpolation=cv2.INTER_AREA) if c<1 else img; im=cv2.GaussianBlur(im,(0,0),sig*c); img=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC) if c<1 else im
    out=[]
    for ch,ab in((0,1.12),(1,1.0),(2,.88)): out.append(cv2.remap(img[...,ch],(dx-nx*bend*ab)/s+W/2,(dy-ny*bend*ab)/s+H/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101))
    pic=np.stack(out,-1); soft=1.1+15*(1-sm(0,20,h)); A=np.clip(.5-d/(2*soft),0,1); A=A*A*(3-2*A); A*=min(1,(h+1)/4)
    lit=np.clip(nx*-.55+ny*-.83,-1,1); band=np.exp(-((d+rim*.30)/(rim*.13+.6))**2); inner=np.exp(-((d+rim*.95)/(rim*.22+.6))**2); edge=np.exp(-((d+1.5)/2.2)**2); g_=(1-e)*(.35+.65*sm(6,22,h))
    pic=pic+(band*(.25+.75*np.maximum(lit,0)**1.5)*.85*g_)[...,None]*np.float32([1,.98,.95])+(inner*(.10+.5*np.maximum(-lit,0)**2)*.6*g_)[...,None]*np.float32([1,.9,.82]); pic=pic*(1-(edge*.30*g_)[...,None])
    glow=np.exp(-np.maximum(d,0)/(26+26*q))*(1-e)*.55*min(1,(h+1)/6); tint=np.stack([.98-.16*(yy/H),.80+.02*yy/H,.86+.13*(yy/H)],-1).astype(np.float32); bg=bg*(1-glow[...,None])+bg*tint*glow[...,None]
    o=bg*(1-A[...,None])+np.clip(pic,0,1)*A[...,None]; cv2.imwrite(f'{OUT}/{F0+h:04d}.png',(np.clip(o,0,1)*255+.5).astype(np.uint8)); return h
if __name__=='__main__':
    L=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(N)
    with ProcessPoolExecutor(3) as ex: list(ex.map(frame,L))
