import mt,ink,math,sys
from mt import *; from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',28)))
F=lambda s:ImageFont.truetype(D+'/phsc.ttf',s)
def face():
    im=Image.new('L',(400,400),90); d=ImageDraw.Draw(im); d.ellipse([22,22,378,378],outline=200,width=6)
    for a in range(0,360,9): x,y=200+158*math.cos(math.radians(a)),200+158*math.sin(math.radians(a)); d.ellipse([x-5,y-5,x+5,y+5],fill=190)
    d.text((200,196),'$3',font=F(210),fill=235,anchor='mm',stroke_width=4,stroke_fill=235); return im.filter(ImageFilter.GaussianBlur(1.6))
C=[coin(f'c{i}',face()) for i in range(8)]; cd=candle(); cd.rotation_mode='XYZ'
def card(txt,w,h,col,bc,seed):
    im=Image.new('RGB',(int(w*200),int(h*200)),(242,243,234)); d=ImageDraw.Draw(im); W,H=im.size
    k=ink.Ink(); k.add(ink.line((9,10),(W-9,8),(W-10,H-10),(8,H-9),(9,8)),bc,40,0,9e9)
    em=H*.62; k.add(ink.text(txt,W/2,H*.70,em,.02,'c',seed=seed),bc,17,0,9e9); return paper('k'+txt,w,h,k.draw(im,9),thick=.03,curl=.03,seed=seed)
L=[('THE SHOP',4.1,ink.RED),('JAR + WAX',4.3,ink.BLACK),('TIME',2.5,ink.BLACK),('PROFIT',3.2,ink.BLUE)]
K=[card(t,w,1.35,0,c,i+2) for i,(t,w,c) in enumerate(L)]
KP=[(400,205,-2.5),(1530,215,2),(420,905,2.2),(1500,900,-1.8)]
R0=[(960+345*math.cos(math.radians(-90+45*i)),540+345*math.sin(math.radians(-90+45*i))) for i in range(8)]
G=[(210,385,0),(345,392,0),(478,383,0),(612,388,0),(1450,398,0),(1590,392,0),(420,725,0),(1500,722,0)]
ORD=[3,4,5,7,6,1,0,2]                            # which ring coin goes to which group place
def pose(t):
    place(cd,t,-.2,(960,1400),(960,540),.6,0,0,.3)
    for i in range(8):
        x,y=R0[i]; a=2.95+ORD[i]*.17
        if t<a: place(C[i],t,.42+i*.27,(x+(x-960)*2.6,y+(y-540)*2.6+60),(x,y),.40,150,12*i-40,.5)
        else: gx,gy,_=G[ORD[i]]; k=io((t-a)/.42); C[i].location=P(x+(gx-x)*k,y+(gy-y)*k,.35*math.sin(math.pi*k)); C[i].rotation_euler=(0,0,math.radians(12*i-40+(30-i*7)*k))
    for i,(x,y,r) in enumerate(KP): place(K[i],t,2.72+i*.34,(x+(x-960)*1.6,y+(y-540)*.6),(x,y),.42,r*6,r,.4)
run('coins',5.6,pose,C+K+[cd])
