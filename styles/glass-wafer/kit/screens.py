"""Three made-up sampler screens, 1500 x 565"""
import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
W,H=1500,565; F=lambda s,w='SemiBold':ImageFont.truetype(f'fonts/Barlow-{w}.ttf',s); rng=np.random.default_rng(3)
def base(c='#0a0e1a'): im=Image.new('RGB',(W,H),c); return im,ImageDraw.Draw(im)
# 1: flowing colour ribbons, like a held chord
X,Y=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H)); a=np.zeros((H,W,3))+np.array([7,12,34]); 
for k in range(26):
    y0=.5+.30*np.sin(X*3.4+k*.13)*np.cos(X*1.3-k*.05)+(k-13)*.012; th=.055; d=(Y-y0)/th; band=np.exp(-d**2*1.6)*(.35+.65*(d>-.1)); q=k/25; col=(1-q)*np.array([30,110,255])+q*np.array([255,120,70]) if k%2 else (1-q)*np.array([20,190,220])+q*np.array([150,80,255])
    a=a*(1-.55*band[...,None])+col*(.55*band[...,None])*1.25
cv2.imwrite('tex/screen1.png',np.clip(a,0,255)[...,::-1])
# 2: sample editor
im,d=base(); d.text((40,26),'Rain on tin',font=F(44),fill='#fff'); d.text((W-40,34),'0:04.2',font=F(34,'Medium'),fill='#8fa3c8',anchor='ra')
env=np.convolve(rng.random(300),np.ones(9)/9,'same')*np.exp(-np.linspace(0,2.2,300))+.06; env/=env.max()
for i in range(236):
    x=40+i*6; h=env[int(i*300/236)]*165*(.6+.4*rng.random())+3; col='#ff7a45' if 66<i<130 else '#4f8dff'; d.rounded_rectangle((x,290-h,x+4,290+h),2,fill=col)
for x in (40+66*6-4,40+130*6): d.rectangle((x,110,x+3,470),fill='#fff'); d.ellipse((x-9,100,x+12,121),fill='#fff')
for i,t in enumerate(['Trim','Pitch +3','Reverse','Loop']): d.rounded_rectangle((40+i*200,492,220+i*200,546),12,fill='#ff7a45' if i==0 else '#1b2338'); d.text((130+i*200,519),t,font=F(28),fill='#fff',anchor='mm')
im.save('tex/screen2.png')
# 3: step grid
im,d=base(); names=['Kick','Tin','Hat','Bass','Hum']; cols=['#ff7a45','#ffc24a','#4fd0c0','#4f8dff','#a06bff']; pat=[[0,4,8,12],[4,12,15],list(range(0,16,2)),[0,3,6,10,11],[8,9,10,11]]
for r in range(5):
    y=36+r*102; d.text((40,y+40),names[r],font=F(36),fill='#dfe7f7',anchor='lm')
    for c in range(16): x=190+c*80; on=c in pat[r]; d.rounded_rectangle((x,y,x+68,y+80),12,fill=cols[r] if on else ('#1f2942' if c//4%2 else '#172036'))
d.rectangle((190+6*80-8,24,190+6*80-3,H-20),fill='#fff'); im.save('tex/screen3.png')
