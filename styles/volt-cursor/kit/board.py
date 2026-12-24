"""Skateboard scenes for Volt Cursor, made in Blender (bpy). 1 unit = 10 cm.
   python board.py <scene> <white|colour> still <out.png> [w h samples]
   python board.py <scene> <white|colour> clip <outdir> <first> <last>   (30 fps frames)
   Scenes: studio street air steps wheel rail tunnel"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix, Euler
D=bpy.data; R=math.radians
def reset(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.04
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3
    r=s.render; r.resolution_x,r.resolution_y=w,h; r.fps=30; r.use_motion_blur=True; r.motion_blur_shutter=.5; r.use_persistent_data=True
    r.image_settings.file_format='PNG'; r.image_settings.compression=15
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; return s
def world(col,s): 
    n=bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value=(*col,1); n.inputs[1].default_value=s
def mat(name,base,rough=.4,metal=0,spec=.5,coat=0,emit=None,es=0):
    m=D.materials.new(name); m.use_nodes=True; i=m.node_tree.nodes['Principled BSDF'].inputs
    i['Base Color'].default_value=(*base,1); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal; i['Specular IOR Level'].default_value=spec; i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=.12
    if emit: i['Emission Color'].default_value=(*emit,1); i['Emission Strength'].default_value=es
    return m
def bump(m,scale,strength,dist=.02,detail=4):
    t=m.node_tree; co=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail
    b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    t.links.new(co.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs['Fac'],b.inputs['Height']); t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal']); return n
def obj(name,v,f,m,parent=None,smooth=35):
    me=D.meshes.new(name); me.from_pydata(v,[],f); me.validate(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=D.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.parent=parent; me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=R(smooth))
    return o
def box(name,a,b,m,parent=None,bev=.02):
    v=[(x,y,z) for x in (a[0],b[0]) for y in (a[1],b[1]) for z in (a[2],b[2])]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=obj(name,v,f,m,parent)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3; d.harden_normals=False
    return o
def lathe(name,prof,m,parent=None,n=64,axis='Y'):
    v=[];f=[];p=len(prof)
    for k in range(n):
        a=2*math.pi*k/n; v+=[(r*math.cos(a),y,r*math.sin(a)) for r,y in prof]
    for k in range(n):
        for j in range(p-1): a=k*p+j; b=((k+1)%n)*p+j; f.append((a,a+1,b+1,b))
    o=obj(name,v,f,m,parent)
    if axis=='X': o.data.transform(Matrix.Rotation(R(90),4,'Z'))
    if axis=='Z': o.data.transform(Matrix.Rotation(R(90),4,'X'))
    return o
def empty(name,parent=None): o=D.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.parent=parent; return o
# ---------------------------------------------------------------- the board
L=4.05; HW=1.03; TH=.115; ZD=1.02
def deck_z(x,y):
    a=max(0,abs(x)-2.75); return ZD+.40*a**1.45*1.05+.10*(y/HW)**2
def deck_w(x):
    a=max(0,(abs(x)-2.95)/(L-2.95)); return HW*(1-min(1,a)**2.6)**.5 if a>0 else HW
def graphic(m,kind):
    """Underside print: slanted bands drawn from the object coordinates."""
    t=m.node_tree; b=t.nodes['Principled BSDF']; N=t.nodes.new; co=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Object'],s.inputs[0])
    q=N('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.55; t.links.new(s.outputs['Y'],q.inputs[0]); t.links.new(s.outputs['X'],q.inputs[2])
    d=N('ShaderNodeMapRange'); d.inputs['From Min'].default_value=-4.4; d.inputs['From Max'].default_value=4.4; t.links.new(q.outputs[0],d.inputs['Value'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
    A,B,C,K=((.93,.20,.045),(.95,.84,.66),(.10,.42,.40),(.035,.03,.05)) if kind=='colour' else ((.80,.81,.83),(.66,.67,.70),(.86,.87,.88),(.55,.56,.6))
    stops=[(0,A),(.30,B),(.335,A),(.36,B),(.42,C),(.56,B),(.59,K),(.615,B),(.65,A)]
    while len(e)<len(stops): e.new(.5)
    for el,(p,c) in zip(e,stops): el.position=p; el.color=(*c,1)
    t.links.new(d.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color']); return m
def board(kind,wet=True):
    col=kind=='colour'; root=empty('board')
    grip=mat('grip',(.022,.022,.026) if col else (.62,.63,.65),.75); bump(grip,140,.5,.01,2)
    under=graphic(mat('under',(1,1,1),.28,coat=.7),kind); ply=mat('ply',(.62,.36,.17) if col else (.72,.73,.75),.45)
    steel=mat('steel',(.62,.63,.66),.22,1); wheelm=mat('wheel',(.60,.93,.78) if col else (.86,.87,.89),.33,coat=.3); core=mat('core',(.93,.20,.045) if col else (.7,.71,.73),.35)
    rub=mat('rub',(.95,.84,.66) if col else (.6,.61,.63),.5); dark=mat('dark',(.02,.02,.025),.4)
    if wet: bump(under,26,.10,.02,1); bump(wheelm,18,.06,.02,1)
    nx,ny=120,18; v=[];f=[]
    xs=[L*math.sin(math.pi/2*(2*i/nx-1)) if False else -L+2*L*i/nx for i in range(nx+1)]
    xs=[math.copysign(L*(1-(1-abs(x)/L)**1.35),x) for x in xs]
    for s in (0,1):
        for x in xs:
            w=max(deck_w(x),.012)
            for j in range(ny+1): y=w*(2*j/ny-1); v.append((x,y,deck_z(x,y)-(TH if s else 0)))
    M=(nx+1)*(ny+1); g=lambda i,j:i*(ny+1)+j; tops=[];bots=[];side=[]
    for i in range(nx):
        for j in range(ny): a=(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)); tops.append(a); bots.append(tuple(M+q for q in a[::-1]))
        for j in (0,ny): side.append((g(i,j),g(i+1,j),M+g(i+1,j),M+g(i,j)))
    for i in (0,nx):
        for j in range(ny): side.append((g(i,j),g(i,j+1),M+g(i,j+1),M+g(i,j)))
    o=obj('deck',v,tops+bots+side,grip,root,40); o.data.materials.append(under); o.data.materials.append(ply)
    # recalc_face_normals keeps face order, so the index ranges still hold
    for k,p in enumerate(o.data.polygons): p.material_index=0 if k<len(tops) else 1 if k<len(tops)+len(bots) else 2
    wheels=[]
    for sx in (-1,1):
        T=empty('truck',root); T.location=(sx*2.15,0,0); T.scale=(sx,1,1)
        box('base',(-.55,-.28,ZD-TH-.09),(.5,.28,ZD-TH-.005),steel,T,.04)
        lathe('bush1',[(0,-.12),(.17,-.12),(.19,-.04),(.19,.04),(.17,.12),(0,.12)],rub,T,40,'Z').location=(-.06,0,.70)
        lathe('bush2',[(0,-.09),(.14,-.09),(.16,0),(.14,.09),(0,.09)],rub,T,40,'Z').location=(-.12,0,.45)
        lathe('pin',[(0,-.36),(.05,-.36),(.05,.36),(0,.36)],steel,T,24,'Z').location=(-.09,0,.58)
        # hanger: a tapered body along y
        hv=[];hf=[];S=[(-.78,.10,.27,.10),(-.5,.13,.29,.13),(-.22,.20,.40,.20),(0,.24,.46,.24),(.22,.20,.40,.20),(.5,.13,.29,.13),(.78,.10,.27,.10)]
        for y,rx,zc,rz in S:
            for k in range(20): a=2*math.pi*k/20; hv.append((rx*math.cos(a),y,.27+(zc-.27)*.8+rz*math.sin(a)))
        for i in range(len(S)-1):
            for k in range(20): a=i*20+k; b=i*20+(k+1)%20; hf.append((a,b,b+20,a+20))
        hf+=[tuple(range(20)),tuple(range(120,140))[::-1]]; obj('hanger',hv,hf,steel,T,50)
        lathe('axle',[(0,-1.22),(.045,-1.22),(.045,1.22),(0,1.22)],steel,T,20).location=(0,0,.27)
        for sy in (-1,1):
            W=empty('wheel',T); W.location=(0,sy*.98,.27); wheels.append(W)
            lathe('tyre',[(.115,-.15),(.15,-.17),(.215,-.165),(.262,-.12),(.27,-.06),(.27,.06),(.262,.12),(.215,.165),(.15,.17),(.115,.15)],wheelm,W)
            lathe('core',[(.05,-.12),(.12,-.12),(.12,.12),(.05,.12)],core,W,40)
            for q in (-.13,.13): lathe('bear',[(.045,q),(.075,q),(.075,q*1.02),(.112,q*1.02),(.112,q)],steel,W,40)
            for k in range(5): b=box('tick',(-.012,sy*.168,.17),(.012,sy*.172,.225),dark,W,0); b.rotation_euler=(0,2*math.pi*k/5,0)
            lathe('nut',[(0,-.05),(.07,-.05),(.07,.05),(0,.05)],steel,W,6).location=(0,sy*.2,0)
        for bx in (-.4,.32):
            for by in (-.18,.18): lathe('bolt',[(0,.03),(.045,.03),(.06,.0),(0,0)],steel,T,16,'Z').location=(bx,by,ZD-.01)
    root['wheels']=1; return root,wheels
# ---------------------------------------------------------------- places
def ground(rough=(.05,.5),pud=.42,scale=.22,size=400,tint=(.018,.019,.024)):
    m=mat('ground',tint,.4,spec=.6); t=m.node_tree; N=t.nodes.new; b=t.nodes['Principled BSDF']; co=N('ShaderNodeTexCoord')
    p=N('ShaderNodeTexNoise'); p.inputs['Scale'].default_value=scale; p.inputs['Detail'].default_value=3; t.links.new(co.outputs['Object'],p.inputs['Vector'])
    k=N('ShaderNodeMapRange'); k.interpolation_type='SMOOTHSTEP'; k.inputs['From Min'].default_value=pud; k.inputs['From Max'].default_value=pud+.10; t.links.new(p.outputs['Fac'],k.inputs['Value'])
    r=N('ShaderNodeMapRange'); r.inputs['To Min'].default_value=rough[0]; r.inputs['To Max'].default_value=rough[1]; t.links.new(k.outputs[0],r.inputs['Value']); t.links.new(r.outputs[0],b.inputs['Roughness'])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; n.inputs['Roughness'].default_value=.75; t.links.new(co.outputs['Object'],n.inputs['Vector'])
    q=N('ShaderNodeMath'); q.operation='MULTIPLY'; t.links.new(n.outputs['Fac'],q.inputs[0]); t.links.new(k.outputs[0],q.inputs[1])
    u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=.55; u.inputs['Distance'].default_value=.12; t.links.new(q.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
    s=size; return obj('ground',[(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(0,1,2,3)],m,None,0)
def emis(name,c,s):
    m=D.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
def area(loc,to,size,energy,col,spread=180,vis=False):
    l=D.lights.new('a','AREA'); l.energy=energy; l.color=col; l.shape='RECTANGLE'; l.size,l.size_y=size; l.spread=R(spread); o=D.objects.new('a',l); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; return o
def bokeh(rng,n,xr,yr,zr,cols,size=(.25,.6),s=(12,40)):
    ms=[emis(f'bk{i}',c,rng.uniform(*s)) for i,c in enumerate(cols)]
    for i in range(n):
        r=rng.uniform(*size); bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=r,location=(rng.uniform(*xr),rng.uniform(*yr),rng.uniform(*zr))); bpy.context.object.data.materials.append(rng.choice(ms))
def rain(rng,n,c,ext,length=(.5,1.5),r=.0042,s=.9,vel=(0,0,-1.4),tilt=.12):
    """Streaks as thin glowing sticks; keyed to fall, wrapping inside the box."""
    m=emis('rain',(.8,.88,1),s); v=[];f=[]
    out=[]
    for i in range(n):
        l=rng.uniform(*length); x,y,z=[c[k]+rng.uniform(-ext[k],ext[k]) for k in range(3)]; y=abs(y+3)-3; b=len(v)
        for q in range(3): a=2*math.pi*q/3; v+=[(x+r*math.cos(a),y+r*math.sin(a),z),(x+r*math.cos(a)+tilt*l,y+r*math.sin(a),z+l)]
        for q in range(3): p=(q+1)%3; f.append((b+2*q,b+2*p,b+2*p+1,b+2*q+1))
    o=obj('rain',v,f,m,None,0); o.visible_shadow=False; o.visible_diffuse=False; return o
def drops(rng,n,c,ext,r=(.012,.04)):
    m=mat('drop',(.9,.95,1),.02,0,1); m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.6
    m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.8,.9,1,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25
    P=empty('drops')
    for i in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=rng.uniform(*r),location=[c[k]+rng.gauss(0,1)*ext[k] for k in range(3)]); o=bpy.context.object; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.parent=P
    return P
def concrete(name='conc',c=(.16,.165,.18)):
    m=mat(name,c,.38,spec=.5); bump(m,2.4,.5,.10,10); return m
def camera(loc,to,lens,foc=None,f=2.0,roll=0):
    c=D.cameras.new('c'); c.lens=lens; c.sensor_width=36; o=D.objects.new('c',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.clip_end=2000
    aim(o,loc,to,roll)
    if foc is not None: c.dof.use_dof=True; c.dof.focus_distance=(Vector(foc)-Vector(loc)).length; c.dof.aperture_fstop=f/10  # scene is 10x life size
    return o
def aim(o,loc,to,roll=0):
    o.location=loc; q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Euler((0,0,R(roll))).to_quaternion()
def key(o,fr,**k):
    for a,v in k.items(): setattr(o,a,v); o.keyframe_insert(a,frame=fr)
def linear(o):
    ad=o.animation_data
    if not ad: return
    for lay in ad.action.layers:
        for st in lay.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for p in fc.keyframe_points: p.interpolation='LINEAR'
WARM=(1,.62,.30); COOL=(.45,.62,1); LIL=(.72,.6,1)
def city(rng,y0,cols=((1,.62,.3),(1,.8,.55),(.5,.7,1),(1,.25,.15)),n=46):
    bokeh(rng,n,(-60,60),(y0,y0+70),(.8,22),cols)
# ---------------------------------------------------------------- shots. each returns fn(frame) or None
def studio(kind):
    world((1,1,1),.55); g=mat('paper',(.60,.61,.63),.6); s=60; obj('g',[(-s,-s,0),(s,-s,0),(s,14,0),(-s,14,0),(s,24,14),(-s,24,14),(s,24,70),(-s,24,70)],[(0,1,2,3),(3,2,4,5),(5,4,6,7)],g,None,60)
    b,_=board(kind,False); b.rotation_euler=(R(-62),R(-14),R(20)); b.location=(0,0,2.3)
    area((-7,-8,12),(0,0,1.5),(7,7),2600,(1,1,1)); area((9,-3,6),(0,0,1.5),(4,8),900,(.9,.95,1)); camera((0,-17,4.2),(0,0,2.05),62)
def street(kind):
    rng=random.Random(4); world((.010,.014,.03),1); g=ground(pud=.47); b,W=board(kind); city(rng,40)
    b.rotation_euler=(0,0,R(24)); area((-6,16,11),(0,0,0),(5,5),16000,WARM); area((12,6,7),(0,0,.7),(2,7),5200,COOL).visible_glossy=False; area((-7,-9,5),(0,0,.8),(5,3),1500,LIL)
    area((3,-8,1.2),(0,0,.6),(5,1.4),520,(1,.85,.7))
    rn=rain(rng,420,(0,6,5),(14,14,6)); cam=camera((-3.2,-9.5,1.15),(.1,0,.75),38,(-.6,-.9,.9),2.2)
    st=empty('st')
    for i in range(-14,15): box('dash',(i*7,3.2,.004),(i*7+3.4,3.55,.012),mat('paint',(.55,.52,.42),.35),st,0)
    dirv=Vector((math.cos(R(24)),math.sin(R(24)),0))
    def anim(n):
        for f in (0,n):
            u=f/30; key(g,f,location=tuple(dirv*u*9)); key(st,f,location=tuple(dirv*u*9)); key(rn,f,location=(0,0,-u*20+8))
            for w in W: key(w,f,rotation_euler=(0,-u*9/.27*(1 if w.parent.location.x>0 else -1),0))
        for o in (g,st,rn,*W): linear(o)
        for f in range(0,n+1,2):
            u=f/30; aim(cam,(-3.2+u*1.5,-9.5+u*.7,1.15+u*.25),(.1,0,.75),-1.5+u); cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f)
            b.rotation_euler=(0,R(-7*max(0,math.sin(u*2.4))),R(24)); b.keyframe_insert('rotation_euler',frame=f)
    return anim
def air(kind):
    rng=random.Random(9); world((.008,.012,.026),1); b,W=board(kind); city(rng,45,n=60)
    pv=empty('pv'); b.parent=pv; b.location=(0,0,-.8); pv.location=(0,0,4.6); pv.rotation_euler=(R(-62),R(-24),R(-18))
    ground(pud=.5); area((5.5,13,10.5),(0,0,4.5),(3,3),15000,WARM); area((-11,5,8),(0,0,4.5),(2,8),7000,COOL); area((-5,-10,3),(0,0,4.6),(6,4),2300,(.92,.9,1)); area((5,-8,8),(0,0,4.6),(3,3),900,(1,.9,.8))
    rn=rain(rng,650,(0,3,6),(13,13,8),s=1.3); dp=drops(rng,120,(0,-.3,4.0),(2.6,1.3,1.1)); cam=camera((-.8,-11.8,2.2),(.1,0,4.5),40,(0,-.6,4.4),2.0,-4)
    def anim(n):
        for f in range(0,n+1,2):
            u=f/30; pv.rotation_euler=(R(-104+u*46),R(-24+u*8),R(-24+u*14)); pv.location=(-.5+u*.5,0,4.15+1.5*u-.62*u*u); pv.keyframe_insert('rotation_euler',frame=f); pv.keyframe_insert('location',frame=f)
            aim(cam,(-.8+u*.9,-11.8+u*.5,2.2),(.1,0,4.6),-4+u*2); cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f)
        for f in (0,n): key(rn,f,location=(0,0,-f/30*11+5)); key(dp,f,location=(f/30*.5,0,-f/30*1.0+.5)); 
        linear(rn); linear(dp)
        for w in W: key(w,0,rotation_euler=(0,0,0)); key(w,n,rotation_euler=(0,n/30*14,0)); linear(w)
    return anim
def steps(kind):
    rng=random.Random(12); world((.010,.014,.028),1); m=concrete(); ground(pud=.5)
    for i in range(7): box('st',(-30,1.2+i*3.2,-1),(30,40,1.35*(i+1)),m,None,.06)
    b,W=board(kind); b.rotation_mode='QUATERNION'
    X=Vector((.30,.42,.86)).normalized(); Z=(Vector((.10,1,0))-X*Vector((.10,1,0)).dot(X)).normalized(); Y=Z.cross(X)   # tail on the ground, deck leaning on the steps, underside to us
    b.rotation_quaternion=Matrix((X,Y,Z)).transposed().to_quaternion()
    b.location=(-.2,-1.5,3.55); area((8,16,17),(0,1,3),(3,3),19000,WARM); area((-11,-1,9),(0,1,3.5),(3,7),4600,COOL); area((-2,-11,4),(0,1,3.6),(5,5),1700,(1,.93,.88))
    rain(rng,320,(0,0,7),(12,8,8),s=.8); camera((-2.8,-11.5,2.0),(.3,1,3.6),38,(.2,0,3.6),2.4,2)
def wheel(kind):
    rng=random.Random(21); world((.010,.014,.03),1); g=ground(pud=.47,scale=.5); b,W=board(kind); city(rng,30,n=50)
    b.rotation_euler=(0,0,R(38)); area((-5,12,6),(0,0,.5),(4,4),9000,WARM); area((8,3,5),(0,0,.5),(1.5,6),3600,COOL); area((-5,-7,2.6),(-1.6,-1.6,.5),(3,2),700,LIL)
    drops(rng,170,(-1.5,-2.2,.42),(1.1,.5,.32),(.008,.028)); rain(rng,260,(0,3,4),(8,8,5),r=.005); camera((-3.6,-6.2,.72),(-1.0,-2.0,.62),58,(-1.1,-2.15,.4),2.6,-3)
def rail(kind):
    rng=random.Random(33); world((.010,.013,.028),1); ground(pud=.5); b,W=board(kind); city(rng,40,n=60)
    st=mat('railm',(.5,.51,.55),.18,1); bump(st,14,.08,.02,2); lathe('rail',[(0,-3.6),(.12,-3.6),(.16,-3.54),(.16,60),(0,60)],st,None,40).location=(0,0,2.6)
    for y in (-2.9,11,25): lathe('post',[(0,0),(.13,0),(.13,2.6),(0,2.6)],st,None,30,'Z').location=(0,y,0) 
    b.location=(0,-.4,1.86); b.rotation_euler=(R(-9),R(-9),R(10)); area((-7,14,9),(0,0,2.5),(4,4),15000,WARM); area((10,2,7),(0,0,2.6),(2,6),5200,COOL); area((2,-10,1.5),(0,0,2.4),(6,3),1500,LIL)
    rain(rng,460,(0,4,6),(13,12,7)); drops(rng,60,(.2,-.6,2.3),(1.2,.5,.3)); camera((5.2,-10.6,3.0),(-.2,0,2.75),40,(0,-1.1,2.6),2.2,3)
def tunnel(kind):
    rng=random.Random(41); world((.006,.007,.012),1); g=ground(pud=.5,size=600); b,W=board(kind); w=concrete('wall',(.11,.115,.13)); T=empty('T')
    prof=[(9*math.cos(R(a)),6.6*math.sin(R(a))) for a in range(-6,187,6)]; v=[];f=[]
    for x in (-160,260): v+=[(x,y+2,z) for y,z in prof]
    k=len(prof); f=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; obj('tube',v,f,w,None,60)
    e1=emis('l1',(1,.55,.22),34); e2=emis('l2',(.62,.72,1),16)
    for i in range(-10,30):
        box('lamp',(i*9,7.5,4.7),(i*9+4.2,7.7,5.0),e1,T,0); box('lamp',(i*9,-7.7,4.7),(i*9+4.2,-7.5,5.0),e1,T,0)
        if i%3==0: box('lamp2',(i*9,1.6,6.4),(i*9+2,2.4,6.5),e2,T,0)
        lathe('rib',[(0,0)],w,T) if False else None
    b.rotation_euler=(0,0,R(7)); area((-3,-4.4,3.4),(0,0,.7),(5,2),420,(1,.8,.62)); area((7,6,4),(0,0,.8),(3,3),900,COOL); area((-6,3,2.6),(0,0,.9),(3,2),700,WARM)
    drops(rng,60,(-2.2,-.6,.35),(1.2,.7,.2),(.008,.024)); cam=camera((-5.4,-4.6,1.0),(1.9,.7,1.35),25,(-1.6,-.9,.9),3.2,-3)
    def anim(n):
        for f_ in (0,n):
            u=f_/30; key(T,f_,location=(-u*42+20,0,0)); key(g,f_,location=(-u*42,0,0))
            for q in W: key(q,f_,rotation_euler=(0,u*42/.27*(1 if q.parent.location.x>0 else -1)*.31,0))
        for o in (T,g,*W): linear(o)
        for f_ in range(0,n+1,3):
            u=f_/30; b.location=(0,.10*math.sin(u*3),0); b.rotation_euler=(R(3*math.sin(u*3)),0,R(7+3*math.cos(u*3))); b.keyframe_insert('location',frame=f_); b.keyframe_insert('rotation_euler',frame=f_)
            aim(cam,(-5.4+u*.9,-4.6+u*.3,1.0+.05*math.sin(u*9)),(1.9,.7,1.35),-3+1.5*u); cam.keyframe_insert('location',frame=f_); cam.keyframe_insert('rotation_quaternion',frame=f_)
    anim.still=12
    return anim
if __name__=='__main__':
    a=sys.argv[1:]; name,kind,mode,out=a[:4]; S={k:globals()[k] for k in 'studio street air steps wheel rail tunnel'.split()}
    if mode=='still':
        w,h,spp=(int(x) for x in a[4:7]) if len(a)>6 else (960,720,96)
        s=reset(w,h,spp); fn=S[name](kind)
        if name=='tunnel': fn(54); s.frame_set(20)
        else: s.render.use_motion_blur=False
        s.render.filepath=out; bpy.ops.render.render(write_still=True)
    else:
        f0,f1=int(a[4]),int(a[5]); s=reset(*((1280,720) if name=='tunnel' else (1080,608)),int(a[6]) if len(a)>6 else 36); fn=S[name](kind); fn(70); os.makedirs(out,exist_ok=True)
        for f in range(f0,f1+1):
            p=f'{out}/{f:04d}.png'
            if os.path.exists(p): continue
            s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True)
