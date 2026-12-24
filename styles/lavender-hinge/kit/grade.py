"""Richer colour for the valley pictures: python3 grade.py <in> <out>"""
import sys,os
import numpy as np
from PIL import Image
a,b=sys.argv[1:3]; os.makedirs(b,exist_ok=True)
for f in sorted(os.listdir(a)):
    x=np.asarray(Image.open(f'{a}/{f}').convert('RGB')).astype(np.float32)/255; h=x.shape[0]; y=np.linspace(0,1,h)[:,None]
    l=x@np.array((.3,.59,.11),np.float32); x=l[...,None]+(x-l[...,None])*1.32
    x=np.clip(x,0,1); x=x+(x*x*(3-2*x)-x)*.45
    hi=np.clip((l-.5)/.4,0,1)[...,None]; x=x*(1-hi*.16)+hi*.16*np.array((1.06,.86,.93))+hi*np.array((.03,-.03,.03))      # rose light in the sky
    Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).save(f'{b}/{f}')
