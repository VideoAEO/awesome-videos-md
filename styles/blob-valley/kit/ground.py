"""Height maps for the two valleys. 1 unit = 1 m, camera looks along +y.
pools: white mineral terraces stepping down to us, each holding turquoise water.
flat:  a cracked salt flat with a winding channel and chalk buttes behind it."""
import numpy as np, numba as nb
from noise import *
NX,NY=1800,2400
def rows(y0,y1): return y0*(y1/y0)**np.linspace(0,1,NY)            # rows get further apart with distance
@nb.njit(parallel=True,fastmath=True)
def pools(ys,W):
    h=np.zeros((NY,NX)); w=np.zeros((NY,NX))
    for j in nb.prange(NY):
        y=ys[j]
        for i in range(NX):
            x=(i/(NX-1)-.5)*W*(y*1.0+30)
            # a bowl: low in the middle, climbing on both sides and away from us
            u=abs(x-5-.05*y)/(22+.42*y); s=.030*(y-10)+ (17 if x>5 else 13)*min(1.6,max(0.,u-.22))**1.7
            s+=3.0*fbm(x*.028,y*.034,3.,3)+1.5*fbm(x*.085,y*.10,5.,3)+.35*fbm(x*.3,y*.3,7.,2)
            s=s*(1 if y<190 else max(.0,1-(y-190)/120.))
            st=1.5; k=np.floor(s/st); f=s/st-k                      # which terrace, how far along it
            wall=min(max((f-.80)/.20,0.),1.); wall=wall*wall*(3-2*wall)
            rim=np.exp(-((f-.985)/.035)**2) + np.exp(-((f-.0)/.02)**2)*0
            b=k*st+wall*st
            lip=np.exp(-(f/.045)**2)*.17+.05*fbm(x*.9,y*.9,1.,3)     # raised lip where water would spill
            drip=.07*fbm(x*1.1,y*.5,k*3.1,3)*np.exp(-((f-.93)/.06)**2)
            basin=-.34*min(1.,max(0.,(f-.05)/.14))*min(1.,max(0.,(.84-f)/.10))
            dry=min(1.,max(0.,(fbm(x*.02+k*2.7,y*.02,8.,2)+.30)*5))  # some terraces are dry
            hh=b+lip+drip+basin*dry+.02*fbm(x*4,y*4,2.,3)
            h[j,i]=hh; w[j,i]=k*st+.02
    return h,w
@nb.njit(fastmath=True,inline='always')
def cell(x,y):
    xi=np.floor(x); yi=np.floor(y); a=9.; b=9.
    for u in range(-1,2):
        for v in range(-1,2):
            cx=xi+u; cy=yi+v; q=np.sin(cx*127.1+cy*311.7)*43758.5; r=np.sin(cx*269.5+cy*183.3)*43758.5
            d=np.hypot(cx+.5+.42*(2*(q-np.floor(q))-1)-x, cy+.5+.42*(2*(r-np.floor(r))-1)-y)
            if d<a: b=a; a=d
            elif d<b: b=d
    return b-a
BUT=np.array([[-98.,235.,34.,44.],[-150.,285.,46.,60.],[-44.,390.,20.,26.],[104.,250.,26.,34.],[142.,300.,40.,68.],[205.,330.,40.,48.],[38.,470.,26.,30.],[-250.,380.,60.,58.],[-4.,640.,40.,34.]])
@nb.njit(parallel=True,fastmath=True)
def flat(ys,W):
    h=np.zeros((NY,NX)); w=np.zeros((NY,NX))-.10
    for j in nb.prange(NY):
        y=ys[j]
        for i in range(NX):
            x=(i/(NX-1)-.5)*W*(y+30)
            c=cell(x*.17+.5*fbm(x*.1,y*.1,1.,2),y*.17+.5*fbm(x*.1,y*.1,9.,2))
            near=np.exp(-y/90.)
            g=.13*np.exp(-(c/.055)**2)*near+.05*fbm(x*1.3,y*1.3,2.,4)*near+.16*fbm(x*.05,y*.05,4.,3)
            cy=46+13*np.sin(x*.030+.6)+6*np.sin(x*.075)+ (0 if x<0 else x*.12)  # the channel winds across
            wd=8.5+3.5*np.sin(x*.05)+3*fbm(x*.06,y*.06,6.,3)
            d=(abs(y-cy)-wd)
            cy2=118+26*np.sin(x*.012+2.); d=min(d,abs(y-cy2)-(9+6*fbm(x*.03,y*.03,5.,3)))
            g-=1.0*min(1.,max(0.,(1.2-d)/3.2)); g+=.14*np.exp(-((d-2.2)/1.3)**2)
            z=g
            for q in range(BUT.shape[0]):
                bx,by,r,H=BUT[q]; ex=x-bx+.38*r*fbm(x*.022,y*.022,q*7.+3,4); ey=(y-by)*1.1+.38*r*fbm(x*.022,y*.022,q*7.+30,4); e=np.hypot(ex,ey)/r
                if e<2.2:
                    an=np.arctan2(ey,ex); cx_=np.cos(an); sy_=np.sin(an)
                    e*=1+.34*fbm(cx_*1.3+q*3,sy_*1.3,q*1.7,3)
                    gl=ridge(cx_*4.5+q,sy_*4.5,e*.35,4,.5)                 # gullies that run down the walls
                    e+=.17*(gl-.55)*min(1.,max(0.,(e-.42)*4))
                    wall=1/(1+np.exp((e-.70)*22)); ledge=1/(1+np.exp((e-.98)*20)); skirt=max(0.,1-e/1.75)**2.2
                    top=1+.10*fbm(x*.05,y*.05,q*5.,4)+.10*fbm(x*.02,y*.02,q*2.,3)
                    z=max(z,H*(wall*.62*top+ledge*.20+skirt*.26)+g+.8*fbm(x*.2,y*.2,q*2.,4)*min(1.,wall*4))
            h[j,i]=z
    return h,w
ya=rows(3.,420.); h,w=pools(ya,1.5); np.savez('tex/pools.npz',h=h.astype('f4'),w=w.astype('f4'),y=ya.astype('f4'),W=1.5); print(h.min(),h.max())
ya=rows(2.,900.); h,w=flat(ya,1.5); np.savez('tex/flat.npz',h=h.astype('f4'),w=w.astype('f4'),y=ya.astype('f4'),W=1.5); print(h.min(),h.max())
