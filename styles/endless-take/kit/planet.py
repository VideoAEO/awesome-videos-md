"""Draws the planet, its air, the sun, the stars and the triangle mesh for any camera. Everything in linear light."""
import numpy as np, numba as nb, cv2, os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/tex/'
W,H=1280,720
def lin(p): return (cv2.imread(D+p).astype(np.float32)/255)[...,::-1]**2.2
def mips(a,n=5):
    o=[np.ascontiguousarray(a)]
    for _ in range(n-1): o.append(np.ascontiguousarray(cv2.resize(o[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)))
    return o
_col=mips(lin('col.png')); _cl=mips(cv2.imread(D+'cloud.png',0).astype(np.float32)/255); _li=mips(np.load(D+'lights.npy').astype(np.float32)); _la=mips(cv2.imread(D+'land.png',0).astype(np.float32)/255)
@nb.njit(fastmath=True,inline='always')
def samp1(t,u,v):
    h,w=t.shape; x=u*w-.5; y=v*h-.5; x0=int(np.floor(x)); y0=int(np.floor(y)); fx=x-x0; fy=y-y0; y1=min(max(y0+1,0),h-1); y0=min(max(y0,0),h-1); x1=(x0+1)%w; x0%=w
    return (t[y0,x0]*(1-fx)+t[y0,x1]*fx)*(1-fy)+(t[y1,x0]*(1-fx)+t[y1,x1]*fx)*fy
@nb.njit(parallel=True,fastmath=True)
def _shade(out,cam,R,f,sun,rot,col,cl,li,la,night,cshift,air,AA):
    h,w=out.shape[:2]; c2=cam[0]**2+cam[1]**2+cam[2]**2
    for j in nb.prange(h):
        for i in range(w):
            r=0.;g=0.;b=0.
            for s in range(AA*AA):
                px=(i+(s%AA+.5)/AA-w/2)/f; py=-(j+(s//AA+.5)/AA-h/2)/f
                dx=R[0,0]*px+R[0,1]*py+R[0,2]; dy=R[1,0]*px+R[1,1]*py+R[1,2]; dz=R[2,0]*px+R[2,1]*py+R[2,2]
                n=1/np.sqrt(dx*dx+dy*dy+dz*dz); dx*=n;dy*=n;dz*=n
                bq=dx*cam[0]+dy*cam[1]+dz*cam[2]; disc=bq*bq-c2+1
                if disc>0 and bq<0:
                    t=-bq-np.sqrt(disc); x=cam[0]+t*dx; y=cam[1]+t*dy; z=cam[2]+t*dz
                    ndl=x*sun[0]+y*sun[1]+z*sun[2]; ndv=-(x*dx+y*dy+z*dz)
                    X=rot[0,0]*x+rot[0,1]*y+rot[0,2]*z; Y=rot[1,0]*x+rot[1,1]*y+rot[1,2]*z; Z=rot[2,0]*x+rot[2,1]*y+rot[2,2]*z
                    u=(np.arctan2(Y,X)+np.pi)/(2*np.pi); v=.5-np.arcsin(min(max(Z,-1.),1.))/np.pi
                    day=min(max(ndl*3.2+.12,0.),1.); day=day*day*(3-2*day); lam=max(ndl,0.)*1.0+.02
                    ck=samp1(cl,(u+cshift)%1.,v); sh=samp1(cl,(u+cshift+.0012)%1.,min(v+.0012,.999)); ln=samp1(la,u,v)
                    ks=1-.55*sh*(1-ck)
                    cr=samp1(col[...,0],u,v)*lam*ks*1.55;cg=samp1(col[...,1],u,v)*lam*ks*1.55;cb=samp1(col[...,2],u,v)*lam*ks*1.55
                    # sun glint on water
                    hx=sun[0]-dx;hy=sun[1]-dy;hz=sun[2]-dz; hn=1/np.sqrt(hx*hx+hy*hy+hz*hz); sp=max((x*hx+y*hy+z*hz)*hn,0.)**220*(1-ln)*(1-ck)*day*.13
                    cr+=sp;cg+=sp*.86;cb+=sp*.66
                    wm=np.exp(-max(ndl,0.)*7)              # warm light near the day/night line
                    cc=(lam*.82+.02)*day; cr=cr*(1-ck)+ck*cc;cg=cg*(1-ck)+ck*cc*(1-.30*wm);cb=cb*(1-ck)+ck*cc*(1-.52*wm)
                    nt=(1-day)*night; L=.62*samp1(li,u,v)*nt*(1-.75*ck)
                    cr+=L*1.0+nt*(.0012+.0035*ln+.0045*ck);cg+=L*.50+nt*(.0022+.0042*ln+.0055*ck);cb+=L*.17+nt*(.0055+.0055*ln+.0080*ck)
                    # air seen edge-on
                    e=(1-ndv)**3.6; sl=min(max(ndl*2.2+.42,0.),1.)**2
                    a=e*sl*air; cr+=a*.16;cg+=a*.42;cb+=a*1.15
                    hz0=sl*.045*air; cr+=hz0*.3;cg+=hz0*.55;cb+=hz0
                    r+=cr;g+=cg;b+=cb
                else:
                    # just outside the disc: thin bright shell of air
                    tm=-bq
                    if tm>0:
                        qx=cam[0]+tm*dx;qy=cam[1]+tm*dy;qz=cam[2]+tm*dz; q=np.sqrt(qx*qx+qy*qy+qz*qz); alt=q-1
                        nl=(qx*sun[0]+qy*sun[1]+qz*sun[2])/q; sl=min(max(nl*2.0+.46,0.),1.)**2; fw=max(dx*sun[0]+dy*sun[1]+dz*sun[2],0.)**24
                        a=np.exp(-alt/.0042)*1.25*sl*air*(1+3.2*fw); a2=np.exp(-alt/.016)*.13*sl*air*(1+2*fw)
                        r+=a*(.24+.55*fw)+a2*.10;g+=a*(.52+.32*fw)+a2*.34;b+=a*1.25+a2
            k=1/(AA*AA); out[j,i,0]+=r*k;out[j,i,1]+=g*k;out[j,i,2]+=b*k
def look(cam,at,up=(0,0,1),roll=0.):
    f=np.asarray(at,float)-cam; f/=np.linalg.norm(f); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
    c,s=np.cos(roll),np.sin(roll); return np.stack([c*r+s*u,-s*r+c*u,f],1)
def rotz(a,tilt=.41):
    c,s=np.cos(a),np.sin(a); Rz=np.array([[c,s,0],[-s,c,0],[0,0,1.]]); c,s=np.cos(tilt),np.sin(tilt); return Rz@np.array([[1,0,0],[0,c,s],[0,-s,c]])
_r=np.random.default_rng(8); _n=9000; _d=_r.normal(size=(_n,3)); _d/=np.linalg.norm(_d,axis=1)[:,None]
_pole=np.array([.5,.55,.67]); _pole/=np.linalg.norm(_pole); _x=_r.normal(size=(60000,3)); _x/=np.linalg.norm(_x,axis=1)[:,None]; _x-=np.outer(_x@_pole,_pole)*(1-np.abs(_r.normal(0,.16,60000)))[:,None]; _x/=np.linalg.norm(_x,axis=1)[:,None]
_d=np.vstack([_d,_x]); _b=np.r_[_r.pareto(1.9,_n)*.11+.015,_r.pareto(2.6,60000)*.013+.003].clip(0,2.2); _t=_r.random(len(_d))
_c=np.stack([.75+.45*_t,.86+.06*_t,1.2-.45*_t],1)
def stars(cam,R,f,amt=1.,w=W,h=H):
    im=np.zeros((h,w,3),np.float32); p=_d@R; ok=p[:,2]>.05; x=p[ok,0]/p[ok,2]*f+w/2-.5; y=-p[ok,1]/p[ok,2]*f+h/2-.5; b=(_b[ok]*amt)[:,None]*_c[ok]
    dv=_d[ok]; bq=dv@cam; hit=(bq<0)&(bq*bq-cam@cam+1>0); x0=np.floor(x).astype(int);y0=np.floor(y).astype(int); m=(~hit)&(x0>=0)&(y0>=0)&(x0<w-1)&(y0<h-1); x,y,x0,y0,b=x[m],y[m],x0[m],y0[m],b[m]; fx=(x-x0)[:,None];fy=(y-y0)[:,None]
    for a,bb,k in((0,0,(1-fx)*(1-fy)),(0,1,fx*(1-fy)),(1,0,(1-fx)*fy),(1,1,fx*fy)): np.add.at(im,(y0+a,x0+bb),b*k)
    return cv2.GaussianBlur(im,(0,0),.62)*1.5
def shade(im,cam,R,f,sun,rot,night=1.,cshift=0.,air=1.,AA=2,lod=None):
    if lod is None:
        d=np.linalg.norm(cam)-1; px=8192/6.283*d/f/AA; lod=int(np.clip(np.floor(np.log2(max(px,1e-3))+.35),0,4))
    _shade(im,np.asarray(cam,float),R,float(f),np.asarray(sun,float),rot,_col[lod],_cl[lod],_li[lod],_la[lod],night,cshift,air,AA); return im
def proj(p,cam,R,f,w=W,h=H):
    q=(p-cam)@R; return np.stack([q[...,0]/q[...,2]*f+w/2-.5,-q[...,1]/q[...,2]*f+h/2-.5],-1),q[...,2]
def sunflare(im,cam,R,f,sun,k,occ=True):
    p,z=proj(np.asarray(sun,float)*1e4,cam,R,f); 
    if z<0 or k<=0: return im
    h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); dx=xx-p[0];dy=yy-p[1]; r=np.hypot(dx,dy)+1e-3; th=np.arctan2(dy,dx)
    ray=(.5+.5*np.cos(th*7+.6))**9*.6+(.5+.5*np.cos(th*11+2.1))**14*.45+(.5+.5*np.cos(th*2+.25))**60*1.1
    g=26*np.exp(-(r/7.5)**2)+2.6*np.exp(-r/15)+.20*np.exp(-r/60)+.018*np.exp(-r/210)+ray*(.75*np.exp(-r/22)+.05*np.exp(-r/80))
    im+=(k*g)[...,None]*np.array([1,.90,.76],np.float32); return im
def tone(im,exp=1.):
    x=np.maximum(im*exp,0); x=x+cv2.GaussianBlur(np.minimum(np.maximum(x-.75,0),6),(0,0),3)*.22+cv2.GaussianBlur(np.minimum(np.maximum(x-.75,0),6),(0,0),14)*.10
    x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)      # filmic curve
    return np.clip(x,0,1)**(1/2.2)
_g=np.random.default_rng(3)
def save(p,im,exp=1.,grain=.010):
    x=tone(im,exp); x=x+_g.normal(0,grain,x.shape[:2])[...,None]*(.35+.65*(1-x)); cv2.imwrite(p,(np.clip(x,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,95])
