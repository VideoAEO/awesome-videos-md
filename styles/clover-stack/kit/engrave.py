"""Draws the engraved props (code only): a shade map per object, turned into cut lines like an old print.
python3 engrave.py  ->  art/*.png"""
import numpy as np, os
from PIL import Image
S=3; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art'); INK=44.; HI=236.
def grid(w,h):
    y,x=np.mgrid[0:h*S,0:w*S].astype(np.float32); return x/S,y/S
def soft(d,w=.6): return np.clip(.5-d/w,0,1)          # signed distance -> coverage
def seg(x,y,ax,ay,bx,by):
    px,py=x-ax,y-ay; dx,dy=bx-ax,by-ay; t=np.clip((px*dx+py*dy)/(dx*dx+dy*dy),0,1); return np.hypot(px-t*dx,py-t*dy)
class Plate:
    """layers are painted back to front: mask, tone (0 dark .. 1 light), line direction field u (px)"""
    def __init__(s,w,h): s.x,s.y=grid(w,h); s.v=np.full(s.x.shape,255.,np.float32); s.a=np.zeros(s.x.shape,np.float32); s.w,s.h=w,h
    def add(s,d,tone,u,pitch=4.2,edge=1.7,cross=None,lo=.05,hi=.93):
        m=soft(d); t=np.clip(tone,0,1); k=np.clip(1-t,0,1)
        def lines(q,dark): f=np.abs(((q/pitch)%1)-.5)*2; return np.clip((f-(1-dark))/(.35)+.5,0,1)
        ink=lines(u,np.clip(k*1.05,lo,hi))
        if cross is not None: ink=np.maximum(ink,lines(cross,np.clip((k-.55)*1.7,0,.8))*(k>.55))
        ink=np.maximum(ink,soft(-d-edge,.8) if edge else 0)
        v=HI+(INK-HI)*ink; s.v=s.v*(1-m)+v*m; s.a=np.maximum(s.a,m)
    def line(s,d,w=1.6,v=INK): m=soft(d-w/2); s.v=s.v*(1-m)+v*m; s.a=np.maximum(s.a,m)
    def save(s,n):
        im=np.dstack([s.v,s.v,s.v,s.a*255]).clip(0,255); pm=im.copy(); pm[...,:3]*=s.a[...,None]
        f=lambda c:np.asarray(Image.fromarray(c.astype(np.float32)).resize((s.w,s.h),Image.LANCZOS))
        A=f(pm[...,3]).clip(0,255); C=[(f(pm[...,i])/np.maximum(A/255,1e-3)).clip(0,255) for i in range(3)]
        Image.fromarray(np.dstack(C+[A]).astype(np.uint8)).save(f'{D}/{n}.png'); print(n,s.w,s.h)
def box(x,y,x0,y0,x1,y1,r=0):
    dx=np.maximum(x0-x,x-x1)+r; dy=np.maximum(y0-y,y-y1)+r; return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-r
def pencil():
    p=Plate(470,90); x,y=p.x,p.y; c=45.; R=27.
    body=box(x,y,112,c-R,368,c+R); v=(y-c)/R
    face=np.where(v<-.42,.93,np.where(v<.42,.66,.30)); p.add(body,face-.12*(np.abs(v+.42)<.03)-.1*(np.abs(v-.42)<.03),y*1.0+x*.0,3.9)
    p.line(np.maximum(np.abs(y-(c-.42*R)),np.maximum(112-x,x-368)),1.2); p.line(np.maximum(np.abs(y-(c+.42*R)),np.maximum(112-x,x-368)),1.2)
    h=R*np.clip((x-12)/100,0,1); cone=np.maximum(np.abs(y-c)-h,np.maximum(12-x,x-(112+7*np.cos((y-c)/R*np.pi*3)))); q=(y-c)/np.maximum(h,1)
    p.add(cone,.96-.5*np.clip(q+.1,0,1)**1.3,(y-c)/np.maximum(h,1)*26,4.6)
    tip=np.maximum(cone,x-44); p.add(tip,.12+.35*(q<-.2),y,3)
    fer=box(x,y,368,c-R-1.5,412,c+R+1.5,2); p.add(fer,.92-.75*np.abs(v+.25)**1.4,y,3.6)
    for k in (376,382,398,404): p.line(np.maximum(np.abs(x-k),np.abs(y-c)-R-1),1.5)
    er=box(x,y,412,c-R+1,456,c+R-1,11); p.add(er,.9-.8*np.clip(v*.7+.35,0,1),(y-c)+(x-412)*.25,4.4); p.save('pencil')
