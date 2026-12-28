# Tidy each cut-out: solid areas keep the filmed pixels, then crop to the 1480 px around the speaker
import numpy as np,os
from PIL import Image
from multiprocessing import Pool
X0,X1=200,1680   # left and right edge of the crop in your 1920 px frame
def one(f):
    c=np.asarray(Image.open('f/al/'+f)); a=np.clip((c[...,3].astype(np.float32)-14)*255/235,0,255).astype(np.uint8)
    s=np.asarray(Image.open('f/src/'+f[:-3]+'jpg')); rgb=np.where((a>250)[...,None],s,c[...,:3])
    Image.fromarray(np.dstack([rgb,a])[:,X0:X1]).save('f/fg/'+f[:-3]+'webp',quality=93)
if __name__=='__main__':
    with Pool(4) as p: p.map(one,sorted(os.listdir('f/al')),8)
