import sys,os
from rembg import remove,new_session
from PIL import Image
s=new_session('isnet-general-use'); src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
for f in sorted(os.listdir(src)):
    if os.path.exists(os.path.join(dst,f)): continue
    m=remove(Image.open(os.path.join(src,f)).convert('RGB'),session=s,only_mask=True)
    m.point(lambda v:min(255,int(v*1.7))).save(os.path.join(dst,f))
print('done')
