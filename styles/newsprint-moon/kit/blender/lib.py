"""Blender helpers for the Lime Border street, town and object scenes."""
import bpy, math, random
import numpy as np
from mathutils import Vector
ROOT='/home/user/w/'
def reset(w,h,spp,exposure=0.0,look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=0.05
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=5
    c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95
    s.view_settings.view_transform='AgX'; s.view_settings.look=look; s.view_settings.exposure=exposure
    s.render.use_persistent_data=True
    return s
def sky(elev,rot,strength=0.35,sun=4.0,col=(1,.93,.82),angle=0.6):
    """rot: compass angle the light comes FROM, degrees, 0 = -Y (camera side), positive = +X"""
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree
    t=nt.nodes.new('ShaderNodeTexSky'); 
    try: t.sky_type='MULTIPLE_SCATTERING'
    except Exception: pass
    t.sun_disc=False; t.sun_elevation=math.radians(elev); t.sun_rotation=math.radians(180-rot)
    bg=nt.nodes['Background']; nt.links.new(t.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength
    l=bpy.data.lights.new('sun','SUN'); l.energy=sun; l.angle=math.radians(angle); l.color=col
    o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o)
    r=math.radians(rot); e=math.radians(elev)
    d=Vector((math.sin(r)*math.cos(e),-math.cos(r)*math.cos(e),math.sin(e)))
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
class M:
    """small node wrapper"""
    def __init__(s,name,col=(.8,.8,.8),rough=.6,metal=0,**k):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.nt=s.m.node_tree; s.b=s.nt.nodes['Principled BSDF']
        s.b.inputs['Base Color'].default_value=(*col,1); s.b.inputs['Roughness'].default_value=rough; s.b.inputs['Metallic'].default_value=metal
        for a,v in k.items(): s.b.inputs[a.replace('_',' ')].default_value=v
    def n(s,t,**k):
        n=s.nt.nodes.new('ShaderNode'+t)
        for a,v in k.items():
            if a.startswith('i_'): n.inputs[a[2:].replace('_',' ')].default_value=v
            else: setattr(n,a,v)
        return n
    def l(s,a,b): s.nt.links.new(a,b)
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def wallvec(s):
        sp=s.n('SeparateXYZ'); s.l(s.pos(),sp.inputs[0]); a=s.n('Math',operation='ADD'); s.l(sp.outputs[0],a.inputs[0]); s.l(sp.outputs[1],a.inputs[1])
        c=s.n('CombineXYZ'); s.l(a.outputs[0],c.inputs[0]); s.l(sp.outputs[2],c.inputs[1]); return c.outputs[0]
    def noise(s,vec,scale,detail=4,rough=.6):
        n=s.n('TexNoise',i_Scale=scale,i_Detail=detail,i_Roughness=rough); s.l(vec,n.inputs['Vector']); return n.outputs['Fac']
    def ramp(s,f,stops):
        r=s.n('ValToRGB'); s.l(f,r.inputs[0]); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for x,(p,c) in zip(e,stops): x.position=p; x.color=(*c,1) if len(c)==3 else c
        return r.outputs[0]
    def mul(s,a,b,f=1.0,mode='MULTIPLY'):
        m=s.n('Mix',data_type='RGBA',blend_type=mode); m.inputs[0].default_value=f; s.l(a,m.inputs[6]); s.l(b,m.inputs[7]); return m.outputs[2]
    def bump(s,h,strength=.4,dist=.01):
        b=s.n('Bump',i_Strength=strength,i_Distance=dist); s.l(h,b.inputs['Height']); s.l(b.outputs[0],s.b.inputs['Normal']); return b
    def col(s,c): s.l(c,s.b.inputs['Base Color'])
def g(v): return (v,v,v)
def brick(name,c1,c2,mortar,bw=.225,rh=.075,ms=.006,grime=.5):
    m=M(name,rough=.9); v=m.wallvec()
    t=m.n('TexBrick',i_Scale=1,i_Mortar_Size=ms,i_Mortar_Smooth=.2,i_Bias=0,i_Brick_Width=bw,i_Row_Height=rh); t.offset=.5
    m.l(v,t.inputs['Vector']); t.inputs['Color1'].default_value=(*c1,1); t.inputs['Color2'].default_value=(*c2,1); t.inputs['Mortar'].default_value=(*mortar,1)
    p=m.pos(); a=m.ramp(m.noise(p,1.1,6,.7),[(.32,g(1-grime)),(.62,g(1))]); f=m.ramp(m.noise(p,60,3),[(.3,g(.72)),(.7,g(1.12))])
    sp=m.n('SeparateXYZ'); m.l(p,sp.inputs[0]); low=m.ramp(sp.outputs[2],[(0,g(.55)),(.55,g(1))])
    m.col(m.mul(m.mul(m.mul(t.outputs[0],a),f),low))
    ad=m.n('Math',operation='MULTIPLY_ADD'); m.l(t.outputs['Fac'],ad.inputs[0]); ad.inputs[1].default_value=-1; m.l(m.noise(p,45,4),ad.inputs[2])
    m.bump(ad.outputs[0],.7,.008); return m.m
def slabs(name,c1,c2,mortar,bw=.9,rh=.6,ms=.008):
    m=M(name,rough=.88); p=m.pos()
    t=m.n('TexBrick',i_Scale=1,i_Mortar_Size=ms,i_Mortar_Smooth=.3,i_Bias=0,i_Brick_Width=bw,i_Row_Height=rh); m.l(p,t.inputs['Vector'])
    t.inputs['Color1'].default_value=(*c1,1); t.inputs['Color2'].default_value=(*c2,1); t.inputs['Mortar'].default_value=(*mortar,1)
    a=m.ramp(m.noise(p,1.7,7,.7),[(.3,g(.62)),(.65,g(1))]); f=m.ramp(m.noise(p,130,2),[(.3,g(.7)),(.7,g(1.15))])
    st=m.ramp(m.noise(p,6,2,.4),[(.24,g(.55)),(.3,g(1))])
    m.col(m.mul(m.mul(m.mul(t.outputs[0],a),f),st)); ad=m.n('Math',operation='MULTIPLY_ADD'); m.l(t.outputs['Fac'],ad.inputs[0]); ad.inputs[1].default_value=-1.5; m.l(m.noise(p,110,3),ad.inputs[2]); m.bump(ad.outputs[0],.5,.006); return m.m
def rough(name,c,r=.85,scale=3,lo=.7,fine=90,b=.3,metal=0):
    m=M(name,c,r,metal); p=m.pos(); base=m.n('RGB'); base.outputs[0].default_value=(*c,1)
    a=m.ramp(m.noise(p,scale,7,.7),[(.3,g(lo)),(.66,g(1))]); f=m.ramp(m.noise(p,fine,3),[(.3,g(.8)),(.7,g(1.1))])
    m.col(m.mul(m.mul(base.outputs[0],a),f)); m.bump(m.noise(p,fine,3),b,.004); return m.m
def paint(name,c,r=.38,wear=.55):
    m=M(name,c,r); p=m.pos(); base=m.n('RGB'); base.outputs[0].default_value=(*c,1)
    a=m.ramp(m.noise(p,2.2,6,.7),[(.28,g(wear)),(.6,g(1))]); sp=m.n('SeparateXYZ'); m.l(p,sp.inputs[0]); low=m.ramp(sp.outputs[2],[(.12,g(.5)),(.5,g(1))])
    m.col(m.mul(m.mul(base.outputs[0],a),low)); m.bump(m.noise(p,25,3),.12,.004); return m.m
def glass(name='glass',c=(.012,.016,.02)): return M(name,c,.04,0,Specular_IOR_Level=.9).m
_bx={}
def box(x0,y0,z0,x1,y1,z1,mat,bev=0,rot=None):
    vs=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    cx=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); vs=[Vector(v)-cx for v in vs]
    fs=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b'); me.from_pydata(vs,[],fs); me.materials.append(mat); o=bpy.data.objects.new('b',me); o.location=cx
    if rot: o.rotation_euler=rot
    bpy.context.collection.objects.link(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def cyl(p,q,r,mat,r2=None,v=20):
    p,q=Vector(p),Vector(q); d=q-p
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(p+q)/2,rotation=d.to_track_quat('Z','Y').to_euler())
    o=bpy.context.object; o.data.materials.append(mat); o.data.shade_smooth() if v>8 else None; return o
