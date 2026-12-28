# One still for the photo on the graph-paper page: three candles on the table, low angle.
from mt import *; import ink; from PIL import Image
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',64)))
def lab(col):
    im=Image.new('RGB',(900,560),(244,240,226)); k=ink.Ink(); k.add(ink.text('TALLOWBY',450,300,190,.02,'c'),ink.BLACK,19,0,9e9); k.add(ink.line((330,400),(570,398)),col,22,0,9e9); k.add(ink.line((40,40),(860,40),(860,520),(40,520),(40,40)),ink.BLACK,9,0,9e9); return k.draw(im,9)
for i,(x,y,col,h,rz,jc) in enumerate(((-2.9,1.3,(200,60,40),1.9,.12,'#C9482F'),(0,-.4,(30,110,140),2.3,-.03,'#1F6E8C'),(2.9,1.5,(230,160,40),1.6,-.2,'#E9B24A'))):
    c=candle(f'c{i}',lab(col),h=h); c.location=(x,y,0); c.rotation_euler=(0,0,rz); bpy.data.materials[f'c{i}c'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=srgb(jc)
c=S.camera; c.location=(0,-15,6.4); c.data.angle=math.radians(33); aim(c,(0,.1,1.0)); c.data.dof.use_dof=True; c.data.dof.focus_distance=15.4; c.data.dof.aperture_fstop=.4
S.world.node_tree.nodes['Background'].inputs[1].default_value=.75; S.world.node_tree.nodes['Background'].inputs[0].default_value=(1,.90,.76,1); S.render.resolution_x,S.render.resolution_y=1500,1000; S.render.image_settings.file_format='PNG'; S.render.filepath=sys.argv[1]; bpy.ops.render.render(write_still=True)
