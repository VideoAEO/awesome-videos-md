# Blender props: python props.py <name> [samples]   -> r3/<name>.png with a transparent background
import bpy,sys,math,os
from mathutils import Vector
N=sys.argv[1]; SAMP=int(sys.argv[2]) if len(sys.argv)>2 else 96
T=os.path.abspath('tex')+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(c,rough=.4,metal=0,coat=0,bump=0,emit=0,name='m',tex=None,noise=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if c: b.inputs['Base Color'].default_value=hexc(c)
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(T+tex,check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=hexc(c); b.inputs['Emission Strength'].default_value=emit
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise or 60; n.inputs['Detail'].default_value=6
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.02; nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def wood(a,b_,sc_=1.0,rough=.42):
    m=bpy.data.materials.new('wood'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=.15
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc_*1.1,sc_*14,sc_*14)
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.2
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=hexc(a); r.color_ramp.elements[1].color=hexc(b_); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68
    for x,y in ((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],n.inputs[0]),(n.outputs[0],r.inputs[0]),(r.outputs[0],b.inputs['Base Color'])): nt.links.new(x,y)
    return m
def fin(o,m,bev=0,sm=True,seg=4):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg; q.limit_method='ANGLE'
    if sm:
        for p in o.data.polygons: p.use_smooth=True
        if bev:
            q=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def cyl(r,d,loc,m,rot=(0,0,0),bev=.02,v=96,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=d,location=loc,rotation=rot,vertices=v)
    return fin(bpy.context.object,m,bev)
def box(s,loc,m,rot=(0,0,0),bev=.02,seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False); return fin(o,m,bev,seg=seg)
def sph(r,loc,m,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=96,ring_count=48); o=bpy.context.object; o.scale=scale; return fin(o,m)
def tor(R,r,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=128,minor_segments=24); return fin(bpy.context.object,m)
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True; s.use_cyclic_u=cyc; s.order_u=4; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=24; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); c.materials.append(m); return o
def lathe(prof,m,loc=(0,0,0),n=128,smooth=False):
    if smooth:
        q=[]
        for i in range(len(prof)-1):
            p0,p1,p2,p3=[Vector(prof[max(0,min(len(prof)-1,k))]) for k in(i-1,i,i+1,i+2)]
            for t in[k/10 for k in range(10)]: v=.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3); q.append((max(0,v.x),v.y))
        prof=q+[prof[-1]]
    me=bpy.data.meshes.new('l'); V=[];F=[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('l',me); o.location=loc; sc.collection.objects.link(o); fin(o,m); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=math.radians(50); return o
def page(w,h,loc,rot,tex,curl=0,n=40,thick=.004,rough=.6,curlx=0):
    me=bpy.data.meshes.new('p'); V=[];F=[];U=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; V.append(((u-.5)*w,(v-.5)*h,curl*((v-.5)*2)**2*(1 if v<.5 else .6)+curlx*((u-.5)*2)**2)); U.append((u,v))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    me.from_pydata(V,[],F); uv=me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv=U[l.vertex_index]
    o=bpy.data.objects.new('p',me); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o); fin(o,mat(None,rough,tex=tex)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=thick; return o
def text(s,size,loc,rot,m,font='lexend-latin-700-normal.ttf',ext=.03,bev=.004):
    c=bpy.data.curves.new('x','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.bevel_depth=bev; c.font=bpy.data.fonts.load(os.path.abspath('fonts/'+font),check_existing=True); o=bpy.data.objects.new('x',c); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o); c.materials.append(m); return o
def area(loc,to,size,pw,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=pw; l.size=size; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def cam(loc,to,lens,res,dof=None,ortho=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o; c.lens=lens; c.sensor_fit='HORIZONTAL'
    sc.render.resolution_x,sc.render.resolution_y=res
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof[0]; c.dof.aperture_fstop=dof[1]
def world(c=(.9,.92,1),s=.6):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Background']; b.inputs[1].default_value=s
    tc=nt.nodes.new('ShaderNodeTexCoord'); g=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB')
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1
    r.color_ramp.elements[0].color=(.12,.11,.1,1); r.color_ramp.elements[1].color=(*c,1); r.color_ramp.elements[1].position=.75
    nt.links.new(tc.outputs['Generated'],g.inputs[0]); nt.links.new(g.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs[0])
def studio():
    world(); area((-4,-5,5),(0,0,0),3.2,420,(1,.97,.93)); area((5,-3,2.5),(0,0,0),2,170,(.93,.96,1),4); area((1,4,5),(0,0,.5),3,260); area((0,-6,-1.5),(0,0,0),4,60)
def render(film=True,out=None,s=None):
    r=sc.render; r.engine='CYCLES'; sc.cycles.samples=s or SAMP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8; r.film_transparent=film; sc.cycles.use_adaptive_sampling=True
    sc.view_settings.view_transform='Khronos PBR Neutral'; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if film else 'RGB'; r.filepath=os.path.abspath(f'r3/{out or N}.png'); bpy.ops.render.render(write_still=True)
H=math.pi/2
CREAM=lambda:mat('#F1E9D8',.28,coat=.6); ORANGE=lambda:mat('#E8601C',.25,coat=.8); STEEL=lambda:mat('#D9D6D0',.18,1); DARK=lambda:mat('#26221F',.35,coat=.3); BRASS=lambda:mat('#D9A24A',.22,1)

def clock(ring=0,z=0,X=0,Y=0,S=1.0,simple=False):
    import bpy
    before=set(bpy.data.objects)
    cyl(1.12,.62,(0,.05,0),ORANGE(),(H,0,0),.09); tor(1.06,.085,(0,-.28,0),STEEL(),(H,0,0))
    bpy.ops.mesh.primitive_circle_add(vertices=128,radius=1.02,fill_type='NGON',location=(0,-.285,0),rotation=(H,0,0)); o=bpy.context.object
    uv=o.data.uv_layers.new()
    for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x/2.04+.5,v.y/2.04+.5)
    o.data.materials.append(mat(None,.5,tex='dial.png'))
    def hand(L,w,a,y,m):  # a: clockwise degrees from 12
        a=math.radians(a); o=box((w,.02,L),(math.sin(a)*(L/2-.1),y,math.cos(a)*(L/2-.1)),m,(0,a,0),.012)
    hand(.62,.085,305,-.32,DARK()); hand(.86,.06,60,-.345,DARK()); hand(.8,.018,236,-.36,ORANGE()); cyl(.075,.06,(0,-.36,0),BRASS(),(H,0,0),.015)
    for s in (-1,1):
        a=s*math.radians(33); d=Vector((math.sin(a),0,math.cos(a)))
        b=sph(.5,d*1.42,STEEL(),(1,1,.62)); b.rotation_euler=(0,a,0)
        bpy.context.view_layer.update()
        # cut the bell to a dome
        import bmesh; bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True); bm.to_mesh(b.data); bm.free()
        q=b.modifiers.new('s','SOLIDIFY'); q.thickness=.05
        p=d*1.27; c=cyl(.055,.42,p,STEEL(),(0,a,0),.01); p=d*1.75; sph(.075,p,BRASS())
        a2=math.radians(150)*s; d2=Vector((math.sin(a2),0,math.cos(a2))); p=d2*1.3; cyl(.075,.5,p,STEEL(),(0,a2+math.pi,0),.02,r2=.11); sph(.13,d2*1.56,STEEL())
    tilt=ring*math.radians(13); d=Vector((math.sin(tilt),0,math.cos(tilt)))
    cyl(.035,.42,Vector((0,0,1.08))+d*.2,STEEL(),(0,tilt,0),.005); cyl(.12,.24,Vector((0,0,1.08))+d*.44,DARK(),(0,tilt+H,0),.03)
    tube([(-.93,0,1.5),(-.78,0,2.0),(0,0,2.32),(.78,0,2.0),(.93,0,1.5)],.05,STEEL())
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}: o.parent=e
    e.location=(X,Y,z); e.scale=(S,S,S); return e
def mug(X,Y,Z,S=1):
    before=set(bpy.data.objects)
    m=mat('#F4EDE0',.3,coat=.6); prof=[(0,0),(.36,0),(.42,.03),(.47,.2),(.5,.6),(.52,1.08),(.505,1.12),(.485,1.1),(.465,.6),(.43,.2),(.36,.1),(0,.09)]
    lathe(prof,m); tube([(.49,0,.92),(.78,0,.95),(.9,0,.62),(.76,0,.3),(.46,0,.3)],.062,m)
    band=lathe([(.4835,.36),(.5,.58),(.504,.78)],mat('#E8601C',.3,coat=.6)); band.scale=(1.006,1.006,1)
    lathe([(0,.98),(.2,.982),(.47,.98)],mat('#6B3A1C',.15,coat=.5)); 
    lathe([(0,.985),(.12,.99),(.2,.984),(.3,.987),(.36,.982)],mat('#D9AE7C',.5))
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}: o.parent=e
    e.location=(X,Y,Z); e.scale=(S,)*3; e.rotation_euler=(0,0,math.radians(-28)); return e

