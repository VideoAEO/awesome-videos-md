from PIL import Image,ImageDraw,ImageFont
import os;os.makedirs('kit/tex',exist_ok=True)
F='kit/abril.ttf'
i=Image.new('RGB',(420,210),(236,120,52));d=ImageDraw.Draw(i);f=ImageFont.truetype(F,64);g=ImageFont.truetype(F,26);b=(60,18,10)
d.rectangle((14,14,390,196),outline=b,width=4);d.text((202,82),'Admit One',font=ImageFont.truetype(F,62),fill=b,anchor='mm');d.text((202,152),'The Lantern Room',font=g,fill=b,anchor='mm')
for y in range(6,210,14): d.ellipse((408,y,414,y+6),fill=(60,20,10))
i.save('kit/tex/ticket.png')
i=Image.new('RGB',(450,630),(244,232,205));d=ImageDraw.Draw(i);d.rectangle((0,0,450,250),fill=(200,45,30));d.text((225,125),'Tonight',font=ImageFont.truetype(F,96),fill=(255,220,40),anchor='mm')
for k in range(7): d.rectangle((60,310+k*40,390-(k%3)*50,320+k*40),fill=(90,70,60))
i.save('kit/tex/prog.png')
