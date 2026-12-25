import sys,os;K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,K+'/blender')
from common import *
s=reset(40,1920,1080);world((.8,.85,.95),.35)
def img(p,rough=.5):
    m=mat(p,(1,1,1),rough);t=m.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);return m
T=mat('tin',(.62,.62,.6),.28,1);R=mat('red',(.52,.012,.01),.12,coat=1);L=img(K+'/art/label-raw.png',.55)
r,h=1.0,2.35
cyl(r,h,(0,0,h/2),T,v=200);
for z in(.03,h-.03):
    bpy.ops.mesh.primitive_torus_add(location=(0,0,z),major_radius=r+.01,minor_radius=.04,major_segments=200,minor_segments=16);add(bpy.context.object,T,smooth=True)
# label as an open cylinder band, front half and more
import bmesh
me=bpy.data.meshes.new('lab');o=bpy.data.objects.new('lab',me);bpy.context.collection.objects.link(o);bm=bmesh.new();uv=bm.loops.layers.uv.new();N=120;A=math.radians(215);rows=[]
z0,z1=.14,2.2; 
for i in range(N+1):
    a=-math.pi/2-A/2+A*i/N;rows.append((bm.verts.new((1.006*math.cos(a),1.006*math.sin(a),z0)),bm.verts.new((1.006*math.cos(a),1.006*math.sin(a),z1)),i/N))
for a,b in zip(rows,rows[1:]):
    f=bm.faces.new((a[0],b[0],b[1],a[1]));f.smooth=True
    for l,u in zip(f.loops,((a[2],0),(b[2],0),(b[2],1),(a[2],1))): l[uv].uv=u
bm.to_mesh(me);me.materials.append(L)
# paint on the rim and runs (metaballs)
cyl(.93,.03,(0,0,h+.02),R,v=128)
mb=bpy.data.metaballs.new('m');mb.resolution=.02;mb.render_resolution=.012;mo=bpy.data.objects.new('m',mb);bpy.context.collection.objects.link(mo);mb.materials.append(R)
random.seed(8)
def ball(x,y,z,q):
    e=mb.elements.new();e.co=(x,y,z);e.radius=q
for ang,ln in((-158,1.0),(-146,1.42),(-136,.42),(-104,.26),(-72,.34),(-46,.55),(-35,1.2),(-24,.5)):
    a=math.radians(ang);k=int(ln/.028)
    for i in range(k+1):
        z=h+.05-i*.028;q=.062 if i<k-2 else .092
        ball(1.045*math.cos(a+.012*math.sin(i*.3)),1.045*math.sin(a+.012*math.sin(i*.3)),z,q*(1.35 if i<4 else 1))
for i in range(150):
    a=math.radians(-175+i*1.17);ball(1.0*math.cos(a),1.0*math.sin(a),h+.055,.085+.02*random.random())
# desk and a brush
D=mat('desk',(.55,.53,.49),.6);t=D.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.08;t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=60);add(bpy.context.object,D)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,9,0),rotation=(math.pi/2,0,0));add(bpy.context.object,mat('wall',(.055,.075,.085),.9))
# second and third tins behind, out of focus
for x,y in((-2.9,2.6),(3.0,2.2)):
    cyl(r,h,(x,y,h/2),T,v=100);c=o.copy();bpy.context.collection.objects.link(c);c.location=(x,y,0)
    cyl(1.03,.12,(x,y,h),T,v=100)
area((-4,-5,6),(0,0,1),2.5,650,(1,.95,.88));area((5,-3,3),(0,0,1.2),3,160,(.75,.85,1));area((0,4,6),(0,0,2),3,300,(.9,.95,1))
import sys
if sys.argv[-1]=='wide': cam((.62,-8.3,1.75),(.62,0,1.36),62,dof=7.3,fstop=1.6);shoot(K+'/art/tin-wide.png')
else: cam((-.42,-4.3,1.05),(-.26,0,.93),82,dof=3.35,fstop=2.4);shoot(K+'/art/tin-tight.png')
