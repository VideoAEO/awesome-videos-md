# A plant on a windowsill lifts its leaves. Everything is grey except the leaves. Blender (bpy), CPU.
# python sill.py <outdir> <first> <last> [samples]      26 frames
import bpy,sys,math,random
from mathutils import Vector
out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);SM=int(sys.argv[4]) if len(sys.argv)>4 else 14;N=26
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r=.6,sss=0,tr=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=sss
    return m
def noisy(m,amt,scale):
    t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=8;bm=t.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=amt;t.links.new(n.outputs[0],bm.inputs['Height']);t.links.new(bm.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);return m
G=lambda v:(v,v,v)
wall=noisy(mat('wall',G(.30),.9),.25,14);sill=noisy(mat('sill',G(.55),.5),.12,30);clay=noisy(mat('clay',G(.22),.85),.2,60);soil=noisy(mat('soil',G(.02),1),1,40);tin=noisy(mat('tin',G(.62),.32,.95),.06,9);frame=mat('frame',G(.7),.45)
leafm=mat('leaf',(.045,.30,.05),.42);stemm=mat('stem',(.06,.22,.05),.5)
def shade(o,m,bev=0):
    o.data.materials.append(m)
    if hasattr(o.data,'polygons'):
        for p in o.data.polygons:p.use_smooth=True
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def box(x,y,z,sx,sy,sz,m,bev=.01):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def lathe(prof,m,loc=(0,0,0)):
    n=64;v=[];f=[]
    for r,z in prof:
        for i in range(n):v.append((r*math.cos(i/n*math.tau),r*math.sin(i/n*math.tau),z))
    for j in range(len(prof)-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);o=bpy.data.objects.new('l',me);S.collection.objects.link(o);o.location=loc;return shade(o,m)
def tube(pts,r,m,loc=(0,0,0)):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;c.resolution_u=16;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for q,p in zip(s.points,pts):q.co=(*p,1)
    s.use_endpoint_u=True;s.order_u=min(4,len(pts));o=bpy.data.objects.new('t',c);S.collection.objects.link(o);o.location=loc;o.data.materials.append(m);return o
box(0,1.55,1.5,9,.1,6,wall,0);box(0,.3,-.09,9,2.5,.18,sill,.03)
box(-1.75,1.46,1.75,.09,.14,3.5,frame);box(.2,1.46,1.75,.07,.12,3.5,frame);box(-.8,1.46,.16,2.0,.16,.1,frame);box(-.8,1.46,1.85,2.0,.1,.06,frame)
# bright, blurred sky behind the glass
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,1,1,1);e.inputs[1].default_value=1.5;o_=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],o_.inputs[0])
box(-.78,1.49,1.75,1.9,.02,3.4,sky,0)
# pot
PX=-.35;lathe([(0,.02),(.30,.02),(.32,.04),(.42,.60),(.47,.60),(.48,.62),(.48,.76),(.46,.78),(.42,.78),(.40,.70),(.40,.64)],clay,(PX,0,0));lathe([(0,.70),(.2,.71),(.41,.68)],soil,(PX,0,0));lathe([(0,.0),(.42,0),(.50,.05),(.48,.06),(.40,.03),(0,.03)],clay,(PX,0,0))
# watering can
CX=1.18;lathe([(0,.0),(.36,0),(.37,.02),(.37,.60),(.355,.62),(.34,.60),(.34,.05),(0,.05)],tin,(CX,.2,0));
for z in(.1,.5):bpy.ops.mesh.primitive_torus_add(location=(CX,.2,z),major_radius=.372,minor_radius=.012,major_segments=64);shade(bpy.context.object,tin)
tube([(.30,.0,.16),(.52,0,.30),(.70,0,.62),(.86,0,.84)],.045,tin,(CX,.2,0));lathe([(.045,0),(.13,.13),(.13,.15),(0,.17)],tin,(CX+.84,.2,.82)).rotation_euler=(0,.7,0)
tube([(-.30,0,.60),(-.36,0,.98),(.10,0,1.08),(.28,0,.92),(.32,0,.58)],.024,tin,(CX,.2,0));tube([(-.36,0,.5),(-.66,0,.55),(-.62,0,.18),(-.36,0,.12)],.024,tin,(CX,.2,0))
# leaves: rest pose vs lifted pose, mixed every frame
random.seed(5);LV=[]
for i in range(11):
    az=i*2.399+.5;L=random.uniform(.78,1.12);LV.append((az,L,random.uniform(.1,.42),random.uniform(.15,.2),random.uniform(-.1,.12)))
objs=[]
def build(p):
    for o in objs:bpy.data.objects.remove(o,do_unlink=True)
    objs.clear()
    for k,(az,L,r0,wd,dz) in enumerate(LV):
        q=min(1,max(0,p*1.35-(k%5)*.0875));q=q*q*(3-2*q)
        up0=1.05+dz-.02*k;bend=3.0-(1.95+.02*k)*q;ang=math.pi/2-.02-((k%6)/6)*(.5+.12*q)
        n=26;pt=Vector((PX+math.cos(az)*r0*.5,math.sin(az)*r0*.5,.70));d=ang;P=[pt.copy()];T=[]
        for j in range(n):
            s=j/n;st=L*1.3/n;T.append(d);pt=pt+Vector((math.cos(az)*math.cos(d)*st,math.sin(az)*math.cos(d)*st,math.sin(d)*st));P.append(pt.copy());d-=bend/n*(.35+1.3*s)
        for z in P:z.z=max(z.z,.06)
        T.append(d);c=9
        objs.append(tube([tuple(x) for x in P[:c+2]],.014,stemm))
        side=Vector((-math.sin(az),math.cos(az),0));v=[];f=[];M=6
        for j in range(c,n+1):
            s=(j-c)/(n-c);w=wd*(math.sin(math.pi*min(1,s**.62))**.85)*(1-.12*s)+.002;nr=Vector((-math.cos(az)*math.sin(T[j]),-math.sin(az)*math.sin(T[j]),math.cos(T[j])))
            for i in range(-M,M+1):
                u=i/M;v.append(tuple(P[j]+side*(u*w)+nr*(abs(u)**1.3*w*(.30-.62*(1-q))+.02*math.sin(s*22+abs(u)*4)*abs(u))))
        R=2*M+1
        for j in range(n-c):
            for i in range(R-1):f.append((j*R+i,j*R+i+1,(j+1)*R+i+1,(j+1)*R+i))
        me=bpy.data.meshes.new('lf');me.from_pydata(v,[],f);o=bpy.data.objects.new('lf',me);S.collection.objects.link(o);shade(o,leafm);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.008;objs.append(o)
def area(loc,to,size,pw):
    l=bpy.data.lights.new('a','AREA');l.energy=pw;l.size=size;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.2,-.8,3.2),(0,0,.6),1.2,190);area((3,-4,2.2),(0,0,.6),3,36)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.12
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.lens=58;co.location=(.55,-5.6,1.75);co.rotation_euler=(Vector((.32,0,.80))-co.location).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=True;c.dof.focus_distance=5.6;c.dof.aperture_fstop=1.1
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SM;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.threads_mode='FIXED';S.render.threads=4
S.render.resolution_x=780;S.render.resolution_y=560;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94
for i in range(a,b+1):
    build(i/(N-1));S.render.filepath=f'{out}/{i:03d}.jpg';bpy.ops.render.render(write_still=True)