if N.startswith('clock'):
    studio(); clock({'clock':0,'clockL':-1,'clockR':1}[N]); cam((-1.6,-8.5,1.0),(0,0,.27),94,(1200,1500))
elif N=='cal':
    studio()
    box((2.3,.16,2.75),(0,.09,0),wood('#6E3E1E','#A8683A',.8),bev=.05)
    for k in range(5): page(2.0,2.3,(0,-.02-k*.012,-.06+k*.004),(H,0,(k-2)*.004),'cal.png',curl=0 if k<4 else -.0)
    p=page(2.0,2.3,(0,-.085,-.06),(H,0,0),'cal.png')
    for v in p.data.vertices:   # lift the lower right corner
        d=max(0,(v.co.x*.9-v.co.y)-1.25); v.co.z+=d*d*1.1
    for x in (-.62,.62):
        tor(.12,.028,(x,-.06,1.14),STEEL(),(0,H,0)); cyl(.05,.05,(x,-.1,1.03),DARK(),(H,0,0),.01)
    tube([(-.5,.1,1.36),(-.25,.1,1.72),(0,.1,1.86),(.25,.1,1.72),(.5,.1,1.36)],.02,STEEL()); sph(.07,(0,.05,1.85),BRASS())
    cam((1.5,-8,.9),(0,0,.22),96,(1200,1500))