def wall(x0,x1,z0,z1,y,ops,mat,t=.35):
    xs=sorted({x0,x1,*[o[0] for o in ops],*[o[1] for o in ops]}); zs=sorted({z0,z1,*[o[2] for o in ops],*[o[3] for o in ops]})
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(zs,zs[1:]):
            if not any(o[0]<=a and b<=o[1] and o[2]<=c and d<=o[3] for o in ops): box(a,y,c,b,y+t,d,mat)
def window(x0,x1,z0,z1,y,frame,gl,cols=2,rows=2,sill=None,d=.14,f=.06):
    box(x0,y+d+.03,z0,x1,y+d+.05,z1,gl)
    for a,b,c,e in((x0,x0+f,z0,z1),(x1-f,x1,z0,z1),(x0,x1,z0,z0+f),(x0,x1,z1-f,z1)): box(a,y+d-.03,c,b,y+d+.06,e,frame,.006)
    for i in range(1,cols): x=x0+(x1-x0)*i/cols; box(x-.014,y+d,z0,x+.014,y+d+.04,z1,frame)
    for i in range(1,rows): z=z0+(z1-z0)*i/rows; k=.03 if i*2==rows else .014; box(x0,y+d,z-k,x1,y+d+.045,z+k,frame)
    if sill: box(x0-.1,y-.08,z0-.12,x1+.1,y+.2,z0,sill,.012); box(x0-.14,y-.03,z1,x1+.14,y+.2,z1+.24,sill,.012)
