"""The made-up folding atlas, modelled in Blender, with a fold angle you can keyframe. Units are cm."""
import bpy,bmesh,math,os
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=HERE+'/../fonts/Outfit-600.ttf'
W,H,T=8.2,11.6,.46                         # one half: width, height, thickness
RO,RH=1.0,.16                             # corner radius outside and at the hinge
BZ=.22; S=.42                             # black border; half-width of the bendy strip
ANG=list(range(0,181,15))                 # fold angles that get a strip shape
sc=None
def scene(w,h,spp,world=1.0):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render
    r.engine='CYCLES'; c=sc.cycles; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.glossy_bounces=4; c.diffuse_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    r.resolution_x=w; r.resolution_y=h; r.film_transparent=True; r.use_motion_blur=True; r.motion_blur_shutter=.5; r.use_persistent_data=True; r.fps=30
    sc.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.compression=15
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; n=wd.node_tree; bg=n.nodes['Background']; bg.inputs[1].default_value=world
    tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); ramp=n.nodes.new('ShaderNodeValToRGB'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1
    n.links.new(tc.outputs['Generated'],sx.inputs[0]); n.links.new(sx.outputs[2],mr.inputs[0]); n.links.new(mr.outputs[0],ramp.inputs[0]); n.links.new(ramp.outputs[0],bg.inputs[0])
    e=ramp.color_ramp.elements; e[0].color=(.16,.11,.24,1); e[1].color=(.62,.52,.80,1); m=e.new(.52); m.color=(.36,.28,.50,1)
    return sc
def mat(name,col,metal=0,rough=.4,coat=0,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.04; b.inputs['Specular IOR Level'].default_value=spec; return m
def screen(name,img,strength=1.0,seq=None):
    """black glass that shows a picture; .node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] is the brightness"""
    m=mat(name,(.004,.004,.006),0,.09,0,.35); n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); t.interpolation='Cubic'; t.extension='EXTEND'
    if seq: t.image.source='SEQUENCE'; t.image_user.frame_duration=seq[0]; t.image_user.frame_start=seq[1]; t.image_user.frame_offset=seq[2]; t.image_user.use_auto_refresh=True
    # the picture itself, plus an even 5% reflection, so grazing angles never white out
    b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; g=n.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.12; x=n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.05
    n.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=strength; n.links.new(b.outputs[0],x.inputs[1]); n.links.new(g.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],n.nodes['Material Output'].inputs[0]); return m
def outline(x0,x1,z0,z1,ri,ro,n=14):
    """rounded rectangle; ri = radius at the x0 (hinge) side, ro at x1"""
    p=[]
    for cx,cz,r,a0 in((x1-ro,z1-ro,ro,0),(x0+ri,z1-ri,ri,90),(x0+ri,z0+ri,ri,180),(x1-ro,z0+ro,ro,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); p.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return p
def inset(d,x0=.02,x1=W): return outline(x0+d,x1-d,-H/2+d,H/2-d,max(RH-d,.03),max(RO-d,.03))
def link(me,name,ms,parent=None,smooth=True):
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); o.parent=parent
    for m in ms: me.materials.append(m)
    return o
def loft(name,rings,m,parent,sx=1,cap=(1,1),flat=False):
    bm=bmesh.new(); vs=[[bm.verts.new((sx*x,y,z)) for x,z in o] for o,y in rings]; n=len(vs[0])
    for a,b in zip(vs,vs[1:]):
        for i in range(n): f=bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])); f.smooth=not flat
    if cap[0]: bm.faces.new(vs[0])
    if cap[1]: bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); return link(me,name,[m],parent)
def sheet(name,pts,y,m,parent,uv,sx=1):
    me=bpy.data.meshes.new(name); me.from_pydata([(sx*x,y,z) for x,z in pts],[],[list(range(len(pts)))]); l=me.uv_layers.new()
    for i,(x,z) in enumerate(pts): l.data[i].uv=uv(sx*x,z)
    return link(me,name,[m],parent)
