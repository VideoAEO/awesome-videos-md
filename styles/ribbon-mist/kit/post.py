"""Film finish: bloom, a cool grade, soft vignette and fine grain. python post.py <exr or folder> <out folder>"""
import numpy as np, cv2, sys, os, glob, OpenEXR
def load(p):
    for part in OpenEXR.File(p).parts:
        for k,v in part.channels.items():
            if k in('RGB','RGBA') or 'Combined' in k: return np.nan_to_num(v.pixels[...,:3].astype(np.float32))
def finish(im,seed=0,bloom=1.):
    h,w=im.shape[:2]; s=cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA); b=np.maximum(np.minimum(s,14)-.85,0); u=w/1280
    g=sum(k*cv2.GaussianBlur(b,(0,0),r*u) for k,r in((.30,1.6),(.17,5),(.10,16),(.05,42)))*bloom; im=im+cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)
    a=im*1.02; im=np.where(a>.62,.62+.38*(1-np.exp(-(a-.62)/.38)),a); im=np.clip(im,0,1)
    y,x=np.mgrid[0:h,0:w].astype(np.float32); v=1-.30*np.clip((((x/w-.5)*1.7)**2+((y/h-.5)*1.5)**2)-.25,0,1); im=im*v[...,None]
    o=np.where(im<=.0031308,im*12.92,1.055*np.maximum(im,1e-6)**(1/2.4)-.055); l=o.mean(-1,keepdims=True); o=o+(1-l)*np.array([-.004,.004,.008],np.float32)*(l>.004); n=np.random.default_rng(seed).normal(0,1,(h,w,1)).astype(np.float32); o=o+n*(.0055+.004*(1-l)); return (np.clip(o,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    a,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); from concurrent.futures import ProcessPoolExecutor as E
    def go(p): cv2.imwrite(f'{o}/{os.path.basename(p)[:-4]}.png',finish(load(p),int(p[-8:-4]))[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,2])
    F=[p for p in sorted(glob.glob(a+'/*.exr') if os.path.isdir(a) else [a]) if os.path.getsize(p)>0 and not os.path.exists(f'{o}/{os.path.basename(p)[:-4]}.png')]
    with E(3) as ex: list(ex.map(go,F)) if len(F)>1 else [go(p) for p in F]
