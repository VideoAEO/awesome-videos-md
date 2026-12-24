"""Crop each object to the box all its frames share, save as webp and update the size list.
python3 post.py [folder of renders]   (objects not in the folder keep their old pictures)"""
import glob,re,json,os,sys
from PIL import Image
RAW=sys.argv[1] if len(sys.argv)>1 else 'raw'
os.makedirs('tr',exist_ok=True)
D={}

for f in sorted(glob.glob(RAW+'/*.png')):
    n=re.sub(r'(_\d\d)?\.png$','',os.path.basename(f));D.setdefault(n,[]).append(f)
J=json.loads(open('tr/list.js').read()[9:-1]) if os.path.exists('tr/list.js') else {}
for n,fs in D.items():
    ims=[Image.open(f).convert('RGBA') for f in fs]
    if n=='birdbox':bb=(0,0)+ims[0].size
    else:
        bs=[i.getchannel('A').point(lambda v:255*(v>8)).getbbox() for i in ims];bb=(min(b[0] for b in bs)-2,min(b[1] for b in bs)-2,max(b[2] for b in bs)+2,max(b[3] for b in bs)+2)
    for k,i in enumerate(ims):i.crop(bb).save(f'tr/{n}_{k}.webp',quality=93,method=4)
    J[n]=[bb[2]-bb[0],bb[3]-bb[1],len(fs)]
open('tr/list.js','w').write('const TR='+json.dumps(J)+';');print(J)
