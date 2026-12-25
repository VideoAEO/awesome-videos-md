# Marigold Cutout: grey props that become grainy black-and-white "photo" cut-outs.
# python objects.py <name> <outdir>
import sys,os,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import bpy
name,out=sys.argv[1:3]
top=name in('record','tonearm','pendulum')
s=reset(48,1100,1100,True);s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;world((1,1,1),.35)
g=lambda v:(v,v,v)
blk=mat('blk',g(.012),.32,coat=.6);dark=mat('dark',g(.05),.45);mid=mat('mid',g(.22),.5);lt=mat('lt',g(.62),.5);wht=mat('wht',g(.85),.55)
chrome=mat('chrome',g(.8),.16,1);brass=mat('brass',g(.62),.2,1);wood=mat('wood',g(.11),.38,coat=.5)
def tex_mix(m,node,a,b,scale,**k):
    t=m.node_tree;n=t.nodes.new(node);n.inputs['Scale'].default_value=scale
    for kk,v in k.items():
        if kk in n.inputs:n.inputs[kk].default_value=v
        else:setattr(n,kk,v)
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*g(a),1);r.color_ramp.elements[1].color=(*g(b),1)
    c=t.nodes.new('ShaderNodeTexCoord');t.links.new(c.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs[1 if node.endswith('Wave') else 0],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);return n
def curve(pts,r,m,cyc=False,radii=None,res=24):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.resolution_u=res;c.use_fill_caps=True
    sp=c.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1);sp.use_cyclic_u=cyc
    for i,p in enumerate(pts):
        b=sp.bezier_points[i];b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
        if radii:b.radius=radii[i]
    o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def line(a,b,r,m):
    a,b=Vector(a),Vector(b);d=b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2,vertices=20);o=bpy.context.object
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler();add(o,m,smooth=True);return o
def ball(r,loc,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=64,ring_count=32);o=bpy.context.object;o.scale=sc;return add(o,m,smooth=True)
def lathe(prof,m,steps=128):
    import bmesh
    me=bpy.data.meshes.new('l');v=[];f=[];n=len(prof)
    for i in range(steps):
        a=2*math.pi*i/steps
        for r,z in prof:v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(steps):
        for j in range(n-1):
            a=i*n+j;b=((i+1)%steps)*n+j;f.append((a,b,b+1,a+1))
    me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);return add(o,m,smooth=True)
view=(2.2,-5,1.6)
if name=='record':
    v=mat('vinyl',g(.012),.27,coat=.3)
    t=v.node_tree;w=t.nodes.new('ShaderNodeTexWave');w.wave_type='RINGS';w.rings_direction='Z';w.inputs['Scale'].default_value=9;c=t.nodes.new('ShaderNodeTexCoord');b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.02
    t.links.new(c.outputs['Object'],w.inputs['Vector']);t.links.new(w.outputs[1],b.inputs['Height']);t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    cyl(2,.05,(0,0,0),v,v=256,bevel=.02);smooth=mat('sm',g(.02),.2)
    for r in(1.62,1.24,.86):lathe([(r-.022,.027),(r,.031),(r+.022,.027)],smooth,256)
    cyl(.72,.06,(0,0,0),lt,v=128)
elif name=='tonearm':
    cyl(.42,.3,(0,2.2,0),mid,bevel=.04);cyl(.25,.5,(0,2.2,.1),chrome,bevel=.04);cyl(.27,.55,(0,2.95,.35),dark,rot=(math.pi/2,0,0),bevel=.05)
    curve([(0,2.8,.4),(0,1.6,.4),(.05,0,.4),(-.28,-1.4,.36)],.06,chrome);o=box(-.42,-1.75,.32,.3,.72,.14,dark,.05);o.rotation_euler=(0,0,-.38)
    line((-.5,-1.35,.4),(-.15,-1.2,.4),.03,chrome)
elif name=='pendulum':
    line((0,-2,0),(0,2,0),.035,chrome);bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.36,radius2=.24,depth=.5,location=(0,.9,0),rotation=(math.pi/2,0,math.pi/4));add(bpy.context.object,brass,.03);bpy.context.object.rotation_euler=(math.pi/2,math.pi/4,0)