elif N=='stamp':
    studio(); W=wood('#7A3F1C','#B9713B',1.6)
    lathe([(0,2.35),(.2,2.33),(.36,2.2),(.42,2.0),(.36,1.78),(.22,1.6),(.17,1.35),(.2,1.1),(.34,.95),(.42,.88),(.42,.8)],mat('#E8601C',.2,coat=.9),smooth=True)
    cyl(.3,.08,(0,0,.8),BRASS(),bev=.02); box((1.9,1.0,.42),(0,0,.55),W,bev=.06); box((1.84,.94,.16),(0,0,.27),mat('#3A2A24',.7),bev=.03); box((1.78,.88,.06),(0,0,.17),mat('#B8321A',.5),bev=.01)
    cam((-2.0,-8.4,2.6),(0,0,1.22),112,(1000,1100))
elif N=='torch':
    studio(); 
    lathe([(0,-1.75),(.3,-1.75),(.36,-1.7),(.36,-1.5),(.32,-1.45),(.32,.35),(.36,.45),(.36,.55),(.62,1.05),(.66,1.12),(.66,1.4),(.62,1.45),(.58,1.45),(.56,1.35),(.3,1.1),(0,1.05)],mat('#E8601C',.28,coat=.7))
    for z in (-1.58,.5,1.26): lathe([(.0,z-.05),(.375 if z<1 else .685,z-.05),(.375 if z<1 else .685,z+.05),(0,z+.05)],STEEL())
    for k in range(9): tor(.325,.022,(0,0,-1.2+k*.12),DARK())
    box((.16,.12,.34),(0,-.33,.12),STEEL(),bev=.04); cyl(.57,.02,(0,0,1.39),mat('#FFF3D0',.1,emit=3.5),bev=0); 
    cam((0,-7.6,3.6),(0,0,-.14),108,(800,1500))
