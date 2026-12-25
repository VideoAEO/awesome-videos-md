import sys,os;K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,K+'/blender')
from common import *
def base(w,h,o):
    s=reset(96,w,h,True);world((.8,.86,1),.55)
    cam((0,0,20),(0,0,0),ortho=o);area((-3,4,6),(0,0,0),3,420,(1,.98,.95),1.2);area((4,-3,5),(0,0,0),4,90,(.8,.87,1));return s
N=(.010,.062,.05)
# highlighter: points down (-Y), tip at (0,-3)
s=base(500,1500,6.6);P=mat('n',N,.28,coat=.7);K=mat("k",(.006,.02,.018),.35);Y=mat('y',(1,.78,.0),.45);YD=mat('yd',(.95,.62,0),.6)
R=(math.pi/2,0,0)
b=box(0,.75,0,.98,3.9,.62,P,.3,10)
for p in b.data.polygons:p.use_smooth=True
box(0,-1.32,0,.8,.5,.52,K,.12,5);box(0,-1.75,0,.62,.5,.42,Y,.08,4)
t=box(0,-2.25,0,.42,.62,.26,YD,.03,3)
for v in t.data.vertices:
    if v.co.y<0: v.co.y+= .22 if v.co.x>0 else -.0
cl=box(.0,1.5,.36,.2,1.9,.1,K,.05,4);cyl(.13,.1,(0,2.35,.33),Y,bevel=.03)
for y in(-.75,-.6,-.45): box(0,y,.31,.7,.05,.03,K,.01)
shoot(K+'/art/marker.png')
# magnifier: ring centre (0,1.6), handle to -Y
s=base(1000,1700,8.5);P=mat('n',N,.25,coat=.8);K=mat('k',(.55,.55,.6),.2,1);YY=mat('y',(1,.75,0),.4)
bpy.ops.mesh.primitive_torus_add(location=(0,1.6,0),major_radius=1.95,minor_radius=.17,major_segments=160,minor_segments=24);add(bpy.context.object,P,smooth=True)
cyl(.12,.5,(0,-.6,0),K,R);cyl(.24,2.9,(0,-2.25,0),P,R,bevel=.1,seg=5);cyl(.25,.14,(0,-.95,0),YY,R,bevel=.03)
shoot(K+'/art/loupe.png')
# pencils: tip at -Y
for nm,c in(('teal',(.0,.2,.19)),('red',(.5,.015,.015)),('lead',(.75,.42,.02))):
    s=base(260,1500,7.2);P=mat('n',c,.3,coat=.6);Wd=mat('w',(.72,.47,.27),.7);L=mat('l',c if nm!='lead' else(.03,.03,.035),.5);M=mat('m',(.7,.7,.72),.25,1);E=mat('e',(.7,.25,.22),.8)
    o=cyl(.3,5,(0,.55,0),P,R,v=6);
    for p in o.data.polygons:p.use_smooth=False
    bpy.ops.mesh.primitive_cone_add(radius1=.295,radius2=.07,depth=.95,location=(0,-2.42,0),rotation=(math.pi/2,0,0),vertices=48);add(bpy.context.object,Wd,smooth=True)
    bpy.ops.mesh.primitive_cone_add(radius1=.09,radius2=.015,depth=.34,location=(0,-3.0,0),rotation=(math.pi/2,0,0),vertices=32);add(bpy.context.object,L,smooth=True)
    shoot(K+f'/art/pencil-{nm}.png')
