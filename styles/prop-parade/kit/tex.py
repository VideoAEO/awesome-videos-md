from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,subprocess,os
from fontTools.ttLib import TTFont
os.makedirs('tex',exist_ok=True)
for n in ('lexend-latin-500-normal','lexend-latin-600-normal','lexend-latin-700-normal','instrument-serif-latin-400-italic','playfair-display-latin-600-italic'):
    f=TTFont(f'fonts/{n}.woff2'); f.flavor=None; f.save(f'fonts/{n}.ttf')
L=lambda w,s:ImageFont.truetype(f'fonts/lexend-latin-{w}-normal.ttf',s)
rng=np.random.default_rng(4)
def paper(w,h,base=(250,247,240),amt=5):
    n=rng.normal(0,1,(h//4,w//4)); n=np.asarray(Image.fromarray(((n*20)+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)-128
    a=np.array(base)[None,None]+n[...,None]*amt/20
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
# envelope front / back, 900x560
def env(front):
    im=paper(900,560,(247,243,233)); d=ImageDraw.Draw(im)
    if front:
        d.rounded_rectangle((90,250,470,430),16,fill=(222,230,236),outline=(170,176,180),width=4)
        for i,w in enumerate((250,300,190)): d.rectangle((120,285+i*42,120+w,299+i*42),fill=(110,116,124))
        d.rectangle((700,50,840,210),fill=(228,96,38)); d.rectangle((714,64,826,196),outline=(255,240,220),width=5)
        d.ellipse((740,96,800,156),fill=(255,226,190))
        for i in range(4): d.arc((520,60+i*24,700,120+i*24),190,350,fill=(120,110,110),width=5)
    else:
        s=ImageDraw.Draw(im)
        s.polygon([(0,560),(450,250),(900,560)],fill=(238,233,221)); s.line([(0,560),(450,250),(900,560)],fill=(200,193,178),width=5)
        sh=Image.new('L',(900,560),0); ImageDraw.Draw(sh).polygon([(0,0),(450,345),(900,0)],fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14))
        im.paste((150,140,120),(0,8),sh); s.polygon([(0,0),(450,330),(900,0)],fill=(250,247,239)); s.line([(0,0),(450,330),(900,0)],fill=(205,198,184),width=5)
        s.ellipse((400,260,500,360),fill=(212,74,28)); s.ellipse((416,276,484,344),outline=(240,140,90),width=5)
    ImageDraw.Draw(im).rectangle((0,0,899,559),outline=(206,200,186),width=6)
    return im
env(1).save('tex/env0.png'); env(0).save('tex/env1.png')
# invoice page 900x1200
def inv(tag,col,seed):
    r=random.Random(seed); im=paper(900,1200,(252,250,245),4); d=ImageDraw.Draw(im)
    d.rectangle((70,80,180,190),fill=(238,110,40)); d.text((210,92),'INVOICE',font=L(700,82),fill=(34,34,38))
    d.text((70,235),f'No. {r.randint(1040,1999)}',font=L(500,40),fill=(120,120,126))
    y=330
    for i in range(6):
        d.rectangle((70,y+10,70+r.randint(260,470),y+30),fill=(150,150,156)); d.rectangle((700,y+10,830,y+30),fill=(90,90,96)); d.line((70,y+62,830,y+62),fill=(222,218,210),width=3); y+=84
    d.text((70,900),'Total',font=L(600,60),fill=(34,34,38)); d.text((830,900),f'${r.randint(6,29)*100+50:,}',font=L(700,64),fill=(34,34,38),anchor='ra')
    if tag:
        t=Image.new('RGBA',(620,190),(0,0,0,0)); q=ImageDraw.Draw(t); q.rounded_rectangle((8,8,611,181),22,outline=col+(255,),width=14); q.text((310,92),tag,font=L(700,104),fill=col+(255,),anchor='mm')
        t=t.rotate(9,expand=True,resample=Image.BICUBIC); im.paste(t,(120,620),t)
    return im
inv('LATE',(206,52,34),1).save('tex/inv_late.png'); inv('PAID',(32,128,84),2).save('tex/inv_paid.png'); inv('',(0,0,0),3).save('tex/inv.png')
# receipt
im=paper(420,1300,(252,251,247),4); d=ImageDraw.Draw(im); r=random.Random(5)
d.text((210,60),'RECEIPT',font=L(700,58),fill=(40,40,44),anchor='mm')
for i in range(17):
    y=130+i*54; d.rectangle((40,y,40+r.randint(110,210),y+16),fill=(120,120,126)); d.rectangle((310,y,380,y+16),fill=(80,80,84))
d.text((40,1070),'TOTAL',font=L(700,48),fill=(30,30,34)); d.text((380,1070),'$84',font=L(700,48),fill=(30,30,34),anchor='ra')
for x in range(40,380,9): d.rectangle((x,1160,x+r.choice((3,5,6)),1240),fill=(30,30,34))
im.save('tex/receipt.png')
# clock dial
S=1400; im=Image.new('RGB',(S,S),(250,246,236)); d=ImageDraw.Draw(im); import math
for i in range(60):
    a=math.radians(i*6-90); R=640; k=70 if i%5==0 else 34
    d.line([(S/2+R*math.cos(a),S/2+R*math.sin(a)),(S/2+(R-k)*math.cos(a),S/2+(R-k)*math.sin(a))],fill=(40,36,34),width=16 if i%5==0 else 7)
for i in range(1,13):
    a=math.radians(i*30-90); d.text((S/2+470*math.cos(a),S/2+470*math.sin(a)),str(i),font=L(600,160),fill=(40,36,34),anchor='mm')
d.text((S/2,S/2+215),'PAY DAY',font=L(600,58),fill=(222,92,34),anchor='mm')
im.save('tex/dial.png')
# calendar page 1000x1100: header strip + month grid
im=paper(1000,1150,(253,251,246),3); d=ImageDraw.Draw(im)
d.rectangle((0,0,1000,250),fill=(226,84,30)); d.text((500,138),'DUE DATES',font=L(700,116),fill=(255,246,234),anchor='mm')
for i,c in enumerate('MTWTFSS'): d.text((92+i*136,310),c,font=L(600,50),fill=(150,146,142),anchor='mm')
for k in range(31):
    c=(k+1)%7; rr=(k+1)//7; x,y=92+c*136,410+rr*142
    if k in(3,10,15,22): d.rounded_rectangle((x-56,y-56,x+56,y+56),22,fill=(255,214,178))
    d.text((x,y),str(k+1),font=L(600 if k in(3,10,15,22) else 500,62),fill=(206,70,24) if k in(3,10,15,22) else (52,50,50),anchor='mm')
im.save('tex/cal.png')
# mini pin envelope icon done from env1
