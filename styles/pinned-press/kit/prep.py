import sys
from PIL import Image,ImageOps,ImageEnhance
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from concurrent.futures import ProcessPoolExecutor as P
Image.MAX_IMAGE_PIXELS=None
W='src/wm/images/%s.jpg';A='src/free_art/';X='ph1/backgrounds/x %s.jpg'
fa=[l.strip() for l in open('fa.txt')]
J={'umbrella':W%'81','drops':W%'79','turbines':W%'35','hedgehog':W%'64','frost':W%'72','ship':W%'41','goose':W%'26','train':W%'47','mist':W%'55','aurora':W%'91','matter':W%'89','capy':W%'85','surf':W%'88','lynx':W%'76','heron':W%'78','pump':W%'59','mush':W%'67','snowroad':W%'75','coast':X%'Rob Bye','tulips':X%'leigh-kendell-581','dock':X%'Jonas Nilsson Lee','walrus':X%'Jay Ruzesky','fog':X%'Carmine De Fazio','pier':'ph1/backgrounds/Sunset by the Pier.jpg','cloud':fa[4],'pebbles':fa[12],'crow':fa[49],'bench':fa[17],'swan':fa[40],'puddle':fa[33],'tower':fa[29],'lavender':W%'01','frog':W%'38'}
def go(kv):
    k,p=kv;m=Image.open(p);m.draft('RGB',(2600,1800));m=ImageOps.exif_transpose(m)
    icc=m.info.get('icc_profile')
    if icc:
        import io;from PIL import ImageCms
        try:m=ImageCms.profileToProfile(m,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'),outputMode='RGB')
        except Exception:pass
    m=m.convert('RGB');s=max(2200/m.width,1240/m.height) if m.width>m.height*1.2 else 1400/m.width
    m=m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS)
    m=ImageEnhance.Color(m).enhance(.86);lut=[int(14+(x/255)**.97*236) for x in range(256)];m=m.point(lut*3)
    m.save(f'k/img/{k}.jpg',quality=90);return k,m.size,p
def tex():
    r=np.random.default_rng(4);H,Wd=1080,1920
    def out(n,base,fib,spk,cre):
        g=r.normal(0,1,(H,Wd));t=g*fib*.55+gf(g,1.1)*fib*3+gf(r.normal(0,1,(H,Wd)),60)*fib*40
        if cre:
            f=gf(r.normal(0,1,(H,Wd)),26);f/=f.std();ed=np.exp(-np.abs(f)*18);gx=gf(np.gradient(f,axis=1),2);t+=ed*cre*-.8+gx/gx.std()*cre*.8
        a=np.clip(base+t,0,255);s=gf((r.random((H,Wd))>.9994).astype(float),.8)*5;a=a*(1-np.clip(s,0,1)*spk)
        Image.fromarray(a.astype('uint8')).save(f'k/tex/{n}.png')
    out('news',236,5,.5,3);out('plain',244,2,.15,0);out('old',228,6,.7,3);out('note',238,1.6,0,4);out('card',228,5,.25,1.5)
    for i in range(4):
        g=r.normal(0,1,(540,960));g=gf(g,.6)/.45*17+128
        Image.fromarray(np.clip(g,0,255).astype('uint8')).resize((1920,1080),3).save(f'k/tex/grain{i}.png')
if __name__=='__main__':
    tex()
    with P(4) as e:
        for x in e.map(go,J.items()): print(x)
