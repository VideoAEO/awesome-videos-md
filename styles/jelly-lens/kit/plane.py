"""The made-up red floatplane, built from code in Blender. build(look) returns {'root','prop'}. +X is the nose, Z up, about 9 units long."""
import bpy, math, numpy as np
from mathutils import Vector

def mat(name, color=(1,1,1), rough=.4, metal=0, coat=0, trans=0, ior=1.45, emis=None, es=0, sheen=0, sss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.04; b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior
    b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Subsurface Weight'].default_value=sss
    if emis: b.inputs['Emission Color'].default_value=(*emis,1); b.inputs['Emission Strength'].default_value=es
    return m

def mesh(name, v, f, m=None, uv=None, sub=0, parent=None, smooth=True, bevel=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in q) for q in f]); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if uv is not None:
        l=me.uv_layers.new(name='UV')
        for p in me.polygons:
            us=[uv[me.loops[i].vertex_index] for i in p.loop_indices]; wrap=max(u[0] for u in us)-min(u[0] for u in us)>.5
            for i,u in zip(p.loop_indices,us): l.data[i].uv=((u[0]+1 if wrap and u[0]<.5 else u[0]),u[1])
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=3
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if m: me.materials.append(m)
    if parent: o.parent=parent
    return o

def loft(name, rings, m, n=32, sub=1, parent=None, axis='x', sq=2.0):
    """rings: (pos, half width, half height, centre y, centre z). Squarish when sq > 2. Capped both ends."""
    v=[];uv=[];f=[]; L=0
    for k,(x,w,h,cy,cz) in enumerate(rings):
        if k: L+=math.hypot(x-rings[k-1][0], h-rings[k-1][2])
        for i in range(n):
            a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); y=cy+w*math.copysign(abs(c)**(2/sq),c); z=cz+h*math.copysign(abs(s)**(2/sq),s)
            v.append((x,y,z) if axis=='x' else (y,x,z)); uv.append((i/n,L*.12))
    for k in range(len(rings)-1):
        for i in range(n): a=k*n+i; b=k*n+(i+1)%n; f.append((a,b,b+n,a+n) if axis!='x' else (a,a+n,b+n,b))
    f.append(range(n)); f.append(range((len(rings)-1)*n,len(rings)*n))
    o=mesh(name,v,f,m,uv,sub,parent)
    bm=o.data; import bmesh; g=bmesh.new(); g.from_mesh(bm); bmesh.ops.recalc_face_normals(g,faces=g.faces); g.to_mesh(bm); g.free()
    return o

def wing(name, stations, m, parent, n=28, sub=1, vertical=False):
    """stations: (span pos, leading x, chord, thickness, z)"""
    t=np.linspace(0,2*np.pi,n,endpoint=False); prof=[(.5+.5*math.cos(a), .5*math.sin(a)*(.35+.65*(.5+.5*math.cos(a))**.6)) for a in t]
    v=[];uv=[];f=[]
    for s,lx,c,th,z in stations:
        for i,(px,pz) in enumerate(prof):
            x=lx-c+c*px; q=pz*th; v.append((x,q,s+z) if vertical else (x,s,z+q)); uv.append((i/n,s*.12))
    for k in range(len(stations)-1):
        for i in range(n): a=k*n+i; b=k*n+(i+1)%n; f.append((a,b,b+n,a+n))
    f.append(range(n)); f.append(range((len(stations)-1)*n,len(stations)*n))
    o=mesh(name,v,f,m,uv,sub,parent); import bmesh; g=bmesh.new(); g.from_mesh(o.data); bmesh.ops.recalc_face_normals(g,faces=g.faces); g.to_mesh(o.data); g.free(); return o

def rod(a,b,r,m,parent,flat=1.0,n=14):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,vertices=n,location=(a+b)/2); o=bpy.context.object
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(flat,1,1) if flat!=1 else (1,1,1); o.data.materials.append(m); o.parent=parent
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o

def paint(name, main=(.62,.022,.015), stripe=(.92,.84,.70)):
    """Glossy red with a cream stripe down each side and a cream belly, by height; faint panel wear."""
    m=mat(name,main,.28,0,1); nt=m.node_tree; N=nt.nodes; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].position=0; e[0].color=(*stripe,1); e[1].position=.30; e[1].color=(*main,1)
    for p,c in ((.47,stripe),(.535,main)): q=e.new(p); q.color=(*c,1)
    mp=N.new('ShaderNodeMapRange'); mp.inputs['From Min'].default_value=-1; mp.inputs['From Max'].default_value=1; nt.links.new(sp.outputs['Z'],mp.inputs[0]); nt.links.new(mp.outputs[0],r.inputs[0])
    no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],no.inputs['Vector'])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=.22; nt.links.new(r.outputs[0],mx.inputs['A']); nt.links.new(no.outputs['Color'],mx.inputs['B']); nt.links.new(mx.outputs['Result'],b.inputs['Base Color'])
    rr=N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=.18; rr.inputs['To Max'].default_value=.42; nt.links.new(no.outputs['Fac'],rr.inputs[0]); nt.links.new(rr.outputs[0],b.inputs['Roughness'])
    return m

