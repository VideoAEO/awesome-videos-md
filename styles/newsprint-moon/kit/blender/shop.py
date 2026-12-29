import sys; sys.path.insert(0,'/home/user/w/b')
from lib import *
import tools as T
mode,w,h,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
night=mode in('night','dusk','half'); lit=mode!='dusk'
s=reset(w,h,spp,exposure=-.1 if not night else 1.25)
random.seed(3)
green=paint('green',(.025,.085,.055),.4,.7); cream=paint('cream',(.62,.53,.36),.6,.75); white=paint('white',(.62,.58,.48),.45,.75)
tin=M('tin',(.42,.43,.44),.42,.9).m; wood=rough('wood',(.27,.15,.07),.7,3,.6,60,.2); dark=M('dark',(.02,.02,.022),.5).m; red=paint('red',(.36,.03,.02),.4,.7)
pave=slabs('pave',(.36,.34,.31),(.30,.285,.26),(.12,.115,.11),1.5,1.5,.012); road=rough('road',(.07,.07,.074),.92,1.2,.65,170,.8); kerb=rough('kerb',(.36,.35,.33),.9,3,.65)
bricks=brick('br',(.26,.085,.05),(.18,.055,.035),(.34,.30,.25)); buff=brick('bf',(.34,.24,.14),(.27,.18,.1),(.36,.32,.27))
gold=M('gold',(.72,.58,.30),.4).m
# clear glass you can see through
gm=M('cg',(1,1,1),.02); mix=gm.n('MixShader'); tr=gm.n('BsdfTransparent'); gl=gm.n('BsdfGlossy'); gl.inputs['Roughness'].default_value=.02; fr=gm.n('Fresnel',i_IOR=1.5)
gm.l(fr.outputs[0],mix.inputs[0]); gm.l(tr.outputs[0],mix.inputs[1]); gm.l(gl.outputs[0],mix.inputs[2]); gm.l(mix.outputs[0],gm.nt.nodes['Material Output'].inputs[0]); cg=gm.m
W=8.0
# upper storey: clapboard
n=22; z0,z1=4.15,7.3
ops=[(1.1,2.3,4.75,6.55),(3.4,4.6,4.75,6.55),(5.7,6.9,4.75,6.55)]
wall(0,W,z0,z1,.05,ops,cream)
for i in range(n):
    z=z0+(z1-z0)*i/n
    segs=[(0,W)]
    for o in ops:
        if o[2]-.05<z+.07<o[3]+.05: segs=[p for a,b in segs for p in((a,min(b,o[0]-.09)),(max(a,o[1]+.09),b)) if p[1]>p[0]]
    for a,b in segs:
        q=box(a,.0,z,b,.05,z+(z1-z0)/n+.012,cream); q.rotation_euler=(math.radians(-9),0,0)
for o in ops: window(*o,.02,white,glass('g2',(.03,.04,.05)),2,2,white)
for x in(0,W-.16): box(x,-.05,0,x+.16,.12,z1,white,.01)
box(-.15,-.45,z1,W+.15,.5,z1+.16,white,.02); box(-.08,-.3,z1-.14,W+.08,.4,z1,white,.02)
for i in range(17): box(.1+i*.475,-.36,z1-.12,.2+i*.475,.1,z1,white,.01)
box(0,.4,0.0,W,.45,4.1,dark) if False else None
# sign board
box(-.02,-.14,3.3,W+.02,.1,4.12,green,.01); box(-.08,-.22,4.12,W+.08,.1,4.22,white,.015); box(-.05,-.18,3.2,W+.05,.1,3.3,white,.015)
text("HOBCROFT HARDWARE",(W/2,-.15,3.71),.62,gold,ext=.012,font='alfa')
# shopfront: bulkhead, posts, windows, recessed door
L=(.3,3.15); R=(4.85,7.7); zb,zt=.62,3.05
for a,b in(L,R):
    box(a-.14,-.02,0,b+.14,.3,zb,green,.01)
    k=3
    for i in range(k): u=a+(b-a)*i/k+.1; v=a+(b-a)*(i+1)/k-.1; box(u,-.04,.12,v,0,zb-.12,green,.02)
    box(a-.16,-.1,zb,b+.16,.32,zb+.07,white,.012)
    for x in(a-.14,b): box(x,-.03,zb,x+.14,.16,3.25,green,.012)
    box(a-.14,-.03,zt,b+.14,.16,3.25,green,.01)
    box(a,.06,zb+.07,b,.075,zt,cg)
    x=(a+b)/2; box(x-.025,.03,zb,x+.025,.1,zt,green,.005); box(a,.03,2.45,b,.1,2.5,green,.005)
