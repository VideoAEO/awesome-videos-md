# photo -> coarse newspaper halftone (black dots on white), 45 degree screen
import sys,numpy as np
from PIL import Image,ImageOps,ImageFilter
src,out,w,h,cell=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
im=ImageOps.fit(Image.open(src).convert('L'),(w,h),Image.LANCZOS);im=ImageOps.autocontrast(im,cutoff=(2,1)).filter(ImageFilter.UnsharpMask(4,140,0))
a=np.asarray(im,np.float32)/255;a=np.clip(a**.8*.92+.06,0,1)
S=2;a=np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((w*S,h*S),Image.BICUBIC),np.float32)/255
y,x=np.mgrid[0:h*S,0:w*S].astype(np.float32);k=2*np.pi/(cell*S);u,v=(x+y)*.7071*k,(x-y)*.7071*k
t=(np.cos(u)+np.cos(v))/4+.5
o=np.clip((a-t)*6+.5,0,1)
Image.fromarray((o*225+30).astype(np.uint8)).resize((w,h),Image.LANCZOS).save(out)
