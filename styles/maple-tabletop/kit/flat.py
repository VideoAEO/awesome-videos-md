# The 2D layers: the presenter shots (desk, chalkboard) and the graph-paper end card.
# python3 flat.py desk|board|close <frames in> <out>      presenter frames: face/%04d.png at 25 fps
import sys,os,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import ink
m,FR,OUT=sys.argv[1:4]; os.makedirs(OUT,exist_ok=True); FPS=25; ease=lambda x:1-(1-min(1,max(0,x)))**3
only=[int(float(x)*FPS) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
NF=len(os.listdir(f'{FR}/face')) if m!='close' else 0
def face(i): return Image.open(f'{FR}/face/{i+1:04d}.png').convert('RGB')
def flame(t,sz=1.):
    """a small candle flame, drawn at 4x: soft halo, orange body, pale core, blue foot"""
    w,h=240,300; s=2; X,Y=np.meshgrid(np.arange(w*s)/s-w/2,h*.80-np.arange(h*s)/s); f=1+.05*math.sin(t*11)+.035*math.sin(t*17.3+1); lean=3.2*math.sin(t*5.1)+1.6*math.sin(t*9.7)
    H=92*sz*f; u=np.clip(Y/H,0,1); wd=15.5*sz*np.sin(np.pi*np.clip(u,0,1)**.62)**.9*(1-.25*u); x=X-lean*u**1.6
    body=np.clip((wd-np.abs(x))/2.6+.4,0,1)*(Y>0)*(Y<H); core=np.clip((wd*.55-np.abs(x))/4+.4,0,1)*(u>.10)*(u<.80)*np.clip((.8-u)*6,0,1); foot=np.clip(1-u*5,0,1)*body
    halo=np.exp(-((X/62)**2+((Y-H*.45)/78)**2))*.34*sz
    rgb=np.stack([255*np.ones_like(X),176-70*u+80*core,60+170*core],2); rgb=rgb*(1-foot[...,None]*.55)+np.array([70,110,255.])*foot[...,None]*.55; a=np.clip(body*.96,0,1)
    out=np.zeros((*X.shape,4)); hal=np.array([255,170,80.]); A=a+halo*(1-a); out[...,:3]=(rgb*a[...,None]+hal*(halo*(1-a))[...,None])/np.maximum(A,1e-4)[...,None]; out[...,3]=A*255
    return Image.fromarray(out.clip(0,255).astype('u1'),'RGBA').resize((w,h),Image.LANCZOS)
if m=='desk':
    N=100; WX,WY=397,759; L=sorted(int(f[:4]) for f in os.listdir(f'{FR}/desk') if f.endswith('.png'))
    for i in only or range(N):
        t=i/FPS; im=face(min(i,NF-1)); q=max([k for k in L if k<=i] or [L[0]]); d=Image.open(f'{FR}/desk/{q:04d}.png'); d=d if d.size==im.size else d.resize(im.size); im.paste(d,(0,0),d)
        if t>1.96: k=ease((t-1.96)/.4); fl=flame(t,.25+.75*k); im.paste(fl,(WX-120,WY-240),fl)
        im.save(f'{OUT}/{i:04d}.jpg',quality=95)
if m=='board':
    N=86; F0=100; Z=1.24; C=np.array(json.load(open(f'{FR}/board.json'))); bd=Image.open(f'{FR}/board.png'); bd=bd if bd.size==(1920,1080) else bd.resize((1920,1080))
    PW,PH=1540,1740; k=ink.Ink(); k.JUMP=9e9; L=ink; WH,YE,BL=(236,236,228),(246,196,84),(120,204,222); V=5200
    k.add(L.text("WHAT'S LEFT?",770,265,250,.02,'c'),WH,17,-3,9e9); k.add(L.line((250,330),(1290,318),bow=6),YE,14,-2,9e9)
    t=k.add(L.text('IN A SHOP',395,1420,142,.01,'c'),WH,13,.10,V); t=k.add(L.arc(395,1190,130,46,-90,275),BL,13,t,V*.8); 
    t=k.add(L.text('$3',395,1050,220,.02,'c'),YE,18,t,V*.7)
    t=k.add(L.text('DIRECT',1140,1420,142,.01,'c'),WH,13,t+.05,V)
    for j in range(5): t=k.add(L.arc(1140+(j%2)*7,1190-j*108,130,46,-90,275),BL,13,t,V*1.15)
    t=k.add(L.text('$15',1140,600,250,.02,'c'),YE,19,t,V*.7); t=k.add(L.line((120,1540),(1420,1530),bow=4),WH,10,-2,9e9) or t
    print('chalk ends',t)
    r=np.random.default_rng(3); g=Image.fromarray(r.integers(0,255,(PH,PW),'u1')).filter(ImageFilter.GaussianBlur(1.5)); g=np.asarray(g).astype('f4'); g=(g-g.mean())/g.std(); gr=np.clip(.80+.30*g,.12,1)
    src=[(0,0),(PW,0),(PW,PH),(0,PH)]; M=[]; b=[]                       # page -> screen, solved for PIL (screen -> page)
    for (x,y),(u,v) in zip(C,src): M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b+=[u,v]
    co=np.linalg.solve(np.array(M,float),np.array(b,float))
    for i in only or range(N):
        t=i/FPS; f=face(min(NF-1,F0+i)); f=f.resize((int(1920*Z),int(1080*Z)),Image.LANCZOS).crop((0,34,1920,1114)); f.paste(bd,(0,0),bd)
        cov=Image.new('L',(PW,PH),0); col=Image.new('RGB',(PW,PH),WH)
        for p,LL,c,w,a,e in k.S:
            if t<=a: continue
            s=min(1,(t-a)/(e-a))*LL[-1]; q=[tuple(z) for z in p[LL<=s]]+[(np.interp(s,LL,p[:,0]),np.interp(s,LL,p[:,1]))]
            ImageDraw.Draw(cov).line(q,fill=255,width=w,joint='curve'); ImageDraw.Draw(col).line(q,fill=c,width=w+14,joint='curve')
            for z in(q[0],q[-1]): ImageDraw.Draw(cov).ellipse([z[0]-w/2,z[1]-w/2,z[0]+w/2,z[1]+w/2],fill=255)
        al=np.asarray(cov.filter(ImageFilter.GaussianBlur(1.6))).astype('f4')*gr+np.asarray(cov.resize((PW//4,PH//4)).filter(ImageFilter.GaussianBlur(4)).resize((PW,PH))).astype('f4')*.10
        ly=col.convert('RGBA'); ly.putalpha(Image.fromarray(al.clip(0,235).astype('u1'))); ly=ly.transform((1920,1080),Image.PERSPECTIVE,co,Image.BICUBIC); f.paste(ly,(0,0),ly); f.save(f'{OUT}/{i:04d}.jpg',quality=95)
if m=='close':
    N=100; S=2; pg=Image.new('RGB',(1920*S,1080*S),(253,253,251)); d=ImageDraw.Draw(pg)
    for x in range(0,1920*S,44*S): d.line([x,0,x,1080*S],fill=(214,226,238),width=2)
    for y in range(20*S,1080*S,44*S): d.line([0,y,1920*S,y],fill=(214,226,238),width=2)
    pg=pg.resize((1920,1080),Image.LANCZOS); ph=Image.open(f'{FR}/photo.png').convert('RGB').resize((900,600),Image.LANCZOS); fr=Image.new('RGB',(940,640),(255,255,255)); fr.paste(ph,(20,20)); fr=fr.convert('RGBA')
    big=Image.new('RGBA',(1200,900),(0,0,0,0)); big.paste(fr,(130,130)); sh=Image.new('RGBA',(1200,900),(0,0,0,0)); sh.paste((40,34,30,120),(136,142,136+940,142+640)); 
    k=ink.Ink(); k.JUMP=9e9; t=k.add(ink.text('TALLOWBY',1500,470,150,.02,'c'),ink.BLACK,15,.42,5600); t=k.add(ink.line((1262,515),(1738,506),bow=4),ink.RED,12,t,4500); t=k.add(ink.text('ONE CANDLE,',1500,620,78,.02,'c'),ink.BLACK,9,t,6800); t=k.add(ink.text('EIGHT COINS',1500,710,78,.02,'c'),ink.BLACK,9,t,6800); print('ink ends',t)
    for i in only or range(N):
        t=i/FPS; e=ease((t+.04)/.42); a=-4-9*(1-e); im=pg.copy(); cx,cy=640,540+(1-e)*1000
        for ly,b in((sh.filter(ImageFilter.GaussianBlur(9)),0),(big,0)):
            q=ly.rotate(a*-1*-.6,Image.BICUBIC); im.paste(q,(int(cx-600),int(cy-450)),q)
        k.draw(im,t).save(f'{OUT}/{i:04d}.jpg',quality=95)
