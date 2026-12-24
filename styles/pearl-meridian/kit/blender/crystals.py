"""Macro heap of sea-salt crystals. python crystals.py out.png [samples] [scale%]"""
import bpy, sys, math, numpy as np, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; C=S.cycles; C.samples=int(sys.argv[2]); C.use_denoising=True; C.max_bounces=10; C.transmission_bounces=8
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
g=np.random.default_rng(3)
def mat(n,c,r,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
clear=mat('c',(.99,.97,.96),.12,Transmission_Weight=.45,IOR=1.5); milk=mat('m',(.95,.91,.89),.45,Subsurface_Weight=.4); floor=mat('f',(.80,.42,.30),.6)
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(floor)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,16,0),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(floor)
protos=[]
for k in range(6):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-50)); o=bpy.context.object
    for v in o.data.vertices: v.co+=mathutils.Vector(g.uniform(-.09,.09,3))
    b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=2; bpy.ops.object.modifier_apply(modifier='b'); o.data.materials.append(clear if k<3 else milk); protos.append(o)
H=lambda x,y:3.1*math.exp(-((x-.6)**2+(y-.5)**2)/9.5)
bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=4.4,radius2=0,depth=2.6,location=(.6,.5,1.05)); bpy.context.object.data.materials.append(milk)
for i in range(5200):
    r=6.4*math.sqrt(g.random())**1.25; t=g.uniform(0,6.283); x=.6+r*math.cos(t); y=.5+r*math.sin(t); s=g.choice([.16,.24,.34,.46],p=[.35,.35,.2,.1])*g.uniform(.8,1.15)
    o=bpy.data.objects.new('i',protos[g.integers(6)].data); o.location=(x,y,max(s*.5,H(x,y)+g.uniform(-.12,.10))); o.scale=(s,s*g.uniform(.7,1.2),s*g.uniform(.6,1)); o.rotation_euler=g.uniform(0,6.28,3) if H(x,y)>.25 else (0,0,g.uniform(0,6)); S.collection.objects.link(o)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.98,.86,.80,1); w.node_tree.nodes['Background'].inputs[1].default_value=.95
def area(p,t,e,c,s): L=bpy.data.lights.new('a','AREA'); L.energy=e; L.color=c; L.size=s; o=bpy.data.objects.new('a',L); o.location=p; o.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
area((-9,7,7),(0,0,1),3000,(1,.72,.50),1.2); area((8,-3,6),(0,0,1),420,(.72,.78,1),5)
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o; p=mathutils.Vector((-1.6,-11.5,4.3)); o.location=p; o.rotation_euler=(mathutils.Vector((.35,.4,1.75))-p).to_track_quat('-Z','Y').to_euler(); c.lens=62; c.dof.use_dof=True; c.dof.focus_distance=10.6; c.dof.aperture_fstop=.09
R=S.render; R.resolution_x=1300; R.resolution_y=1000; R.resolution_percentage=int(sys.argv[3]); R.filepath=sys.argv[1]; bpy.ops.render.render(write_still=True)
