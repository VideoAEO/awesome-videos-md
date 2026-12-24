"""The valley in Blender (Cycles, CPU). python valley.py MODE out_prefix first last step
MODE real = sunrise light, wire = blue line twin, look tests with SAMP/RX/RY."""
import bpy, bmesh, math, sys, os, json, numpy as np
from mathutils import Vector, Matrix
A=sys.argv[sys.argv.index('--')+1:]; MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4])
LIT=('real',); E=os.environ.get; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=24
sys.path.insert(0,ROOT+'/tools'); from path import cam_at, TURB, SUN_AZ, SUN_EL, BALLOON, BURST_T
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=sc.render; R.engine='CYCLES'; sc.cycles.device='CPU'
sc.cycles.samples=int(E('SAMP','10' if MODE!='wire' else '10')); sc.cycles.use_denoising=MODE!='wire'; sc.cycles.max_bounces=3; sc.cycles.diffuse_bounces=1; sc.cycles.glossy_bounces=2; sc.cycles.transmission_bounces=0; sc.cycles.caustics_reflective=False; sc.cycles.use_adaptive_sampling=False
R.resolution_x=int(E('RX',1280)); R.resolution_y=int(E('RY',720)); R.fps=FPS; R.use_persistent_data=True; R.use_motion_blur=MODE!='wire'; R.motion_blur_shutter=.45
h=np.maximum(np.load(ROOT+'/tex/height.npy'),-.6); step=int(E('STEP',1 if MODE in LIT else 1)); h=h[::step,::step]; N=h.shape[0]; S=160.
def link(o): sc.collection.objects.link(o); return o
def grid(h,name):
    N=h.shape[0]; ax=np.linspace(-S/2,S/2,N,dtype=np.float32); X,Y=np.meshgrid(ax,ax); co=np.stack([X,Y,h],-1).reshape(-1,3).astype(np.float32)
    i=np.arange(N*N).reshape(N,N); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel().astype(np.int32)); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); return link(bpy.data.objects.new(name,me))
class Mat:
    def __init__(s,n): s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,k,**kw):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,v in kw.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=None):
        x=s.n('Math',operation=op)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
