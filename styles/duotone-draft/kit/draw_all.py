"""Turn each data frame into a drawing as soon as it is finished, keep a small depth map, drop the big data frame."""
import sys,os,glob,time; from palettes import *
FN={'bd':lambda d,f:board(d),'pd':lambda d,f:loop(d),'td':wheel,'ld':None,'vd':lambda d,f:np.dstack([valley(d),np.ones((d['z'].shape[0]//2,d['z'].shape[1]//2),np.float32)])}
me,n=int(sys.argv[1]),int(sys.argv[2]); os.chdir(WORK); idle=0   # worker number, number of workers
while idle<1500:
    did=0
    for k,fn in FN.items():
        os.makedirs('fr/D'+k,exist_ok=True)
        for p in sorted(glob.glob(f'fr/{k}/*.exr')):
            f=int(os.path.basename(p)[:4]); q=f'fr/D{k}/{f:04d}.png'
            if f%n!=me or os.path.exists(q) or time.time()-os.path.getmtime(p)<4: continue
            p2=p.replace('/ld/','/ln/')
            if k=='ld' and (not os.path.exists(p2) or time.time()-os.path.getmtime(p2)<4): continue
            try: d=read(p); r=lens(d,read(p2)) if k=='ld' else fn(d,f)
            except Exception as e: print(p,repr(e),flush=True); time.sleep(3); continue
            if k in('td','ld'): np.save(q[:-4]+'.npy',cv2.resize(np.where(d['ma']>0,d['z'],60),(640,360),interpolation=cv2.INTER_NEAREST).astype(np.float16))
            if k=='ld' : np.save(q[:-4]+'g.npy',cv2.resize((d['ma']==8).astype(np.float32),(640,360),interpolation=cv2.INTER_AREA).astype(np.float16))
            cv2.imwrite(q[:-4]+'.t.png',(np.clip(r,0,1)*255+.5).astype(np.uint8)[...,[2,1,0,3]]); os.rename(q[:-4]+'.t.png',q); os.remove(p); did+=1
            if k=='ld': os.remove(p2)
    if not did: idle+=5; time.sleep(5)
    else: idle=0
