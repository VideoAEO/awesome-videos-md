"""Shared Blender parts: the chip, the sampler (solid or see-through) and the light. Cycles on the CPU."""
import bpy,bmesh,math,json,os
from mathutils import Vector,Matrix
R=math.radians; HERE=os.path.dirname(os.path.abspath(__file__))
hx=lambda h:[int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
lin=lambda h:tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in hx(h))+(1,)
def start(w=1280,h=720,spp=40):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles
    c.device='CPU'; c.samples=spp; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.max_bounces=8; c.transparent_max_bounces=12; c.caustics_reflective=c.caustics_refractive=False
    r.resolution_x,r.resolution_y=w,h; r.film_transparent=True; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2'))
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'
    return sc
def world(top='#ffffff',mid='#cfe0fb',low='#7f93bd',k=1.0):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes; L=w.node_tree.links
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; ra=n.new('ShaderNodeValToRGB')
    e=ra.color_ramp.elements; e[0].color=lin(low); e[1].color=lin(top); m=e.new(.5); m.color=lin(mid)
    L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],ra.inputs[0]); L.new(ra.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=k
def backdrop(img):
    """a flat picture behind everything, seen by the camera only. Baked in so the denoiser also cleans the clear plastic"""
    sc=bpy.context.scene; sc.render.film_transparent=False; w=sc.world; n=w.node_tree.nodes; L=w.node_tree.links; bg=n['Background']; o=n['World Output']
    t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/tex/{img}'); tc=n.new('ShaderNodeTexCoord'); L.new(tc.outputs['Window'],t.inputs[0]); b=n.new('ShaderNodeBackground'); L.new(t.outputs[0],b.inputs[0]); lp=n.new('ShaderNodeLightPath'); x=n.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Camera Ray'],x.inputs[0]); L.new(bg.outputs[0],x.inputs[1]); L.new(b.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0])
def area(loc,look,size,power,col='#ffffff',sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=lin(col)[:3]; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
_M={}
def mat(col='#ffffff',rough=.4,metal=0,coat=0,img=None,emit=0,bump=None,spec=.5,alpha=1):
    k=(col,rough,metal,coat,img,emit,bump,spec,alpha)
    if k in _M: return _M[k]
    m=_M[k]=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.05; I['Specular IOR Level'].default_value=spec; I['Alpha'].default_value=alpha
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/tex/{img}',check_existing=True); nt.links.new(t.outputs[0],I['Base Color'])
        if emit: nt.links.new(t.outputs[0],I['Emission Color']); I['Emission Strength'].default_value=emit
    elif emit: I['Emission Color'].default_value=lin(col); I['Emission Strength'].default_value=emit
    if bump:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/tex/{bump}',check_existing=True); t.image.colorspace_settings.name='Non-Color'; q=nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=.5 if bump[0]=='d' else .8; q.inputs['Distance'].default_value=.004 if bump[0]=='d' else .02
        nt.links.new(t.outputs[0],q.inputs['Height']); nt.links.new(q.outputs[0],I['Normal'])
    return m
def ghost(tint='#eef4ff',a0=.10,a1=.75,rough=.08):
    """thin clear plastic: see-through face on, milky and bright at the edges. No refraction, so it renders fast"""
    k=('g',tint,a0,a1,rough)
    if k in _M: return _M[k]
    m=_M[k]=bpy.data.materials.new('g'); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; L=nt.links; o=n['Material Output']; n.remove(n['Principled BSDF'])
    lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.38; mr=n.new('ShaderNodeMapRange'); mr.inputs[3].default_value=a0; mr.inputs[4].default_value=a1; L.new(lw.outputs['Facing'],mr.inputs[0])
    g=n.new('ShaderNodeBsdfGlossy'); g.inputs[0].default_value=lin(tint); g.inputs['Roughness'].default_value=rough; t=n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.93,.96,1,1); x=n.new('ShaderNodeMixShader')
    L.new(mr.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); m['ghost']=1; return m
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def empty(par=None): return link(bpy.data.objects.new('e',None),par)
def slab(w,d,h,m,loc=(0,0,0),r=.08,bev=.012,par=None,cham=None,uv=False,seg=8):
    """rounded plate, centre bottom at loc. cham: one cut corner"""
    pts=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        cx,cy=sx*(w/2-r),sy*(d/2-r)
        if cham and i==0: pts+=[(w/2,d/2-cham),(w/2-cham,d/2)]; continue
        for k in range(seg+1): a=math.pi/2*(i+k/seg); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in pts]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,h)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if uv:
        L=bm.loops.layers.uv.new()
        for f in bm.faces:
            for l in f.loops: l[L].uv=(l.vert.co.x/w+.5,l.vert.co.y/d+.5)
    me=bpy.data.meshes.new('s'); bm.to_mesh(me); o=bpy.data.objects.new('s',me); me.materials.append(m); link(o,par); o.location=loc
    if bev:
        q=o.modifiers.new('b','BEVEL'); q.width=min(bev,h*.45); q.segments=3; q.limit_method='ANGLE'; q.angle_limit=R(50)
        for p in me.polygons: p.use_smooth=True
        s=o.modifiers.new('w','WEIGHTED_NORMAL'); s.keep_sharp=True
    return o