elif name=='metronome':
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1.35,radius2=.5,depth=3.4,location=(0,0,1.9),rotation=(0,0,math.pi/4));tex_mix(wood,'ShaderNodeTexNoise',.05,.2,1.6,Detail=8,Distortion=1.2);add(bpy.context.object,wood,.05)
    box(0,0,.1,2.3,2.3,.3,wood,.06)
    # front panel, set into the sloping face
    a=math.atan((1.35-.5)*.7071/3.4);o=box(0,-.70,1.95,.62,.05,2.7,wht,.02);o.rotation_euler=(-a,0,0)
    for i in range(13):
        z=.85+i*.18;y=-(.955-(z-.2)*(.601/3.4))-.035;o=box(-.12 if i%2 else .12,y,z,.16,.02,.022,blk)
    for sx in(-1,1):
        for sy in(-1,1):ball(.13,(sx*.95,sy*.95,-.1),dark)
    cyl(.1,.5,(1.2,0,.9),brass,rot=(0,math.pi/2,0));box(1.5,0,.9,.06,.5,.16,brass,.03);view=(1.5,-6,1.3)
elif name=='cassette':
    body=mat('b',g(.07),.38,coat=.2)
    box(0,0,0,4,.36,2.5,body,.09,4);box(0,-.17,.22,3.55,.05,1.65,wht,.05);box(0,-.2,.16,2.1,.05,.62,dark,.12,4)
    for x in(-.68,.68):
        cyl(.3,.06,(x,-.215,.16),wht,rot=(math.pi/2,0,0));cyl(.2,.07,(x,-.22,.16),blk,rot=(math.pi/2,0,0))
        for k in range(6):
            a=k*math.pi/3;o=box(x+.19*math.cos(a),-.235,.16+.19*math.sin(a),.12,.05,.06,wht);o.rotation_euler=(0,-a,0)
    for z in(.78,.92):box(0,-.2,z,3.2,.02,.018,mid)
    box(0,-.2,-.42,3.55,.02,.2,mid)
    import bmesh
    me=bpy.data.meshes.new('t');P=[(-1.45,-1.25),(1.45,-1.25),(1.25,-.72),(-1.25,-.72)];v=[(x,-.27,z) for x,z in P]+[(x,.1,z) for x,z in P]
    me.from_pydata(v,[],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);add(o,body,.03)
    for x,z in((-1.85,1.1),(1.85,1.1),(-1.85,-1.1),(1.85,-1.1),(0,-1)):cyl(.07,.08,(x,-.18 if abs(x)>1 else -.27,z),chrome,rot=(math.pi/2,0,0))
    for x in(-.9,.9,-.45,.45):cyl(.09,.05,(x,-.26,-1.02),blk,rot=(math.pi/2,0,0))
    view=(.8,-7,.7)
elif name=='radio':
    box(0,0,0,4.4,1.1,2.5,mat('rb',g(.33),.42,coat=.3),.16,5);box(0,-.52,-.02,4.1,.12,2.2,lt,.08)
    for i in range(17):
        for j in range(15):
            x=-1.75+i*.135;z=-.95+j*.135
            if (x+.67)**2+(z)**2<1.02:cyl(.042,.06,(x,-.57,z),blk,rot=(math.pi/2,0,0),v=16)
    box(1.2,-.57,.55,1.3,.06,.6,blk,.04);box(1.2,-.6,.6,1.1,.04,.03,wht);box(1.42,-.62,.55,.03,.05,.5,wht)
    for i in range(9):box(.72+i*.12,-.6,.42,.015,.04,.09,wht)
    for x in(.82,1.58):cyl(.27,.25,(x,-.65,-.45),chrome,rot=(math.pi/2,0,0),bevel=.04);box(x,-.79,-.32,.03,.02,.16,blk)
    curve([(-1.9,0,1.15),(-1.8,0,1.75),(0,0,1.95),(1.8,0,1.75),(1.9,0,1.15)],.09,dark);line((1.7,.3,1.2),(3.1,.3,3.2),.03,chrome);ball(.07,(3.1,.3,3.2),chrome);view=(1.4,-7,1.2)