# door recess
box(3.29,.0,0,3.33,1.2,3.25,green); box(4.67,0,0,4.71,1.2,3.25,green); box(3.3,-.02,3.05,4.7,1.2,3.25,green)
box(3.55,1.1,0,4.45,1.16,.85,green,.01); box(3.55,1.1,.85,3.67,1.16,2.35,green); box(4.33,1.1,.85,4.45,1.16,2.35,green); box(3.55,1.1,2.25,4.45,1.16,2.4,green); box(3.67,1.12,.85,4.33,1.13,2.25,cg)
box(3.3,1.1,0,3.55,1.16,3.05,green); box(4.45,1.1,0,4.7,1.16,3.05,green); box(3.55,1.1,2.4,4.45,1.16,3.05,cg)
box(4.36,1.03,.98,4.4,1.1,1.16,gold,.005); box(3.86,1.07,1.5,4.14,1.09,1.7,M('open',(.7,.66,.55),.6).m,.004); text('OPEN',(4.0,1.065,1.6),.1,red,ext=.002)
# interior
inw=paint('inw',(.45,.36,.22),.7,.9); peg=rough('peg',(.34,.22,.11),.8,3,.8,50,.1)
box(-.0,4.2,0,W,4.3,3.4,inw); box(-.05,.2,0,0,4.3,3.4,inw); box(W,.2,0,W+.05,4.3,3.4,inw); box(0,.1,3.28,W,4.3,3.34,inw); box(0,.3,-.02,W,4.3,.0,wood)
for i,x in enumerate((.9,2.2,3.5,4.8,6.1,7.3)): T.hang(['saw','hammer','drill','spanner','saw','drill'][i%6],(x,4.12,2.2),1.5)
box(.2,4.15,1.2,7.8,4.2,3.0,peg)
box(1,3.0,0,7,3.5,1.0,wood,.01)
# goods in the window
for a,b in(L,R):
    box(a,.35,.62,b,1.0,.69,wood)
cols=[red,green,cream,tin,gold,M('blue',(.05,.12,.25),.4).m]
for i in range(9):
    x=.55+i*.12; 
for k in range(3):
    for i in range(4-k): cyl((.62+i*.25+k*.125,.6,.69+k*.24),(.62+i*.25+k*.125,.6,.92+k*.24),.11,cols[(i+k)%6]); 
T.stand('drill',(2.2,.55,1.35),2.2); T.stand('hammer',(2.85,.6,1.2),1.7)
T.stand('saw',(5.4,.6,1.55),1.7); T.stand('drill',(6.35,.55,1.2),1.9); 
for k in range(3): cyl((7.1,.65,.69+k*.17),(7.1,.65,.93+k*.17),.17,tin,.21)
card=M('card',(.78,.70,.50),.8).m
for x,t in((1.75,'BORROW ME'),(5.9,'BORROW ME')): box(x-.52,.035,1.98,x+.52,.045,2.36,card); text(t,(x,.03,2.17),.17,red,ext=.001,font='alfa')
# lamps
def lamp(p,e,c=(1,.62,.28),r=.09):
    m=M('l',c,1); m.b.inputs['Emission Color'].default_value=(*c,1); m.b.inputs['Emission Strength'].default_value=e
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p); bpy.context.object.data.materials.append(m.m)
def pt(p,e,c=(1,.62,.3),r=.1):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=p; bpy.context.collection.objects.link(o)
for x in(1.5,4,6.5):
    for y in(1.2,2.7):
        cyl((x,y,3.28),(x,y,2.95),.01,dark); cyl((x,y,2.78),(x,y,2.95),.2,green,.03)
        if lit: lamp((x,y,2.76),14 if night else 5); pt((x,y,2.62),70 if night else 45)
for x in(1.4,4,6.6):   # gooseneck lamps over the sign
    cyl((x,-.1,4.5),(x,-.75,4.72),.02,dark); cyl((x,-.8,4.55),(x,-.75,4.74),.17,green,.04)
    if mode=='night': lamp((x,-.8,4.56),16,(1,.7,.4),.06); l=bpy.data.lights.new('s','SPOT'); l.energy=130; l.color=(1,.68,.38); l.spot_size=2.2; l.spot_blend=.9; o=bpy.data.objects.new('s',l); o.location=(x,-.86,4.5); o.rotation_euler=(Vector((x,-.05,3.2))-Vector((x,-.86,4.5))).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o)
