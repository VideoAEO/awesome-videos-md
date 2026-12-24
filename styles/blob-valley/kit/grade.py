"""Final colour for the two valleys: more contrast, warmer rock, deeper sky. python3 grade.py in.png out.jpg"""
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]).astype(np.float32)/255
a=np.clip(a+.12*np.sin((a-.55)*np.pi*1.1)*.75,0,1)                       # contrast around the light mid-tones
l=a.mean(2,keepdims=True); a=l+(a-l)*1.03                                # richer colour
warm=np.clip((l-.55)*2.2,0,1)*np.clip(1-(a[...,:1]-a[...,2:])*5,0,1); a=a*(1+warm*np.array([-.045,-.005,.022],np.float32))
cv2.imwrite(sys.argv[2],(np.clip(a,0,1)*255+.5).astype(np.uint8),[1,95])
