import bpy,math,random
from mathutils import Vector
def reset(eng_samples=64,w=1600,h=1000,film=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=eng_samples;s.cycles.use_denoising=True
    try:s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print(e)
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=film
    s.view_settings.view_transform='Standard' if film else 'AgX'
    s.world=bpy.data.worlds.new('w');s.world.use_nodes=True
    return s
def world(c,st):
    n=bpy.context.scene.world.node_tree.nodes['Background'];n.inputs[0].default_value=(*c,1);n.inputs[1].default_value=st
def mat(name,c,rough=.5,metal=0,coat=0,trans=0,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08;b.inputs['Transmission Weight'].default_value=trans
    return m
def add(o,m=None,bevel=0,seg=3,smooth=False):
    if m:o.data.materials.append(m)
    if bevel:
        b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=seg;b.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    return o
def box(x,y,z,w,d,h,m,bevel=0,seg=2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return add(o,m,bevel,seg)
def cyl(r,h,loc,m,rot=(0,0,0),v=96,bevel=0,seg=3):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=v);o=bpy.context.object;add(o,m,bevel,seg)
    bpy.ops.object.shade_smooth_by_angle(angle=.7);return o
def cam(loc,look,lens=50,ortho=None,dof=None,fstop=2.8):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=fstop
    bpy.context.scene.camera=o;return o
def area(loc,look,size,power,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=c
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def shoot(p):
    bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True)
