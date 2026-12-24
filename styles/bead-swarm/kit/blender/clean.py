# lifts the plain product shots to near white, so they sit on the wall as clean cards
import cv2,glob,numpy as np
for p in glob.glob('../pk/*.jpg'):
    a=cv2.imread(p).astype(np.float32); w=a[:12].max(2).mean(); cv2.imwrite(p,np.clip(a*243/w,0,247).astype(np.uint8),[1,95])