def balloon():
    W,H=420,600; p=Plate(W,H); x,y=p.x,p.y; cx,cy,R=210.,196.,180.
    b=np.where(y<cy,R,R*np.sqrt(np.clip(1-((y-cy)/262)**2,0,1))**1.25); b=np.where(y>cy+222,b*0,b)
    half=np.where(y<cy,np.sqrt(np.clip(R*R-(y-cy)**2,0,None)),b); d=np.maximum(np.abs(x-cx)-half,np.maximum(16-y,y-(cy+215)))
    n=np.clip((x-cx)/np.maximum(half,1),-1,1); th=np.arcsin(n); L=np.cos(th+.55)*(.75+.25*np.cos((y-cy+60)/230*1.4))
    g=np.floor((th+np.pi/2)/(np.pi/8)); stripe=(g%2)
    p.add(d,np.where(stripe>0,.30,.86)*np.clip(L,0,1)**.8+.06,(y+26*np.cos(th)*np.sign(y-cy+.01)*0+ (y-cy)*0)+18*np.cos(th),4.6)
    for k in range(1,8):
        a=-np.pi/2+k*np.pi/8; p.line(np.maximum(np.abs(x-(cx+half*np.sin(a)))*.9,np.maximum(18-y,y-(cy+214))),1.5)
    p.add(box(x,y,cx-46,cy+206,cx+46,cy+224,4),.25+.5*(n<0),x,4)
    for sx in (-1,1):
        for o in (40,16): p.line(seg(x,y,cx+sx*o,cy+224,cx+sx*(o*.8),cy+306),1.6)
    bk=box(x,y,cx-40,cy+304,cx+40,cy+362,9); wv=((np.floor(x/8)+np.floor(y/7))%2); p.add(bk,.35+.4*wv-.25*(x-cx)/40,np.where(wv>0,x,y),3.4)
    p.add(box(x,y,cx-45,cy+299,cx+45,cy+311,5),.8-.5*(x-cx)/45,y,3); p.save('balloon')
def cloud(name,seed,w,h):
    # one soft body: a smooth union of puffs, shaded as a single surface
    r=np.random.default_rng(seed); p=Plate(w,h); x,y=p.x,p.y; z=np.zeros_like(x)+0.; k=.055*h
    n=7
    for i in range(n):
        u=(i+.5)/n; g=np.sin(u*np.pi)**.8; R=h*(.15+.19*g*r.uniform(.75,1.05)); cx=w*(.13+.74*u)+r.uniform(-.02,.02)*w; cy=h*(.70-.25*g*r.uniform(.7,1))
        z+=np.exp(np.sqrt(np.clip(R*R-(x-cx)**2-(y-cy)**2,0,None))/k)-1
    for i in range(6):
        u=(i+.5)/6; R=h*r.uniform(.12,.17); cx=w*(.12+.76*u); cy=h*(.76+r.uniform(-.02,.03)); z+=np.exp(np.sqrt(np.clip(R*R-(x-cx)**2-((y-cy)*1.25)**2,0,None))/k)-1
    z=k*np.log1p(z); gy,gx=np.gradient(z); s0=x[0,1]-x[0,0]; gx/=s0; gy/=s0; m=np.sqrt(1+gx*gx+gy*gy); lit=np.clip(.52+.5*(.35*-gx*-1+.8*gy+.45)/m,0,1)
    from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
    d=np.where(z>0,-edt(z>0),edt(z<=0))*s0; p.add(d,gf(lit,3)*.75+.24,y-.35*gf(z,2),5.0,edge=2,lo=.0); p.save(name)
