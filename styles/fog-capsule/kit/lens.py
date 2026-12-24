"""Colour-split lens edge: python3 lens.py in_dir out_dir a b. A thin band at the frame edge bends and splits into soft colour; the middle is untouched."""
import sys,os,cv2,numpy as np
i,o,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(o,exist_ok=True)
cv2.setNumThreads(1);W,H=1920,1080
y,x=np.mgrid[0:H,0:W].astype(np.float32)
ex=np.clip(1-np.minimum(x,W-1-x)/78,0,1)**1.6; ey=np.clip(1-np.minimum(y,H-1-y)/56,0,1)**1.6
sx=np.where(x<W/2,1,-1); sy=np.where(y<H/2,1,-1)
T=[[(cv2.convertMaps((x+sx*ex*k).astype(np.float32),(y+sy*ey*k*.75).astype(np.float32),cv2.CV_16SC2)) for k in ks] for ks in ((26,40,54,68),(12,22,32,42),(0,6,12,18))]
B=80
on=lambda t:(t<17.1) or (23.3<=t<24.35) or (32.3<=t<36.4)
for n in range(a,b):
    im=cv2.imread(f'{i}/{n:04d}.jpg')
    if im is None: continue
    if on(n/30):
        im=cv2.merge([(sum(cv2.remap(im[:,:,c],*m,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.uint16) for m in T[c])//4).astype(np.uint8) for c in range(3)])
    cv2.imwrite(f'{o}/{n:04d}.jpg',im,[1,95])
