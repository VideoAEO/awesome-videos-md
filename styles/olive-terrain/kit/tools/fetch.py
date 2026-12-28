import concurrent.futures as c, subprocess, urllib.request as u, numpy as np, io
from PIL import Image
Z=6; Y0,Y1=6,48
H=np.zeros(((Y1-Y0)*256,64*256),np.int16)
def g(a):
    x,y=a
    for k in range(5):
        try:
            b=u.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',timeout=30).read()
            p=np.asarray(Image.open(io.BytesIO(b)).convert('RGB')).astype(np.float32)
            H[(y-Y0)*256:(y-Y0+1)*256,x*256:(x+1)*256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768; return 1
        except Exception as e: err=e
    print(a,err); return 0
with c.ThreadPoolExecutor(48) as ex: r=list(ex.map(g,[(x,y) for x in range(64) for y in range(Y0,Y1)]))
print(sum(r),len(r)); np.save('data/dem.npy',H)
import cv2
s=cv2.resize(H.astype(np.float32),None,fx=1/8,fy=1/8,interpolation=cv2.INTER_AREA)
v=np.where(s>0,120+np.clip(s/20,0,135),60+np.clip(s/100,-60,0)).astype(np.uint8); cv2.imwrite('z/world.jpg',v)
