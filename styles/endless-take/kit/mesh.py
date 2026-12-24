"""The planet as a triangle mesh: geodesic edges, corner dots and coastlines, drawn as soft vector lines."""
import numpy as np, cv2
from planet import proj, D, W, H
def geodesic(n):
    p=(1+5**.5)/2; V=np.array([[-1,p,0],[1,p,0],[-1,-p,0],[1,-p,0],[0,-1,p],[0,1,p],[0,-1,-p],[0,1,-p],[p,0,-1],[p,0,1],[-p,0,-1],[-p,0,1]],float)
    F=[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]]
    key={}; P=[]; E=set()
    def add(v):
        v=v/np.linalg.norm(v); k=tuple(np.round(v,5))
        if k not in key: key[k]=len(P); P.append(v)
        return key[k]
    for a,b,c in F:
        g={(i,j):add((V[a]*(n-i-j)+V[b]*i+V[c]*j)/n) for i in range(n+1) for j in range(n+1-i)}
        for i in range(n):
            for j in range(n-i):
                for q in((g[i,j],g[i+1,j]),(g[i,j],g[i,j+1]),(g[i+1,j],g[i,j+1])): E.add(tuple(sorted(q)))
    return np.array(P),np.array(sorted(E))
P,E=geodesic(13)
_l=cv2.GaussianBlur(cv2.resize(cv2.imread(D+'land.png',0),(3072,1536),interpolation=cv2.INTER_AREA),(0,0),1.6)
_l[:, :1]=_l[:, -1:]=0
def sph(uv): lo=uv[:,0]*2*np.pi-np.pi; la=np.pi*(.5-uv[:,1]); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1)
COAST=[sph(c[:,0,:][::2]/np.array([3072,1536])) for c in cv2.findContours((_l>127).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0] if len(c)>60]
CA=np.concatenate([c[:-1] for c in COAST]); CB=np.concatenate([c[1:] for c in COAST]); _lo=lambda q:np.abs(np.arctan2(q[:,1],q[:,0])); _k=(np.linalg.norm(CA-CB,axis=1)<.05)&~((_lo(CA)>3.135)&(_lo(CB)>3.135)); CA,CB=CA[_k],CB[_k]
SS=2
def segs(im,a,b,z,val,th):
    """im: float layer at SS size; draws segments grouped by brightness"""
    q=np.clip((val*24).astype(int),0,24)
    for k in range(1,25):
        m=q==k
        if m.any():
            pts=(np.stack([a[m],b[m]],1)*SS*16).round().astype(np.int32); lay=np.zeros(im.shape,np.uint8); cv2.polylines(lay,list(pts),False,255,th,cv2.LINE_AA,4); np.maximum(im,lay.astype(np.float32)*(k/24/255),out=im)
def draw(cam,R,f,rot,front,edge=.10,node=True,grid=.34,coast=.95):
    """front(points in space) -> 0..1 how much of the mesh is lit there, plus a bright leading edge"""
    lay=np.zeros((H*SS,W*SS),np.float32); hot=np.zeros_like(lay); inv=rot.T
    def do(a,b,g,th):
        a3=a@inv.T; b3=b@inv.T; m=(a3+b3)/2; v=cam-m; v/=np.linalg.norm(v,axis=1)[:,None]; fc=(m*v).sum(1); A,za=proj(a3,cam,R,f); B,zb=proj(b3,cam,R,f)
        ok=(fc>0.0)&(za>0)&(zb>0)&(np.abs(A)<4000).all(1)&(np.abs(B)<4000).all(1); on,lead=front(m)
        val=g*on*np.clip(fc*4+.12,0,1)*(.55+.45*np.clip(1-fc,0,1)); segs(lay,A[ok],B[ok],0,val[ok],th); hl=lead*np.clip(fc*4,0,1)*g*1.0; segs(hot,A[ok],B[ok],0,np.clip(hl[ok],0,1),th)
    do(P[E[:,0]],P[E[:,1]],grid,2); do(CA,CB,coast,2)
    if node:
        p3=P@inv.T; v=cam-p3; v/=np.linalg.norm(v,axis=1)[:,None]; fc=(p3*v).sum(1); A,z=proj(p3,cam,R,f); on,lead=front(p3)
        for q,o,l,c in zip(A,on,lead,fc):
            if c>.05 and o>.03 and 0<q[0]<W and 0<q[1]<H: cv2.circle(lay,tuple((q*SS*16).round().astype(int)),int((1.5+1.6*l)*SS*16*.62),float(min(1,.62*o*min(1,c*4)+l*.6)),-1,cv2.LINE_AA,4)
    s=lambda x:cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA); lay=s(lay);hot=s(hot)
    g=cv2.GaussianBlur(hot,(0,0),7)*2.2+cv2.GaussianBlur(hot,(0,0),2)*1.4+hot*1.6
    return lay[...,None]*np.array([.80,.90,1.05],np.float32)*.85+g[...,None]*np.array([.55,.82,1.15],np.float32)+cv2.GaussianBlur(lay,(0,0),5)[...,None]*np.array([.10,.17,.28],np.float32)