def lathe(name,prof,m,parent,loc,n=96):
    """turns a (radius, height) line round +Y"""
    bm=bmesh.new(); vs=[[bm.verts.new((r*math.cos(2*math.pi*i/n),h,r*math.sin(2*math.pi*i/n))) for i in range(n)] for r,h in prof]
    for a,b in zip(vs,vs[1:]):
        for i in range(n): f=bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])); f.smooth=True
    if prof[-1][0]<1.5: bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); o=link(me,name,[m],parent); o.location=loc
    md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(38); return o
def text(s,size,m,parent,loc,rot,depth=.004,align='CENTER',space=1.0):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.size=size; c.font=bpy.data.fonts.load(FONT,check_existing=True); c.extrude=depth; c.align_x=align; c.align_y='CENTER'; c.space_character=space
    o=bpy.data.objects.new(s,c); sc.collection.objects.link(o); c.materials.append(m); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
LOOK=dict(plum=dict(body=(.17,.095,.19),back=(.055,.028,.068),ink=(.62,.50,.68)),mist=dict(body=(.60,.55,.70),back=(.60,.54,.72),ink=(.36,.30,.46)))
class Device:
    def __init__(s,look,cover,inner,seq=None):
        c=LOOK[look]; s.root=bpy.data.objects.new('dev',None); sc.collection.objects.link(s.root); s.L=bpy.data.objects.new('L',None); s.R=bpy.data.objects.new('R',None)
        for h in(s.L,s.R): sc.collection.objects.link(h); h.parent=s.root
        metal=mat('metal',c['body'],1,.24); back=mat('back',c['back'],.55,.46,.12); black=mat('black',(.003,.003,.004),0,.10,0,.4); dark=mat('dark',(.006,.005,.008),.2,.35); s.spine=mat('spine',c['body'],1,.30); ink=mat('ink',c['ink'],1,.35)
        s.ci=screen('coverpic',cover); s.ii=screen('innerpic',inner,seq=seq); uvi=lambda x,z:((x+W-BZ)/(2*(W-BZ)),(z+H/2-BZ)/(H-2*BZ))
        c0=.085
        for h,sx in((s.L,-1),(s.R,1)):
            rg=[]                                                                      # frame with rounded edges
            for i in range(6): a=math.radians(90*i/5); rg.append((inset(c0*(1-math.sin(a))),c0*(1-math.cos(a))))
            rg+=[(o,T-y) for o,y in rg[::-1]]; loft('frame',rg,metal,h,sx)
            loft('bezel',[(inset(c0-.02,S),-.010),(inset(c0-.035,S),.03)],black,h,sx)          # black border of the big screen
            sheet('screen',outline(S,W-BZ,-H/2+BZ,H/2-BZ,.001,RO-BZ+.04),-.0125,s.ii,h,uvi,sx)
            for z in(4.0,-4.0): loft('band',[(outline(W-.005,W+.0015,z-.05,z+.05,.001,.001,1),T*.02),(outline(W-.005,W+.0015,z-.05,z+.05,.001,.001,1),T*.98)],dark,h,sx)
        loft('coverglass',[(inset(c0-.01,.06),T-.02),(inset(c0+.005,.06),T+.012)],black,s.L,-1)
        CX0=.06+BZ+.02; sheet('cover',outline(CX0,W-BZ,-H/2+BZ,H/2-BZ,.35,RO-BZ+.04),T+.0135,s.ci,s.L,lambda x,z:((-x-CX0)/(W-BZ-CX0),(z+H/2-BZ)/(H-2*BZ)),-1)   # its left edge is the hinge
        loft('backglass',[(inset(c0-.01,.06),T-.02),(inset(c0+.012,.06),T+.014)],back,s.R)
        for z,l in((2.3,1.5),(.35,.8)): loft('button',[(outline(W-.05,W+.055,z-l/2,z+l/2,.03,.03,4),T*.32),(outline(W-.05,W+.055,z-l/2,z+l/2,.03,.03,4),T*.68)],metal,s.R)
        s.lens(look,metal,ink)
        # rounded spine
        R=T-.03; n=30; bm=bmesh.new(); hh=H/2-.06
        prof=[(R*.90,hh),(R*.97,hh-.02),(R,hh-.06),(R,-hh+.06),(R*.97,-hh+.02),(R*.90,-hh)]; vs=[[bm.verts.new((r*math.cos(math.pi*i/n),r*math.sin(math.pi*i/n),z)) for i in range(n+1)] for r,z in prof]
        for a,b in zip(vs,vs[1:]):
            for i in range(n): bm.faces.new((a[i],a[i+1],b[i+1],b[i])).smooth=True
        bm.faces.new(vs[0]); bm.faces.new(vs[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('spine'); bm.to_mesh(me); s.sp=link(me,'spine',[s.spine],s.root)
        md=s.sp.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(40)
        t=text('TARNLY',.50,ink,s.root,(0,R+.0015,0),(math.radians(90),math.radians(-90),math.radians(180)),0,space=1.25); s.wrap(t,R)
        s.strip(black,uvi); s.fold(180)
    def wrap(s,t,R):
        """bends the engraved name round the spine"""
        bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
        for _ in range(4):
            e=[x for x in bm.edges if x.calc_length()>.035]
            if e: bmesh.ops.subdivide_edges(bm,edges=e,cuts=1); bmesh.ops.triangulate(bm,faces=bm.faces)
        M=t.matrix_basis.copy()
        for v in bm.verts: p=M@v.co; v.co=(p.x,math.sqrt(max((R+.0025)**2-p.x**2,0)),p.z)
        me2=bpy.data.meshes.new('name'); bm.to_mesh(me2); m=t.data.materials[0]; bpy.data.objects.remove(t); s.name=link(me2,'name',[m],s.root,False)
    def lens(s,look,metal,ink):
        """one round porthole with a compass scale"""
        P=bpy.data.objects.new('lens',None); sc.collection.objects.link(P); P.parent=s.R; P.location=(W-2.55,T,H/2-2.55); s.P=P
        rim=mat('rim',(.30,.24,.34) if look=='plum' else (.72,.68,.80),1,.20); well=mat('well',(.012,.010,.016),.3,.32); glass=mat('lensglass',(.006,.004,.012),0,.02,1,.9); tick=mat('tick',(.75,.70,.82),.6,.3)
        lathe('base',[(1.98,-.02),(1.98,.10),(1.93,.16),(1.86,.18),(1.74,.18),(1.72,.165)],metal,P,(0,0,0))
        lathe('dial',[(1.72,.165),(1.16,.165)],well,P,(0,0,0))
        lathe('ring',[(1.17,.10),(1.17,.29),(1.13,.33),(1.05,.33),(1.02,.30),(1.02,.05)],rim,P,(0,0,0))
        lathe('steps',[(1.02,.22),(.90,.20),(.90,.15),(.78,.13),(.78,.06),(.62,.04),(.62,-.02),(.44,-.04)],well,P,(0,0,0))
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=32,radius=1); me=bpy.data.meshes.new('eye'); bm.to_mesh(me)
        for p in me.polygons: p.use_smooth=True
        for r,h,y in((.60,.20,-.07),(.30,.12,.075)):
            o=link(me.copy(),'eye',[glass],P); o.scale=(r,h,r); o.location=(0,y,0); 
            if r==.30: o.data.materials[0]=mat('iris',(.10,.05,.30),.9,.12,1)
        for i in range(48):
            a=2*math.pi*i/48; big=i%12==0; l=.30 if big else(.18 if i%4==0 else .10); bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.data.materials.append(tick); o.parent=P
            o.scale=(l,.006,.030 if big else .016); r=1.64-l/2; o.location=(r*math.cos(a),.168,r*math.sin(a)); o.rotation_euler=(0,-a,0)
        fl=mat('flash',(.95,.90,.85),0,.25,1); lathe('flash',[(.17,-.01),(.17,.035),(.15,.045)],fl,s.R,(W-2.55,T,H/2-5.2),40)
    def strip(s,black,uvi):
        n=28; k=.92*S; zs=[-H/2+c for c in(.065,BZ)]+[H/2-c for c in(BZ,.065)]; y0=-.0125
        def curve(th):
            f=math.radians(90-th/2); u=Vector((math.cos(f),-math.sin(f))); nn=Vector((-math.sin(f),-math.cos(f)))       # right half: along, outward normal
            A=u*S+nn*(-y0); B=Vector((-A.x,A.y)); a1=A-u*k; b1=Vector((-a1.x,a1.y)); r=[]
            for i in range(n+1): t=i/n; r.append(B*(1-t)**3+b1*3*t*(1-t)**2+a1*3*t*t*(1-t)+A*t**3)
            return r
        v=[(p.x,p.y,z) for z in zs for p in curve(180)]; f=[]; m=n+1
        for j in range(3):
            for i in range(n): f.append((j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i))
        me=bpy.data.meshes.new('strip'); me.from_pydata(v,[],f); l=me.uv_layers.new()
        for p in me.polygons:
            p.use_smooth=True; p.material_index=1 if n<=p.index<2*n else 0
            for li in p.loop_indices: i=me.loops[li].vertex_index; l.data[li].uv=uvi(-S+2*S*(i%m)/n,zs[i//m])
        s.st=link(me,'strip',[black,s.ii],s.root); s.st.shape_key_add(name='Basis'); s.keys={}
        for a in ANG[:-1]:
            sk=s.st.shape_key_add(name=str(a)); c=curve(a); s.keys[a]=sk
            for j,z in enumerate(zs):
                for i in range(m): sk.data[j*m+i].co=(c[i].x,c[i].y,z)
    def fold(s,th,frame=None):
        f=math.radians(90-th/2); s.R.rotation_euler=(0,0,-f); s.L.rotation_euler=(0,0,f); i=min(int(th//15),11); w=(th-15*i)/15
        for a,sk in s.keys.items(): sk.value=(1-w if a==15*i else 0)+(w if a==15*(i+1) else 0)
        if frame is not None:
            s.R.keyframe_insert('rotation_euler',frame=frame); s.L.keyframe_insert('rotation_euler',frame=frame)
            for sk in s.keys.values(): sk.keyframe_insert('value',frame=frame)
def softbox(loc,look,w,h,power,col=(1,1,1),spread=180):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=power; l.color=col; l.spread=math.radians(spread)
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def camera(lens=70):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=2000; c.clip_start=.05; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; return o
def aim(cam,loc,target,roll=0,lens=None,fstop=None,focus=None,frame=None):
    d=Vector(target)-Vector(loc); q=d.to_track_quat('-Z','Y') @ Matrix.Rotation(math.radians(roll),3,'Z').to_quaternion()
    cam.rotation_mode='QUATERNION'
    if frame is not None and getattr(aim,'last',None) and q.dot(aim.last)<0: q.negate()
    aim.last=q.copy(); cam.location=loc; cam.rotation_quaternion=q; c=cam.data
    if lens: c.lens=lens
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or d.length
    if frame is not None:
        cam.keyframe_insert('location',frame=frame); cam.keyframe_insert('rotation_quaternion',frame=frame); c.keyframe_insert('lens',frame=frame)
        if fstop: c.dof.keyframe_insert('focus_distance',frame=frame); c.dof.keyframe_insert('aperture_fstop',frame=frame)
def linear():
    for a in bpy.data.actions:
        for ly in a.layers:
            for st in ly.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points: k.interpolation='LINEAR'
