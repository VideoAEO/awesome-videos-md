"""Scene helpers shared by every scene: shapes, materials, camera path, and two ways to render the same frame.
real = lifelike picture (Cycles).  data = position, normal and part number for every pixel, which ink.py turns into a drawing."""
import bpy, bmesh, math, os, sys, numpy as np
from mathutils import Vector, Matrix, Quaternion
FPS=24; pi=math.pi
def args(): return sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
def ss(a,b,x): t=min(max((x-a)/(b-a),0.),1.); return t*t*(3-2*t)
def ease(a,b,x): t=min(max((x-a)/(b-a),0.),1.); return 1-(1-t)**4                 # very fast, then settles
def io(a,b,x):
    t=min(max((x-a)/(b-a),0.),1.); return 8*t**4 if t<.5 else 1-8*(1-t)**4
def setup(mode,samples=32,scale=1.,mb=True,trans=8):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; r=s.render; c=s.cycles; r.engine='CYCLES'; r.fps=FPS; r.resolution_x,r.resolution_y=1280,720; r.resolution_percentage=int(100*scale*(2 if mode=='data' else 1)); r.use_persistent_data=True
    c.device='CPU'; c.caustics_reflective=False; c.caustics_refractive=False; r.film_transparent=False
    if mode=='data': c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; c.max_bounces=0; c.filter_width=.01; r.filter_size=.01; r.use_motion_blur=False
    else:
        c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=float(os.environ.get('AT','.05')); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=trans+2; c.glossy_bounces=4; c.diffuse_bounces=2; c.transmission_bounces=trans; c.transparent_max_bounces=12; c.sample_clamp_indirect=4; c.sample_clamp_direct=30; r.use_motion_blur=mb; r.motion_blur_shutter=.5
    v=s.view_layers[0]; v.use_pass_position=v.use_pass_normal=v.use_pass_object_index=v.use_pass_material_index=v.use_pass_uv=(mode=='data'); v.use_pass_z=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    i=r.image_settings
    if mode=='data': i.media_type='MULTI_LAYER_IMAGE'; i.file_format='OPEN_EXR_MULTILAYER'; i.color_depth='32'; i.exr_codec='ZIPS'
    else: i.file_format='PNG'; i.color_mode='RGB'; i.compression=10
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; return s
def world(col,k=1.): b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=k
def link(o): bpy.context.scene.collection.objects.link(o); return o
_m={}; _oi=[0]
def mat(name,idx,col=(.5,.5,.5),rough=.4,metal=0.,ior=None,trans=0.,emit=None,k=1.,coat=0.,aniso=0.):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; m.pass_index=idx; b=m.node_tree.nodes['Principled BSDF']; i=b.inputs
    i['Base Color'].default_value=(*col,1); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal; i['Transmission Weight'].default_value=trans; i['Coat Weight'].default_value=coat; i['Anisotropic'].default_value=aniso
    if ior: i['IOR'].default_value=ior
    if emit: i['Emission Color'].default_value=(*emit,1); i['Emission Strength'].default_value=k
    _m[name]=m; return m
def obj(me,name='o',m=None,parent=None,smooth=35):
    o=link(bpy.data.objects.new(name,me)); _oi[0]+=1; o.pass_index=_oi[0]
    if m and not me.materials: me.materials.append(m)
    if smooth is not None and len(me.polygons):
        me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
        try: me.set_sharp_from_angle(angle=math.radians(smooth))
        except Exception: pass
    if parent: o.parent=parent
    return o
def empty(name='e',parent=None): o=link(bpy.data.objects.new(name,None)); o.parent=parent; return o
def mesh(v,f,name='m',uv=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],[tuple(q) for q in f]); me.update()
    if uv is not None:
        l=me.uv_layers.new(name='uv'); idx=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.asarray(uv,np.float32)[idx].ravel())
    return me
def lathe(prof,seg=128,a0=0.,a1=2*pi,closed=True,name='lathe'):
    """prof = [(r,z)...] closed outline turned round Z."""
    full=abs(a1-a0-2*pi)<1e-6; n=seg if full else seg+1; P=len(prof); v=[];uv=[]
    for i in range(n):
        a=a0+(a1-a0)*i/seg; c,s=math.cos(a),math.sin(a)
        for j,(r,z) in enumerate(prof): v.append((r*c,r*s,z)); uv.append((i/seg,j/P))
    f=[]
    for i in range(seg):
        k=(i+1)%n
        for j in range(P if closed else P-1): q=(j+1)%P; f.append((i*P+j,k*P+j,k*P+q,i*P+q))
    if not full and closed: f.append(tuple(range(P))[::-1]); f.append(tuple((n-1)*P+j for j in range(P)))
    return mesh(v,f,name,uv)
def rbox(w,d,h,b=.02,seg=2,name='box'):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    if b: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); return me
def cyl(r,h,seg=24,b=.01,name='cyl',inner=None):
    z=h/2; o=[(r-b,z),(r,z-b),(r,-z+b),(r-b,-z)]
    if inner: return lathe([(inner,-z),(inner,z)]+o,seg,name=name)
    return lathe([(1e-4,z)]+o+[(1e-4,-z)],seg,name=name,closed=False)
