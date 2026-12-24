"""Draws the printed receipt: python3 receipt.py   (Liberation Mono, a free font; any monospaced font works)"""
import random
from PIL import Image,ImageDraw,ImageFont
D='/usr/share/fonts/truetype/liberation/LiberationMono-'; INK='#1C1C1E'; W,H=680,1550
im=Image.new('RGB',(W,H),'#FAF9F5'); d=ImageDraw.Draw(im)
def t(x,y,s,z,b=False,a='la'): d.text((x,y),s,INK,ImageFont.truetype(D+('Bold' if b else 'Regular')+'.ttf',z),anchor=a)
def rule(y): d.rectangle([50,y,W-50,y+3],fill=INK)
t(W/2,88,'AFTER HOURS',46,True,'mm'); t(W/2,150,'00:41  No. 0219',38,True,'mm'); rule(199)
t(50,300,'Is my bike',74,True,'lm'); t(50,390,'ready yet?',74,True,'lm'); rule(479)
for i,s in enumerate(('New chain','Brake pads','Rear wheel','Bell')): t(50,552+66*i,s,48,True,'lm'); t(W-50,552+66*i,'done',48,True,'rm')
rule(819); t(50,892,'Ready',58,True,'lm'); t(W-50,892,'08:30',58,True,'rm')
random.seed(4); x=60
while x<W-65:
    w=random.choice((5,5,8,14)); d.rectangle([x,980,x+w,1130],fill=INK); x+=w+random.choice((5,8,12))
t(W/2,1190,'answered while you slept',34,True,'mm'); im.save('receipt.png')
