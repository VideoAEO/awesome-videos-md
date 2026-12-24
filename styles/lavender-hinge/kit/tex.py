"""Screen pictures: a folded-paper contour map in coral, pink and violet.  python3 tex.py <outdir>"""
import sys,os
import numpy as np
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image,ImageDraw,ImageFont
OUT=sys.argv[1] if __name__=='__main__' else '.'; HERE=os.path.dirname(os.path.abspath(__file__))
PX=200                                    # pixels per cm
def font(s,w):
    f=ImageFont.truetype(HERE+'/../fonts/Outfit.ttf',int(s)); f.set_variation_by_axes([w]); return f
def lerp(stops,t):
    t=np.clip(t,0,1); xs=[s[0] for s in stops]; return np.stack([np.interp(t,xs,[s[1][i] for s in stops]) for i in range(3)],-1)
def contour(w,h,seed,stops,bands=9,scale=.30):
    q=2; W,H=w//q,h//q; r=np.random.default_rng(seed); n=np.zeros((H,W),np.float32)
    for o,a in((scale,1),(scale*.45,.22)):
        g=gaussian_filter(r.standard_normal((int(H/40)+30,int(W/40)+30)),o*H/40,mode='wrap'); g=zoom(g,40,order=3)[600:600+H,600:600+W]; n+=a*(g-g.mean())/g.std()
    y,x=np.mgrid[0:H,0:W]/H; n+=1.1*(y-.5)-.5*(x-x.mean())
    n=(n-n.min())/(n.max()-n.min())*(bands-.4)+.2; U=4; n=np.asarray(Image.fromarray(n.astype(np.float32)).resize((W*U,H*U),3)); n=np.clip(n,0,bands); H,W=n.shape; y=(np.mgrid[0:H,0:1][0]/H).astype(np.float32)      # colour it at 4x so the sheet edges come out smooth
    k=np.minimum(np.floor(n),bands-1); f=n-k; gy,gx=np.gradient(n); gm=U*(np.hypot(gx,gy)+1e-6)
    base=lerp(stops,.58*k/bands+.42*(1-y)); d=f/gm                       # d = pixels in from the band's lower edge
    sheen=.10*np.exp(-d/70)-.0; edge=np.clip(1.6-d,0,1)*.28               # each sheet has a soft lit rim
    shade=1-.20*np.exp(-((1-f)/gm)/46)                                     # and a shadow from the sheet above
    c=base*shade[...,None]; c=c+(1-c)*(sheen+edge)[...,None]
    im=Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).resize((w,h),1); return im,n
WARM=[(0,(.42,.22,.62)),(.25,(.66,.36,.74)),(.5,(.90,.47,.62)),(.75,(.98,.66,.60)),(1,(1,.84,.76))]
COOL=[(0,(.50,.42,.86)),(.3,(.68,.58,.93)),(.55,(.86,.74,.95)),(.8,(.99,.84,.86)),(1,(1,.94,.90))]
def route(im,pts,wd):
    d=ImageDraw.Draw(im); P=np.array(pts,float); t=np.linspace(0,len(P)-1,900); from scipy.interpolate import make_interp_spline as sp
    c=sp(range(len(P)),P)(t); s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=int(s[-1]/(wd*2.6))
    for i in range(n+1):
        x,y=[np.interp(i*s[-1]/n,s,c[:,j]) for j in(0,1)]; d.ellipse((x-wd/2,y-wd/2,x+wd/2,y+wd/2),fill='white')
    for (x,y),R in((c[0],1.5),(c[-1],2.4)): d.ellipse((x-wd*R,y-wd*R,x+wd*R,y+wd*R),fill='white'); d.ellipse((x-wd*R*.5,y-wd*R*.5,x+wd*R*.5,y+wd*R*.5),fill=(120,70,170))
def aa(fn,im):
    big=im.resize((im.width*2,im.height*2),1); fn(big); return big.resize(im.size,1)
def cover(w,h,stops,seed,ink):
    im,_=contour(w,h,seed,stops)
    def ui(b):
        d=ImageDraw.Draw(b); W,H=b.size; u=W/100
        d.text((9*u,7*u),'Low Fell',font=font(8.2*u,500),fill=ink); d.text((8.4*u,14.5*u),'6.4',font=font(27*u,600),fill=ink); d.text((49*u,32*u),'km',font=font(8.2*u,500),fill=ink)
        route(b,[(.20*W,.86*H),(.36*W,.72*H),(.30*W,.58*H),(.52*W,.55*H),(.62*W,.70*H),(.80*W,.62*H),(.76*W,.44*H)],1.5*u)
    return aa(ui,im)
def inner(w,h):
    im,_=contour(w,h,31,WARM,bands=11,scale=.34)
    def ui(b):
        d=ImageDraw.Draw(b); W,H=b.size; u=H/100
        d.text((8*u,6*u),'Low Fell',font=font(5.6*u,500),fill='white'); d.text((7.6*u,11*u),'6.4 km',font=font(14*u,600),fill='white')
        route(b,[(.10*W,.84*H),(.20*W,.66*H),(.33*W,.72*H),(.44*W,.52*H),(.56*W,.60*H),(.66*W,.38*H),(.80*W,.44*H),(.88*W,.22*H)],1.25*u)
        for x,y,t in((.44,.52,'Tarn'),(.66,.38,'Old gate')):
            f=font(3*u,500); tw=d.textlength(t,font=f); X,Y=x*W+2.5*u,y*H-6.5*u; d.rounded_rectangle((X,Y,X+tw+4*u,Y+5.4*u),2.7*u,fill=(255,255,255)); d.text((X+2*u,Y+.85*u),t,font=f,fill=(94,52,140))
    return aa(ui,im)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    cover(1552,2232,WARM,4,'white').save(OUT+'/cover-plum.png'); cover(1552,2232,COOL,12,(74,48,120)).save(OUT+'/cover-mist.png'); inner(3192,2232).save(OUT+'/inner.png')