def build(M=None):
    """M: dict of materials body, wing, metal, glass, float, prop (any missing one is the real paint job)."""
    M=dict(M or {}); g=M.get
    body=g('body') or paint('paint'); wm=g('wing') or mat('wing',(.62,.022,.015),.27,0,1); metal=g('metal') or mat('alu',(.75,.77,.8),.25,1); glass=g('glass') or mat('glass',(.02,.035,.05),.03,0,1)
    fl=g('float') or mat('float',(.90,.82,.68),.3,0,1); pr=g('prop') or mat('prop',(.05,.05,.055),.3,.2,1); trim=g('trim') or fl; dark=g('dark') or mat('dark',(.02,.02,.022),.5)
    root=bpy.data.objects.new('plane',None); bpy.context.scene.collection.objects.link(root)
    # fuselage, stubby, tail rising
    loft('fuse',[(3.05,.62,.62,0,.02),(2.9,.80,.80,0,.02),(2.3,.88,.90,0,.04),(1.3,.90,1.0,0,.10),(.3,.90,1.08,0,.16),(-.8,.82,.98,0,.18),(-2.0,.60,.72,0,.26),(-3.2,.36,.46,0,.38),(-4.3,.16,.26,0,.52),(-4.62,.06,.14,0,.58)],body,parent=root,sq=2.35,sub=2)
    # engine ring, spinner, cylinders
    loft('cowl',[(3.02,.74,.74,0,.02),(3.12,.90,.90,0,.02),(3.42,.93,.93,0,.02),(3.62,.84,.84,0,.02),(3.66,.70,.70,0,.02),(3.55,.62,.62,0,.02),(3.2,.6,.6,0,.02)],g('cowl') or fl,parent=root,sub=2,n=40)
    for i in range(9):
        a=2*math.pi*i/9; c,s=math.cos(a),math.sin(a); rod((3.3,.18*c,.02+.18*s),(3.3,.58*c,.02+.58*s),.10,dark if not M else metal,root)
    prop=bpy.data.objects.new('prop',None); bpy.context.scene.collection.objects.link(prop); prop.parent=root; prop.location=(3.86,0,.02)
    loft('spin',[(-.22,.26,.26,0,0),(0,.27,.27,0,0),(.2,.2,.2,0,0),(.36,.09,.09,0,0),(.4,.02,.02,0,0)],g('spin') or metal,parent=prop,sub=2)
    for i in range(3):
        o=wing('blade',[(.15,.07,.16,.5,0),(.5,.13,.27,.28,0),(1.0,.15,.31,.18,0),(1.42,.12,.24,.12,0),(1.58,.05,.10,.10,0)],pr,prop,n=16,vertical=True)
        for v in o.data.vertices: x,y,z=v.co; a=.9-.35*z; v.co=(x*math.cos(a)-y*math.sin(a)*.4, x*math.sin(a)+y*.4, z)
        o.rotation_euler=(2*math.pi*i/3,0,0)
    # windscreen, cabin windows
    loft('cab',[(1.55,.55,.30,0,1.02),(1.15,.70,.46,0,1.12),(.3,.74,.50,0,1.18),(-.7,.68,.42,0,1.10),(-1.35,.46,.24,0,.98)],glass,parent=root,sub=2,sq=3.2)
    loft('roof',[(.95,.60,.10,0,1.58),(.5,.76,.13,0,1.64),(-.4,.74,.13,0,1.62),(-1.3,.50,.12,0,1.36),(-2.0,.2,.1,0,1.0)],body if M else wm,parent=root,sub=2,sq=3)
    for sy in (1,-1):
        for x in (.62,-.22): rod((x,sy*.745,.86),(x,sy*.72,1.56),.05,body if M else wm,root)
        rod((1.3,sy*.55,.98),(.86,sy*.60,1.60),.05,body if M else wm,root)
        for x in (-1.25,-1.75):  # portholes
            bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=.1,vertices=32,location=(x,sy*(.80 if x>-1.5 else .69),.52),rotation=(math.pi/2,0,sy*.17)); o=bpy.context.object; o.data.materials.append(glass); o.parent=root
            bpy.ops.mesh.primitive_torus_add(major_radius=.18,minor_radius=.028,location=(x,sy*(.84 if x>-1.5 else .73),.52),rotation=(math.pi/2,0,sy*.17)); o=bpy.context.object; o.data.materials.append(metal); o.parent=root
    # high wing
    S=[(-5.0,1.05,.7,.06,1.92),(-4.9,1.25,1.1,.16,1.90),(-4.5,1.42,1.5,.24,1.87),(-2.6,1.5,1.72,.30,1.78),(0,1.5,1.76,.32,1.70),(2.6,1.5,1.72,.30,1.78),(4.5,1.42,1.5,.24,1.87),(4.9,1.25,1.1,.16,1.90),(5.0,1.05,.7,.06,1.92)]
    wing('wing',S,wm,root,sub=2)
    for sy in (1,-1):
        wing('band',[(sy*3.55,1.49,1.68,.29,1.835),(sy*3.95,1.475,1.63,.28,1.85)],trim,root,sub=0,n=40)
        for x in (1.0,.1): rod((x*.9+.1,sy*.86,.1),(x,sy*2.75,1.70),.055,trim,root,flat=1.7)
    # tail
    wing('stab',[(-1.7,-4.05,.45,.05,.72),(-1.6,-3.9,.75,.10,.72),(-.8,-3.7,1.05,.14,.7),(0,-3.6,1.15,.16,.7),(.8,-3.7,1.05,.14,.7),(1.6,-3.9,.75,.10,.72),(1.7,-4.05,.45,.05,.72)],wm,root,sub=2)
    wing('fin',[(.4,-2.9,1.9,.16,0),(.9,-3.35,1.45,.15,0),(1.6,-3.75,1.1,.13,0),(2.05,-3.98,.8,.10,0),(2.2,-4.2,.4,.05,0)],trim,root,sub=2,vertical=True)
    # floats
    for sy in (1,-1):
        y=sy*1.45; loft('float',[(3.35,.06,.05,y,-1.55),(3.1,.24,.18,y,-1.62),(2.3,.38,.32,y,-1.75),(1.0,.42,.40,y,-1.82),(-.2,.41,.42,y,-1.82),(-1.6,.34,.32,y,-1.72),(-2.8,.2,.18,y,-1.58),(-3.3,.06,.07,y,-1.5)],fl,parent=root,sub=2,sq=2.6)
        loft('fband',[(1.55,.435,.415,y,-1.80),(1.15,.445,.425,y,-1.82)],g('band') or (wm if not M else trim),parent=root,sub=0,sq=2.6)
        for x in (1.6,-.7): rod((x*.75,sy*.62,-.62),(x,y,-1.45),.055,metal,root,flat=1.6)
        rod((1.2,sy*.62,-.62),(-.7,y,-1.45),.035,metal,root)
    for x in (1.6,-.7): rod((x,-1.45,-1.5),(x,1.45,-1.5),.045,metal,root)
    return dict(root=root,prop=prop)

