# Draws the README banner. Before running: cut five text-free 2 second shots from a finished video into seg/0 ... seg/4
# as 880x316 PNG frames at 10 fps. It writes frames to g/; turn them into a GIF with ffmpeg (palettegen + paletteuse).
import numpy as np, os, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=880,316; FPS=10; SH=1.6; TR=0.4; NS=5
ACC=(46,242,139); INK=(236,240,238)
F="/usr/share/fonts/opentype/inter/"
ft=ImageFont.truetype(F+"InterDisplay-SemiBold.otf",46)
fl=ImageFont.truetype(F+"InterDisplay-Medium.otf",25)
fw=ImageFont.truetype(F+"InterDisplay-Bold.otf",19)
fc=ImageFont.truetype(F+"Inter-Medium.otf",13)
seg=[[Image.open(p).convert("RGB") for p in sorted(glob.glob(f"seg/{i}/*.png"))] for i in range(NS)]
LINES=[[("Copy",0),("a",0),("prompt.",1)],[("Paste",0),("it",0),("into",0),("Claude.",1)],
       [("Approve",0),("the",0),("storyboard.",1)],[("Get",0),("the",0),("video.",1)],[("Free",1),("and",0),("open",0),("source.",0)]]
STEP=["Step 1","Step 2","Step 3","Step 4","MIT licence"]
ease=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def place(img,z=1.0):
    c=Image.new("RGB",(W,H),(3,6,5))
    if z!=1.0:
        w,h=int(W*z),int(H*z); img=img.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
    c.paste(img,(235,0)); return c
g=np.zeros((H,W,4),np.uint8); xs=np.linspace(0,1,W)[None,:]
g[...,3]=np.repeat(np.clip(1-(xs-0.50)/0.20,0,1)*255,H,0).astype(np.uint8); g[...,:3]=(3,6,5)
ov=Image.fromarray(g); d=ImageDraw.Draw(ov); X=48
d.ellipse((X,42,X+10,52),fill=ACC); d.text((X+19,36),"VideoAEO",font=fw,fill=(240,244,242))
tx=X; TY=84
glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
for t,c in [("awesome-",INK),("videos",ACC),("-md",INK)]:
    if c==ACC: gd.text((tx,TY),t,font=ft,fill=ACC+(140,))
    d.text((tx,TY),t,font=ft,fill=c); tx+=d.textlength(t,font=ft)
glow=glow.filter(ImageFilter.GaussianBlur(9))
LY=TY+72; CY=LY+52
def word_layer(txt,col,x,y,a,dy,bl):
    L=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(L).text((x,y+dy),txt,font=fl,fill=col+(int(255*a),))
    return L.filter(ImageFilter.GaussianBlur(bl)) if bl>0.3 else L
os.makedirs("g",exist_ok=True)
for f in glob.glob("g/*.png"): os.remove(f)
N=int(NS*SH*FPS)
for i in range(N):
    t=i/FPS; k=int(t//SH); lt=t-k*SH; fi=int(round(lt*FPS))
    a=place(seg[k][fi])
    if lt>SH-TR:   # push forward: outgoing zooms and blurs, incoming comes out of a blur
        q=ease((lt-(SH-TR))/TR)
        a=place(seg[k][fi],1+0.16*q).filter(ImageFilter.GaussianBlur(7*q))
        b=place(seg[(k+1)%NS][0]).filter(ImageFilter.GaussianBlur(7*(1-q)))
        a=Image.blend(a,b,q)
    fr=Image.alpha_composite(a.convert("RGBA"),ov); fr=Image.alpha_composite(fr,glow); fr=Image.alpha_composite(fr,ov)
    out=1-ease((lt-(SH-0.25))/0.25)          # the line leaves by fading up into a blur
    x=X
    for j,(w,acc) in enumerate(LINES[k]):
        p=ease((lt-0.07*j)/0.38)
        if p>0:
            fr=Image.alpha_composite(fr,word_layer(w,ACC if acc else (205,214,209),x,LY,p*out,int(16*(1-p))-int(10*(1-out)),5*(1-p)+4*(1-out)))
        x+=ImageDraw.Draw(fr).textlength(w+" ",font=fl)
    # chip pops in with a spring overshoot
    cp=(lt-0.30)/0.45
    if cp>0:
        s=1-np.exp(-6*cp)*np.cos(9*cp) if cp<1.5 else 1.0; s=0.82+0.18*s
        txt=STEP[k]; cw=int(ImageDraw.Draw(fr).textlength(txt,font=fc))+38; ch=28
        C=Image.new("RGBA",(cw+8,ch+8),(0,0,0,0)); cd=ImageDraw.Draw(C)
        cd.rounded_rectangle((4,4,cw+3,ch+3),14,fill=(255,255,255,26),outline=(255,255,255,80))
        cd.ellipse((15,14,22,21),fill=ACC); cd.text((30,9),txt,font=fc,fill=(220,228,224))
        C=C.resize((max(1,int(C.width*s)),max(1,int(C.height*s))),Image.LANCZOS)
        al=min(1,cp*3)*out; C.putalpha(C.getchannel("A").point(lambda v:int(v*al)))
        L=Image.new("RGBA",(W,H),(0,0,0,0)); L.paste(C,(X-4+(cw+8-C.width)//2,CY+(ch+8-C.height)//2)); fr=Image.alpha_composite(fr,L)
    fr.convert("RGB").save(f"g/{i:04d}.png")
