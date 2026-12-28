import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random, sys
from mathutils import noise, Vector
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; random.seed(2)
def mat(n,v,r=.8):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(v,v,v,1); b.inputs['Roughness'].default_value=r; return m
wh,dk,md,gl=mat('w',.82),mat('d',.03),mat('m',.25),mat('g',.6,.1)
def add(f,m,**k): f(**k); o=bpy.context.object; o.data.materials.append(m); return o
C=bpy.ops.mesh.primitive_cone_add; Y=bpy.ops.mesh.primitive_cylinder_add; Q=bpy.ops.mesh.primitive_cube_add
r0,r1,h=1.05,.62,7.; 
for i in range(7): # painted bands
    a=i/7; b=(i+1)/7; add(C,wh if i%2==0 else dk,vertices=72,radius1=r0+(r1-r0)*a,radius2=r0+(r1-r0)*b,depth=h/7,location=(0,0,1+h*(a+b)/2))
add(Y,dk,vertices=64,radius=1.02,depth=.14,location=(0,0,8.08)); add(Y,wh,vertices=64,radius=.6,depth=.35,location=(0,0,8.3))
add(Y,gl,vertices=12,radius=.5,depth=1.0,location=(0,0,8.95)); add(C,dk,vertices=32,radius1=.72,radius2=.05,depth=.62,location=(0,0,9.75)); add(bpy.ops.mesh.primitive_uv_sphere_add,dk,radius=.1,location=(0,0,10.12)); add(Y,dk,radius=.02,depth=.8,location=(0,0,10.5))
for i in range(20):
    a=i/20*math.tau; add(Y,dk,radius=.018,depth=.5,location=(.98*math.cos(a),.98*math.sin(a),8.4))
    if i<12: b=i/12*math.tau; add(Y,dk,radius=.025,depth=1.0,location=(.5*math.cos(b),.5*math.sin(b),8.95))
for z in(8.4,8.63): bpy.ops.mesh.primitive_torus_add(major_radius=.98,minor_radius=.02,location=(0,0,z)); bpy.context.object.data.materials.append(dk)
for i,z in enumerate((2.6,4.6,6.4)): add(Q,dk,size=1,location=(.12*i-.15,-(r0+(r1-r0)*(z-1)/7)+.03,z),scale=(.24,.12,.42))
add(Q,wh,size=1,location=(2.5,.2,1.55),scale=(2.5,1.7,1.4)); 
for sx in(-1,1): o=add(Q,dk,size=1,location=(2.5,.2+sx*.5,2.55),scale=(2.7,1.25,.08)); o.rotation_euler=(-sx*.62,0,0)
add(Q,wh,size=1,location=(3.4,.2,3.0),scale=(.3,.3,.9))
for x in(1.7,2.5,3.3): add(Q,dk,size=1,location=(x,-.66,1.6),scale=(.3,.08,.5))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=160,size=1,location=(1,0,0)); g=bpy.context.object; g.scale=(14,9,1); bpy.ops.object.transform_apply(location=False,scale=True)
for v in g.data.vertices:
    x,y=v.co.x,v.co.y; d=max(0,1-((x/5.6)**2+(y/3.4)**2)); p=Vector((x*.8,y*.8,0)); v.co.z=1.35*min(1,d*2.2)-.9*(d<=0)+(.35+.5*(1-min(1,d*1.6)))*noise.fractal(p*1.7,1.,2.1,5)*(1 if d<.55 else .15)-(.0 if d>0 else 1)
g.data.materials.append(md)
L=bpy.data.lights.new('s','SUN'); L.energy=5; L.angle=.02; o=bpy.data.objects.new('s',L); o.rotation_euler=(math.radians(52),0,math.radians(-52)); S.collection.objects.link(o)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); W.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c'); c.lens=70; co=bpy.data.objects.new('c',c); co.location=(3,-26,3.2); co.rotation_euler=(math.radians(93.5),0,math.radians(4.5)); S.collection.objects.link(co); S.camera=co
S.render.engine='CYCLES'; S.cycles.samples=48; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x=1100; S.render.resolution_y=1300; S.view_settings.view_transform='Standard'; S.render.filepath=ROOT+'/data/lh.png'; bpy.ops.render.render(write_still=True)
