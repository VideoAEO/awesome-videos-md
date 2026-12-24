"""Scenes 1-3: sunrise orbit, the light edge that turns the planet into a mesh, the dive into cloud. python tools/space.py first last step"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from planet import *; import mesh; from words import *; from cloud import *
FPS=24; F=0.0
n_=lambda v:np.array(v,float)/np.linalg.norm(v)
S0,S1=n_((-.62,.80,.36)),n_((-.55,-.60,.45)); AX=n_((.45,-.35,.82)); AX2=n_((-.7,-.5,.35))
def cam(t):
    a=eio((t-3.3)/2.6)*(1-.0); p=np.array([0,-1.95+.05*t*.6,.35])*(1-a)+np.array([0,-4.6,.9])*a; at=np.array([-.62,0,.55])*(1-a)+np.array([-.75,0,.05])*a; f=900+100*a
    p=p*(1+.012*max(t-5.9,0)); d=np.clip((t-7.5)/2.35,0,1); d=d**2.3
    q=np.array([.02,-1.30,.33]); q=q/np.linalg.norm(q); r0=np.linalg.norm(p)-1; r1=.045; r=1+r0*(r1/r0)**d; m=eio(d*1.15); dirn=p/np.linalg.norm(p)*(1-m)+q*m; dirn/=np.linalg.norm(dirn); at=at*(1-m)+np.array([-.08,.12,.50])*m
    return dirn*r,at,f,.06*np.sin(t*.4)-.16*m
def sphere(c,R,f):
    xx,yy=np.meshgrid((np.arange(W)+.5-W/2)/f,-(np.arange(H)+.5-H/2)/f); d=np.stack([xx,yy,np.ones_like(xx)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); d=d@R.T; b=d@c; D_=b*b-c@c+1; t=-b-np.sqrt(np.maximum(D_,0)); return c+d*t[...,None],np.maximum(D_,0)
V1,V2=(1.0,-.35),(1.0,-.35)          # where each edge enters and leaves the side of the planet we see
def edge(t,t0,hi,lo,d=1.4): return hi+.06-(t-t0)/d*(hi-lo+.12) if t<t0+d*1.6 else -9.
def frame(t):
    c,at,f,ro=cam(t); R=look(c,at,roll=ro); rot=rotz(1.33+.022*t+.05*eio((t-7)/3)); s1=edge(t,3.8,*V1); s2=edge(t,6.5,*V2,1.2)
    use=3.7<t<7.95; day=t>6.5; im=stars(c,R,f)
    if not use: shade(im,c,R,f,S0 if t<5 else S1,rot,AA=3 if t<4 else 2)
    else:
        P_,q=sphere(c,R,f); A=im.copy(); shade(A,c,R,f,S1 if day else S0,rot); B=im; shade(B,c,R,f,S0,rot,air=.22,night=0)
        if day: k=np.clip((P_@AX2-s2)/.05,0,1)
        else: k=1-np.clip((P_@AX-s1)/.05,0,1)
        # off the disc, carry the mask outwards along the limb
        k=cv2.GaussianBlur(k.astype(np.float32),(0,0),2.5)[...,None]; im=A*k+B*(1-k)
        def g(p):
            d=p@AX; on=np.clip((d-s1)/.05,0,1); ld=np.exp(-((d-s1)/.05)**2)
            if day: d=p@AX2; on=on*(1-np.clip((d-s2)/.05,0,1)); ld=np.exp(-((d-s2)/.05)**2)
            return on,ld
        im+=mesh.draw(c,R,f,rot,g)
    k=(1-ss(3.9,5.2,t))*(.55+.45*ss(0,2.2,t)); im=sunflare(im,c,R,f,S0,k)
    if t>9.1:
        u=t-9.1; im=zoomblur(im,.12*ss(8.9,9.8,t)); c_,w_=veil(t); im=lay(im*(1-w_)+DEEP*w_,c_)
    return im
def finish(im,t):
    x=tone(im,1.); x=x+_g.normal(0,.010,x.shape[:2])[...,None]*(.35+.65*(1-x)); x=x*ss(0,.5,t)+0; x=(np.clip(x,0,1)*255+.5).astype(np.uint8)
    x=caption(x,'Somewhere, the wind\njust changed.',fade(t,.7,3.5),34,112,350); return caption(x,'Solvane felt it first.',fade(t,5.0,7.1),34,112,350)
from planet import _g
if __name__=='__main__':
    a,b,s=map(int,sys.argv[1:4]); out=sys.argv[4] if len(sys.argv)>4 else 'f/a'
    for f in range(a,b+1,s): cv2.imwrite(f'{out}{f:04d}.png',finish(frame(f/FPS),f/FPS)[...,::-1])