def tube(P,r,sides=8,closed=False,name='tube',prof=None):
    """Sweep a circle (or prof [(side,up)...]) along points P."""
    P=np.asarray(P,float); n=len(P); T=np.gradient(P,axis=0) if not closed else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    up=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([1.,0,0]); N=[]; u=up-T[0]*(up@T[0]); u/=np.linalg.norm(u)
    for t in T: u=u-t*(u@t); u/=np.linalg.norm(u)+1e-9; N.append(u.copy())
    N=np.array(N); B=np.cross(T,N); q=r if np.isscalar(r) else 1.; pr=prof or [(math.cos(2*pi*k/sides)*q,math.sin(2*pi*k/sides)*q) for k in range(sides)]; S=len(pr); rr=np.ones(n) if np.isscalar(r) or prof else np.asarray(r)
    v=np.concatenate([[P[i]+B[i]*a*rr[i]+N[i]*b*rr[i] for a,b in pr] for i in range(n)]); f=[]; uv=[(i/n,k/S) for i in range(n) for k in range(S)]
    for i in range(n if closed else n-1):
        k=(i+1)%n
        for j in range(S): f.append((i*S+j,i*S+(j+1)%S,k*S+(j+1)%S,k*S+j))
    if not closed: f.append(tuple(range(S))[::-1]); f.append(tuple((n-1)*S+j for j in range(S)))
    return mesh(v,f,name,uv)
def join(ms,name='j'):
    """Join (mesh, matrix, material) triples into one mesh."""
    v=[];f=[];mi=[];ml=[];uv=[]
    for me,M,m in ms:
        o=len(v); v+=[tuple(M@x.co) for x in me.vertices]; f+=[tuple(o+i for i in p.vertices) for p in me.polygons]
        if m not in ml: ml.append(m)
        mi+=[ml.index(m)]*len(me.polygons)
    me=mesh(v,f,name); [me.materials.append(m) for m in ml]; me.polygons.foreach_set('material_index',np.array(mi,np.int32)); return me
Rz=lambda a:Matrix.Rotation(a,4,'Z'); Rx=lambda a:Matrix.Rotation(a,4,'X'); Ry=lambda a:Matrix.Rotation(a,4,'Y'); Tr=lambda x,y,z:Matrix.Translation((x,y,z))
def soft_edges(l):
    """Lamp fades to nothing at its edges, so reflections look like soft window light, not hard boxes."""
    l.use_nodes=True; t=l.node_tree; e=next(n for n in t.nodes if n.type=='EMISSION'); g=t.nodes.new('ShaderNodeNewGeometry'); x=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Parametric'],x.inputs[0])
    def M(op,a,b=None):
        n=t.nodes.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: t.links.new(v,n.inputs[i])
        return n.outputs[0]
    f=lambda c:M('POWER',M('MULTIPLY',M('MULTIPLY',c,M('SUBTRACT',1.,c)),4.),1.6)
    t.links.new(M('MULTIPLY',M('MULTIPLY',f(x.outputs[0]),f(x.outputs[1])),3.2),e.inputs['Strength'])
def area(loc,tgt,size,power,col=(1,1,1),spread=180,cam=False):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=col; l.spread=math.radians(spread); o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; soft_edges(l); return o
def lerpkeys(K,t):
    """K=[(t,value...)...]: smooth path through keys (monotone Hermite, flat ends)."""
    T=[k[0] for k in K]; V=np.array([np.hstack(k[1:]) for k in K],float)
    if t<=T[0]: return V[0]
    if t>=T[-1]: return V[-1]
    i=max(j for j in range(len(T)) if T[j]<=t); d=np.diff(V,axis=0)/np.diff(T)[:,None]; m=np.zeros_like(V)
    for j in range(1,len(T)-1):
        a,b=d[j-1],d[j]; h0,h1=T[j]-T[j-1],T[j+1]-T[j]; same=a*b>0; w1,w2=2*h1+h0,h1+2*h0
        with np.errstate(all='ignore'): m[j]=np.where(same,(w1+w2)/(w1/np.where(same,a,1)+w2/np.where(same,b,1)),0)
    h=T[i+1]-T[i]; s=(t-T[i])/h; return (2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*h*m[i+1]
def camera(path,f0,f1,fstop=None,clip=(.01,500)):
    """path(t) -> (loc, target, lens, roll[, focus distance])"""
    c=bpy.data.cameras.new('cam'); o=link(bpy.data.objects.new('cam',c)); bpy.context.scene.camera=o; c.sensor_width=36; c.clip_start,c.clip_end=clip; o.rotation_mode='QUATERNION'; prev=None
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop
    for f in range(f0-1,f1+2):
        r=path(f/FPS); q=(Vector(r[1])-Vector(r[0])).to_track_quat('-Z','Y')@Matrix.Rotation(r[3],4,'Z').to_quaternion()
        if prev and prev.dot(q)<0: q.negate()
        prev=q.copy(); o.location=r[0]; o.rotation_quaternion=q; c.lens=r[2]; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); c.keyframe_insert('lens',frame=f)
        if fstop: c.dof.focus_distance=r[4] if len(r)>4 else (Vector(r[1])-Vector(r[0])).length; c.dof.keyframe_insert('focus_distance',frame=f)
    return o
def bake(o,fn,f0,f1):
    """Keyframe an object from fn(t) -> (loc, euler, scale)."""
    for f in range(f0-1,f1+2):
        l,r,s=fn(f/FPS); o.location=l; o.rotation_euler=r; o.scale=(s,s,s) if np.isscalar(s) else s
        for p in('location','rotation_euler','scale'): o.keyframe_insert(p,frame=f)
def run(mode,out,f0,f1,step,per=None):
    s=bpy.context.scene; os.makedirs(out,exist_ok=True)
    for f in range(f0,f1+1,step):
        p=f'{out}/{f:04d}.'+('exr' if mode=='data' else 'png')
        if os.path.exists(p) and not os.environ.get('FORCE'): continue
        s.frame_set(f)
        if per: per(f/FPS); bpy.context.view_layer.update()
        s.render.filepath=p; bpy.ops.render.render(write_still=True)
