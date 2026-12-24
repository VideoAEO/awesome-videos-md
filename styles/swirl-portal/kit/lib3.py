"""Small helpers for building Blender scenes in code (bpy 5)."""
import bpy, math, random, numpy as np
from mathutils import Vector, noise as mn
def reset(w=1280,h=720,samples=48,fps=30):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transparent_max_bounces=12; c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=w,h; s.render.fps=fps; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
    return s
def mat(name,color=(.8,.8,.8),rough=.6,metal=0,emit=0,bump=None,**kw):
    """Principled material. bump=(scale,strength,detail)"""
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*color,1); b.inputs['Emission Strength'].default_value=emit
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    if bump:
        t=N(n,'ShaderNodeTexNoise',Scale=bump[0],Detail=bump[2] if len(bump)>2 else 6); tc=N(n,'ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],t.inputs['Vector'])
        bp=N(n,'ShaderNodeBump',Strength=bump[1],Distance=bump[3] if len(bump)>3 else .05); n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def N(tree,kind,**inp):
    n=tree.nodes.new(kind)
    for k,v in inp.items():
        k=k.replace('_',' ')
        if k in n.inputs: n.inputs[k].default_value=v
    return n
def ramp(tree,stops,interp='LINEAR'):
    r=tree.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp; e.interpolation=interp
    while len(e.elements)>1: e.elements.remove(e.elements[-1])
    for i,(p,c) in enumerate(stops):
        el=e.elements[0] if i==0 else e.elements.new(p); el.position=p; el.color=(*c,1) if len(c)==3 else c
    return r
def hexc(h):
    h=h.lstrip('#'); f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4); return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))
def link(o,m=None,smooth=False):
    if o.name not in bpy.context.scene.collection.all_objects: bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
def mesh(name,v,f,m=None,smooth=False,loc=(0,0,0)):
    d=bpy.data.meshes.new(name); d.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]); d.update(); o=bpy.data.objects.new(name,d); o.location=loc; return link(o,m,smooth)
def lathe(name,prof,m=None,seg=64,loc=(0,0,0),smooth=True):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg; v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    o=mesh(name,v,f,m,smooth,loc); return o
def box(name,size,loc,m=None,bevel=0,seg=3,rot=(0,0,0)):
    x,y,z=[s/2 for s in size]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=mesh(name,v,f,m,False,loc); o.rotation_euler=rot
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; 
        for p in o.data.polygons: p.use_smooth=True
    return o
def tube(name,pts,r,m=None,cyclic=False,res=4,kind='POLY'):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; s=c.splines.new(kind); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyclic
    if kind=='NURBS': s.use_endpoint_u=True; s.order_u=4
    o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o)
    if m: c.materials.append(m)
    return o
def ball(name,r,loc,m=None,sub=3,scale=(1,1,1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=loc); o=bpy.context.object; o.name=name; o.scale=scale
    for p in o.data.polygons: p.use_smooth=True
    if m:o.data.materials.append(m)
    return o
def sun(rot,energy,color=(1,1,1),angle=.05):
    d=bpy.data.lights.new('sun','SUN'); d.energy=energy; d.color=color; d.angle=angle; o=bpy.data.objects.new('sun',d); o.rotation_euler=rot; bpy.context.scene.collection.objects.link(o); return o
def area(loc,target,size,energy,color=(1,1,1)):
    d=bpy.data.lights.new('area','AREA'); d.energy=energy; d.color=color; d.size=size; o=bpy.data.objects.new('area',d); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def point(loc,energy,color=(1,1,1),r=.1):
    d=bpy.data.lights.new('pt','POINT'); d.energy=energy; d.color=color; d.shadow_soft_size=r; o=bpy.data.objects.new('pt',d); o.location=loc; bpy.context.scene.collection.objects.link(o); return o
def camera(loc,target,lens=35,fstop=None,focus=None):
    d=bpy.data.cameras.new('cam'); d.lens=lens; o=bpy.data.objects.new('cam',d); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; aim(o,loc,target)
    if fstop: d.dof.use_dof=True; d.dof.aperture_fstop=fstop; d.dof.focus_distance=focus or (Vector(target)-Vector(loc)).length
    return o
def aim(o,loc,target,roll=0):
    o.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); e=q.to_euler(); o.rotation_euler=e
    if roll: o.rotation_euler.rotate_axis('Z',roll)
def world_flat(c,s=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s; return w
def world_ramp(stops,strength=1,clouds=None,scale=1):
    """Sky by elevation. stops: (0..1 of up direction, colour). clouds=(colour,amount,scale)"""
    w=world_flat((0,0,0)); t=w.node_tree; bg=t.nodes['Background']; L=t.links.new
    g=N(t,'ShaderNodeNewGeometry'); sp=N(t,'ShaderNodeSeparateXYZ'); L(g.outputs['Incoming'],sp.inputs[0]); tc=N(t,'ShaderNodeTexCoord'); L(tc.outputs['Generated'],sp.inputs[0])
    r=ramp(t,stops); mu=N(t,'ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=scale; L(sp.outputs[2],mu.inputs[0]); L(mu.outputs[0],r.inputs[0]); out=r.outputs[0]
    if clouds:
        col,amt,sc=clouds; mp=N(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,sc,sc*4.5); L(tc.outputs['Generated'],mp.inputs[0])
        no=N(t,'ShaderNodeTexNoise',Scale=1.0,Detail=9,Roughness=.58); L(mp.outputs[0],no.inputs['Vector']); cr=ramp(t,[(.46,(0,0,0)),(.72,(amt,)*3)]); L(no.outputs[0],cr.inputs[0])
        mx=N(t,'ShaderNodeMixRGB'); L(cr.outputs[0],mx.inputs[0]); L(out,mx.inputs[1]); mx.inputs[2].default_value=(*col,1); out=mx.outputs[0]
    L(out,bg.inputs[0]); bg.inputs[1].default_value=strength; return w
def fbm(x,y,z=0,oct=5,seed=0): return mn.fractal(Vector((x+seed,y,z)),1.0,2.0,oct)
def render(path):
    s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