# outside goods
def bucket(x,y,z): cyl((x,y,z),(x,y,z+.3),.13,tin,.18,32)
for k in range(5): bucket(.75,-.4,k*.09)
bucket(1.25,-.38,0); bucket(1.2,-.75,0)
for dx in(0,.42):
    cyl((2.15+dx,-.62,0),(2.25+dx,-.08,3.05),.032,wood)
for i in range(9): z=.25+i*.3; y=-.62+.54*z/3.05; x=2.15+.1*z/3.05; cyl((x,y,z),(x+.42,y,z),.018,wood)
cyl((6.9,-.5,0),(6.9,-.5,.35),.24,wood,.29,28); cyl((6.9,-.5,.35),(6.9,-.5,.72),.29,wood,.25,28)
for z in(.12,.58): cyl((6.9,-.5,z),(6.9,-.5,z+.05),.292,dark,.292,28)
for i in range(9):
    a=random.uniform(0,6.28); r=random.uniform(.03,.16); x,y=6.9+r*math.cos(a),-.5+r*math.sin(a); tx,ty=x+.9*r*math.cos(a)*1.5,y+.3*r*math.sin(a); H=random.uniform(1.5,1.85)
    cyl((x,y,.3),(tx,ty,H),.015,[wood,red,cream][i%3])
    if i%3==0: box(tx-.16,ty-.03,H-.02,tx+.16,ty+.03,H+.28,gold,.02)
    elif i%3==1: box(tx-.12,ty-.008,H,tx+.12,ty+.012,H+.3,tin,.004)
box(5.2,-.55,0,5.95,-.1,.34,wood,.01); box(5.25,-.52,.34,5.85,-.12,.62,wood,.01)
# street
box(-12,-2.6,-.06,20,.4,0,pave); box(-12,-2.75,-.2,20,-2.6,.005,kerb,.02); box(-60,-30,-.25,60,-2.75,-.15,road)
wall(-7,-.02,0,6.2,0,[(-5.6,-3.6,.8,2.8),(-2.2,-1.1,.05,2.6),(-5.4,-4.3,3.9,5.3),(-2.5,-1.4,3.9,5.3)],bricks); box(-7,.4,0,-.12,8,6.0,dark); box(-7.1,-.12,6.2,-.02,.4,6.4,kerb,.02)
for o in((-5.6,-3.6,.8,2.8),(-5.4,-4.3,3.9,5.3),(-2.5,-1.4,3.9,5.3)): window(*o,0,white,glass('g3'),2,2,kerb)
box(-2.2,.14,.05,-1.1,.2,2.6,green)
wall(8.02,17,0,5.4,0,[(9,11.6,.8,2.7),(12.6,13.7,.05,2.6)],buff); box(8.02,.4,0,17,8,5.3,dark); window(9,11.6,.8,2.7,0,white,glass('g4'),3,1,kerb)
box(0,4.4,0,W,9,7.2,dark)
# pole and wires
cyl((-.9,-2.3,0),(-.9,-2.3,8.5),.11,wood,.08); box(-1.7,-2.36,7.6,-.1,-2.24,7.72,wood)
# tree
if not night or True:
    lf=leafmat((.12,.17,.03) if not night else (.02,.03,.012)); leaves([(10.4,-1.4,6.6,1.9,1.3,1.5),(9.2,-1.6,7.6,1.5,1.2,1.1),(11.6,-1.5,7.4,1.6,1.2,1.4)],9000,lf,.12); cyl((10.7,-1.5,0),(10.5,-1.5,6),.16,wood,.1)
if night:
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']
    tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
    e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.16,.15,.22,1); e[1].position=.6; e[1].color=(.02,.035,.10,1); bg.inputs[1].default_value=.42
    pt((-1.5,-7,5),60,(1,.75,.5),.4)
    camera((9.6,-9.2,1.5),(4.5,0,3.0),44) 
else:
    sky(36,-34,.17,8.5,(1,.86,.66),.5)
    camera((-1.2,-9.6,1.55),(3.7,0,2.95),44)
render(out)
