# Moss Junction: frames to finished clips. python3 compose.py <blender frames> [move,move]
import sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FR=os.path.abspath(sys.argv[1]); D=os.path.dirname(os.path.abspath(__file__)); W,H=1920,1080; T='/tmp/mj'
DUR=dict(town=4.8,passby=4.0,turn=4.0,route=5.4,stacks=4.2,board=4.6,wide=5.0); ORDER=['town','passby','turn','route','stacks','board','wide']
F=lambda n,s:ImageFont.truetype(f'{D}/fonts/{n}.ttf',s)
def layer(s,xy,font,fill=(255,255,255),anchor='ls'):
    im=Image.new('RGBA',(W,H),(*fill,0)); ImageDraw.Draw(im).text(xy,s,font=font,fill=(*fill,255),anchor=anchor); return im
def wipe(im,lay,t,t0,dur=1.0,x0=80,x1=1100,soft=170):
    """text appears from left to right behind a soft, blurred edge"""
    k=(t-t0)/dur
    if k<=0: return im
    if k<1:
        e=x0+(x1+soft-x0)*k; g=np.clip((e-np.arange(W))/soft,0,1); a=lay.getchannel('A'); b=np.asarray(a.filter(ImageFilter.GaussianBlur(9)),float); a=np.asarray(a,float); m=(b*(1-g)*.9+a*g)*np.clip(g*1.6,0,1); lay=lay.copy(); lay.putalpha(Image.fromarray(m.clip(0,255).astype(np.uint8)))
    im.alpha_composite(lay); return im
C1=layer('The ten o\u2019clock train carries 400 parcels',(80,1010),F('Urbanist-BoldItalic',46)); N1=layer('1.',(1840,1010),F('Urbanist-Bold',34),anchor='rs')
C2=layer('Asleep by ten. Delivered by seven.',(80,1012),F('Urbanist-Bold',50)); N2=layer('Nettlepost',(1840,1012),F('Urbanist-XBold',50),(238,170,52),'rs')
SH=Image.new('RGBA',(W,H)); SH.putalpha(Image.fromarray((np.clip((np.arange(H)-800)/280,0,1)[:,None]**1.3*165*np.ones((1,W))).astype(np.uint8)))
LIFT=[round(255*(i/255)**.76) for i in range(256)]*3  # the view from above, a little brighter
def one(a):
    m,i=a; t=i/25; p=Image.open(f'{FR}/{m}/{i:04d}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
    im=p.filter(ImageFilter.UnsharpMask(1.6,55,2))
    if m=='turn': im=ImageEnhance.Color(im.convert('RGB').point(LIFT)).enhance(1.12).convert('RGBA')
    if m=='passby': im.alpha_composite(SH); wipe(im,C1,t,.45,1.1,80,980); wipe(im,N1,t,.45,.3,1800,1850)
    if m=='wide': wipe(im,C2,t,1.9,1.1,80,900); wipe(im,N2,t,2.9,.6,1540,1850)
    im.convert('RGB').save(f'{T}/{m}/{i:04d}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    only=sys.argv[2].split(',') if len(sys.argv)>2 else ORDER
    J=[]
    for m in only: os.makedirs(f'{T}/{m}',exist_ok=True); J+=[(m,i) for i in range(round(DUR[m]*25)) if os.path.exists(f'{FR}/{m}/{i:04d}.png')]
    with ProcessPoolExecutor(int(os.environ.get('P','4'))) as ex: list(ex.map(one,J,chunksize=8))
    print(len(J),'frames')
