import onnxruntime as ort, numpy as np, os
from PIL import Image
o=ort.SessionOptions(); o.intra_op_num_threads=4
s=ort.InferenceSession('rvm.onnx',o); r=[np.zeros((1,1,1,1),np.float32)]*4
ds=np.array([0.3],np.float32); fs=sorted(os.listdir('f/src'))
for k,f in enumerate(fs[24:0:-1]+fs):   # warm up backwards so the first frames are clean
    x=np.asarray(Image.open('f/src/'+f)).astype(np.float32).transpose(2,0,1)[None]/255
    fg,p,*r=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':ds})
    if k<24: continue
    a=(p[0,0]*255).astype(np.uint8); g=(fg[0].transpose(1,2,0)*255).clip(0,255).astype(np.uint8)
    Image.fromarray(np.dstack([g,a])).save('f/al/'+f[:-3]+'png',compress_level=1)
print('done')
