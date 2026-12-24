"""The made-up product: Chirruck, a pocket sound recorder. Units are cm, face looks up (+Z), top is +Y."""
import bpy, math, os, numpy as np
from mathutils import Vector
FONTS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')
W,H,T=6.4,9.6,1.25
PORT=(-1.1,2.3); PORT_R=1.42; DOME=(1.68,3.1); LAMP=(.98,1.3); DIAL=(1.45,-2.3)
FINISH={'silver':((.50,.545,.59),.34),'ink':((.045,.055,.07),.38),'sage':((.37,.50,.42),.38),'clay':((.78,.50,.42),.38)}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=48; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.glossy_bounces=3; c.transmission_bounces=6
    c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=1280,720; s.render.fps=25
    s.render.film_transparent=True; s.render.motion_blur_shutter=.5; s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    s.render.use_persistent_data=True; s.render.threads_mode='AUTO'
    return s

def mat(name,color=(.8,.8,.8),metal=0,rough=.4,bump=None,emit=None,trans=0,ior=1.45,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Metallic'].default_value=metal
    b.inputs['Roughness'].default_value=rough; b.inputs['Transmission Weight'].default_value=trans
    b.inputs['IOR'].default_value=ior; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*emit[0],1); b.inputs['Emission Strength'].default_value=emit[1]
    if bump:
        scale,strength,kind=bump; tc=nt.nodes.new('ShaderNodeTexCoord')
        if kind=='noise': n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=2
        else: n=nt.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=scale; n.inputs['Randomness'].default_value=0
        nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength; bp.inputs['Distance'].default_value=.01
        nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m

def rrect(w,h,r,n=14,cx=0,cy=0):
    p=[]
    for (sx,sy,a0) in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); p.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(h/2-r)+r*math.sin(a)))
    return p
def circ(r,n=96,cx=0,cy=0): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]

