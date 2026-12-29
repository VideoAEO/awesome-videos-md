"""Cleans the cut-out: solid areas keep the filmed pixels, only the edge uses the matte. al/*.png -> cut/*.webp (x 600 to 1280). python3 cut.py"""
import os,numpy as np
from PIL import Image
os.makedirs('cut',exist_ok=True)
for f in sorted(os.listdir('al')):
    a4=np.asarray(Image.open('al/'+f)); a=np.clip((a4[...,3].astype(np.float32)-14)*255/230,0,255).astype(np.uint8); s=np.asarray(Image.open('face/'+f[:-3]+'jpg'))
    Image.fromarray(np.dstack([np.where((a>250)[...,None],s,a4[...,:3]),a])[:,600:1280]).save('cut/'+f[:-3]+'webp',quality=93,method=1)
