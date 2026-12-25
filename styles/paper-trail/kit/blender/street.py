import sys,os;K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,K+'/blender')
from common import *
random.seed(4)
s=reset(48,1500,1000);world((.75,.8,.88),.75)
sun=bpy.data.lights.new('s','SUN');sun.energy=3.4;sun.angle=.03;so=bpy.data.objects.new('s',sun);bpy.context.collection.objects.link(so);so.rotation_euler=(math.radians(52),0,math.radians(38))
def brick(n,c1,c2):
    m=mat(n,c1,.9);t=m.node_tree;b=t.nodes['Principled BSDF'];k=t.nodes.new('ShaderNodeTexBrick');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value=(math.radians(90),0,0);k.inputs['Scale'].default_value=4.2;k.inputs['Color1'].default_value=(*c1,1);k.inputs['Color2'].default_value=(*c2,1);k.inputs['Mortar'].default_value=(.42,.4,.37,1);k.inputs['Mortar Size'].default_value=.012
    t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],k.inputs['Vector']);t.links.new(k.outputs['Color'],b.inputs['Base Color'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.4;t.links.new(k.outputs['Fac'],u.inputs['Height']);u.invert=True;t.links.new(u.outputs[0],b.inputs['Normal']);return m
BR=[brick('b1',(.28,.13,.09),(.2,.09,.06)),brick('b2',(.33,.2,.14),(.26,.14,.1))]
W=mat('white',(.8,.78,.72),.6);S=mat('stone',(.52,.5,.45),.8);G=mat('glass',(.03,.035,.04),.06);D=mat('door',(.42,.025,.02),.22,coat=1);BK=mat('iron',(.02,.02,.02),.4);RF=mat('slate',(.09,.1,.115),.7);RD=mat('road',(.13,.13,.13),.9);PV=mat('pave',(.36,.35,.33),.9);BR2=mat('brass',(.8,.6,.25),.3,1);CUR=mat('curtain',(.55,.53,.5),.9)
H=6.2
for i in range(-3,9):
    x=i*4.6;b=BR[i%2]
    box(x,1,H/2,4.6,2,H,b)
    box(x,-.06,H+.08,4.66,.35,.22,S,.03);box(x,-.02,3.25,4.6,.1,.16,S,.02)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,1.1,H+1.05));o=bpy.context.object;o.scale=(4.6,3.1,1);o.rotation_euler=(math.radians(40),0,0);add(o,RF)
    box(x+2.1,1.4,H+1.9,.8,.6,2.2,b,.02);[cyl(.12,.5,(x+2.1+dx,1.4,H+3.2),S) for dx in(-.2,.2)]
    dx=x-1.15
    box(dx,-.02,1.52,1.34,.16,2.62,W,.03);box(dx,-.06,1.32,.98,.14,2.1,D,.01)
    for px in(-.22,.22):
        for pz,ph in((.72,.62),(1.62,.86)): box(dx+px,-.135,pz,.33,.03,ph,D,.02,3)
    box(dx,-.07,2.55,.98,.1,.26,G);box(dx,-.15,1.12,.26,.03,.07,BR2,.01);cyl(.035,.06,(dx+.4,-.17,1.25),BR2,(math.pi/2,0,0))
    box(dx,-.22,2.92,1.55,.42,.12,S,.03);box(dx,-.35,.12,1.5,.7,.24,S,.03);box(dx,-.75,.05,1.7,.5,.12,S,.03)
    for wx,wz,ww in((x+.95,1.75,1.25),(x+.95,4.6,1.15),(x-1.15,4.6,1.0)):
        box(wx,-.01,wz,ww+.18,.1,1.78,W,.02);box(wx,-.05,wz,ww,.06,1.6,G);box(wx,-.09,wz,ww,.05,.06,W);box(wx,-.09,wz,.04,.05,1.6,W)
        for q in(-1,1): box(wx+q*(ww/2-.14),-.065,wz,.24,.05,1.56,CUR)
        box(wx,-.13,wz-.93,ww+.3,.26,.1,S,.02)
    for r in range(7): cyl(.016,.95,(x+.0+r*.36,-1.35,.52),BK,v=10)
    box(x+1.05,-1.35,.98,2.3,.04,.04,BK)
box(15,-2.2,-.04,80,3.6,.1,PV);box(15,-4.05,-.07,80,.18,.14,S,.02)
bpy.ops.mesh.primitive_plane_add(size=1,location=(15,-12,-.13));o=bpy.context.object;o.scale=(120,16,1);add(o,RD)
for x in(3.4,17): cyl(.07,4.6,(x,-3.6,2.3),BK);cyl(.13,.8,(x,-3.6,.4),BK);box(x,-3.6,4.8,.34,.34,.5,G,.03);box(x,-3.6,5.12,.42,.42,.12,BK,.03)
# parked van
V=mat('van',(.55,.53,.47),.3,coat=1);T=mat('tyre',(.02,.02,.02),.8)
vx,vy=10.8,-5.2
box(vx,vy,1.35,3.0,1.75,1.75,V,.28,6);box(vx-1.95,vy,.85,1.3,1.6,.85,V,.25,6);box(vx-1.42,vy,1.65,.5,1.55,.55,G,.12,4);box(vx-2.62,vy,.5,.12,1.75,.16,BR2,.04)
for wx in(vx-1.75,vx+.95):
    for wy in(vy-.82,vy+.82): cyl(.38,.22,(wx,wy,.28),T,(math.pi/2,0,0));cyl(.19,.25,(wx,wy,.28),V,(math.pi/2,0,0))
cam((-6.2,-8.2,1.9),(3.6,-.3,2.55),34)
shoot(K+'/art/street.png')
s.render.resolution_x,s.render.resolution_y=1000,1200
cam((-1.9,-5.6,1.6),(-1.0,-.1,1.55),46);shoot(K+'/art/door.png')