def text(s,loc,size,mat,rot=(math.pi/2,0,0),ext=.012,font='alfa',align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=align; c.align_y='CENTER'; c.font=bpy.data.fonts.load(ROOT+f'fonts/{font}.ttf'); c.materials.append(mat)
    o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=rot; bpy.context.collection.objects.link(o); return o
def leaves(blobs,n,mat,size=.11,seed=1):
    """blobs: (x,y,z,rx,ry,rz). One mesh of folded leaf quads."""
    R=np.random.default_rng(seed); V=[];
    w=np.array([b[3]*b[4]*b[5] for b in blobs]); k=R.choice(len(blobs),n,p=w/w.sum()); B=np.array(blobs)[k]
    d=R.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; rad=R.random(n)**.45
    c=B[:,:3]+d*rad[:,None]*B[:,3:]; u=R.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(u,R.normal(size=(n,3))); v/=np.linalg.norm(v,axis=1)[:,None]
    s=size*(.6+.8*R.random(n))[:,None]; vs=np.stack([c-u*s,c-v*s*.45,c+u*s,c+v*s*.45],1).reshape(-1,3)
    me=bpy.data.meshes.new('lv'); me.from_pydata(vs.tolist(),[],(np.arange(n*4).reshape(-1,4)).tolist()); me.materials.append(mat); o=bpy.data.objects.new('lv',me); bpy.context.collection.objects.link(o); return o
def leafmat(c=(.10,.19,.025)):
    m=M('leaf',c,.55); i=m.n('NewGeometry').outputs['Random Per Island']; m.col(m.ramp(i,[(0,tuple(x*.55 for x in c)),(.5,c),(1,(c[0]*2.1,c[1]*1.55,c[2]))]))
    t=m.n('BsdfTranslucent'); t.inputs[0].default_value=(c[0]*2.6,c[1]*2.4,c[2]*1.5,1); mx=m.n('MixShader'); mx.inputs[0].default_value=.35; out=m.nt.nodes['Material Output']
    m.l(m.b.outputs[0],mx.inputs[1]); m.l(t.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],out.inputs[0]); return m.m
def camera(loc,look,lens,fstop=None,focus=None,roll=0):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; c.clip_end=5000; c.clip_start=.01
    aim(o,loc,look,roll)
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(look)-Vector(loc)).length
    return o
def aim(o,loc,look,roll=0):
    o.location=loc; q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'
    from mathutils import Quaternion
    o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll))
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
