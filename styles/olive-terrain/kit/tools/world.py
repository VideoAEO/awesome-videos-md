"""Invent a world from public elevation data: turned, mirrored, resized patches with new coastlines.
Map plane = azimuthal equidistant, degrees from centre, x right, y up. python3 world.py <px> <out.npz>"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, sys
from scipy import ndimage as nd
R=75.0
DEM=np.load(ROOT+'/data/dem.npy',mmap_mode='r'); Z=6; Y0=6; N=64*256
PYR=[np.asarray(DEM,np.float32)]
for i in range(3): PYR.append(cv2.resize(PYR[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def dem(lat,lon,lod):
    lon=(lon+180)%360-180; f=2.0**-lod
    x=(lon+180)/360*N*f-.5; s=np.radians(np.clip(lat,-84,84))
    y=((1-np.arcsinh(np.tan(s))/np.pi)/2*N-Y0*256)*f-.5
    return cv2.remap(PYR[lod],x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
HI={}
for nm in('ice','sco'):
    d=np.load(ROOT+f'/data/{nm}.npz'); HI[nm]=(d['H'],int(d['x0']),int(d['y0']))
def demhi(lat,lon,nm):
    H,x0,y0=HI[nm]; n=256*256
    x=(lon+180)/360*n-.5-x0*256; y=(1-np.arcsinh(np.tan(np.radians(np.clip(lat,-84,84))))/np.pi)/2*n-.5-y0*256
    return cv2.remap(H,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=-2000)
def _noise():
    r=np.random.default_rng(5); n=2048; o=np.zeros((n,n),np.float32); a=1
    for k in range(7):
        m=min(n,14*2**k); o+=a*cv2.resize(r.standard_normal((m,m)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); a*=.5
    return o/2
NO=_noise()
def noise(X,Y,ox=0):
    return cv2.remap(NO,((X+R)/(2*R)*2047+ox).astype(np.float32),((R-Y)/(2*R)*2047).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# name, source, real lat, lon, target x,y, scale, turn, flip, radius (target degrees), sea shift m, vertical gain
P=[('sub','ice',64.9,-18.6, -1,3, 3.4,150,1, 12, 0,1.0),
   ('sub','sco',57.2,-4.6, 3.4,-5.6, 3.0,75,1, 9.5, -12,1.6),
   ('rust',0,56,140, 45,-4, 1.25,115,1, 36, 60,1.0),
   ('teal',0,61.2,9.5, -23,26, 1.75,205,1, 14, 230,1.0),
   ('isles',0,67,-88, -23,-4, 1.05,140,1, 15, -10,1.0),
   ('south',0,-46,-72, -19,-37, 1.5,75,1, 22, 0,1.0),
   ('north',0,-5.2,143, 10,40, 1.5,20,1, 19, 0,1.0),
   ('spit',0,78.6,17, 16,17, 1.0,30,1, 5, 0,1.0),
   ('isl2',0,-42,146.6, 14,-24, 1.3,250,1, 5, 0,1.0)]
ID=list(dict.fromkeys(p[0] for p in P))
def build(n,ext=(-R,R,-R,R)):
    X,Y=np.meshgrid(np.linspace(ext[0],ext[1],n,dtype=np.float32),np.linspace(ext[3],ext[2],n,dtype=np.float32))
    H=np.full((n,n),-4000,np.float32); I=np.zeros((n,n),np.uint8); W=noise(X,Y); dpp=(ext[1]-ext[0])/n
    for nm,src,la,lo,tx,ty,sc,rot,fl,rad,sea,vg in P:
        rr=rad*1.5
        c0=int(np.clip((tx-rr-ext[0])/dpp,0,n)); c1=int(np.clip((tx+rr-ext[0])/dpp,0,n)); r0=int(np.clip((ext[3]-ty-rr)/dpp,0,n)); r1=int(np.clip((ext[3]-ty+rr)/dpp,0,n))
        if c1<=c0 or r1<=r0: continue
        s=np.s_[r0:r1,c0:c1]; dx,dy,wob=X[s]-tx,Y[s]-ty,W[s]; D=np.hypot(dx,dy)
        u,v=dx/sc,dy/sc
        if fl: u=-u
        t=np.radians(rot); u,v=u*np.cos(t)-v*np.sin(t),u*np.sin(t)+v*np.cos(t)
        r=np.radians(np.hypot(u,v)); az=np.arctan2(u,v); l0=np.radians(la)
        lat=np.arcsin(np.clip(np.sin(l0)*np.cos(r)+np.cos(l0)*np.sin(r)*np.cos(az),-1,1))
        lon=np.radians(lo)+np.arctan2(np.sin(az)*np.sin(r)*np.cos(l0),np.cos(r)-np.sin(l0)*np.sin(lat))
        lat,lon=np.degrees(lat),np.degrees(lon)
        if src: h=demhi(lat,lon,src)
        else: h=dem(lat,lon,int(np.clip(np.floor(np.log2(max(dpp*111/sc/(2.445*np.cos(l0)),1))),0,3)))
        h=np.where(h>0,h*vg,h)-sea+wob*70*np.clip(1-np.abs(h)/600,0,1)-np.clip(np.abs(lat)-81.5,0,2)*1500
        q=np.clip((D*(1+.10*wob)-rad*.78)/(rad*.22),0,3); h=h-q*q*1500-q*250
        m=h>H[s]; H[s]=np.where(m,h,H[s]); I[s]=np.where(m,ID.index(nm)+1,I[s])
    L=H>0; px=1/dpp
    k,lab,st,_=cv2.connectedComponentsWithStats(L.astype(np.uint8),connectivity=8); H[(st[:,4]<(.17*px)**2)[lab]&L]=-15
    k,lab,st,_=cv2.connectedComponentsWithStats((H<=0).astype(np.uint8),connectivity=4); H[(st[:,4]<(.3*px)**2)[lab]&(H<=0)]=8
    return H,I,X,Y
if __name__=='__main__':
    H,I,_,_=build(int(sys.argv[1])); np.savez(sys.argv[2],H=H,I=I)
