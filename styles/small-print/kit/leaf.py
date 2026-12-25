# Lifts the leaf green so it reads as living, touches nothing else. python3 leaf.py <in dir> <out dir>
import numpy as np,glob,os,sys
from PIL import Image,ImageFilter
for f in sorted(glob.glob(sys.argv[1]+'/*.jpg')):
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255
    m=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))*7,0,1)
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)[...,None]/255
    b=np.power(a,.68)*np.array([.86,1.06,.86])
    Image.fromarray((np.clip(a*(1-m)+b*m,0,1)*255).astype(np.uint8)).save(os.path.join(sys.argv[2],os.path.basename(f)),quality=95,subsampling=0)
