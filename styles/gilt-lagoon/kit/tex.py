"""Board texture for the made-up module: colour mask, gold mask and height, drawn in Python. python3 tex.py <outdir>"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=sys.argv[1]; N=4096; R=.74                       # the square covers -R..R in module units
P=lambda x,y:((x/R*.5+.5)*N,(.5-y/R*.5)*N); S=N/(2*R); random.seed(4)
gold=Image.new('L',(N,N),0); tr=Image.new('L',(N,N),0); silk=Image.new('L',(N,N),0); g,t,k=map(ImageDraw.Draw,(gold,tr,silk))
pol=lambda r,a:(r*math.cos(a),r*math.sin(a))
def disc(d,x,y,r,f=255): cx,cy=P(x,y); q=r*S; d.ellipse([cx-q,cy-q,cx+q,cy+q],fill=f)
def arc(d,r,a0,a1,w,f=255):
    n=max(3,int(abs(a1-a0)*r*S/14)); pts=[P(*pol(r,a0+(a1-a0)*i/n)) for i in range(n+1)]; d.line(pts,fill=f,width=max(1,int(w*S)),joint='curve')
def line(d,pts,w,f=255): d.line([P(*p) for p in pts],fill=f,width=max(1,int(w*S)),joint='curve')
# fan-out traces: from pads at the middle ring to the rim, each with two bends
for i in range(168):
    a=i/168*2*math.pi; b=a+.10*math.sin(a*4); r1=.505+.012*(i%3)
    line(t,[pol(.45,a),pol(.47,a)],.0032); arc(t,.47+.0045*(i%7),a,b,.0032); line(t,[pol(.47+.0045*(i%7),b),pol(r1+.02,b)],.0032); line(t,[pol(r1+.02,b),pol(.60+.02*(i%4),b+.05)],.0032); disc(g,*pol(.60+.02*(i%4),b+.05),.0042); disc(t,*pol(.60+.02*(i%4),b+.05),.0065)
for i in range(96):
    a=i/96*2*math.pi; line(g,[pol(.462,a),pol(.482,a)],.006)
for r in(.700,.708): arc(t,r,0,2*math.pi,.0022)
arc(g,.722,0,2*math.pi,.012)
for c in(math.pi/2,-math.pi/2):                       # pad fields under the two arc clamps
    for q in range(5):
        for j in range(44):
            a=c+(j-21.5)*.026; x,y=pol(.505+.030*q,a); disc(g,x,y,.0085); disc(t,x,y,.0115)
for s in(0,math.pi):                                 # combs left and right
    for j in range(26):
        a=s+(j-12.5)*.0165; line(g,[pol(.52,a),pol(.575,a)],.0045)
    arc(g,.585,s-.21,s+.21,.008); arc(g,.51,s-.21,s+.21,.006)
for q in range(9): arc(t,.06+.034*q,0,2*math.pi,.0022)                 # middle of the board: rings, spokes and landing pads for the coil
for i in range(48): a=i/48*2*math.pi; line(t,[pol(.10+.05*(i%3),a),pol(.40,a)],.0022); disc(g,*pol(.40,a),.0075); disc(g,*pol(.205+.034*(i%4),a),.0052)
for i in range(6): a=i/6*2*math.pi+.26; disc(g,*pol(.335,a),.020); disc(t,*pol(.335,a),.027)
arc(g,.052,0,2*math.pi,.016)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',int(.021*S))
def put(x,y,s,rot):
    w=int(F.getlength(s))+8; im=Image.new('L',(w,int(.03*S)),0); ImageDraw.Draw(im).text((4,0),s,font=F,fill=255); im=im.rotate(rot,expand=True); cx,cy=P(x,y); silk.paste(im,(int(cx-im.width/2),int(cy-im.height/2)),im)
for a,s in((38,'REV C'),(142,'SN 0317'),(218,'11 000 M'),(322,'LOT 26-12')): r=math.radians(a); put(*pol(.645,r),s,a-90 if a<180 else a+90)
gold.save(f'{OUT}/gold.png'); tr=tr.filter(ImageFilter.GaussianBlur(.8)); tr.save(f'{OUT}/trace.png'); silk.save(f'{OUT}/silk.png')
h=np.maximum(np.asarray(gold)*.9,np.asarray(tr)*.6).astype('uint8'); Image.fromarray(h).filter(ImageFilter.GaussianBlur(1.6)).save(f'{OUT}/height.png')
