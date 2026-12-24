"""Stage, soft lights and a frame-by-frame key baker (Cycles, transparent film; comp.py lays the backdrop in, using the clean edge masks from mask())."""
import bpy, math, sys, os
from mathutils import Vector, Matrix, Euler, Quaternion
FPS=25
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def eio(x,p=4): x=max(0,min(1,x)); return .5*(2*x)**p if x<.5 else 1-.5*(2*(1-x))**p
def eo(x,p=3): x=max(0,min(1,x)); return 1-(1-x)**p
def lerp(a,b,x): return a+(b-a)*x if not isinstance(a,(tuple,list)) else tuple(u+(v-u)*x for u,v in zip(a,b))
def seg(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def softbox(name,w,h,soft=.45):
    """emissive card with feathered edges; colour and power come from object colour, unseen by the camera"""
    m=bpy.data.materials.get("softbox%.2f"%soft)
    if not m:
        m=bpy.data.materials.new("softbox%.2f"%soft); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
        o=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); oi=N.new("ShaderNodeObjectInfo"); tc=N.new("ShaderNodeTexCoord"); sp=N.new("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["UV"],sp.inputs[0]); out=[]
        for ax in ("X","Y"):
            a=N.new("ShaderNodeMath"); a.operation='PINGPONG'; a.inputs[1].default_value=.5; L.new(sp.outputs[ax],a.inputs[0])
            r=N.new("ShaderNodeMapRange"); r.interpolation_type='SMOOTHERSTEP'; r.inputs["From Max"].default_value=soft; L.new(a.outputs[0],r.inputs["Value"]); out.append(r.outputs["Result"])
        mu=N.new("ShaderNodeMath"); mu.operation='MULTIPLY'; L.new(out[0],mu.inputs[0]); L.new(out[1],mu.inputs[1])
        m2=N.new("ShaderNodeMath"); m2.operation='MULTIPLY'; L.new(mu.outputs[0],m2.inputs[0]); L.new(oi.outputs["Alpha"],m2.inputs[1])
        g=N.new("ShaderNodeNewGeometry"); inv=N.new("ShaderNodeMath"); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; L.new(g.outputs["Backfacing"],inv.inputs[1])
        m3=N.new("ShaderNodeMath"); m3.operation='MULTIPLY'; L.new(m2.outputs[0],m3.inputs[0]); L.new(inv.outputs[0],m3.inputs[1])
        L.new(oi.outputs["Color"],e.inputs["Color"]); L.new(m3.outputs[0],e.inputs["Strength"]); L.new(e.outputs[0],o.inputs[0])
    me=bpy.data.meshes.new(name); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)])
    uv=me.uv_layers.new(); 
    for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    o.visible_camera=False; o.visible_shadow=False; o.color=(1,1,1,0); return o
def aim(o,loc,to,roll=0):
    """+Z face of a card looks at the target"""
    d=(Vector(to)-Vector(loc)); q=d.to_track_quat('Z','Y'); o.rotation_mode='QUATERNION'; o.location=loc; o.rotation_quaternion=q@Quaternion((0,0,1),roll)
