"""Tamsel grinder (made-up product), built and lit in Blender through Python.
   bl/bin/python grinder.py <shot> <outdir> <first> <last> [scale%] [samples]
   shots: turn (360 deg, alpha), macro (knurl fly-over), tilt (top view to front, alpha)"""
import bpy, sys, math, os, numpy as np
from mathutils import Vector
shot,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
scale=int(sys.argv[5]) if len(sys.argv)>5 else 100; spp=int(sys.argv[6]) if len(sys.argv)>6 else 48
os.makedirs(out,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; D=bpy.data
def mat(name,col,metal=1.,rough=.3,bump=0,bscale=900,aniso=0,emit=None,stretch=None):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;p=n['Principled BSDF'];L=m.node_tree.links
    p.inputs['Base Color'].default_value=(*col,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
    p.inputs['Anisotropic'].default_value=aniso
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bscale;t.inputs['Detail'].default_value=2
        c=n.new('ShaderNodeTexCoord');
        if stretch:
            mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L.new(c.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector'])
        else: L.new(c.outputs['Object'],t.inputs['Vector'])
        bm=n.new('ShaderNodeBump');bm.inputs['Strength'].default_value=bump;bm.inputs['Distance'].default_value=.002
        L.new(t.outputs[0],bm.inputs['Height']);L.new(bm.outputs[0],p.inputs['Normal'])
    if emit: p.inputs['Emission Color'].default_value=(*emit,1);p.inputs['Emission Strength'].default_value=6
    return m
STEEL=mat('steel',(.50,.505,.52),1,.34,.25)
KN=mat('knurl',(.56,.565,.58),1,.24,.10)
POL=mat('polish',(.72,.72,.74),1,.12)
DARK=mat('dark',(.012,.012,.014),0,.45)
INK=mat('ink',(.02,.02,.022),0,.5)
CAV=mat('cavity',(.03,.03,.033),.6,.5)
LIGHT=mat('light',(1,1,1),0,.5,emit=(1,1,1))
root=D.objects.new('root',None);S.collection.objects.link(root)
def lathe(name,prof,seg,mt,rf=None,t0=0,t1=2*math.pi,smooth=True):
    """prof: list of (r,z); rf(theta,z,i)->radius offset"""
    P=np.array(prof,float);n=len(P);full=abs(t1-t0-2*math.pi)<1e-6
    th=np.linspace(t0,t1,seg,endpoint=not full)
    T,_=np.meshgrid(th,np.arange(n));R=np.repeat(P[:,:1],seg,1);Z=np.repeat(P[:,1:],seg,1)
    if rf is not None: R=R+rf(T,Z)
    V=np.stack([R*np.sin(T),-R*np.cos(T),Z],-1).reshape(-1,3)
    c=seg if full else seg-1;i=np.arange(n-1)[:,None];j=np.arange(c)[None]
    q=np.stack(np.broadcast_arrays(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j),-1).reshape(-1,4)
    me=D.meshes.new(name);me.from_pydata(V.tolist(),[],q.tolist());me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=D.objects.new(name,me);o.data.materials.append(mt);S.collection.objects.link(o);o.parent=root;return o
def bev(r0,z0,r1,z1,r=.012,k=6):
    """rounded outer profile bottom->top"""
    p=[(r0-.02,z0)]
    for i in range(k+1): a=i/k*math.pi/2;p.append((r0-r+r*math.sin(a),z0+r-r*math.cos(a)))
    for i in range(k+1): a=i/k*math.pi/2;p.append((r1-r+r*math.cos(a),z1-r+r*math.sin(a)))
    p.append((r1-.03,z1));return p
tri=lambda x:np.abs((x%1)*2-1)
macro=shot=='macro'
# foot
lathe('foot',bev(.50,-.045,.50,.0,.006),256,DARK)
# fluted lower body
NF=96
zz=np.linspace(.03,.40,50);prof=[(.52,.0),(.548,.004),(.556,.014)]+[(.556,z) for z in zz]+[(.556,.412),(.55,.42),(.53,.424)]
fl=lambda T,Z:-.016*np.clip(1-tri(T*NF/2/math.pi)*1.25,0,1)**.7*np.clip((Z-.02)/.03,0,1)*np.clip((.405-Z)/.03,0,1)
body=lathe('body',prof,NF*(10 if not macro else 6),STEEL,fl)
# smooth scale band
lathe('band',bev(.556,.43,.556,.575,.01),384,STEEL)
# polished ring
lathe('ring',bev(.545,.578,.545,.594,.004),384,POL)
# knurled collar
NK=132;H0,H1=.600,.745
def knurl(T,Z):
    u=T*NK/2/math.pi;w=(Z-H0)*NK/2/math.pi/.55
    h=np.minimum(tri(u+w),tri(u-w))
    e=np.clip((Z-H0-.012)/.008,0,1)*np.clip((H1-.012-Z)/.008,0,1)
    return .013*np.clip(h*1.25,0,1)*e
rows=150 if not macro else 420
if macro:   # close-up: every crease rounded, and the mesh lines up with the diamonds, so faces stay flat and clean
    CP=80;PZ=2*math.pi/NK*.55
    ts=lambda x:np.arccos(.992*np.cos(2*math.pi*x))/math.pi
    sm=lambda a,b,e:(a+b-np.sqrt((a-b)**2+e*e))/2
    def knurl(T,Z):
        u=T*NK/2/math.pi;w=(Z-H0)/PZ
        e=np.clip((Z-H0-.012)/.008,0,1)*np.clip((H1-.012-Z)/.008,0,1)
        return .013*sm(sm(ts(u+w),ts(u-w),.05)*1.22,1.,.05)*e
kp=bev(.548,H0,.548,H1,.010,4);kp=kp[:6]+[(.548,z) for z in np.linspace(H0+.011,H1-.011,rows)]+kp[6:]
kp+= [(.505,H1),(.495,H1-.012)]
if macro:
    kp=kp[:6]+[(.548,z) for z in H0+np.arange(math.ceil(.011/PZ*CP),int((H1-H0-.011)/PZ*CP))*PZ/CP]+[(.548,H1-.004),(.544,H1),(.505,H1),(.495,H1-.012)]
    n=24*CP;lathe('knurl',kp,2*n+1,mat('knurl2',(.56,.565,.58),1,.30,.05,1,stretch=(260,260,5200)),knurl,-n*2*math.pi/NK/CP,n*2*math.pi/NK/CP)
else: lathe('knurl',kp,NK*12,KN,knurl)
# recessed top: spun face with fine rings + polished centre cap
g=np.linspace(.497,.13,420);lathe('top',[(r,H1-.014-.0006*math.cos(r*620)) for r in g],256,mat('spun',(.5,.5,.52),1,.26,0,aniso=.6))
lathe('cap',[(.13,H1-.016),(.128,H1+.002),(.12,H1+.008)]+[(r,H1+.008+.01*(1-(r/.12)**2)) for r in np.linspace(.118,.0005,20)],192,POL)
# pointer dot on the collar's top edge
def box(sz,loc,m,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=sz;o.location=loc;o.rotation_euler[2]=rz;o.data.materials.append(m);o.parent=root;return o
box((.012,.07,.004),(0,-.455,H1-.008),LIGHT)
# scale: ticks and numbers engraved on the band
f=D.fonts.load(os.path.abspath('fonts/RobotoMono.ttf'))
for k in range(60):
    t=(k-14)/60*2*math.pi*.82
    big=k%5==0;h=.034 if big else .018
    box((.0032 if big else .0022,.002,h),(.5565*math.sin(t),-.5565*math.cos(t),.560-h/2),INK,t)
    if big:
        cu=D.curves.new('n','FONT');cu.body=str(k);cu.font=f;cu.size=.052;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.0006
        o=D.objects.new('n',cu);S.collection.objects.link(o);o.parent=root;o.data.materials.append(INK)
        o.location=(.5572*math.sin(t),-.5572*math.cos(t),.478);o.rotation_euler=(math.pi/2,0,t)
if not macro:
    # arch opening for the cup
    w,hh=.17,.31;pts=[(-w,-.1)]+[(-w*math.cos(x),hh-w+w*math.sin(x)+.02) for x in np.linspace(0,math.pi,40)]+[(w,-.1)]
    n=len(pts);V=[(x,-.80,z) for x,z in pts]+[(x,-.12,z) for x,z in pts]
    F=[list(range(n))[::-1],list(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=D.meshes.new('cut');me.from_pydata(V,[],F);me.update();cut=D.objects.new('cut',me);S.collection.objects.link(cut);cut.parent=root;cut.data.materials.append(CAV);cut.hide_render=True
    cap=lathe('inner',[(.0005,.002),(.52,.002),(.52,.42),(.0005,.42)],96,CAV,smooth=False)
    # solid body: close it, then cut
    import bmesh
    for o in (body,):
        bm=bmesh.new();bm.from_mesh(o.data);ed=[e for e in bm.edges if e.is_boundary];bmesh.ops.holes_fill(bm,edges=ed,sides=0);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
        md=o.modifiers.new('b','BOOLEAN');md.object=cut;md.operation='DIFFERENCE';md.solver='EXACT';o.data.materials.append(CAV)
    D.objects.remove(cap)
    # polished lip round the arch
    cu=D.curves.new('lip','CURVE');cu.dimensions='3D';cu.bevel_depth=.0045;sp=cu.splines.new('POLY');lp=[(-w,.012)]+pts[1:-1]+[(w,.012)];sp.points.add(len(lp)-1)
    for q,(x,z) in zip(sp.points,lp): q.co=(x,-math.sqrt(.553**2-x*x),z,1)
    o=D.objects.new('lip',cu);S.collection.objects.link(o);o.parent=root;o.data.materials.append(POL)
    # steel cup in the opening
    c=lathe('cup',[(.0005,.004),(.10,.004),(.112,.012),(.118,.17),(.114,.17),(.107,.02),(.0005,.02)],128,mat('cup',(.62,.61,.60),0,.32));c.location=(0,-.36,0)
# lights: tall strips each side, wide soft top, faint front fill
rig=D.objects.new('rig',None);S.collection.objects.link(rig)
def area(loc,tgt,sx,sy,e,col=(1,1,1)):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col
    o=D.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.parent=rig;return o
W=D.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
cam=D.cameras.new('c');co=D.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
def look(p,t,roll=0,ang=0):
    # turning the product by ang = turning camera and lights by -ang (much faster: the mesh never moves)
    from mathutils import Matrix
    Z=Matrix.Rotation(-ang,4,'Z');p=Z@Vector(p);t=Z@Vector(t);rig.rotation_euler[2]=-ang
    q=(Vector(t)-Vector(p)).to_track_quat('-Z','Y');co.location=p;e=q.to_matrix().to_4x4()
    from mathutils import Matrix
    co.rotation_euler=(e@Matrix.Rotation(roll,4,'Z')).to_euler()
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=5
S.render.use_persistent_data=True
S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.compression=15;S.render.resolution_percentage=scale
ease=lambda x:x*x*(3-2*x)
if macro:
    area((-1.6,-1.2,1.0),(0,-.5,.68),.5,1.6,38);area((1.4,-.9,1.7),(0,-.5,.7),.9,.5,26);area((0,-2.6,.75),(0,-.5,.68),2.4,.12,16)
    S.render.resolution_x,S.render.resolution_y=1280,720;cam.lens=60;cam.dof.use_dof=True;cam.dof.aperture_fstop=1.6;cam.clip_start=.002
else:
    area((-1.9,-.9,.55),(0,0,.36),.5,2.2,34);area((1.9,-.9,.55),(0,0,.36),.5,2.2,24)
    area((0,-.5,2.6),(0,0,.4),1.6,1.2,15);area((0,-4,.9),(0,0,.4),1.0,2.2,17);area((.3,1.8,1.6),(0,0,.6),2,.4,22);area((0,-1.5,-.02),(0,-.3,.12),.45,.12,1.5)
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.render.resolution_x,S.render.resolution_y=1080,900;cam.lens=85
N=dict(turn=72,macro=72,tilt=48)[shot]
for fr in range(a,b+1):
    u=fr/N
    if shot=='turn':
        look((0,-3.6,.62),(0,0,.345),0,u*2*math.pi)
    elif shot=='tilt':
        k=ease(min(1,u*1.02));el=math.radians(88-81*k);d=3.6+.1*(1-k);look((0,-d*math.cos(el),.345+d*math.sin(el)),(0,0,.345+.2*(1-k)),0,-.9*(1-k))
    else:
        # skim along the collar, low, then lift to look straight into the diamonds
        k=ease(u);th=-.55+.80*u;R=.655+.19*k;z=.735-.02*k
        p=(R*math.sin(th),-R*math.cos(th),z);ta=th+.26*(1-k)+.03;t=(.553*math.sin(ta),-.553*math.cos(ta),.672)
        look(p,t,.38*(1-k));cam.dof.focus_distance=(Vector(p)-Vector(t)).length*(.82+.18*k)
    S.render.filepath=f'{os.path.abspath(out)}/{fr:03d}.png';bpy.ops.render.render(write_still=True)
