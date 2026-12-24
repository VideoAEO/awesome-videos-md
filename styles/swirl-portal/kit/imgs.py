from PIL import Image; import os
d='kit/img/'; g=lambda *p:next(Image.open(q).convert('RGB') for q in p if os.path.exists(q))
def crop(im,w,h,cx=.5,cy=.5,z=1.0):
    W,H=im.size; s=min(W/w,H/h)/z; x=min(max(0,cx*W-w*s/2),W-w*s); y=min(max(0,cy*H-h*s/2),H-h*s); return im.resize((w,h),Image.LANCZOS,box=(x,y,x+w*s,y+h*s))
m=lambda n:g(f'fr/m/{n}.png',f't/m/{n}.png'); ho=g('fr/paper/0120.png','t/paper/0150.png'); real=g('fr/real/0060.png','t/real/0060.png'); pl=g('fr/plane/0008.png','t/plane/0008.png'); ch=g('fr/chair/0000.png','t/velvet/0040.png')
for n in('basket','stairs'): crop(m(n),480,500).save(d+n+'.jpg',quality=93)
crop(real,640,362,.17,.22,2.5).save(d+'sky.jpg',quality=93); crop(pl,640,362,.31,.72,2.0).save(d+'plane.jpg',quality=93)
for n in('turbine','dahlia','stairs','umbrella'): crop(m(n),500,500).save(d+f'sq-{n}.jpg',quality=93)
crop(ho,500,500).save(d+'sq-house.jpg',quality=93); crop(pl,500,500,.34,.7,1.3).save(d+'sq-plane.jpg',quality=93); crop(ch,500,500).save(d+'sq-chair.jpg',quality=93)