elif N=='phone':
    studio(); O=mat('#1F6F78',.22,coat=.9)
    me=box((2.5,1.7,.95),(0,0,.1),O,bev=.12)
    for v in me.data.vertices:
        if v.co.z>0: v.co.x*=.66; v.co.y=v.co.y*.45+.3
    box((2.62,1.82,.12),(0,0,-.4),DARK(),bev=.05)
    n=Vector((0,-.83,.62)).normalized(); rx=math.radians(90-37)
    cyl(.6,.1,(0,-.42,.22),STEEL(),(rx,0,0),.03); cyl(.55,.12,(0,-.44,.25),mat('#F4EDE0',.3,coat=.6),(rx,0,0),.02)
    for k in range(10):
        a=math.radians(60+k*28); v=Vector((.4*math.cos(a),.4*math.sin(a),.085)); v.rotate(__import__('mathutils').Euler((rx,0,0))); p=Vector((0,-.44,.25))+v; cyl(.075,.06,p,DARK(),(rx,0,0),.01)
    v=Vector((0,0,.09)); v.rotate(__import__('mathutils').Euler((rx,0,0))); cyl(.2,.05,Vector((0,-.44,.25))+v,ORANGE(),(rx,0,0),.015)
    for s in (-1,1):
        box((.16,.5,.3),(s*.5,.32,.7),O,bev=.05); sph(.42,(s*1.13,.32,.93),O,(1,1,.62)); cyl(.4,.2,(s*1.13,.32,.78),O,bev=.05)
    tube([(-1.2,.32,1.1),(-.8,.32,1.32),(0,.32,1.36),(.8,.32,1.32),(1.2,.32,1.1)],.19,O)
    pts=[]
    for k in range(260):
        t=k/259; a=t*2*math.pi*26; cx=-1.3-.55*math.sin(t*math.pi); cz=.75-1.05*t; pts.append((cx+.07*math.cos(a),.1-.5*t+.07*math.sin(a),cz))
    tube(pts,.026,DARK())
    cam((-2.6,-8,3.2),(-.12,0,.35),78,(1400,1080))
elif N=='clip':  # clipped bundle marked late
    studio()
    for k in range(6): page(1.5,2.0,((k%3-1)*.02,.03*(5-k),0),(H,0,(k-3)*.012),'inv_late.png' if k==5 else 'inv.png',curl=-.05)
    box((.62,.2,.3),(0,0,1.0),DARK(),bev=.03); tube([(-.22,-.12,1.1),(-.25,-.14,1.42),(0,-.14,1.5),(.25,-.14,1.42),(.22,-.12,1.1)],.024,STEEL())
    cam((-1.2,-8,.8),(0,0,.2),112,(1000,1250))
