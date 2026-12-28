# Real-looking props for Bargain Aisle: python props.py kettle|duck out.png [size] [samples]
import bpy,sys,math
from mathutils import Vector
what,out=sys.argv[1:3];S=int(sys.argv[3]) if len(sys.argv)>3 else 500;SM=int(sys.argv[4]) if len(sys.argv)>4 else 48
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,col,rough=.4,metal=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if 'coat' in k:b.inputs['Coat Weight'].default_value=k['coat'];b.inputs['Coat Roughness'].default_value=.12
    return m
def bump(m,scale,strength,stretch=(1,1,1),mixcol=None,amt=.5,dist=.02):
    t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=strength;bp.inputs['Distance'].default_value=dist;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if mixcol:
        r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.5-amt*.35;r.color_ramp.elements[1].position=.5+amt*.35;c=b.inputs['Base Color'].default_value[:];r.color_ramp.elements[0].color=(*mixcol,1);r.color_ramp.elements[1].color=c;L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    return m
def obj(n,v,f,m,sub=2):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def lathe(n,prof,m,k=64,sub=2):
    v=[(r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),z) for r,z in prof for a in range(k)];f=[(i*k+a,i*k+(a+1)%k,(i+1)*k+(a+1)%k,(i+1)*k+a) for i in range(len(prof)-1) for a in range(k)]
    return obj(n,v,f,m,sub)
def tube(n,pts,rad,m,k=24,flat=1):
    P=[Vector(p) for p in pts];v=[];f=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=Vector((0,1,0));b=d.cross(a).normalized();r=rad[i] if hasattr(rad,'__len__') else rad
        v+=[tuple(p+a*math.cos(t*2*math.pi/k)*r*flat+b*math.sin(t*2*math.pi/k)*r) for t in range(k)]
    f=[(i*k+a,i*k+(a+1)%k,(i+1)*k+(a+1)%k,(i+1)*k+a) for i in range(len(P)-1) for a in range(k)]+[tuple(range(k))[::-1],tuple((len(P)-1)*k+a for a in range(k))]
    return obj(n,v,f,m,1)
def loft(n,secs,m,k=32,sub=2):  # (x, z, half width, half height)
    v=[(x,w*math.cos(a*2*math.pi/k),z+h*math.sin(a*2*math.pi/k)) for x,z,w,h in secs for a in range(k)];q=len(secs)
    f=[(i*k+a,i*k+(a+1)%k,(i+1)*k+(a+1)%k,(i+1)*k+a) for i in range(q-1) for a in range(k)]+[tuple(range(k))[::-1],tuple((q-1)*k+a for a in range(k))]
    return obj(n,v,f,m,sub)