def scale():
    # beam: 1200 x 150, pivot at centre (600,70)
    p=Plate(1200,150); x,y=p.x,p.y; u=np.abs(x-600)/560
    top=70-18*np.clip(1-u,0,1)**.8-7*np.cos(np.clip(u,0,1)*np.pi*3)*(1-u); bot=84+30*np.clip(1-u*1.25,0,1)**2; d=np.maximum(np.maximum(top-y,y-bot),np.abs(x-600)-560); v=(y-top)/np.maximum(bot-top,1)
    p.add(d,.95-.8*np.clip(v,0,1)**1.1,(y-top)/np.maximum(bot-top,1)*30,3.9)
    for sx in (-1,1):
        q=np.hypot(x-600-sx*560,y-78); p.add(q-19,.9-.5*((x-600-sx*560)+(y-78))/19,q,3.6); p.add(q-6,.1*np.ones_like(q),q,3)
        t=np.hypot(x-600-sx*250,y-(80)); p.add(np.abs(t-9)-3,.5*np.ones_like(t),t,3)
    q=np.hypot(x-600,y-76); p.add(q-33,.95-.55*((x-600)*.5+(y-76)*.85)/33,q,4); p.add(q-12,.25*np.ones_like(q),q,3); p.save('beam')
    # pillar: 420 x 900 pivot at (210,60)
    p=Plate(420,900); x,y=p.x,p.y; cx=210; hw=15+7*np.clip((y-60)/700,0,1)+7*np.exp(-((y-130)/16)**2)+9*np.exp(-((y-430)/22)**2)+10*np.exp(-((y-470)/12)**2)+14*np.exp(-((y-770)/24)**2)
    d=np.maximum(np.abs(x-cx)-hw,np.maximum(60-y,y-800)); n=(x-cx)/hw; p.add(d,.95-.85*np.clip(np.abs(n+.35)/1.35,0,1)**1.2,x,4.1,cross=y)
    p.add(np.maximum(np.abs(x-cx)-(60+120*np.clip((y-790)/60,0,1)**1.6),np.maximum(790-y,y-852)),.92-.8*np.clip(np.abs((x-cx)/180+.3)/1.3,0,1),y+.0006*(x-cx)**2,4.2); p.add(box(x,y,cx-196,850,cx+196,884,6),.85-.6*(x-cx+196)/392,y,4)
    f=np.maximum(np.abs(x-cx)-(6+10*np.sin(np.clip((y-4)/56,0,1)*np.pi)),np.maximum(4-y,y-62)); p.add(f,.9-.6*np.clip((x-cx)/14+.3,0,1),y,3.4); p.save('pillar')
    # pan: 760 x 90, top rim at y=14
    p=Plate(760,96); x,y=p.x,p.y; e=((x-380)/372)**2; d=np.maximum(16-y,y-(16+62*np.sqrt(np.clip(1-e,0,1)))); p.add(d,.95-.85*np.clip(np.abs((x-380)/372+.35)/1.35,0,1)-.15*(y-16)/62,(y-16)/np.maximum(np.sqrt(np.clip(1-e,.02,1)),.15),4.4)
    p.add(box(x,y,4,6,756,20,7),.92-.7*np.clip((y-6)/14,0,1),y,3.2); p.save('pan')
def dome():
    # ring frame for the glass, 460 x 460, glass radius 176
    p=Plate(460,460); x,y=p.x-230,p.y-230; q=np.hypot(x,y); a=np.arctan2(y,x); L=np.clip(.55-.5*np.cos(a-np.pi*.25),0,1)
    p.add(np.abs(q-196)-19,L*.9+.05,np.where(np.abs(q-196)<9,a*200*3.14/3.0,q),5.2); p.line(np.abs(q-206),1.5); p.line(np.abs(q-186),1.5); p.save('ring')
def quillmark():
    pass
os.makedirs(D,exist_ok=True)
pencil();balloon();cloud('cloud1',3,760,330);cloud('cloud2',8,620,260);cloud('cloud3',21,900,360);scale();dome()