elif N=='curl':  # long receipt that curls at both ends
    studio(); w,L=.95,3.2; n=160; me=bpy.data.meshes.new('p');V=[];F=[];U=[]
    # path in y,z: roll at the bottom, gentle wave, small curl at the top
    path=[];y,z,a=0,-1.1,math.radians(-250)
    for i in range(n+1):
        t=i/n; path.append((y,z)); k=(5.2 if t<.22 else .0 if t<.86 else -5.5)*1.0+ .5*math.sin(t*9); a+=k*L/n; y+=math.sin(a)*L/n*-1; z+=math.cos(a)*L/n
    zc=sum(p[1] for p in path)/len(path)
    for i,(y,z) in enumerate(path):
        for j in range(2): V.append(((j-.5)*w,y,z-zc)); U.append((j,i/n))
    for i in range(n): F.append((i*2,i*2+1,i*2+3,i*2+2))
    me.from_pydata(V,[],F); uv=me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv=U[l.vertex_index]
    o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); fin(o,mat(None,.55,tex='receipt.png')); o.modifiers.new('s','SOLIDIFY').thickness=.006
    cam((1.6,-8,1.6),(0,0,0),140,(800,1250))
elif N=='envs':  # stack of three envelopes with a band
    studio()
    for k,(r,x) in enumerate(((-9,-.1),(6,.08),(-2,0))): page(2.0,1.25,(x,.12-.06*k,-.05*k),(H,0,0),'env0.png',thick=.03); bpy.context.scene.collection.objects[-1].rotation_euler=(H,math.radians(r),0)
    cam((-1.2,-8,1.0),(0,0,-.03),100,(1200,820))
elif N in('desk','deskmug'):
    world((1,.93,.84),.45); area((-3,-2,5),(0,0,0),2.6,330,(1,.93,.82)); area((4,-4,3),(0,0,0),2.5,120,(1,.95,.9)); area((0,4,3),(0,0,0),3,120,(1,.86,.7))
    W=wood('#8A552C','#C08A55',.55); d=box((9,8,.3),(0,-2.1,-.15),W,bev=.03)
    M=mug(-.98,-.75,0,1.12); 
    C=clock(0,.75,.98,.55,.5); C.rotation_euler=(0,0,math.radians(-16))
    for k in range(4): page(1.15,.72,(.2-.02*k,-1.2+.012*k,.014+.028*k),(0,0,math.radians((-14,-8,-17,-10)[k])),'env1.png' if k==3 else 'env0.png',thick=.024)
    pl=page(.9,1.2,(1.1,-1.0,.012),(0,0,math.radians(-14)),'inv_paid.png',thick=.01)
    if N=='deskmug':
        keep=set([M]+list(M.children))
        for o in list(sc.collection.objects)+list(bpy.data.objects):
            if o.type in('MESH','CURVE') and o not in keep: o.is_holdout=False; o.visible_camera=False
    cam((0,-7.2,3.0),(0,-.5,.42),68,(1300,1300))
