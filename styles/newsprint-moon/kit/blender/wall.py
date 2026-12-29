import sys; sys.path.insert(0,'/home/user/w/b')
from lib import *
import tools as T
w,h,spp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
s=reset(w,h,spp,exposure=.35); random.seed(5)
def area(loc,look,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.5,.42,.32,1); b.inputs[1].default_value=.16
# pegboard with real-looking holes
m=M('peg',rough=.75); p=m.pos(); sp=m.n('SeparateXYZ'); m.l(p,sp.inputs[0])
def ma(op,a,b=None):
    n=m.n('Math',operation=op); m.l(a,n.inputs[0]) 
    if b is not None: (m.l(b,n.inputs[1]) if not isinstance(b,(int,float)) else setattr(n.inputs[1],'default_value',b))
    return n.outputs[0]
fx=ma('SUBTRACT',ma('FRACT',ma('MULTIPLY',sp.outputs[0],1/.0254)),.5); fz=ma('SUBTRACT',ma('FRACT',ma('MULTIPLY',sp.outputs[2],1/.0254)),.5)
d=ma('SQRT',ma('ADD',ma('MULTIPLY',fx,fx),ma('MULTIPLY',fz,fz))); hole=m.ramp(d,[(.11,g(.04)),(.14,g(1))])
base=m.ramp(m.noise(p,5,8,.7),[(.3,(.20,.30,.24)),(.6,(.27,.38,.30)),(.8,(.31,.42,.33))]); m.col(m.mul(base,hole)); peg=m.m
wood=rough('wood',(.24,.12,.05),.5,3,.6,60,.1); top=rough('top',(.20,.095,.04),.33,2.2,.55,80,.08); brass=M('brass',(.62,.44,.14),.28,1).m; card=M('card',(.75,.66,.46),.85).m; ink=M('ink',(.05,.02,.02),.6).m; red=paint('red',(.42,.03,.02),.4,.8)
box(-1.6,0,-.2,1.6,.02,3.6,peg)
for z in(-.02,3.2): box(-1.6,-.025,z,1.6,.0,z+.07,wood,.004)
for x in(-1.05,1.05): box(x-.035,-.025,0,x+.035,0,3.3,wood,.004)
# sign board
box(-.86,-.03,1.52,.86,.0,1.80,red,.006); text('LENDING WALL',(0,-.032,1.662),.165,M('gold',(.80,.68,.42),.45).m,ext=.003,font='alfa')
rows=[(2.62,[('hammer',1),('saw',1),('drill',0),('spanner',1),('drill',1)]),(2.08,[('drill',1),('spanner',0),('saw',1),('hammer',1),('level',0)]),(1.22,[('saw',1),('hammer',0),('drill',1),('spanner',0),('saw',1)]),(.72,[('drill',0),('level',1),('hammer',1),('drill',0),('spanner',1)]),(.26,[('hammer',1),('drill',0),('driver',1),('spanner',1),('hammer',0)])]
n=0
for z,it in rows:
    for i,(t,on) in enumerate(it):
        x=-.80+i*.40; n+=1; k=.98 if t!='saw' else .62; k=1.05 if t=='drill' else k; k=.72 if t=='level' else k; k=1.0 if t in('spanner','hammer') else k
        if t=='saw': k=.60
        if t=='driver': k=1.0
        T.outline(t,(x,-.003,z),k,0,.0042)
        if on: T.hang(t,(x,-.034,z),k,random.uniform(-2,2))
        cyl((x-.012,0,z+.19*k*.8),(x-.012,-.05,z+.19*k*.8+.004),.0025,brass)
        # number tag
        cyl((x+.135,-.001,z-.155),(x+.135,-.004,z-.155),.021,brass,None,32); text(str(n),(x+.135,-.0058,z-.155),.024,ink,ext=.001)
        if not on:  # paper loan card where the tool should be
            o=box(x-.05,-.006,z-.045,x+.05,-.004,z+.075,card,0,(0,random.uniform(-.09,.09),0)); text('OUT',(x,-.0068,z+.03),.034,red,ext=.0003); [box(x-.036,-.0067,z-.028+j*.014,x+.036,-.0062,z-.0268+j*.014,ink) for j in range(3)]
# counter with a card box and a tin of screws
box(-1.6,-.62,-.12,1.6,-.02,-.05,top,.01)
for i in range(3): cyl((.55+i*.13,-.18,-.05),(.55+i*.13,-.18,.05),.05,[red,T.mat('greenp'),T.mat('alu')][i],None,40)
box(-.75,-.30,-.05,-.40,-.12,.04,wood,.004)
for i in range(16): box(-.735+i*.0205,-.29,-.03,-.731+i*.0205,-.13,.085+random.uniform(-.006,.006),card,0,(0,.12,0))
area((-1.7,-2.5,3.2),(0,0,1.1),.5,95,(1,.80,.55)); area((1.9,-2.8,1.4),(0,0,.7),1.2,18,(.75,.88,1))
camera((.26,-3.05,1.5),(0.0,0,1.40),37,9,3.05)
render(out)
