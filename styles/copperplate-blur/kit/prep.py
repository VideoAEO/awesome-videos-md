# scanned plate -> clean black ink on clear. python3 prep.py   (reads eng/raw, writes tex/e)
import cv2,numpy as np,glob,os
from scipy.ndimage import gaussian_filter as G
M=dict(fox='American_Red_Fox',woodpecker='black_woodpecker',giraffe='Giraffe',badger='Badger_Meles_vulgaris',vireo='red_eyed_vireo',lark='Lark_Bunting',bunting='Bunting_Black',lory='Papuan_Lory',courlan='Courlan')
EDGE=dict(courlan=[('L',.0,2),('B',-1,2),('T',.3,2),('R',.38,2)],giraffe=[('R',.55,2),('B',-1,2),('L',-1,2)],badger=[('T',.35,2),('R',-1,.36),('R',.66,2)],lark=[('L',-1,.62),('B',-1,2),('R',.4,2)],lory=[('L',-1,.8),('B',.2,2),('R',.35,2)],fox=[('L',.45,2)])
os.makedirs('tex/e',exist_ok=True)
for k,s in M.items():
    f=[f for f in glob.glob('eng/raw/*') if s in f]
    if not f: print('no',k); continue
    a=cv2.imread(f[0],0).astype(np.float32); z=min(4,2000/max(a.shape)); a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_LANCZOS4)
    bg=cv2.resize(G(cv2.dilate(cv2.resize(a,None,fx=.2,fy=.2,interpolation=cv2.INTER_AREA),np.ones((9,9))),12),a.shape[::-1]); d=1-a/np.maximum(bg,1)
    lo,hi=.30,.62; al=np.clip((d-lo)/(hi-lo),0,1); al=al*al*(3-2*al)
    e=max(5,int(min(a.shape)*.008)); m=np.zeros_like(al); m[e:-e,e:-e]=1; al*=np.clip(G(m,e*.5)*1.6-.3,0,1)
    h,w=al.shape; Y,X=np.mgrid[0:h,0:w]; wob=G(np.random.default_rng(5).standard_normal((h//8+1,w//8+1)),4); wob=cv2.resize(wob/wob.std(),(w,h))*.018*w  # ragged fade on scenes that were printed as a rectangle
    for sd,r0,r1 in EDGE.get(k,[]):
        dist=dict(L=X,R=w-1-X,T=Y,B=h-1-Y)[sd].astype(np.float32); f=np.clip((dist-.045*w-wob)/(.05*w),0,1); u=(Y if sd in 'LR' else X)/(h if sd in 'LR' else w)
        gate=np.clip((u-r0)/.05,0,1)*np.clip((r1-u)/.05,0,1); al*=1-gate*(1-f)
    n,lab,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8)); bad=np.where(st[:,4]<40)[0]; al[np.isin(lab,bad[bad>0])]=0
    ys,xs=np.where(al>.4); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; al=al[y0:y1,x0:x1]
    A=(al*255).astype(np.uint8); cv2.imwrite(f'tex/e/{k}.png',np.dstack([np.full_like(A,26),np.full_like(A,28),np.full_like(A,31),A])); print(k,A.shape,round(z,2))