elif name=='trumpet':
    R=.09
    curve([(-3.4,0,.55),(-1,0,.55),(1.3,0,.55),(2.35,0,.55)],R,brass)           # lead pipe
    curve([(2.35,0,.55),(2.75,0,.15),(2.35,0,-.25)],R,brass)                      # tuning slide
    curve([(2.35,0,-.25),(1,0,-.25),(.75,0,-.25)],R,brass)
    curve([(-.6,-.02,-.35),(-1.6,-.02,-.35),(-2.1,-.02,-.05),(-1.6,-.02,.27),(0,-.02,.27),(1.9,-.02,.27)],R,brass)
    o=lathe([(.1,0),(.105,.4),(.13,.8),(.2,1.2),(.36,1.5),(.68,1.72),(1.0,1.8),(1.02,1.78),(.7,1.68),(.34,1.45),(.17,1.15),(.09,.7)],brass);o.location=(1.75,-.02,.27);o.rotation_euler=(0,math.pi/2,0)
    for i,x in enumerate((-.45,0,.45)):
        cyl(.18,1.5,(x,0,.08),brass,bevel=.03);cyl(.2,.1,(x,0,.8),chrome,bevel=.02);cyl(.2,.1,(x,0,-.68),chrome,bevel=.02);cyl(.05,.35,(x,0,1.0),chrome);cyl(.15,.07,(x,0,1.18),wht,bevel=.02)
    o=lathe([(.06,0),(.08,.25),(.2,.45),(.21,.5),(.15,.5),(.04,.3)],chrome);o.location=(-3.35,0,.55);o.rotation_euler=(0,-math.pi/2,0);view=(1.6,-7,1.1)
elif name=='bell':
    lathe([(1.75,0),(1.78,.06),(1.7,.2),(1.5,.26),(0,.26)],dark);lathe([(1.5,.42),(1.53,.47),(1.5,.55),(1.42,.8),(1.2,1.2),(.85,1.5),(.4,1.65),(.12,1.68),(0,1.68)],chrome)
    cyl(.1,.4,(0,0,1.8),chrome);cyl(.22,.12,(0,0,2.02),chrome,bevel=.05);view=(1,-6,2.0)
elif name=='gumball':
    red=mat('rd',g(.09),.3,coat=.8);lathe([(1.1,0),(1.12,.12),(.95,.25),(.72,.5),(.62,1.3),(.75,1.55),(.95,1.62),(.95,1.7),(0,1.7)],red)
    gl=mat('gl',g(1),.0,trans=1);gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.06;gl.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;ball(1.42,(0,0,2.9),gl)
    random.seed(4);P=[]
    ms=[mat(f'm{i}',g(v),.25,coat=.8) for i,v in enumerate((.03,.2,.5,.9,.75))]
    for t in range(60000):
        p=Vector((random.uniform(-1.3,1.3),random.uniform(-1.3,1.3),random.uniform(1.7,3.35)))
        if (p-Vector((0,0,2.9))).length<1.18 and all((p-q).length>.345 for q in P):P.append(p)
    for p in P:ball(.19,p,random.choice(ms))
    lathe([(.75,4.15),(.8,4.2),(.7,4.4),(.3,4.5),(.12,4.52),(.12,4.62),(.2,4.72),(.12,4.86),(0,4.88)],red)
    box(0,-.72,.95,.62,.2,.75,chrome,.06);cyl(.2,.16,(0,-.86,1.05),chrome,rot=(math.pi/2,0,0),bevel=.03);box(0,-.98,1.05,.5,.08,.1,chrome,.03);box(0,-.86,.68,.36,.1,.18,blk,.03);view=(1.2,-7,1.3)
