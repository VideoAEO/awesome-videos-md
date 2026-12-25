"""python3 kit/matte.py <first> <last>   cut-outs for face/NNNN.jpg into matte/, and the head track for the doodle into kit_track.json"""
import onnxruntime as ort,numpy as np,os,sys,json
from PIL import Image
a,b=int(sys.argv[1]),int(sys.argv[2])
o=ort.SessionOptions();o.intra_op_num_threads=max(1,os.cpu_count()-1)
S=ort.InferenceSession('model/rvm.onnx',o,providers=['CPUExecutionProvider'])
r=[np.zeros((1,1,1,1),np.float32)]*4;os.makedirs('matte',exist_ok=True);T=[]
for i in range(max(0,a-10),b):                       # ten frames of run-up settle the model
    x=np.asarray(Image.open(f'face/{i:04d}.jpg').convert('RGB'),np.float32).transpose(2,0,1)[None]/255
    f,p,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.3],np.float32)})
    if i<a: continue
    m=p[0,0];Image.fromarray((m*255).astype(np.uint8)).save(f'matte/{i:04d}.png',compress_level=1)
    c=m[:,560:1200]>.5;y=int(np.argmax(c.sum(1)>60));xs=np.nonzero(c[y+60:y+180].any(0))[0]   # 560:1200 = columns the head stays in
    T.append((560+(xs[0]+xs[-1])/2,y,int(xs[-1]-xs[0])))
T=np.array(T,float);k=np.exp(-(np.arange(-4,5)/2)**2/2);k/=k.sum();q=np.pad(T,((4,4),(0,0)),mode='edge')
json.dump({'from':a,'track':np.stack([np.convolve(q[:,c],k,'valid') for c in range(3)],1).round(2).tolist()},open('kit_track.json','w'))
