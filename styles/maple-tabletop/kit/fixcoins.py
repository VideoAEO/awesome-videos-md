# even out the faint edge round the candle's soft shadow: python3 fixcoins.py <frames>
import sys,os,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
F=sys.argv[1]; c=np.asarray(Image.open(F+'/clean/0010.jpg')).astype(np.float32); a=np.asarray(Image.open(F+'/coins/0010.jpg')).astype(np.float32)
d=gaussian_filter(np.clip((c-a).mean(2)[::4,::4],-6,6),3); d=np.asarray(Image.fromarray(d).resize(c.shape[1::-1],Image.BILINEAR))[...,None]
os.makedirs(F+'/o-coins',exist_ok=True)
for i,f in enumerate(sorted(os.listdir(F+'/coins'))):
    im=np.asarray(Image.open(f'{F}/coins/{f}')).astype(np.float32)+d*min(1,max(0,(i-3)/7)); Image.fromarray(np.clip(im+.5,0,255).astype(np.uint8)).save(f'{F}/o-coins/{f}',quality=95)