elif name=='trolley':
    r=.028
    F=lambda x,y,z:(x,y,z)
    # basket: back x=1.5 (tall), front x=-1.6 (low)
    def P(u,v,w): # u 0 front..1 back, v -1..1 side, w 0 bottom..1 top
        x=-1.6+u*3.1+(1-u)*(-.18)*w+u*.22*w;h0=.0+.12*(1-u);h1=1.35+.35*u;return(x,v*(.62+.3*w)*(.82+.18*u),h0+(h1-h0)*w)
    for i in range(15):
        u=i/14
        for v in(-1,1):line(P(u,v,0),P(u,v,1),r*.6,chrome)
        line(P(u,-1,0),P(u,1,0),r*.6,chrome)
    for j in range(8):
        w=j/7;R=r*(1.7 if j in(0,7) else .6)
        for v in(-1,1):line(P(0,v,w),P(1,v,w),R,chrome)
        line(P(0,-1,w),P(0,1,w),R,chrome);line(P(1,-1,w),P(1,1,w),R,chrome)
    for i in range(1,8):
        v=-1+i/4;line(P(0,v,0),P(0,v,1),r*.6,chrome);line(P(1,v,0),P(1,v,1),r*.6,chrome);line(P(0,v,0),P(1,v,0),r*.6,chrome)
    for v in(-1,1):line(P(1,v,1),(2.25,v*.9,1.95),.045,chrome);line((1.45,v*.6,0),(1.25,v*.62,-.85),.045,chrome);line((1.25,v*.62,-.85),(-1.3,v*.42,-.95),.045,chrome);line((-1.3,v*.42,-.95),(-1.5,v*.5,.1),.04,chrome)
    line((2.25,-.98,1.95),(2.25,.98,1.95),.085,blk)
    for x,y in((1.25,.62),(1.25,-.62),(-1.3,.42),(-1.3,-.42)):cyl(.19,.1,(x,y,-1.2),blk,rot=(math.pi/2,0,0),bevel=.02);box(x,y,-1.03,.1,.16,.2,mid,.02)
    view=(-2.6,-6,2.0)
elif name=='book':
    random.seed(2)
    for k,(z,w,rz,c) in enumerate(((0,3.6,.05,.05),(.62,3.2,-.12,.5),(1.18,3.4,.09,.16))):
        h=.56 if k!=1 else .46
        co=mat(f'c{k}',g(c),.5);pg=mat(f'p{k}',g(.8),.8);tex_mix(pg,'ShaderNodeTexWave',.35,.9,14,wave_type='BANDS',bands_direction='Z',Distortion=.6)
        objs=[box(0,0,z+h/2-.03,w,2.3,.06,co,.02),box(0,0,z-h/2+.03,w,2.3,.06,co,.02),box(0,1.12,z,w,.07,h,co,.03),box(0,-.02,z,w-.16,2.1,h-.12,pg)]
        e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
        for o in objs:o.parent=e
        e.rotation_euler=(0,0,rz+math.pi*(k==1))
    view=(2,-6,2.2)
bpy.context.view_layer.update()
pts=[o.matrix_world@Vector(c) for o in bpy.context.scene.objects if o.type in('MESH','CURVE') for c in o.bound_box]
ce=(Vector([min(p[i] for p in pts) for i in range(3)])+Vector([max(p[i] for p in pts) for i in range(3)]))/2
rad=max((p-ce).length for p in pts)
if top:
    cam(ce+Vector((0,0,10)),ce,ortho=rad*2*(.74 if name=='record' else 1.04))
    area(ce+Vector((-6,5,5)),ce,3,900,sy=7);area(ce+Vector((6,-4,5)),ce,2,500,sy=6)
else:
    d=Vector(view).normalized();c=cam(ce+d*rad*7,ce,lens=100);bpy.context.view_layer.update()
    # fit
    from bpy_extras.object_utils import world_to_camera_view as wv
    q=[wv(s,c,p) for p in pts];m=max(max(abs(p.x-.5),abs(p.y-.5)) for p in q);c.data.lens*=.47/m
    k=rad*1.0
    area(ce+Vector((-1.5*k,-1.6*k,1.9*k)),ce,k*1.1,170*k*k);area(ce+Vector((2.4*k,-.4*k,.6*k)),ce,k*.5,75*k*k,sy=k*2);area(ce+Vector((.3*k,1.8*k,2.2*k)),ce,k,120*k*k)
shoot(f'{out}/{name}.png');print('done',name)
