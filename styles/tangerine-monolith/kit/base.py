"""Shared helpers: scene set-up, materials, lights, camera. Units are metres, +Z is up."""
import bpy, math, os, sys, numpy as np
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__)); FPS=25
cl=lambda x:max(0.,min(1.,x))
out3=lambda x:1-(1-cl(x))**3
def io(x): x=cl(x); return x*x*(3-2*x)
mix=lambda a,b,k:a+(b-a)*k
def mixv(a,b,k): return tuple(mix(p,q,k) for p,q in zip(a,b))
def curve(keys,t):
    """keys: [(time,value),...], eased between neighbours."""
    if t<=keys[0][0]: return keys[0][1]
    for (a,u),(b,v) in zip(keys,keys[1:]):
        if t<=b: return mix(u,v,io((t-a)/(b-a)))
    return keys[-1][1]

def reset(samples=32,w=1280,h=720):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.04
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=3; c.transparent_max_bounces=6
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.seed=3
    s.render.resolution_x,s.render.resolution_y=w,h; s.render.fps=FPS
    s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=-.55
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGB'
    s.render.use_persistent_data=True; s.render.motion_blur_shutter=.5
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.93,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.10
    return s

def mat(name,color=(.8,.8,.8),metal=0,rough=.5,attr=None,coat=0,emit=None,sheen=0,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=(*color,1); I['Metallic'].default_value=metal; I['Roughness'].default_value=rough
    I['Coat Weight'].default_value=coat; I['Specular IOR Level'].default_value=spec; I['Sheen Weight'].default_value=sheen
    if emit: I['Emission Color'].default_value=(*emit[0],1); I['Emission Strength'].default_value=emit[1]
    if attr: a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name=attr; nt.links.new(a.outputs['Color'],I['Base Color'])
    return m
def bump(m,scale=20,strength=.2,dist=.01,detail=4,coord='Object',vec=(1,1,1)):
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=vec
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength; bp.inputs['Distance'].default_value=dist
    nt.links.new(tc.outputs[coord],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def imgmat(name,arr,rough=.4,rough_arr=None,spec=.5,coat=0,interp='Cubic'):
    """arr: HxWx3 sRGB uint8, row 0 at the top; mapped by UV."""
    m=mat(name,rough=rough,spec=spec,coat=coat); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    def im(a,cs):
        h,w=a.shape[:2]; i=bpy.data.images.new(name,w,h); i.colorspace_settings.name=cs
        p=np.ones((h,w,4),np.float32); p[...,:3]=(a[::-1] if a.ndim==3 else a[::-1,:,None])/255.; i.pixels.foreach_set(p.ravel()); i.update(); i.pack()
        n=nt.nodes.new('ShaderNodeTexImage'); n.image=i; n.interpolation=interp; return n
    nt.links.new(im(arr,'sRGB').outputs[0],b.inputs['Base Color'])
    if rough_arr is not None: nt.links.new(im(rough_arr,'Non-Color').outputs[0],b.inputs['Roughness'])
    return m

def obj(name,v,f,m=None,smooth=False,parent=None,uv=None,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in q) for q in f]); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv is not None:
        l=me.uv_layers.new(name='UVMap'); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); l.data.foreach_set('uv',np.asarray(uv,np.float32)[li].ravel())
    if col is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(v),4),np.float32); c[:,:3]=col; a.data.foreach_set('color',c.ravel())
    if parent: o.parent=parent
    return o
def box(name,lo,hi,m,bev=0,parent=None,seg=2):
    x,y,z=lo; X,Y,Z=hi; v=[(x,y,z),(X,y,z),(X,Y,z),(x,Y,z),(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)]
    o=obj(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,parent=parent)
    if bev: bevel(o,bev,seg)
    return o
def bevel(o,w,seg=2):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.harden_normals=True; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
def lathe(name,prof,m,n=64,loc=(0,0,0),flute=0,parent=None):
    """prof: [(radius,z),...] spun round Z. flute>0 cuts that many grooves where radius is flagged by a third value."""
    k=len(prof); v=[]; f=[]
    for i in range(n):
        a=2*math.pi*i/n
        for p in prof:
            r=p[0]
            if flute and len(p)>2: r*=1-.05*abs(math.sin(a*flute/2))**.6*0-.045*(0.5+.5*math.cos(a*flute))**2
            v.append((r*math.cos(a),r*math.sin(a),p[1]))
    for i in range(n):
        j=(i+1)%n; f+=[(i*k+q,j*k+q,j*k+q+1,i*k+q+1) for q in range(k-1)]
    o=obj(name,v,f,m,True,parent); o.location=loc; e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40); return o
def tube(P,R,n=16,cap=True):
    """Tube through points P with radii R -> verts, faces."""
    P=np.asarray(P,float); v=[]; f=[]
    for i,p in enumerate(P):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); u=np.cross(d,[0,0,1.]) if abs(d[2])<.9 else np.cross(d,[1.,0,0]); u/=np.linalg.norm(u); w=np.cross(d,u)
        v+=[p+R[i]*(math.cos(2*math.pi*j/n)*u+math.sin(2*math.pi*j/n)*w) for j in range(n)]
    for i in range(len(P)-1): f+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    if cap: f+=[tuple(range(n-1,-1,-1)),tuple(range((len(P)-1)*n,len(P)*n))]
    return v,f

def area(loc,target,size,power,color=(1,1,1),sy=None,spread=180):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=color; l.spread=math.radians(spread)
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(lens=35,fstop=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_width=36; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; o.rotation_mode='QUATERNION'; c.clip_start=.02
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop
    return o
def look(cam,p,q,focus=None,roll=0):
    p=Vector(p); d=Vector(q)-p; cam.location=p; cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Euler((0,0,math.radians(roll))).to_quaternion()
    if focus is not None: cam.data.dof.focus_distance=(Vector(focus)-p).length if hasattr(focus,'__len__') else focus
def fbm(h,w,cells,seed,octaves=5):
    """Smooth value noise, 0..1."""
    from scipy.ndimage import zoom
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(octaves):
        ch=max(2,int(cells*2**o*h/w)+2); cw=int(cells*2**o)+2
        if ch>h or cw>w: break
        z=zoom(r.random((ch+1,cw+1)).astype(np.float32),(h/ch*1.02,w/cw*1.02),order=1 if o>2 else 3)[:h,:w]; a+=amp*z; tot+=amp; amp*=.5
    return np.clip(a/tot,0,1)
