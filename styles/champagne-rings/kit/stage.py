# Camera, soft lights with feathered edges, and a glowing backdrop.
import bpy, math, numpy as np
from mathutils import Vector
from model import link, Mat
def reset(w=1280,h=544,spp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.035
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=5; s.cycles.glossy_bounces=2; s.cycles.diffuse_bounces=1; s.cycles.sample_clamp_indirect=4; s.cycles.blur_glossy=.4
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.use_persistent_data=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[1].default_value=0
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('cam',c)); s.camera=o; c.sensor_width=36; c.clip_start=.05; c.clip_end=500; return s
def cam(loc,at,lens,roll=0,focus=None,f=None):
    o=bpy.context.scene.camera; loc=Vector(loc); d=Vector(at)-loc; q=d.to_track_quat('-Z','Y'); o.location=loc; o.rotation_mode='QUATERNION'
    from mathutils import Quaternion
    o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
    o.data.dof.use_dof=f is not None
    if f is not None: o.data.dof.aperture_fstop=f; o.data.dof.focus_distance=(d.length if focus is None else focus)
class Box:
    """A soft light: a plane that glows brightest in the middle and feathers to nothing."""
    def __init__(s,name,feather=(.5,.5),seen=False):
        bpy.ops.mesh.primitive_plane_add(size=2); s.o=bpy.context.object; s.o.name=name; m=Mat(name); s.o.data.materials.append(m.m); m.t.nodes.remove(m.b)
        c=m.n('TexCoord'); x=m.n('SeparateXYZ'); m.l(c.outputs['Object'],x.inputs[0]); prev=None
        for i in(0,1):
            a=m.n('Math',operation='ABSOLUTE'); m.l(x.outputs[i],a.inputs[0]); r=m.n('MapRange',interpolation_type='SMOOTHERSTEP'); r.inputs[1].default_value=1-max(.001,feather[i]); r.inputs[2].default_value=1; r.inputs[3].default_value=1; r.inputs[4].default_value=0; m.l(a.outputs[0],r.inputs[0])
            if prev is None: prev=r.outputs[0]
            else: k=m.n('Math',operation='MULTIPLY'); m.l(prev,k.inputs[0]); m.l(r.outputs[0],k.inputs[1]); prev=k.outputs[0]
        s.k=m.n('Math',operation='MULTIPLY'); m.l(prev,s.k.inputs[0]); s.e=m.n('Emission'); m.l(s.k.outputs[0],s.e.inputs[1])
        g=m.n('NewGeometry'); tr=m.n('BsdfTransparent'); mx=m.n('MixShader'); m.l(g.outputs['Backfacing'],mx.inputs[0]); m.l(s.e.outputs[0],mx.inputs[1]); m.l(tr.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],m.o.inputs[0])
        s.o.visible_camera=seen; s.o.visible_shadow=False
    def put(s,loc,at,size,power,col=(1,.86,.70),roll=0):
        loc=Vector(loc); s.o.location=loc; s.o.rotation_mode='QUATERNION'; from mathutils import Quaternion
        s.o.rotation_quaternion=(Vector(at)-loc).to_track_quat('Z','Y')@Quaternion((0,0,1),math.radians(roll)); s.o.scale=(size[0]/2,size[1]/2,1); s.k.inputs[1].default_value=power; s.e.inputs[0].default_value=(*col,1); s.o.hide_render=power<=1e-4
class Back:
    """Backdrop seen only by the camera: a base colour plus one soft pool of light, in screen space."""
    def __init__(s):
        bpy.ops.mesh.primitive_plane_add(size=2); s.o=bpy.context.object; m=Mat('back'); s.o.data.materials.append(m.m); m.t.nodes.remove(m.b); s.o.parent=bpy.context.scene.camera
        s.o.visible_glossy=s.o.visible_diffuse=s.o.visible_shadow=False
        c=m.n('TexCoord'); s.map=m.n('Mapping',vector_type='TEXTURE'); m.l(c.outputs['Object'],s.map.inputs[0]); l=m.n('VectorMath',operation='LENGTH'); m.l(s.map.outputs[0],l.inputs[0])
        s.r=m.n('MapRange',interpolation_type='SMOOTHERSTEP'); s.r.inputs[1].default_value=0; s.r.inputs[2].default_value=1; s.r.inputs[3].default_value=1; s.r.inputs[4].default_value=0; m.l(l.outputs['Value'],s.r.inputs[0])
        s.mix=m.n('Mix',data_type='RGBA'); m.l(s.r.outputs[0],s.mix.inputs['Factor']); s.e=m.n('Emission'); m.l(s.mix.outputs['Result'],s.e.inputs[0]); m.l(s.e.outputs[0],m.o.inputs[0])
        s.A=[i for i in s.mix.inputs if i.type=='RGBA'][0]; s.B=[i for i in s.mix.inputs if i.type=='RGBA'][1]
    def put(s,at,size,pool,base=(0,0,0),rot=0,gain=1):
        c=bpy.context.scene.camera; d=220; k=d*36/c.data.lens/2*1.15; s.o.location=(0,0,-d); s.o.scale=(k,k,1)
        s.map.inputs['Location'].default_value=(at[0]/1.15,at[1]/1.15,0); s.map.inputs['Rotation'].default_value=(0,0,math.radians(rot)); s.map.inputs['Scale'].default_value=(size[0]/1.15,size[1]/1.15,1)
        s.A.default_value=(*base,1); s.B.default_value=(*pool,1); s.e.inputs[1].default_value=gain
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def out(t,p=3): t=max(0,min(1,t)); return 1-(1-t)**p
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*t
