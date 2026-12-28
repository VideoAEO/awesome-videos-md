"""The same made-up world as an 1880s printed chart. Writes data/old.png (68 x 68 degrees)."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, sys
import world as w
from PIL import Image, ImageDraw, ImageFont
n=4080; E=34; H,I,X,Y=w.build(n,(-E,E,-E,E)); px=n/(2*E); r=np.random.default_rng(4)
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
L=(H>0).astype(np.uint8); D=cv2.distanceTransform(1-L,cv2.DIST_L2,5)/px; Di=cv2.distanceTransform(L,cv2.DIST_L2,5)/px
o=np.zeros((n,n,3),np.float32); o[:]=(206,214,204)
deep=np.clip(B(np.clip(-H,0,4000),40)/4000,0,1)[...,None]; o+=deep*np.array([-4,-22,-34],np.float32)
# water lines that thin out from the coast
for k in range(9):
    d=.10+.115*k+.006*k*k; a=np.clip(1-np.abs(D-d)*px/1.25,0,1)*(1-k/11)*(L==0); o-=a[...,None]*np.array([40,78,104],np.float32)*.75
wash=[(150,196,214),(128,170,206),(168,184,160),(170,196,196),(140,182,186),(150,178,206),(170,196,206),(170,196,206)]
for i in range(8):
    m=(I==i+1)&(L>0); o[m]=np.array(wash[i],np.float32)
edge=np.exp(-(Di/.28)**2)*L; o-=edge[...,None]*np.array([64,58,16],np.float32)
# hachures: short pen strokes that run downhill
hb=B(np.clip(H,0,None),2.2); gx=cv2.Sobel(hb,cv2.CV_32F,1,0,scale=.125)*px; gy=cv2.Sobel(hb,cv2.CV_32F,0,1,scale=.125)*px; sl=np.hypot(gx,gy)
ink=np.zeros((n,n),np.uint8); ys,xs=np.where((sl>900)&(L>0)); p=r.permutation(len(ys))[:230000]
for y,x in zip(ys[p],xs[p]):
    s=sl[y,x]; ln=min(9,2.5+s/900); u,v=gx[y,x]/s,gy[y,x]/s
    if u*.6+v*.8>-.25 or s>4200: cv2.line(ink,(int((x-u*ln)*8),int((y-v*ln)*8)),(int((x+u*ln)*8),int((y+v*ln)*8)),170,1,cv2.LINE_AA,3)
o-=(ink.astype(np.float32)/255)[...,None]*(o-np.array([34,48,74],np.float32))*.8
coast=np.clip(1-np.abs(D-.0)*px/1.5,0,1)*(D<.05)*(L==0); o+=(np.array([48,52,66],np.float32)-o)*np.clip(coast,0,1)[...,None]*.85
im=Image.fromarray(np.clip(o[...,::-1],0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA')
P=(6.2,-.7); q=lambda x,y:((x+E)*px,(E-y)*px)
for rr in range(6,60,6): c=q(*P); d.ellipse([c[0]-rr*px,c[1]-rr*px,c[0]+rr*px,c[1]+rr*px],outline=(60,70,86,90),width=2)
for a in range(0,360,15): c=q(*P); t=np.radians(a); d.line([c[0]+np.cos(t)*6*px,c[1]+np.sin(t)*6*px,c[0]+np.cos(t)*70*px,c[1]+np.sin(t)*70*px],fill=(60,70,86,80),width=2)
F=lambda s:ImageFont.truetype(ROOT+'/fonts/IMFell.ttf',s)
def arc(t,rad,a0,step,s,al=215):
    for i,ch in enumerate(t):
        a=np.radians(a0+i*step); g=Image.new('RGBA',(s*2,s*2)); ImageDraw.Draw(g).text((s,s),ch,font=F(s),fill=(46,44,48,al),anchor='mm'); g=g.rotate(90-(a0+i*step)-180 if False else (a0+i*step)-90,Image.BICUBIC)
        x,y=q(P[0]+rad*np.cos(a),P[1]+rad*np.sin(a)); im.alpha_composite(g,(max(0,int(x-s)),max(0,int(y-s))))
arc('MIDDLE SEA',9.6,112,-8.6,120); arc('ELLERY',4.7,50,-6.4,44)
nm=['Holm','Skerry','Pt. Anselm','Low Head','Garn','Cold Bay','Tarrow','St. Brice','Ness','Old Quay','Wick I.','Farrow','Cape Dunn','Mell','Hythe Bank','Sound of Orr','Lantern Pt.','Brae','Thole','Quern']
cy,cx=np.where((D>.18)&(D<.6)); k=0
used=[]
for j in r.permutation(len(cy))[:6000]:
    x,y=cx[j],cy[j]
    if k>=70 or any(abs(x-a)<230 and abs(y-b)<75 for a,b in used) or (nm[k%len(nm)] in [z for z,(a,b) in zip(kn,used) if np.hypot(a-x,b-y)<1500] if used else False): continue
    s=int(r.integers(24,34)); g=Image.new('RGBA',(420,60)); ImageDraw.Draw(g).text((210,30),nm[k%len(nm)],font=F(s),fill=(40,40,48,225),anchor='mm'); kn=(kn if used else [])+[nm[k%len(nm)]]; used.append((x,y)); k+=1
    g=g.rotate(float(r.normal(0,14)),Image.BICUBIC,expand=True); im.alpha_composite(g,(int(np.clip(x-g.width//2,0,n-g.width)),int(np.clip(y-g.height//2,0,n-g.height))))
for j in r.permutation(len(cy))[:900]: d.text((cx[j]+r.normal(0,60),cy[j]+r.normal(0,60)),str(int(r.integers(3,90))),font=F(17),fill=(50,56,72,150),anchor='mm')
o=np.asarray(im.convert('RGB'),np.float32)[...,::-1].copy()
pn=cv2.resize(r.standard_normal((90,90)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*3+cv2.resize(r.standard_normal((900,900)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*3+r.standard_normal((n,n)).astype(np.float32)*3
for f in(.31,.68): # folds
    for ax in(0,1): z=np.arange(n)-f*n; l=np.exp(-(z/5)**2)*-20+np.exp(-((z-8)/10)**2)*12; pn+=(l[None,:] if ax else l[:,None]).astype(np.float32)
o=np.clip((o+pn[...,None])*np.array([.93,.985,1.0],np.float32),0,255); cv2.imwrite(ROOT+'/data/old.png',o.astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(ROOT+'/z/old.jpg',o[900:2900,1300:3300][::1,::1])
