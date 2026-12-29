"""Cuts the host out with Robust Video Matting: face/*.jpg -> al/*.png. python3 matte.py"""
import onnxruntime as ort, numpy as np, os
from PIL import Image
s=ort.InferenceSession('rvm.onnx'); r=[np.zeros((1,1,1,1),np.float32)]*4; ds=np.array([0.3],np.float32); fs=sorted(os.listdir('face')); os.makedirs('al',exist_ok=True)
for k,f in enumerate(fs[24:0:-1]+fs):   # warm up backwards so the first frames are clean
    x=np.asarray(Image.open('face/'+f)).astype(np.float32).transpose(2,0,1)[None]/255
    fg,p,*r=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':ds})
    if k<24: continue
    Image.fromarray(np.dstack([(fg[0].transpose(1,2,0)*255).clip(0,255).astype(np.uint8),(p[0,0]*255).astype(np.uint8)])).save('al/'+f[:-3]+'png',compress_level=1)
