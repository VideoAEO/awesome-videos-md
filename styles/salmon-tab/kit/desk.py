# One still desk plate and one marker pen, for the notes scene. Blender 5 + Python, Cycles.
# python desk.py desk|pen <out.png>
import bpy,sys,math,random
from mathutils import Vector
what,out=sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=72;S.cycles.use_denoising=True
S.render.resolution_x,S.render.resolution_y=(1920,1080) if what=='desk' else (900,900)
S.view_settings.view_transform='Standard'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.93,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));cam.data.type='ORTHO';cam.location=(0,0,12);S.collection.objects.link(cam);S.camera=cam
def srgb(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v],1]
def mat(c,r=.7,m=0):
    M=bpy.data.materials.new('m');M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;return M
def area(loc,p,size,c=(1,.95,.88)):
    l=bpy.data.lights.new('l','AREA');l.energy=p;l.size=size;l.color=c;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
P=lambda x,y,z=0:((x-640)/100,(360-y)/100,z)
if what=='desk':
    cam.data.ortho_scale=12.8
    area((-6,5,6),470,2.6);area((7,-2,8),120,6,(.85,.92,1))
    # birch top: stretched noise for the grain
    bpy.ops.mesh.primitive_plane_add(size=30);d=bpy.context.object;M=mat('#E3C59A',.55);d.data.materials.append(M);T=M.node_tree;N=T.nodes;L=T.links
    co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.3,2.6,1);mp.inputs['Rotation'].default_value=(0,0,.03);L.new(co.outputs['Object'],mp.inputs[0])
    n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.6;n1.inputs['Detail'].default_value=9;n1.inputs['Distortion'].default_value=.7;L.new(mp.outputs[0],n1.inputs['Vector'])
    mp2=N.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(1.2,34,1);L.new(co.outputs['Object'],mp2.inputs[0]);n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.5;n2.inputs['Detail'].default_value=4;L.new(mp2.outputs[0],n2.inputs['Vector'])
    mx=N.new('ShaderNodeMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=.22;L.new(n2.outputs['Fac'],mx.inputs[0]);L.new(n1.outputs['Fac'],mx.inputs[2])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=srgb('#B98A55');r.color_ramp.elements[1].position=.95;r.color_ramp.elements[1].color=srgb('#D3AB78');L.new(mx.outputs[0],r.inputs[0]);L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    def note(x,y,s,a,c,z=.004,curl=.16):
        n=24;V=[];F=[];h=s/200
        for j in range(n+1):
            for i in range(n+1):
                u,v=i/n*2-1,j/n*2-1;k=max(0,-v)**2.4;V.append((u*h,v*h+k*curl*.18,z+k*curl*(1+.25*u)))
        for j in range(n):
            for i in range(n):q=j*(n+1)+i;F.append((q,q+1,q+n+2,q+n+1))
        me=bpy.data.meshes.new('n');me.from_pydata(V,[],F);o=bpy.data.objects.new('n',me);o.location=P(x,y);o.rotation_euler[2]=math.radians(-a);S.collection.objects.link(o);me.materials.append(mat(c,.85));[setattr(p,'use_smooth',True) for p in me.polygons]
    for q in((330,330,262,-4,'#FF9FCF'),(645,398,262,2.5,'#F7CF2E'),(955,322,262,-2,'#4CCBB4')):note(*q)
    # a loose pad, top right, and spare notes
    for i in range(9):note(1235+i*.6,40+i*.5,230,17+random.Random(i).uniform(-1,1),'#B79CF0',.01+i*.018,.02)
    note(1120,700,230,-14,'#5DBBF5',.006,.1)
    # mug, bottom left
    def cyl(x,y,r,h,c,z=0,ro=.25):bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=P(x,y,z+h/2),vertices=128);o=bpy.context.object;o.data.materials.append(mat(c,ro));b=o.modifiers.new('b','BEVEL');b.width=.04;b.segments=4;bpy.ops.object.shade_smooth();return o
    mx_,my_=95,655
    cyl(mx_,my_,1.02,1.1,'#F0665F')
    bpy.ops.mesh.primitive_torus_add(major_radius=.98,minor_radius=.055,location=P(mx_,my_,1.12),major_segments=128);bpy.context.object.data.materials.append(mat('#F0665F',.25));bpy.ops.object.shade_smooth()
    cyl(mx_,my_,.92,.012,'#4A2C1B',1.1,.08)
    bpy.ops.mesh.primitive_torus_add(major_radius=.42,minor_radius=.13,location=P(mx_+118,my_-38,.6),rotation=(math.pi/2,0,.32));bpy.context.object.data.materials.append(mat('#F0665F',.25));bpy.ops.object.shade_smooth()
    # pencil along the top
    def rod(a,b,r,c,v=6,r2=None,ro=.35):
        a,b=Vector(a),Vector(b);D=b-a;bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=D.length,location=(a+b)/2,vertices=v);o=bpy.context.object;o.rotation_euler=D.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(c,ro))
    rod(P(470,88,.12),P(820,58,.12),.1,'#2F8FE8');rod(P(820,58,.12),P(858,55,.12),.1,'#E9C79A',6,.03);rod(P(858,55,.12),P(872,54,.12),.03,'#222222',6,.004);rod(P(445,90,.12),P(470,88,.12),.1,'#C9CDD2',24,None,.2);rod(P(418,92.3,.12),P(445,90,.12),.1,'#F58A8A',24)
else:
    S.render.film_transparent=True;cam.data.ortho_scale=9;area((-6,5,6),560,2.6);area((5,-4,8),200,5)
    # marker: tip at the lower left corner of the picture, body up to the right
    tip=Vector((-4.1,-4.1,.1));dirn=Vector((.62,.78,.42)).normalized()
    def seg(a,b,r1,r2,c,ro=.3):
        A,B=tip+dirn*a,tip+dirn*b;D=B-A;bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=D.length,location=(A+B)/2,vertices=96);o=bpy.context.object;o.rotation_euler=D.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(c,ro));bv=o.modifiers.new('b','BEVEL');bv.width=.03;bv.segments=3;bpy.ops.object.shade_smooth()
    seg(0,.3,.05,.11,'#1A1A1A',.8);seg(.28,1.15,.17,.3,'#2A2B2E',.4);seg(1.12,1.5,.42,.46,'#2A2B2E',.35);seg(1.48,6.6,.5,.5,'#F6F6F4',.3);seg(2.6,4.6,.507,.507,'#F0665F',.35);seg(6.58,7.7,.5,.46,'#2A2B2E',.35)
S.render.image_settings.file_format='PNG';S.render.filepath=out;bpy.ops.render.render(write_still=True)