elif N=='roomA':  # late-afternoon studio office, soft focus
    world((1,.9,.78),.35); fl=wood('#7A4A28','#A9713F',.5,.35); wall=mat('#D9B48C',.8); dk=mat('#3B2A20',.6)
    box((14,16,.1),(0,2,-.05),fl,bev=0); box((14,.2,6),(0,8,3),wall,bev=0); box((14,16,.1),(0,2,4.6),mat('#E9D9C2',.9),bev=0); box((.2,16,6),(-5,2,3),wall,bev=0); box((.2,16,6),(5,2,3),mat('#6B4128',.7),bev=0)
    # back shelves with post trays, books and folders
    import random; R=random.Random(3); cols=['#E8601C','#F1E9D8','#C94A16','#8C6A4A','#F4B878','#5B3A28','#D8CDBB','#2F5D62']
    for sx in(-3.1,0.1,3.3):
        for z in (0.1,1.0,1.9,2.8,3.7): box((2.9,.7,.07),(sx,7.5,z),dk,bev=.01)
        for x in(-1.45,1.45): box((.07,.7,3.7),(sx+x,7.5,1.9),dk,bev=.01)
        for z in (0.14,1.04,1.94,2.84):
            x=sx-1.35
            while x<sx+1.2:
                w=R.uniform(.07,.2); h=R.uniform(.45,.72)
                if R.random()<.75: box((w,.5,h),(x+w/2,7.4,z+h/2),mat(R.choice(cols),.6),bev=.01)
                x+=w+.015
    for x,y in ((-3.2,4.6),(2.6,5.2),(-2.8,1.6),(3.2,2.0)):   # desks and orange chairs
        box((2.1,1.0,.07),(x,y,.78),wood('#A66A38','#D09A62',.7),bev=.02)
        for a in(-.95,.95):
            for b in(-.42,.42): box((.06,.06,.76),(x+a,y+b,.38),dk,bev=0)
        c=ORANGE(); s=1 if x<0 else -1
        box((.6,.55,.08),(x+s*.3,y-.8,.5),c,bev=.03); box((.6,.08,.6),(x+s*.3,y-1.08,.85),c,bev=.03)
        for a in(-.25,.25): box((.04,.04,.5),(x+s*.3+a,y-.8,.25),dk,bev=0)
        box((.5,.04,.34),(x-.3*s,y+.1,1.0),DARK(),bev=.01)
    for x,y in ((-2.4,5.6),(0,5.6),(2.4,5.6),(-2.6,2.6),(2.6,2.6)):  # pendant lamps
        cyl(.012,1.0,(x,y,4.1),dk,bev=0); lathe([(.1,.3),(.14,.28),(.4,0),(.38,0),(.12,.26)],ORANGE(),(x,y,3.35)); sph(.13,(x,y,3.42),mat('#FFE2B0',.3,emit=30)); 
        area((x,y,3.3),(x,y,0),.5,55,(1,.84,.62))
    area((-4.6,1,3),(3,4,1),3.5,480,(1,.88,.7)); area((0,-3,3),(0,5,3.4),4,520,(1,.92,.82))
    text('POST',.5,(0.1,7.05,4.12),(H,0,0),mat('#F4B878',.4,emit=2.5))
    cam((0,-5.2,1.75),(0,6,1.95),42,(1500,2400),(4.2,.3))
elif N=='roomB':  # cafe wall with the made-up sign
    world((1,.9,.8),.35); O=mat('#C4501A',.75,bump=.15,noise=90); W=wood('#5C341B','#8B5730',.6)
    box((12,.2,16),(0,3,3),O,bev=0)
    for k in range(16): box((.26,.12,2.1),(-4+k*.53,2.86,1.05),W,bev=.02)
    box((8,.24,.1),(0,2.8,2.14),W,bev=.02)
    sg=mat('#FBF3E6',.35,coat=.4); text('Chimbrook',.86,(0,2.74,3.98),(H,0,0),sg,ext=.07,bev=.012)
    # round bell mark over the name
    b=lathe([(.0,.62),(.12,.6),(.27,.5),(.34,.3),(.37,.08),(.46,-.02),(.46,-.09),(0,-.09)],mat('#F6C64A',.25,coat=.5),(0,2.72,4.78)); b.scale=(1,.35,1); sph(.1,(0,2.7,4.64),mat('#F6C64A',.25)); sph(.07,(0,2.72,5.44),mat('#F6C64A',.25))
    for x in(-2.0,2.0): box((1.6,.5,1.3),(x,2.4,.65),mat('#1F3B3E',.6),bev=.12)
    for x in(-1.75,1.75): cyl(.014,3,(x,2.0,6.4),DARK(),bev=0); lathe([(.1,.3),(.14,.28),(.42,0),(.4,0),(.12,.26)],BRASS(),(x,2.0,4.9)); sph(.13,(x,2.0,4.98),mat('#FFE2B0',.3,emit=25)); 
    area((-3,-2,5),(0,3,3),2.4,330,(1,.9,.76)); area((3,-2,5),(0,3,3),2.4,170,(1,.93,.84))
    for x in(-1.75,1.75): area((x,1.9,4.85),(x,2.6,2),.4,40,(1,.84,.6))
    cam((0,-6,2.6),(0,3,3.35),44,(1500,2200),(6.2,1.0))
render(N not in('roomA','roomB'))