if what=='kettle':
    cop=bump(mat('copper',(.93,.42,.22),.13,1),3,.05);blk=mat('blk',(.015,.013,.012),.3,coat=.6);wood=bump(mat('wood',(.42,.17,.06),.35,coat=.5),4,.1,(1,1,14),(.2,.07,.02));brass=mat('brass',(.95,.66,.25),.16,1)
    lathe('body',[(0,0),(.9,0),(1.06,.03),(1.16,.16),(1.2,.36),(1.16,.62),(1.02,.9),(.8,1.12),(.6,1.22),(.56,1.25),(.56,1.29),(.6,1.31)],cop)
    lathe('base',[(1.0,-.06),(1.1,-.05),(1.11,.02),(1.05,.05)],brass)
    lathe('lid',[(.61,1.29),(.6,1.33),(.5,1.41),(.3,1.48),(.1,1.51),(.0,1.51)],cop);lathe('rim',[(.63,1.27),(.65,1.3),(.63,1.33),(.58,1.33)],brass)
    lathe('knob',[(.05,1.48),(.07,1.56),(.15,1.62),(.19,1.7),(.15,1.79),(0,1.82)],wood)
    P=[];R=[]
    for i in range(22):
        t=i/21;p=[(.95,.42),(1.55,.42),(1.38,1.1),(1.92,1.3)];b=[(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3];P.append((sum(b[j]*p[j][0] for j in range(4)),0,sum(b[j]*p[j][1] for j in range(4))));R.append(.25-.13*t+(.03 if t>.95 else 0))
    tube('spout',P,R,cop);tube('tip',[(1.86,0,1.27),(1.93,0,1.31),(1.97,0,1.33)],[.14,.15,.14],brass)
    A=[(.9*math.cos(a),0,1.0+1.36*math.sin(a)) for a in [math.pi*i/40 for i in range(41)]]
    tube('handle',A,.052,brass);tube('grip',A[12:29],[.09+.045*math.sin(math.pi*i/16) for i in range(17)],wood)
    for s in(1,-1):
        o=lathe('riv',[(0,-.1),(.11,-.1),(.12,.05),(0,.12)],brass,24,1);o.location=(s*.9,.03,1.02);o.rotation_euler=(math.pi/2,0,0)
    cen,dist,h=(.36,0,1.15),8.0,1.45
else:
    body=bump(mat('body',(.40,.27,.16),.55,coat=.25),5,.35,(1.2,5,5),(.16,.085,.04),.9);head=bump(mat('head',(.02,.16,.075),.38,coat=.5),7,.25,(1,4,4),(.012,.06,.035),.8);bill=bump(mat('bill',(.85,.46,.05),.42,coat=.3),8,.2,(1,4,4),(.55,.24,.02),.7);wht=bump(mat('w',(.82,.77,.66),.6),8,.2,(1,1,1),(.55,.45,.32),.6);chest=bump(mat('ch',(.24,.075,.035),.5,coat=.3),6,.3,(1,4,4),(.12,.035,.018),.8);eye=mat('eye',(.004,.004,.004),.05,coat=1);am=mat('am',(.8,.42,.02),.1,coat=1);wing=bump(mat('wing',(.56,.5,.42),.55,coat=.2),6,.35,(1.2,6,6),(.27,.21,.15),.9)
    B=[(-1.75,.72,.05,.03),(-1.6,.66,.24,.1),(-1.3,.55,.48,.26),(-.8,.45,.72,.45),(-.1,.42,.84,.54),(.5,.46,.8,.56),(.95,.55,.62,.52),(1.22,.64,.36,.36),(1.33,.68,.1,.12)]
    o=loft('body',B[:6]+[(.62,.475,.775,.557),(.68,.485,.75,.555)]+B[6:],body);o.data.materials.append(chest)
    for p in o.data.polygons:
        if p.center.x>.6:p.material_index=1
    for s in(1,-1):
        w=loft('wing',[(-1.45,.78,.04,.03),(-1.1,.7,.1,.16),(-.5,.62,.13,.28),(.1,.6,.12,.3),(.42,.6,.05,.16)],wing);w.location=(0,s*.7,0);w.rotation_euler=(0,0,s*.05)
    lathe('neck',[(.40,-.06),(.38,.12),(.33,.34),(.3,.5),(.32,.66)],head).location=(.82,0,.8)
    lathe('ring',[(.40,.0),(.405,.05),(.355,.13)],wht).location=(.82,0,.96)
    loft('head',[(.42,1.62,.05,.05),(.5,1.62,.24,.24),(.75,1.66,.36,.36),(1.02,1.64,.34,.33),(1.24,1.56,.22,.22),(1.33,1.53,.13,.14)],head)
    loft('bill',[(1.24,1.52,.17,.15),(1.42,1.49,.18,.1),(1.65,1.45,.2,.06),(1.82,1.45,.17,.045),(1.9,1.46,.06,.03)],bill)
    for s in(1,-1):
        for r,m,y in((.075,am,.315),(.048,eye,.36)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(1.0,s*y,1.74));o=bpy.context.object;o.data.materials.append(m)
            for p in o.data.polygons:p.use_smooth=True
    cen,dist,h=(.08,0,.98),8.9,1.35
def light(loc,e,sz,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=sz;d.color=col
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(cen)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-4,-4.5,4.5),420,2.2,(1,.97,.92),3.5);light((4.5,-3,2.5),160,1,(.8,.9,1),4);light((0,3.5,5),300,3);light((-1,-6,-1),25,4)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;T=w.node_tree;g=T.nodes.new('ShaderNodeTexGradient');tc=T.nodes.new('ShaderNodeTexCoord');mp=T.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.pi/2,0);r=T.nodes.new('ShaderNodeValToRGB')
E=r.color_ramp.elements;E[0].position=.0;E[0].color=(.75,.78,.85,1);E[1].position=1;E[1].color=(.05,.04,.04,1);e=E.new(.46);e.color=(.5,.5,.55,1);e=E.new(.52);e.color=(.03,.025,.03,1)
T.links.new(tc.outputs['Generated'],mp.inputs[0]);T.links.new(mp.outputs[0],g.inputs[0]);T.links.new(g.outputs[0],r.inputs[0]);T.links.new(r.outputs[0],T.nodes['Background'].inputs[0]);T.nodes['Background'].inputs[1].default_value=.9
c=bpy.data.cameras.new('c');c.lens=75;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=(cen[0]+(-.0 if what=='kettle' else .9),-dist,cen[2]+h);o.rotation_euler=(Vector(cen)-o.location).to_track_quat('-Z','Y').to_euler();sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=sc.render.resolution_y=S;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.filepath=out;sc.render.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