class Stage:
    def __init__(s,res=None,samples=64):
        res=res or tuple(map(int,os.environ.get("TH_SIZE","1280x720").split("x")))
        sc=s.sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=False; c.use_light_tree=False
        c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.glossy_bounces=3; c.transparent_max_bounces=8; c.diffuse_bounces=1; c.caustics_reflective=False; c.caustics_refractive=False
        c.sample_clamp_indirect=6; sc.render.use_persistent_data=True
        sc.render.resolution_x,sc.render.resolution_y=res; sc.render.fps=FPS; sc.render.film_transparent=True
        sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.compression=15
        sc.view_settings.view_transform='Filmic'; sc.view_settings.look='Medium High Contrast'
        w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links; s.bg=N["Background"]; s.bg.inputs[1].default_value=.2
        # reflections see a soft sky (bright above, dim at the sides); the camera sees the plain backdrop colour
        g=N.new("ShaderNodeTexCoord"); sp=N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Generated"],sp.inputs[0])
        r=N.new("ShaderNodeMapRange"); r.interpolation_type='SMOOTHERSTEP'; r.inputs["From Min"].default_value=-.15; r.inputs["From Max"].default_value=1; r.inputs["To Min"].default_value=.28; r.inputs["To Max"].default_value=1.45; L.new(sp.outputs["Z"],r.inputs["Value"])
        q=N.new("ShaderNodeMapRange"); q.interpolation_type='SMOOTHERSTEP'; q.inputs["From Min"].default_value=-1; q.inputs["To Min"].default_value=1.35; q.inputs["To Max"].default_value=.55; L.new(sp.outputs["X"],q.inputs["Value"])
        s.amb=N.new("ShaderNodeValue"); m1=N.new("ShaderNodeMath"); m1.operation='MULTIPLY'; m2=N.new("ShaderNodeMath"); m2.operation='MULTIPLY'; L.new(r.outputs["Result"],m1.inputs[0]); L.new(q.outputs["Result"],m1.inputs[1]); L.new(m1.outputs[0],m2.inputs[0]); L.new(s.amb.outputs[0],m2.inputs[1]); L.new(m2.outputs[0],s.bg.inputs[1])
        s.back=N.new("ShaderNodeBackground"); lp=N.new("ShaderNodeLightPath"); mx=N.new("ShaderNodeMixShader"); L.new(lp.outputs["Is Camera Ray"],mx.inputs[0]); L.new(s.bg.outputs[0],mx.inputs[1]); L.new(s.back.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N["World Output"].inputs[0]); s.backdrop=None
        cam=bpy.data.cameras.new("cam"); s.cam=bpy.data.objects.new("cam",cam); sc.collection.objects.link(s.cam); sc.camera=s.cam; cam.dof.use_dof=True; cam.dof.aperture_blades=0; s.cam.rotation_mode='QUATERNION'
        s.objs=[s.cam]
    def track(s,*o): s.objs+=o
    def look(s,loc,to,lens=70,roll=0,f=4.,focus=None):
        c=s.cam; d=Vector(to)-Vector(loc); q=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll)); c.location=loc
        if c.rotation_quaternion.dot(q)<0: q=-q
        c.rotation_quaternion=q; c.data.lens=lens; c.data.dof.aperture_fstop=f; c.data.dof.focus_distance=(Vector(focus)-Vector(loc)).dot(d.normalized()) if focus is not None else d.length
    def ambient(s,col,k): s.bg.inputs[0].default_value=(*col,1); s.amb.outputs[0].default_value=k
    def bake(s,fn,frames,blur=False):
        for f in frames:
            fn(f/FPS)
            for o in s.objs:
                o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
                o.keyframe_insert("rotation_quaternion" if o.rotation_mode=='QUATERNION' else "rotation_euler",frame=f)
                if o.type=='MESH': o.keyframe_insert("color",frame=f)
            cd=s.cam.data; cd.keyframe_insert("lens",frame=f); cd.dof.keyframe_insert("focus_distance",frame=f); cd.dof.keyframe_insert("aperture_fstop",frame=f)
            s.bg.inputs[0].keyframe_insert("default_value",frame=f); s.amb.outputs[0].keyframe_insert("default_value",frame=f)
            if s.backdrop: s.back.inputs[0].default_value=(*s.unview(s.backdrop(max(0,f/FPS))),1); s.back.inputs[0].keyframe_insert("default_value",frame=f)
        s.sc.render.use_motion_blur=blur; s.sc.render.motion_blur_shutter=.6
    def unview(s,rgb):
        """scene colour that comes out of the film look as exactly this sRGB colour"""
        import numpy as np
        key=tuple(round(v,1) for v in rgb); c=s.__dict__.setdefault('_uv',{})
        if key in c: return c[key]
        tgt=np.array(key)/255; x=np.clip(tgt,.004,.97)**2.2*1.2
        im=bpy.data.images.get('uv') or bpy.data.images.new('uv',16,16,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'
        from PIL import Image
        for _ in range(22):
            im.pixels.foreach_set(np.tile(np.r_[x,1],256).astype('f4')); fp='/tmp/uv_%d.png'%os.getpid(); f=s.sc.render.film_transparent; im.save_render(fp,scene=s.sc)
            y=np.asarray(Image.open(fp).convert('RGB'))[8,8]/255; e=tgt-y
            if abs(e).max()<.003: break
            x=np.clip(x*np.exp(np.clip(e*4.5/np.maximum(tgt,.12)*.6,-1,1)),1e-4,40)
        c[key]=tuple(float(v) for v in x); s.err=max(s.__dict__.get('err',0),float(abs(e).max())); return c[key]
    def render(s,frames,out,scale=100):
        os.makedirs(out,exist_ok=True); s.sc.render.resolution_percentage=scale
        for f in frames:
            p="%s/f%04d.png"%(out,f)
            if os.path.exists(p): continue
            s.sc.frame_set(f); s.sc.render.filepath=p; bpy.ops.render.render(write_still=True)

    def mask(s,frames,out,scale=100,hide=()):
        """clean, smooth edges: every surface flat white, no light bounces, many samples; comp.py uses only the alpha"""
        m=bpy.data.materials.new("mask"); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); m.node_tree.links.new(e.outputs[0],o.inputs[0])
        vl=s.sc.view_layers[0]; vl.material_override=m; c=s.sc.cycles; c.max_bounces=0; c.use_denoising=False; c.samples=96; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.adaptive_min_samples=10
        for h in hide: h.hide_render=True
        s.render(frames,out,scale)