def ringplate(w,d,h,hole_w,hole_d,m,loc,r=.08,hr=.06,cham=None,par=None,bev=.012):
    o=slab(w,d,h,m,loc,r,0,par,cham); c=slab(hole_w,hole_d,h*4,m,(loc[0],loc[1],loc[2]-h),hr,0,par); c.hide_render=True; c.hide_viewport=True; c.display_type='WIRE'
    q=o.modifiers.new('c','BOOLEAN'); q.object=c; q.operation='DIFFERENCE'; q.solver='EXACT'
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=R(50); return o
def cyl(r,h,m,loc,par=None,n=48,bev=.01,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(0,0,0)); o=bpy.context.object; o.data.materials.append(m); o.parent=par; o.location=(loc[0],loc[1],loc[2]+h/2)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; q.limit_method='ANGLE'; q.angle_limit=R(50)
    return o
def torus(R0,r,m,loc,par=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R0,minor_radius=r,major_segments=64,minor_segments=10); o=bpy.context.object; o.data.materials.append(m); o.parent=par; o.location=loc; bpy.ops.object.shade_smooth(); return o
# ---------- the chip: 2 x 2 units, top face up (+Z) ----------
def chip(par=None,s=1.0,glow=.35):
    e=empty(par); blk=mat('#15161d',.42,.2,.35); rim=mat('#23242e',.34,.55,.5); well=mat('#0d0f16',.3,0,.6); sil=mat('#b9c2d0',.25,.9); gold=mat('#e2b35a',.3,1)
    slab(2,2,.07,blk,(0,0,0),.05,.01,e,.13); ringplate(1.99,1.99,.07,1.62,1.62,rim,(0,0,.07),.05,.09,.13,e,.016); slab(1.62,1.62,.012,well,(0,0,.07),.09,0,e)
    slab(1.04,1.04,.02,mat('#05060a',.25,0,.8),(0,0,.08),.01,.004,e); slab(.97,.97,.024,mat(img='die.png',rough=.32,coat=.7,emit=glow,bump='die_h.png'),(0,0,.095),.004,.003,e,uv=True)
    for side in range(4):          # rows of tiny capacitors, broken into uneven groups
        for i in range(24):
            if i in ((5,13),(9,),(3,4,17),(11,19))[side]: continue
            for k in range(1+(side+i//6)%2):
                a=-.62+i*.054; b=.62+k*.065; x,y=((a,b),(b,a),(a,-b),(-b,a))[side]; slab(.028 if side%2==0 else .04,.04 if side%2==0 else .028,.016,sil,(x,y,.082),.003,0,e,seg=1)
    slab(.10,.03,.016,gold,(-.66,-.66,.082),.003,0,e,seg=1); e.scale=(s,)*3; return e
# ---------- the sampler: a base 3.2 x 2.1, a slim hinged screen behind it ----------
BW,BD,BH=3.2,2.1,.17
PADS=[(-1.12+i*.37,-.72+j*.37) for j in range(4) for i in range(4)]
KN=[(.55+i*.36,.62) for i in range(3)]+[(.55+i*.36,.24) for i in range(3)]
def controls(par,solid,z):
    pc=['#f2f4f8','#f2f4f8','#f2f4f8','#f2f4f8'] ; hot={5:'#ff7a45',10:'#4f8dff',12:'#ffc24a',3:'#4f8dff'}
    g=ghost('#ffffff',.22,.8,.2)
    for i,(x,y) in enumerate(PADS): slab(.32,.32,.05,(mat(hot[i],.35,emit=.3 if i in hot else 0) if i in hot else mat('#3a3f4c',.55)) if solid else g,(x,y,z),.05,.014,par)
    for i,(x,y) in enumerate(KN):
        cyl(.12,.12,mat('#c9ced8',.28,.9) if solid else g,(x,y,z),par,64,.018,.108)
        if solid: slab(.014,.08,.006,mat('#ff7a45',.4,emit=.8),(x+.03,y+.03,z+.12),.004,0,par,seg=2)
    for i in range(8): slab(.115,.17,.035,mat('#e8ebf1',.5) if solid else g,(.48+i*.128,-.16,z),.025,.008,par)
    for i in range(4):
        x=.57+i*.24; slab(.03,.42,.006,mat('#0c0d12',.6) if solid else g,(x,-.60,z),.012,0,par); slab(.13,.075,.055,mat('#f2f4f8',.4) if solid else g,(x,-.72+(i*37%5)*.06,z),.015,.01,par)
def inside(par,z=0,c='#cdd9ee'):
    """pale moulded parts: speakers, batteries, ribs, cables, screws"""
    m=mat(c,.38,0,.5); m2=mat('#a9bbdc',.3,.25,.7); w=mat('#d3def3',.28,.1,.7)
    slab(3.0,1.9,.02,mat(c,.34,.15,.6,bump='tray_h.png'),(0,0,z),.1,.006,par,uv=True)
    for sx in (-1,1):
        x=sx*1.03; cyl(.40,.05,m2,(x,.42,z+.02),par,72)
        for r in (.36,.27,.18): torus(r,.016,w,(x,.42,z+.075),par)
        cyl(.09,.05,w,(x,.42,z+.06),par)
        for k in range(26): a=k*math.tau/26; q=slab(.012,.10,.02,w,(x+.225*math.cos(a),.42+.225*math.sin(a),z+.068),.003,0,par,seg=1); q.rotation_euler[2]=a+.9
        slab(.86,.62,.055,m2,(x,-.52,z+.02),.05,.015,par); slab(.74,.5,.012,w,(x,-.52,z+.075),.04,.005,par)
        for k in range(4): slab(.60,.018,.03,w,(x,-.36-k*.09,z+.085),.006,.004,par,seg=2)
    for k in range(17): slab(.022,.24,.05,w,(-.36+k*.045,.72,z+.02),.005,.004,par,seg=2)
    for k in range(5): slab(.05,.34,.03,m2,(-.2+k*.1,-.68,z+.02),.01,.005,par,seg=2)
    slab(.5,.16,.05,m2,(0,-.86,z+.02),.02,.01,par)
    for x,y in [(-1.42,.86),(1.42,.86),(-1.42,-.86),(1.42,-.86),(-.5,.88),(.5,.88),(-.5,-.88),(.5,-.88),(-.5,-.1),(.5,-.1)]: cyl(.05,.07,w,(x,y,z+.02),par,24); cyl(.022,.02,mat('#8fa0bd',.3,.8),(x,y,z+.085),par,6,0)
    for k,(x,y,ww,d) in enumerate([(-.52,.2,.12,.3),(.52,.2,.12,.3),(-.38,-.40,.18,.10),(.38,-.40,.18,.10),(-.38,.48,.14,.08),(.38,.48,.14,.08)]): slab(ww,d,.045,m2,(x,y,z+.02),.015,.008,par)
def lid(par,solid,ang,screen='screen1.png'):
    """hinge at the back edge"""
    h=empty(par); h.location=(0,BD/2-.03,BH*.8); h.rotation_euler=(R(ang),0,0)
    if solid:
        slab(BW,1.34,.055,mat('#8d95a6',.33,.85,.2),(0,.67,-.055),.10,.012,h); slab(BW-.05,1.29,.012,mat('#08090d',.12,0,1),(0,.67,0),.08,.003,h); slab(BW-.2,1.13,.004,mat(img=screen,rough=.15,emit=1.05,coat=.0),(0,.67,.012),.02,0,h,uv=True)
    else:
        slab(BW,1.34,.06,ghost(a0=.18,a1=.85),(0,.67,-.055),.10,.012,h); slab(BW-.2,1.13,.006,mat('#8ea3c6',.2,.2,.8,alpha=.55),(0,.67,.008),.04,0,h)
    q=cyl(.045,2.4,mat('#5d6474',.35,.8) if solid else ghost(a0=.3,a1=.9),(0,0,0),h); q.rotation_euler=(0,R(90),0); q.location=(0,0,0); return h
def device(par=None,solid=True,ang=112,screen='screen1.png',withchip=True):
    e=empty(par)
    if solid:
        slab(BW,BD,BH,mat('#8d95a6',.33,.85,.2),(0,0,0),.12,.03,e); slab(BW-.12,BD-.12,.008,mat('#22252e',.5,.2),(0,0,BH-.002),.09,.003,e); controls(e,True,BH+.005)
    else:
        slab(BW,BD,BH+.02,ghost(),(0,0,-.01),.12,.03,e); inside(e,.0)
        if withchip: c=chip(e,.22,.9); c.location=(0,.18,.07)
    lid(e,solid,ang,screen); return e
def camera(lens=50):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_width=36; o=link(bpy.data.objects.new('c',c)); bpy.context.scene.camera=o; return o
def aim(o,loc,look,roll=0):
    o.location=loc; q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler()
def project(o):
    sc=bpy.context.scene; bpy.context.view_layer.update(); P=o.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=sc.render.resolution_x,y=sc.render.resolution_y); return [list(r) for r in (P@o.matrix_world.inverted())]
ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
def io(a,b,t,p=3):
    x=min(1,max(0,(t-a)/(b-a))); return x**p/(x**p+(1-x)**p)
def out(a,b,t,p=3): x=min(1,max(0,(t-a)/(b-a))); return 1-(1-x)**p
def shoot(cam,frames,fn,d,keep=False):
    for o in bpy.data.objects:
        if o.type=='MESH' and any(m and m.get('ghost') for m in o.data.materials): o.visible_shadow=False
    os.makedirs(d,exist_ok=True); sc=bpy.context.scene; J={}
    for f in frames:
        fn(f/30); J[f]=project(cam); p=f'{d}/{f:04d}.png'
        if os.environ.get('CAMS') or os.path.exists(p) and not os.environ.get('RE'): continue
        sc.render.filepath=p; bpy.ops.render.render(write_still=True)
    return J