def prism(name,pts,z0,z1,m,bevel=0,seg=4,parent=None):
    n=len(pts); v=[(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts]
    f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(50); b.harden_normals=True
    else:
        for p in me.polygons[:2]: p.use_smooth=False
    if parent: o.parent=parent
    return o

def lathe(name,prof,m,n=128,parent=None,loc=(0,0,0)):
    """prof: closed or open list of (radius,z), spun round Z."""
    k=len(prof); v=[]; f=[]
    for i in range(n):
        a=2*math.pi*i/n
        v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(n):
        j=(i+1)%n
        f+=[(i*k+q,j*k+q,j*k+q+1,i*k+q+1) for q in range(k-1)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.validate(); o=bpy.data.objects.new(name,me)
    bpy.context.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    o.location=loc
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(35)
    if parent: o.parent=parent
    return o

def ring(name,r0,r1,z0,z1,b,m,**k):
    p=[]
    for (cx,cz,a0) in ((r1-b,z1-b,0),(r0+b,z1-b,90),(r0+b,z0+b,180),(r1-b,z0+b,270)):
        p+=[(cx+b*math.cos(math.radians(a0+18*i)),cz+b*math.sin(math.radians(a0+18*i))) for i in range(6)]
    return lathe(name,p+[p[0]],m,**k)

def cut(o,cutter):
    d=o.modifiers.new('cut','BOOLEAN'); d.operation='DIFFERENCE'; d.object=cutter; d.solver='EXACT'; cutter.hide_render=True; cutter.hide_set(True)

def bake(root):
    """Apply every modifier once, so frames do not redo the cuts and bevels."""
    dg=bpy.context.evaluated_depsgraph_get(); obs=[o for o in root.children_recursive if o.type in('MESH','FONT')]
    new=[(o,bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)) for o in obs if not o.hide_render]
    for o,me in new:
        if o.type=='FONT':
            q=bpy.data.objects.new('txt',me); bpy.context.collection.objects.link(q); q.parent=o.parent; q.matrix_local=o.matrix_local.copy(); bpy.data.objects.remove(o)
        else: o.modifiers.clear(); o.data=me
    for o in obs:
        try:
            if o.hide_render: bpy.data.objects.remove(o)
        except ReferenceError: pass

def text(s,font,size,m,loc,parent=None,rot=0,ext=.004,axes=None):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(os.path.join(FONTS,font),check_existing=True); c.size=size; c.extrude=ext
    c.align_x='LEFT'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(0,0,rot); c.materials.append(m)
    if parent: o.parent=parent
    return o

# ---- pixel window ---------------------------------------------------------------------------------
N=17; CELL=56; PX=N*CELL
_yy,_xx=np.mgrid[0:N,0:N]; INSIDE=((_xx-8)**2+(_yy-8)**2)<=8.6**2
def cell_mask():
    a=np.zeros((CELL,CELL),np.float32); g=5; r=7
    y,x=np.mgrid[0:CELL,0:CELL]+.5; q=CELL/2-g
    dx=np.maximum(abs(x-CELL/2)-(q-r),0); dy=np.maximum(abs(y-CELL/2)-(q-r),0)
    return np.clip(r+.5-np.hypot(dx,dy),0,1).astype(np.float32)
_M=cell_mask()
def pixels(level):
    """level: NxN, 0..1, row 0 at the top. Returns linear PX x PX."""
    lv=np.where(INSIDE,np.maximum(level,0)*.985+.004,0).astype(np.float32)
    return np.kron(lv,_M)
def window_image(name):
    im=bpy.data.images.new(name,PX,PX,float_buffer=True); im.colorspace_settings.name='Non-Color'; return im
def set_window(node,level):
    old=node.image; im=window_image('win'); node.image=im    # a new image each frame, or Cycles keeps showing the first one
    if old: bpy.data.images.remove(old)
    a=np.empty((PX,PX,4),np.float32); a[...,:3]=pixels(level)[::-1,:,None]; a[...,3]=1
    im.pixels.foreach_set(a.ravel()); im.update()

def build(finish='silver',tag=''):
    col,ro=FINISH[finish]; dark=finish=='ink'
    root=bpy.data.objects.new('root'+tag,None); bpy.context.collection.objects.link(root); R=dict(root=root)
    body=mat('body',col,1,ro,(100,.32,'noise')); trayc=tuple(c*.55 for c in col)
    tray=mat('tray',trayc,1,.42,(46,.55,'dots')); trim=mat('trim',tuple(min(1,c*1.25) for c in col) if not dark else (.16,.18,.21),1,.2)
    black=mat('black',(.006,.006,.008),0,.12,coat=1); rub=mat('rub',(.012,.013,.016),0,.55); steel=mat('steel',(.55,.57,.6),1,.16)
    # body with tray, speaker holes and dial well cut in
    b=prism('body',rrect(W,H,1.35),-T/2,T/2,body,.16,6,root)
    z=T/2
    cutters=[prism('c1',rrect(W-.72,4.05,.98,cx=0,cy=2.42),z-.17,z+1,trim,0,1,root)]
    holes=[]
    for i in range(7):
        for j in range(7):
            x,y=(i-3)*.33,(j-3)*.33
            if x*x+y*y<1.12**2: holes.append((-1.42+x,-2.3+y))
    vs=[];fs=[]; n=20
    for (cx,cy) in holes:
        k=len(vs); pp=circ(.088,n,cx,cy); vs+=[(x,y,z-.35) for x,y in pp]+[(x,y,z+.3) for x,y in pp]
        fs+=[tuple(k+i for i in range(n-1,-1,-1)),tuple(k+n+i for i in range(n))]+[(k+i,k+(i+1)%n,k+n+(i+1)%n,k+n+i) for i in range(n)]
    me=bpy.data.meshes.new('h'); me.from_pydata(vs,[],fs); me.materials.append(rub); h=bpy.data.objects.new('h',me); bpy.context.collection.objects.link(h); h.parent=root; cutters.append(h)
    cutters.append(prism('c3',circ(1.36,96,*DIAL),z-.2,z+1,trim,0,1,root))
    cutters.append(prism('c4',rrect(.62,.26,.13,8,0,0),-1,1,rub,0,1,None)); c4=cutters[-1]; c4.rotation_euler=(math.pi/2,0,0); c4.location=(0,-H/2,0); c4.parent=root; c4.scale=(1,1,.4)
    for c in cutters: cut(b,c)
    b.modifiers.move(0,len(b.modifiers)-1)   # bevel after cuts so every cut edge catches light
    # tray floor and trim line
    prism('floor',rrect(W-.74,4.03,.97,cx=0,cy=2.42),z-.30,z-.168,tray,0,1,root)
    # pixel window
    x,y=PORT; ring('pr',PORT_R,PORT_R+.17,z-.2,z+.10,.05,trim,parent=root,loc=(x,y,0))
    im=window_image('win'+tag); g=bpy.data.materials.new('win'); g.use_nodes=True; nt=g.node_tree; bs=nt.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value=(.004,.004,.005,1); bs.inputs['Roughness'].default_value=.10; bs.inputs['Coat Weight'].default_value=0; bs.inputs['Specular IOR Level'].default_value=.10
    ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=im; ti.extension='CLIP'; nt.links.new(ti.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=1.35
    d=prism('glass',circ(PORT_R+.02,128),z-.2,z+.045,g,0,1,root); d.location=(x,y,0)
    uv=d.data.uv_layers.new(name='uv')
    for lp in d.data.loops:
        v=d.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv=(.5+v.x/(2*PORT_R*.985),.5+v.y/(2*PORT_R*.985))
    R['win']=ti
    # microphone dome: woven mesh over dark foam
    x,y=DOME; ring('dr',.86,1.02,z-.2,z+.12,.05,trim,parent=root,loc=(x,y,0))
    mesh=mat('mesh',(.62,.65,.69) if not dark else (.2,.21,.23),1,.25)
    m=26; vs=[];idx={};fs=[]; Rr=1.25
    for i in range(-m,m+1):
        for j in range(-m,m+1):
            px,py=i*.88/m,j*.88/m
            if px*px+py*py<=.885**2: idx[i,j]=len(vs); vs.append((px,py,math.sqrt(Rr*Rr-px*px-py*py)-math.sqrt(Rr*Rr-.87**2)))
    for i,j in idx:
        q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
        if all(k in idx for k in q): fs.append(tuple(idx[k] for k in q))
    me=bpy.data.meshes.new('dm'); me.from_pydata(vs,[],fs); me.materials.append(mesh); o=bpy.data.objects.new('dm',me); bpy.context.collection.objects.link(o); o.parent=root; o.location=(x,y,z+.02); o.rotation_euler=(0,0,math.radians(45))
    w=o.modifiers.new('w','WIREFRAME'); w.thickness=.0135; w.use_replace=True; w.use_even_offset=False
    lathe('foam',[(0.0001,z+.30)]+[(.86*math.sin(a),z+.30*math.cos(a)-.02) for a in np.linspace(.05,1.57,14)],rub,parent=root,loc=(x,y,0))
    # lamp
    lm=mat('lamp',(.22,.012,.01),0,.35,emit=((1,.17,.012),0),coat=.4); R['lamp']=lm
    prism('lf',rrect(.50,.50,.09,cx=LAMP[0],cy=LAMP[1]),z-.2,z-.135,rub,.012,2,root)
    prism('lp',rrect(.42,.42,.06,cx=LAMP[0],cy=LAMP[1]),z-.2,z-.10,lm,.02,3,root)
    # screws, slider pill, tiny holes
    for (sx,sy) in ((2.42,.86),(-2.38,.95),(-2.42,4.02)):
        lathe('s',[(.0001,z-.13),(.05,z-.13),(.06,z-.085),(.15,z-.085),(.185,z-.11),(.19,z-.17)],steel,64,root,(sx,sy,0))
        s=prism('sx',circ(.075,6),z-.09,z-.082,rub,0,1,root); s.location=(sx,sy,0)
    kx,ky=1.86,1.42; prism('pw',circ(.40,64,kx,ky),z-.2,z-.155,rub,.01,2,root)
    prism('pl',[(kx+(.33 if i%4<2 else .305)*math.cos(math.pi*i/56),ky+(.33 if i%4<2 else .305)*math.sin(math.pi*i/56)) for i in range(112)],z-.2,z-.01,trim,.012,2,root)
    prism('pt',rrect(.05,.20,.025,6,kx,ky+.12),z-.012,z-.004,rub,0,1,root)
    for (sx,sy) in ((.60,3.95),(.60,.75),(.82,.75),(1.04,.75)): lathe('hh',[(.0001,z-.166),(.045,z-.166),(.06,z-.160),(.075,z-.166)],rub,32,root,(sx,sy,0))
    # dial
    dr=bpy.data.objects.new('dial',None); bpy.context.collection.objects.link(dr); dr.parent=root; dr.location=(*DIAL,0); R['dial']=dr
    prism('df',circ(1.37,96),z-.26,z-.198,rub,0,1,dr)
    k=90; gp=[]
    for i in range(k):
        for a,r in ((0,1.235),(.28,1.20),(.62,1.20),(.9,1.235)): t=2*math.pi*(i+a)/k; gp.append((r*math.cos(t),r*math.sin(t)))
    prism('dk',gp,z-.2,z+.36,trim,.02,2,dr)
    cap=mat('cap',tuple(c*.95 for c in col),1,.36); nt=cap.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Anisotropic'].default_value=.55
    tg=nt.nodes.new('ShaderNodeTangent'); tg.direction_type='RADIAL'; tg.axis='Z'; nt.links.new(tg.outputs[0],bs.inputs['Tangent'])
    lathe('dc',[(.0001,z+.355)]+[(r,z+.355+.03*(r/1.08)**2) for r in np.linspace(.05,1.08,14)]+[(1.13,z+.385),(1.17,z+.37),(1.18,z+.33)],cap,160,dr)
    prism('dn',rrect(.075,.42,.037,8,0,.80),z+.36,z+.392,rub,0,1,dr)
    # side key, seam, port, name
    kw=prism('kw',rrect(.56,2.0,.28),-.02,.012,rub,.008,2,root); kw.rotation_euler=(0,math.pi/2,0); kw.location=(W/2,1.75,0)
    kk=prism('kk',rrect(.42,1.86,.21),-.05,.10,mat('keym',tuple(min(1,c*1.35) for c in col),1,.44),.05,5,root); kk.rotation_euler=(0,math.pi/2,0); kk.location=(W/2,1.75,0); R['key']=kk
    eng=mat('eng',(.05,.055,.06) if not dark else (.5,.5,.52),0,.6)
    text('CHIRRUCK','Doto.ttf',.5,eng,(-2.62,-4.18,z+.001),root,0,.002)
    bake(root)
    return R

# ---- studio ---------------------------------------------------------------------------------------
def world(strength=1.0,top=1.3,low=.05,sharp=6):
    """White room: bright above and behind the camera, a dark band to give the metal a black edge."""
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
    tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1
    nt.links.new(sp.outputs['Z'],mr.inputs[0]); nt.links.new(mr.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(low,low,low*1.1,1); e[1].position=1; e[1].color=(top,top*1.01,top*1.03,1)
    for p,v in ((.40,low*.8),(.52,.26),(.72,.55)): q=e.new(p); q.color=(v*.97,v,v*1.04,1)
    nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength; return bg
def area(loc,target,size,power,color=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=color; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(lens=70,fstop=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o
    c.clip_start=.05; c.clip_end=500
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop
    return o
def look(cam,pos,target,roll=0,focus=None,up=None):
    d=(Vector(target)-Vector(pos)).normalized(); q=d.to_track_quat('-Z','Y'); cam.location=pos
    if up:      # straight-on shots: keep a fixed up direction so the camera never flips
        from mathutils import Matrix
        r=d.cross(Vector(up)).normalized(); u=r.cross(d); q=Matrix((r,u,-d)).transposed().to_quaternion()
    from mathutils import Quaternion
    cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll))
    if cam.data.dof.use_dof: cam.data.dof.focus_distance=(Vector(focus or target)-Vector(pos)).length