anim=[]
if MODE in ('real','wire'):
    ter=grid(h,'terrain'); g=Mat('ground'); geo=g.n('NewGeometry'); 
    sep=g.n('SeparateXYZ'); g.l(geo.outputs['Position'],sep.inputs[0]); comb=g.n('CombineXYZ'); g.l(g.math('ADD',g.math('DIVIDE',sep.outputs[0],S),.5),comb.inputs[0]); g.l(g.math('ADD',g.math('DIVIDE',sep.outputs[1],S),.5),comb.inputs[1])
    if MODE in LIT:
        im=cvimg=bpy.data.images.load(ROOT+'/tex/ground.png'); tx=g.n('TexImage',image=im,extension='EXTEND')
        # the picture is stored top row first; flip v
        inv=g.n('CombineXYZ'); s2=g.n('SeparateXYZ'); g.l(comb.outputs[0],s2.inputs[0]); g.l(s2.outputs[0],inv.inputs[0]); g.l(g.math('SUBTRACT',1.0,s2.outputs[1]),inv.inputs[1]); g.l(inv.outputs[0],tx.inputs[0])
        n1=g.n('TexNoise'); n1.inputs['Scale'].default_value=3.2; n1.inputs['Detail'].default_value=5; n1.inputs['Roughness'].default_value=.68; g.l(geo.outputs['Position'],n1.inputs['Vector'])
        bp=g.n('Bump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.12; g.l(n1.outputs[0],bp.inputs['Height']); g.l(bp.outputs[0],g.b.inputs['Normal'])
        mx=g.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=.55; g.l(tx.outputs[0],mx.inputs[6]); rr=g.n('MapRange'); rr.inputs[1].default_value=.3; rr.inputs[2].default_value=.7; rr.inputs[3].default_value=.45; rr.inputs[4].default_value=1.55; g.l(n1.outputs[0],rr.inputs[0]); g.l(rr.outputs[0],mx.inputs[7])
        g.l(mx.outputs[2],g.b.inputs['Base Color']); g.b.inputs['Roughness'].default_value=.92; g.b.inputs['Specular IOR Level'].default_value=.15
    else:
        # twin: fine survey grid plus height contours, all light, no shading
        def line(v,period,w):
            a=g.math('PINGPONG',v,period/2); cd=g.n('CameraData'); ww=g.math('MULTIPLY',cd.outputs['View Distance'],w); r=g.math('SUBTRACT',1.0,g.math('DIVIDE',a,ww)); return g.math('MAXIMUM',r,0.0)
        cd=g.n('CameraData'); gr=g.math('MAXIMUM',line(sep.outputs[0],.8,.0011),line(sep.outputs[1],.8,.0011)); ct=line(sep.outputs[2],.5,.0011)
        fr=g.n('LayerWeight'); fr.inputs[0].default_value=.35
        near=g.math('POWER',2.718,g.math('DIVIDE',cd.outputs['View Distance'],-26.)); val=g.math('ADD',g.math('MULTIPLY',gr,g.math('MULTIPLY',near,.30)),g.math('MULTIPLY',ct,g.math('ADD',g.math('MULTIPLY',near,.42),.05)))
        val=g.math('ADD',val,g.math('MULTIPLY',fr.outputs['Facing'],.045))
        em=g.n('Emission'); em.inputs[0].default_value=(.20,.55,1.,1); g.l(val,em.inputs[1]); base=g.n('Emission'); base.inputs[0].default_value=(.0045,.014,.036,1); ad=g.n('AddShader'); g.l(em.outputs[0],ad.inputs[0]); g.l(base.outputs[0],ad.inputs[1]); g.l(ad.outputs[0],g.o.inputs[0])
    ter.data.materials.append(g.m)
    # lake
    bpy.ops.mesh.primitive_plane_add(size=S,location=(0,0,.35)); lake=bpy.context.object; w=Mat('lake')
    if MODE in LIT:
        w.b.inputs['Base Color'].default_value=(.006,.022,.030,1); w.b.inputs['Roughness'].default_value=.05; w.b.inputs['IOR'].default_value=1.33
        ge=w.n('NewGeometry'); mp=w.n('Mapping'); mp.inputs['Scale'].default_value=(1.,2.3,1); w.l(ge.outputs['Position'],mp.inputs[0]); hs=[]
        for scl,amt in((2.2,.6),(9.,.35)):
            k=w.n('TexNoise',noise_dimensions='4D'); k.inputs['Scale'].default_value=scl; k.inputs['Detail'].default_value=4; w.l(mp.outputs[0],k.inputs['Vector']); d=k.inputs['W'].driver_add('default_value').driver; d.expression='frame/60'; hs.append(w.math('MULTIPLY',k.outputs[0],amt))
        b=w.n('Bump'); b.inputs['Strength'].default_value=.10; b.inputs['Distance'].default_value=.10; w.l(w.math('ADD',*hs),b.inputs['Height']); w.l(b.outputs[0],w.b.inputs['Normal'])
    else:
        ge=w.n('NewGeometry'); sp=w.n('SeparateXYZ'); w.l(ge.outputs['Position'],sp.inputs[0]); cd=w.n('CameraData')
        wv=w.math('ADD',sp.outputs[1],w.math('MULTIPLY',w.math('SINE',w.math('MULTIPLY',sp.outputs[0],1.7)),.10)); a=w.math('PINGPONG',wv,.3); r=w.math('MAXIMUM',w.math('SUBTRACT',1.,w.math('DIVIDE',a,w.math('MULTIPLY',cd.outputs['View Distance'],.0010))),0.)
        v=w.math('MULTIPLY',r,w.math('MULTIPLY',w.math('POWER',2.718,w.math('DIVIDE',cd.outputs['View Distance'],-20.)),.16)); em=w.n('Emission'); em.inputs[0].default_value=(.25,.7,1,1); w.l(v,em.inputs[1]); bs=w.n('Emission'); bs.inputs[0].default_value=(.002,.007,.020,1); ad=w.n('AddShader'); w.l(em.outputs[0],ad.inputs[0]); w.l(bs.outputs[0],ad.inputs[1]); w.l(ad.outputs[0],w.o.inputs[0])
    lake.data.materials.append(w.m)
    # plain material helper for things on the ground
    def solid(n,col,rough=.5,glow=None):
        m=Mat(n)
        if MODE in LIT: m.b.inputs['Base Color'].default_value=(*col,1); m.b.inputs['Roughness'].default_value=rough
        else:
            lw=m.n('LayerWeight'); lw.inputs[0].default_value=.25; k=m.math('ADD',m.math('MULTIPLY',lw.outputs['Facing'],glow or .5),.05*(glow or .5)); e=m.n('Emission'); e.inputs[0].default_value=(.35,.78,1,1); m.l(k,e.inputs[1]); m.l(e.outputs[0],m.o.inputs[0])
        return m.m
    # conifers: three stacked cones, one instance per small quad
    T=np.load(ROOT+'/tex/trees.npy'); T=T[::1] if MODE in LIT else T[::4]
    bm=bmesh.new()
    for z,r,hh in((.18,.21,.42),(.42,.165,.36),(.66,.115,.36)): bmesh.ops.create_cone(bm,cap_ends=False,segments=7,radius1=r,radius2=.0,depth=hh,matrix=Matrix.Translation((0,0,z+hh/2-.02)))
    me=bpy.data.meshes.new('tree'); bm.to_mesh(me); tree=link(bpy.data.objects.new('tree',me)); tm=solid('needles',(.016,.034,.013),.9,.16); me.materials.append(tm)
    c=T[:,:3]; s=T[:,3]*1.0; a=T[:,4]; q=np.array([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]]); ca,sa=np.cos(a)[:,None],np.sin(a)[:,None]
    vx=c[:,0:1]+s[:,None]*(q[:,0]*ca-q[:,1]*sa); vy=c[:,1:2]+s[:,None]*(q[:,0]*sa+q[:,1]*ca); vz=np.repeat(c[:,2:3],4,1); co=np.stack([vx,vy,vz],-1).reshape(-1,3).astype(np.float32); n=len(T)
    pm=bpy.data.meshes.new('spots'); pm.vertices.add(n*4); pm.vertices.foreach_set('co',co.ravel()); pm.loops.add(n*4); pm.loops.foreach_set('vertex_index',np.arange(n*4,dtype=np.int32)); pm.polygons.add(n); pm.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); pm.update(calc_edges=True)
    spots=link(bpy.data.objects.new('spots',pm)); tree.parent=spots; spots.instance_type='FACES'; spots.use_instance_faces_scale=True; spots.instance_faces_scale=1.35; spots.show_instancer_for_render=False
    # wind turbines
    white=solid('turbine',(.78,.80,.82),.35,2.6)
    def cone(r1,r2,d,loc,rot=(0,0,0),seg=24):
        bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r1,radius2=r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(white); return o
    bm=bmesh.new(); prof=[(0.03,.018),(.10,.044),(.22,.040),(.62,.014)]
    for k in range(3):
        M=Matrix.Rotation(k*2.0944,4,'Y'); ring=[]
        for z,w_ in prof: ring.append([bm.verts.new(M@Vector(p)) for p in((-w_*.35,-.006,z),(0,.008,z),(w_*.75,.0,z),(0,-.010,z))])
        for p,q in zip(ring,ring[1:]):
            for i in range(4): bm.faces.new((p[i],p[(i+1)%4],q[(i+1)%4],q[i]))
    bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=.034); bm.normal_update(); rm=bpy.data.meshes.new('rotor'); bm.to_mesh(rm); rm.materials.append(white)
    hz=lambda x,y:float(h[int(round((y/S+.5)*(N-1))),int(round((x/S+.5)*(N-1)))])
    info=[]
    for i,(x,y) in enumerate(TURB):
        z=hz(x,y)-.03; k=1.55; cone(.034*k,.019*k,1.0*k,(x,y,z+.5*k)); nb_=cone(.030*k,.024*k,.13*k,(x,y+.02*k,z+1.02*k),(math.pi/2,0,0)); ro=link(bpy.data.objects.new('rotor%d'%i,rm)); ro.scale=(k,k,k); ro.location=(x,y-.065*k,z+1.02*k); ro.rotation_euler=(0,0,0)
        d=ro.driver_add('rotation_euler',1).driver; d.expression=f'{i*.7}+frame*{.085+.012*(i%3)}'; info.append((x,y,z,z+1.02*k))
    json.dump(info,open(ROOT+'/tex/turbines.json','w'))
    # sky and sun
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']
    if MODE in LIT:
        sky=nt.nodes.new('ShaderNodeTexSky'); sky.sky_type='MULTIPLE_SCATTERING'; sky.sun_elevation=math.radians(SUN_EL); sky.sun_rotation=math.radians(SUN_AZ); sky.altitude=600; sky.sun_disc=False; nt.links.new(sky.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(E('SKY','.16'))
        l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=float(E('SUNP','6.5')); l.data.angle=math.radians(.8); l.data.color=(1,.66,.40)
        az,el=math.radians(SUN_AZ),math.radians(SUN_EL+3.0); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); l.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    else: bg.inputs[0].default_value=(.0025,.008,.022,1); bg.inputs[1].default_value=1
else: exec(open(ROOT+'/tools/toy.py').read())
exec(open(ROOT+'/tools/balloon.py').read())
cam=link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam'))); sc.camera=cam; cam.data.clip_end=400; cam.rotation_mode='QUATERNION'; cam.data.sensor_width=36
prev=None
for f in range(min(F0,0)-2,F1+3):
    p,at,lens,roll=cam_at(f/FPS); p=Vector(p); q=(Vector(at)-p).to_track_quat('-Z','Y')@Matrix.Rotation(roll,4,'Z').to_quaternion()
    if prev and prev.dot(q)<0: q.negate()
    prev=q.copy(); cam.location=p; cam.rotation_quaternion=q; cam.data.lens=lens; cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f); cam.data.keyframe_insert('lens',frame=f)
vl=sc.view_layers[0]; vl.use_pass_z=True
R.image_settings.media_type='MULTI_LAYER_IMAGE'; R.image_settings.file_format='OPEN_EXR_MULTILAYER'; R.image_settings.color_depth='16'; R.image_settings.exr_codec='DWAA'
for f in range(F0,F1+1,ST): sc.frame_set(f); [q(f) for q in anim]; R.filepath=f'{OUT}{f:04d}.exr'; bpy.ops.render.render(write_still=True)
