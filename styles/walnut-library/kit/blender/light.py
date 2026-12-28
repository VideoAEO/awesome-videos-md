"""Mix the light sets of one shot and tone-map: python light.py <dir> <shot> <out.png> base=1 desk=1 ... [exp=1] [bw=1]"""
import sys,cv2,OpenEXR,numpy as np
def load(p,full=True):
    c=OpenEXR.File(p).channels(); k='RGBA' if 'RGBA' in c else 'RGB'; x=c[k].pixels[...,:3].astype(np.float32); return cv2.resize(x,(1920,1080),interpolation=cv2.INTER_CUBIC) if full and x.shape[1]!=1920 else x
def tone(x):                       # filmic curve, then sRGB
    x=np.maximum(x,0)*.62; y=np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
    g=(y@np.float32([.3,.55,.15]))[...,None]; y=np.clip(g+(y-g)*.80,0,1)      # a little less colour, like film
    return (np.where(y<.0031308,12.92*y,1.055*np.maximum(y,1e-6)**(1/2.4)-.055)*255+.5).astype(np.uint8)
if __name__=='__main__':
    d,s,o=sys.argv[1:4]; kw=dict(a.split('=') for a in sys.argv[4:]); ex=float(kw.pop('exp',1)); bw=kw.pop('bw',0); x=0
    for g,v in kw.items(): x=x+load(f'{d}/{s}-{g}.exr')*float(v)
    x=x*ex
    if bw: x=np.repeat((x@np.float32([.30,.5,.2]))[...,None],3,2)
    cv2.imwrite(o,tone(x)[...,::-1])