def reset(w=1280,h=720,samples=24,denoise=True,transparent=False,view='AgX'):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=denoise; c.denoiser='OPENIMAGEDENOISE'
    c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transparent; s.view_settings.view_transform=view; s.render.use_persistent_data=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=10
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True
    cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera=cam; return s,cam
def look(cam,loc,at,lens=50,roll=0,fstop=None,focus=None):
    cam.location=loc; q=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'; from mathutils import Quaternion; cam.rotation_quaternion=q@Quaternion((0,0,1),roll); cam.data.lens=lens; cam.data.clip_end=5000
    cam.data.dof.use_dof=bool(fstop)
    if fstop: cam.data.dof.aperture_fstop=fstop; cam.data.dof.focus_distance=focus or (Vector(at)-Vector(loc)).length
def sun(rot,strength,color=(1,1,1),angle=.01):
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.color=color; l.angle=angle; o=bpy.data.objects.new('sun',l); o.rotation_euler=rot; bpy.context.scene.collection.objects.link(o); return o
def area(loc,at,size,power,color=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=color; o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y'); return o
def sky(s,top,hor,strength=1):
    nt=s.world.node_tree; N=nt.nodes; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*hor,1); r.color_ramp.elements[1].color=(*top,1); r.color_ramp.elements[1].position=.45
    nt.links.new(sp.outputs['Z'],r.inputs[0]); nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength; return r
