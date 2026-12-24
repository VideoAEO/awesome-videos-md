"""Camera, lights and render settings shared by every shot."""
import bpy, math, sys, os
from mathutils import Vector
def setup(samples=48,res=(1280,720),fps=24,transparent=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=res; r.resolution_percentage=100; r.fps=fps; r.film_transparent=transparent
    c=s.cycles; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.glossy_bounces=5; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.film_transparent_glass=True
    r.use_persistent_data=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'; r.image_settings.compression=15
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.055,.065,.062,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
    return s
def cam(lens=85,f=None):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.lens=lens; c.clip_start=.01
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.aperture_blades=0
    return o
def aim(o,loc,tgt,roll=0):
    o.location=loc; q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y'); e=q.to_matrix().to_4x4()
    from mathutils import Matrix
    o.rotation_mode='QUATERNION'; n=(e@Matrix.Rotation(roll,4,'Z')).to_quaternion(); 
    if o.rotation_quaternion.dot(n)<0: n.negate()
    o.rotation_quaternion=n
def soft(loc,tgt,size,power,col=(1,1,1),spread=180):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=col; l.spread=math.radians(spread); o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def motion_blur(on=True,sh=.5): r=bpy.context.scene.render; r.use_motion_blur=on; r.motion_blur_shutter=sh
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
