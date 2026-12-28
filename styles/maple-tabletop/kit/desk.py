# The desk edge, candle and price card that sit in front of the presenter (see-through background).
from mt import *; import ink; from PIL import Image
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',32)),table=False); S.render.film_transparent=True; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
c=cam((0,0)); c.location=(0,-21,6.2); c.data.angle=math.radians(38); aim(c,(0,0,3.25))
me=bpy.data.meshes.new('t'); hw,hd,z=12,4.2,0; me.from_pydata([(-hw,-9,z),(hw,-9,z),(hw,hd,z),(-hw,hd,z),(-hw,hd,-.9),(hw,hd,-.9)],[],[(0,1,2,3),(3,2,5,4)]); uv(me,[(0,0.02),(1,0.02),(1,.98),(0,.98),(0,.9),(1,.9)])
o=obj('table',me); o.data.materials.append(mat('wood',img=bpy.data.images.load(D+'/wood.jpg'),rough=.36,spec=.4,bump=.02))
light('key',(-7,-11,12),4,1500,(1,.93,.84),(0,0,0)); light('rimL',(-9,10,6),5,900,(.55,.42,1),(0,0,1)); light('rimR',(9,10,6),5,700,(.45,.45,1),(0,0,1)); S.world.node_tree.nodes['Background'].inputs[1].default_value=.28
def lab():
    im=Image.new('RGB',(900,560),(244,240,226)); k=ink.Ink(); k.add(ink.text('TALLOWBY',450,300,190,.02,'c'),ink.BLACK,19,0,9e9); k.add(ink.text('FIG + CEDAR',450,440,100,.02,'c'),(150,60,40),11,0,9e9); k.add(ink.line((40,40),(860,40),(860,520),(40,520),(40,40)),ink.BLACK,9,0,9e9); return k.draw(im,9)
cd=candle('candle',lab()); cd.rotation_mode='XYZ'
def tent():
    im=Image.new('RGB',(760,460),(243,244,235)); k=ink.Ink(); k.add(ink.line((14,16),(746,13),(745,446),(13,447),(14,16)),ink.RED,34,0,9e9); k.add(ink.text('$24',380,335,310,.02,'c'),ink.RED,34,0,9e9); return k.draw(im,9)
tc=bpy.data.objects.new('tent',None); S.collection.objects.link(tc); tc.rotation_mode='XYZ'
f=paper('tf',2.6,1.57,tent(),thick=.03,curl=0); f.rotation_euler=(math.radians(74),0,0); f.location=(0,-.22,.76); f.parent=tc
bk=paper('tb',2.6,1.57,None,thick=.03,curl=0); bk.rotation_euler=(math.radians(106),0,0); bk.location=(0,.22,.76); bk.parent=tc
def pose(t):
    k=ease((t-.35)/.5); cd.location=(-9.4+(5.1)*k,-1.1,0); cd.rotation_euler=(0,0,math.radians(-55+61*k)); u=ease((t-1.15)/.5)
    tc.location=(10.5-11.85*u,-1.7,0); tc.rotation_euler=(0,0,math.radians(24-31*u))
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); fr=[int(float(x)*FPS) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(int(os.environ.get('G0',0)),45)
    for g in range(-1,48):
        pose(g/FPS); [q.keyframe_insert(p,frame=g+2) for q in(cd,tc) for p in('location','rotation_euler')]
    from bpy_extras.object_utils import world_to_camera_view as wc
    S.frame_set(46); v=wc(S,c,Vector((-4.3,-1.1,1.95))); print('PROG wick px',round(v.x*1920),round(1080-v.y*1080))
    R=S.render; sc=R.resolution_percentage/100; FW,FH=int(1920*sc),int(1080*sc); R.image_settings.file_format='PNG'; R.use_border=True; R.use_crop_to_border=True; cur=Image.open(f'{out}/0027.png') if os.environ.get('G0') else None; tmp=out.rstrip('/')+'-tmp.png'
    # frame 0 = the empty desk; after that only the part with the moving prop is drawn again
    for g in fr:
        if cur is None: b=(0,1,0,.52)
        elif 8<=g<=23: b=(0,.44,0,.40)
        elif 28<=g<=42: b=(.24,1,0,.30)
        else: cur.save(f'{out}/{g:04d}.png'); continue
        R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=b; S.frame_set(g+2); R.filepath=tmp; bpy.ops.render.render(write_still=True); im=Image.open(tmp).convert('RGBA')
        if cur is None: cur=Image.new('RGBA',(FW,FH))
        cur.paste(im,(round(b[0]*FW),FH-round(b[2]*FH)-im.size[1])); cur.save(f'{out}/{g:04d}.png'); print('PROG desk',g,flush=True)
