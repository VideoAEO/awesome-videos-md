"""Turns a data frame (position, normal, part number per pixel) into a two-ink technical drawing."""
import OpenEXR, numpy as np, cv2
def read(p):
    ch={}
    for part in OpenEXR.File(p,separate_channels=True).parts:
        for k,v in part.channels.items(): ch[k.replace('ViewLayer.','').replace('View Layer.','')]=np.asarray(v.pixels,np.float32)
    g=lambda n,c:np.dstack([ch[f'{n}.{q}'] for q in c]); one=lambda *n:next(v for k,v in ch.items() if any(k.startswith(x) for x in n))
    d={'pos':g('Position','XYZ'),'nor':g('Normal','XYZ'),'z':one('Depth','Z'),'ob':np.rint(one('Object Index','IndexOB')).astype(np.int32),'ma':np.rint(one('Material Index','IndexMA')).astype(np.int32)}
    for c in('UV','UVW','UVA'):
        try: d['uv']=g('UV',c); break
        except KeyError: pass
    return d
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
def edges(d,crease=.22,plane=.012,soft=(),plain=()):
    """0..1 line strength between parts, on folds and where depth jumps; plus the outer silhouette."""
    P,N,z=d['pos'],d['nor'],d['z']; lab=d['ma']*4096+d['ob']; H,W=z.shape; e=np.zeros((H,W),np.uint8); sil=np.zeros((H,W),np.uint8); bg=d['ma']==0
    for dy,dx in((0,1),(1,0)):
        a=(slice(0,H-dy),slice(0,W-dx)); b=(slice(dy,H),slice(dx,W)); zz=np.minimum(z[a],z[b]); near=(z[b]<z[a])
        idd=lab[a]!=lab[b]; dn=(1-np.einsum('ijk,ijk->ij',N[a],N[b]))>crease
        q=P[b]-P[a]; dj=np.maximum(np.abs(np.einsum('ijk,ijk->ij',q,N[a])),np.abs(np.einsum('ijk,ijk->ij',q,N[b])))>plane*zz
        for k in soft: q2=(d['ma'][a]==k)&(d['ma'][b]==k); dn&=~q2; dj&=~q2|(np.abs(z[a]-z[b])>.10*zz)      # smooth ground: only real overlaps
        m=(idd|dn|dj)&~(bg[a]&bg[b])
        for k in plain: m&=~((d['ma'][a]==k)|(d['ma'][b]==k))
        s=(bg[a]!=bg[b])|(dj&(np.abs(z[a]-z[b])>.10*zz))
        for k in plain: s&=~((d['ma'][a]==k)|(d['ma'][b]==k))
        e[a]|=(m&~near).astype(np.uint8); e[b]|=(m&near).astype(np.uint8); sil[a]|=(s&~near).astype(np.uint8); sil[b]|=(s&near).astype(np.uint8)
    return e,sil
def draw(d,pal,ink,L=(-.45,-.35,.82),bgcol=None,ao=.35,fog=None,extra=None,thick=1,keep=None,soft=(),plain=()):
    """pal: material number -> (light, dark) hex.  Returns float RGB at half the data size, and the coverage."""
    ma,N,z=d['ma'],d['nor'],d['z']; H,W=z.shape; L=np.array(L,np.float32); L/=np.linalg.norm(L)
    lut=np.ones((max(max(pal),int(ma.max()))+1,2,3),np.float32)
    for k,(a,b) in pal.items(): lut[k,0]=hexc(a); lut[k,1]=hexc(b)
    s=np.clip(N@L,-1,1); t=np.clip((s-.05)/.10,0,1)*.62+np.clip((s-.70)/.08,0,1)*.38
    if ao:
        q=cv2.resize(np.where(ma>0,z,z[ma>0].max() if (ma>0).any() else 1),(W//4,H//4),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(q,(0,0),7); o=np.clip((q-g)/(.05*g+1e-6),0,1); t=t*(1-ao*cv2.resize(o,(W,H)))
    t=t[...,None]; c=lut[ma]; col=c[:,:,1]*(1-t)+c[:,:,0]*t
    # fine shading lines in the dark parts, fixed to the sheet
    yy,xx=np.mgrid[0:H,0:W]; hat=(((xx+yy)%10)<2)&(s<.05)&(ma>0); col[hat]=col[hat]*.80+hexc(ink)*.20
    if extra is not None: col=extra(d,col)
    e,sil=edges(d,soft=soft,plain=plain)
    if thick>1: sil=cv2.dilate(sil,np.ones((thick,thick),np.uint8))
    else: sil=cv2.dilate(sil,np.ones((2,2),np.uint8))
    e=e.astype(np.float32)*.85; e=np.maximum(e,sil)[...,None]
    if fog is not None: e=e*fog(d)[...,None]
    col=col*(1-e)+hexc(ink)*e; cov=np.maximum((ma>0).astype(np.float32),sil)
    if keep is not None: cov*=keep
    rgba=np.dstack([col*cov[...,None],cov]); return cv2.resize(rgba.astype(np.float32),(W//2,H//2),interpolation=cv2.INTER_AREA)

def rings(axis,ink,every=.11,k=.35,sect=24):
    """Fine circles and spokes on glass: drawn from the 3D position, so they stay on the surface. axis(d)->(radius, angle, mask)."""
    c=hexc(ink)
    def f(d,col):
        r,a,m=axis(d); z=d['z']; px=z*.00042; w=np.abs((r/every+.5)%1-.5)*every; l=np.clip(1.4-w/px,0,1); q=np.abs((a/(2*np.pi)*sect+.5)%1-.5)/sect*2*np.pi*r; l=np.maximum(l,np.clip(1.2-q/px,0,1)*.7)*m; l=(l*k)[...,None]; return col*(1-l)+c*l
    return f
def over(a,b): return a+b*(1-a[...,3:])
