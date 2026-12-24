"""Finish the Blender frames: words on the end card, lamp bloom, light grain; then encode loops, hero and stills.
python3 comp.py frames | encode"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sheet_bg import bg,seg,ease
R=ROOT+"/"; OUT=R+"out/"; FIN=R+"fin/"; os.makedirs(FIN,exist_ok=True)
LEN=dict(A=3.0,B=3.2,C=3.4,D=2.72,E=3.4,F=3.4,G=4.0); START=dict(C=1,E=5,F=5); F=25; ORDER="ABCDFEG"
W,H=map(int,os.environ.get("TH_SIZE","1280x720").split("x")); Z=H/720      # same size as the renders
def font(s,w): return ImageFont.truetype(R+f"fonts/Manrope-{w}.ttf",s)
def words(im,t):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for txt,y,s,w,col,t0,ls in (("orrin duo",286,84,600,(22,20,30),.55,-1.5),("Two sizes. One bright idea.",400,28,500,(70,66,84),.80,0)):
        a=ease(seg(t,t0,t0+.55)); 
        if a<=0: continue
        x=104.*Z
        for ch in txt: d.text((x,Z*(y+10*(1-a))),ch,font=font(s*Z,w),fill=(*col,int(255*a))); x+=font(s*Z,w).getlength(ch)+ls*Z
    return Image.alpha_composite(im.convert("RGBA"),lay).convert("RGB")
def cut(n,k):
    """colour from the render, edge from the clean mask: the few noisy edge pixels take their colour from just inside"""
    m=Image.open(f"{OUT}{n}/f{k:04d}.png"); mk=Image.open(f"{OUT}{n}m/f{k:04d}.png").getchannel("A"); return m,mk
def lay(m,mk,back):
    al=m.getchannel("A"); solid=Image.composite(m.convert("RGB"),Image.new("RGB",m.size),al); bl=ImageFilter.GaussianBlur(1.6*Z)
    s=np.asarray(solid.filter(bl)).astype("f4"); w=np.asarray(al.filter(bl)).astype("f4")[...,None]/255; soft=s/np.maximum(w,.02)
    c=np.asarray(m.convert("RGB")).astype("f4"); keep=(np.asarray(al.filter(ImageFilter.MinFilter(3)))>250)[...,None]; c=np.where(keep,c,soft)
    a=np.asarray(mk).astype("f4")[...,None]/255*np.clip(w*12,0,1); return Image.fromarray((c*a+np.asarray(back).astype("f4")*(1-a)).clip(0,255).astype("u1"))
def frame(n,k,rng):
    t=k/F; col=tuple(round(v) for v in bg(n,t)); flat=Image.new("RGB",(W,H),col)
    if n=="A": m=Image.open(f"{OUT}A/f{k:04d}.png")
    else:
        m,mk=cut(n,k)
        if n!="G": m=lay(m,mk,flat)
    if n=="G":
        al=m.getchannel("A"); aa=np.asarray(al).astype("f4"); near=np.asarray(mk.point(lambda v:255 if v>0 else 0).filter(ImageFilter.MaxFilter(3)))>0
        M=(~near).astype("f4"); bl=lambda x: np.asarray(Image.fromarray(x.clip(0,255).astype("u1")).filter(ImageFilter.GaussianBlur(5))).astype("f4")      # the floor shadow on its own, carried in under the products
        ss=bl(aa*M)*255/np.maximum(bl(M*255),1); q=np.where(near&(np.asarray(mk)>250),0,ss).clip(0,255).astype("u1")
        flat.paste((0,0,0),(0,0),Image.fromarray(q)); solid=Image.fromarray(np.where(np.asarray(mk)>0,aa,0).astype("u1")); m.putalpha(solid); m=words(lay(m,mk,flat),t)
        v=1-ease(seg(t,0,.65)); m=Image.blend(m,Image.new("RGB",(W,H),(255,253,248)),v)      # clears from the lamp's white
    m=m.convert("RGB")
    if n=="E" and t<.55: m=Image.blend(Image.new("RGB",(W,H)),m,ease(seg(t,.16,.5)))      # comes up out of the dark
    if n=="E" and t>2.6:
        g=ease(seg(t,2.62,3.3)); s=m.resize((320,180)); a=np.asarray(s).astype("f4"); hi=np.where(a.min(2,keepdims=True)>215,a,0).astype("u1"); hi=Image.fromarray(hi)
        glow=sum(np.asarray(hi.filter(ImageFilter.GaussianBlur(r)).resize((W,H),Image.BICUBIC)).astype("f4")*w for r,w in ((4,.5),(16,.9),(48,1.8)))*np.array([1,.96,.88],"f4")
        w=np.asarray(hi).astype("f4").sum(2)[60:140,90:230]; yy,xx=np.mgrid[60:140,90:230]; tot=w.sum()+1e-3; cx,cy=((xx*w).sum()/tot*W/320,(yy*w).sum()/tot*H/180) if tot>1 else (W/2,H*.58)
        Y,X=np.mgrid[0:H,0:W].astype("f4"); d=np.hypot(X-cx,Y-cy); u=seg(t,2.78,3.36); rad=(60+1700*u**2.2)*Z; k=1/(1+np.exp((d-rad*.62)/(rad*.13+18*Z)))*ease(u*3)      # a soft disc of light that swells out of the lamp
        a=np.asarray(m).astype("f4"); a=255-(255-a)*(1-np.clip(glow*g/255,0,1)); a+=(np.array([255,253,248],"f4")-a)*k[...,None]; a+=(255-a)*ease(seg(t,3.22,3.36)); m=Image.fromarray(a.clip(0,255).astype("u1"))
    a=np.asarray(m).astype("i2")+rng.integers(-2,3,(H,W,1),dtype="i2"); return Image.fromarray(a.clip(0,255).astype("u1"))
def frames(which):
    rng=np.random.default_rng(3); i=0
    for n in ORDER:
        for k in range(START.get(n,0),round(LEN[n]*F)):
            p=f"{FIN}{i:04d}.jpg"; i+=1
            if n in which and os.path.exists(f"{OUT}{n}/f{k:04d}.png") : frame(n,k,rng).save(p,quality=97,subsampling=0)
if __name__=="__main__": frames(sys.argv[1])
