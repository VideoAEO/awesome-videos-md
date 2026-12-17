import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="styles/glass-3d/reference/stills/"  # run from the repo root; writes frames to ./f, then turn them into a GIF with ffmpeg
names=["01-card-on-ring","03-network-orb","07-figure-and-sphere","09-three-pedestals","05-ring-gate"]
W,H=1000,360; FPS=10; HOLD=1.6; TR=0.5
ACC=(46,242,139)
F="/usr/share/fonts/opentype/inter/"
ft=ImageFont.truetype(F+"InterDisplay-SemiBold.otf",54)
fs=ImageFont.truetype(F+"Inter-Medium.otf",21)
fw=ImageFont.truetype(F+"InterDisplay-Bold.otf",22)
fc=ImageFont.truetype(F+"Inter-Medium.otf",15)
src=[Image.open(R+n+".jpg").convert("RGB") for n in names]
def shot(img,p):
    # slow push: scale 1.00 -> 1.08, object centre placed at x=700
    s=1.0+0.05*p; bw=int(800*s); bh=int(bw*img.height/img.width)
    im=img.resize((bw,bh),Image.LANCZOS)
    cx=bw//2; cy=int(bh*0.52)
    x0=cx-785; y0=cy-H//2
    c=Image.new('RGB',(W,H),(3,6,5)); c.paste(im,(-x0,-y0)); return c
# static overlay
ov=Image.new("RGBA",(W,H),(0,0,0,0))
g=np.zeros((H,W,4),np.uint8)
xs=np.linspace(0,1,W)[None,:]
a=np.clip(1-(xs-0.42)/0.22,0,1)*255
g[...,3]=np.repeat(a,H,0).astype(np.uint8); g[...,0:3]=(4,8,6)
ov=Image.alpha_composite(ov,Image.fromarray(g))
d=ImageDraw.Draw(ov)
x=56
# wordmark
d.ellipse((x,50,x+12,62),fill=ACC)
d.text((x+22,43),"VideoAEO",font=fw,fill=(240,244,242))
# title
y=104
parts=[("awesome-",(236,240,238)),("videos",ACC),("-md",(236,240,238))]
tx=x
for t,c in parts:
    d.text((tx,y),t,font=ft,fill=c); tx+=d.textlength(t,font=ft)
d.text((x,y+78),"Copy a prompt. Get a video in that style.",font=fs,fill=(190,200,195))
# chip
ct="Open-source video styles for Claude"
cw=d.textlength(ct,font=fc)
d.rounded_rectangle((x,y+130,x+cw+34,y+162),16,fill=(255,255,255,22),outline=(255,255,255,70))
d.text((x+17,y+137),ct,font=fc,fill=(215,225,220))
glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
gd.text((x+d.textlength("awesome-",font=ft),y),"videos",font=ft,fill=ACC+(150,))
glow=glow.filter(ImageFilter.GaussianBlur(10))
ease=lambda t:t*t*(3-2*t)
n=len(src); per=HOLD+TR; total=n*per; frames=[]
os.makedirs("f",exist_ok=True)
for i in range(int(total*FPS)):
    t=i/FPS; k=int(t//per); lt=t-k*per
    p=lt/per
    a=shot(src[k],p)
    if lt>HOLD:
        q=ease((lt-HOLD)/TR)
        a=a.filter(ImageFilter.GaussianBlur(6*q))
        b=shot(src[(k+1)%n],(lt-per)/per).filter(ImageFilter.GaussianBlur(6*(1-q)))
        a=Image.blend(a,b,q)
    fr=a.convert("RGBA")
    fr=Image.alpha_composite(fr,ov); fr=Image.alpha_composite(fr,glow); fr=Image.alpha_composite(fr,ov)
    fr.convert("RGB").save(f"f/{i:04d}.png")
