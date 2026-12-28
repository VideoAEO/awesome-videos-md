"""sticker.py <turns dir> <out dir>: gives every object a white die-cut edge and packs its turn frames in one strip (webp)."""
import sys,glob,os
from PIL import Image,ImageFilter
from multiprocessing import Pool
A,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);NEAR=set((sys.argv[3] if len(sys.argv)>3 else '').split(','))
def go(n):
    fs=sorted(glob.glob(f'{A}/{n}_*.png'));s=512 if n in NEAR else 288;st=Image.new('RGBA',(s*len(fs),s))
    for i,f in enumerate(fs):
        im=Image.open(f).convert('RGBA');a=im.getchannel('A').point(lambda v:255 if v>90 else 0)
        # grow, then round the corners of the grown edge
        e=a.filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(5)).point(lambda v:max(0,min(255,(v-108)*12)))
        w=Image.new('RGBA',im.size,(255,255,255,0));w.putalpha(e);w.alpha_composite(im);st.paste(w.resize((s,s),Image.LANCZOS),(i*s,0))
    st.save(f'{O}/{n}.webp',quality=90,method=2);return n
if __name__=='__main__':
    ns=sorted({os.path.basename(f)[:-7] for f in glob.glob(A+'/*_16.png')})
    with Pool(2) as p:print(len(p.map(go,ns)))
