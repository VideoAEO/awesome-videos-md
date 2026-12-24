"""Trinket Sky: small lifelike objects and the helper, modelled and rendered in Blender through Python.
bv/bin/python obj.py <outdir> <size> <samples> name[:frames] ...   frames>1 = one gentle turn left-right loop."""
import bpy,sys,math,random,os
from math import pi,sin,cos
from mathutils import Vector
C=dict(cobalt=(.012,.07,.62),sky=(.25,.52,.95),tomato=(.78,.06,.03),butter=(.95,.58,.07),cream=(.88,.80,.66),white=(.86,.86,.86),kraft=(.52,.29,.12),leaf=(.06,.25,.07),wood=(.55,.28,.09),black=(.012,.012,.015),grey=(.35,.37,.4),pink=(.9,.3,.32),lilac=(.42,.28,.8),mint=(.25,.62,.45),tan=(.68,.42,.2),brown=(.12,.045,.02))
M={}
def mat(c,r=.45,metal=0,trans=0,emit=0,bump=0,scale=30,sheen=0,coat=0):
    k=(str(c),r,metal,trans,emit,bump,scale,sheen,coat)
    if k in M:return M[k]
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;b=n['Principled BSDF'];col=(*(C[c] if isinstance(c,str) else c),1)
    b.inputs['Base Color'].default_value=col;b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    b.inputs['Transmission Weight'].default_value=trans;b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Coat Weight'].default_value=coat
    if emit:b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=emit
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=6
        g=n.new('ShaderNodeBump');g.inputs['Strength'].default_value=bump;g.inputs['Distance'].default_value=.05
        q=n.new('ShaderNodeTexCoord');L=m.node_tree.links;L.new(q.outputs['Object'],t.inputs['Vector']);L.new(t.outputs[0],g.inputs['Height']);L.new(g.outputs[0],b.inputs['Normal'])
    M[k]=m;return m
ROOT=None
def fin(m,bev=0,sm=True,sub=0):
    o=bpy.context.object;o.data.materials.append(m)
    if bev:
        x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=4;x.limit_method='ANGLE'
    if sub:
        x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    if sm:bpy.ops.object.shade_auto_smooth(angle=.7)
    o.parent=ROOT;return o
P=bpy.ops.mesh
def box(s,p=(0,0,0),m=None,bev=.04,rot=(0,0,0)):
    P.primitive_cube_add(size=1,location=p,rotation=rot);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False);return fin(m,bev)
def cyl(r,h,p=(0,0,0),m=None,rot=(0,0,0),bev=.02,r2=None):
    P.primitive_cone_add(vertices=96,radius1=r,radius2=r if r2 is None else r2,depth=h,location=p,rotation=rot);return fin(m,bev)
def sph(r,p=(0,0,0),m=None,s=(1,1,1),rot=(0,0,0)):
    P.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=p,rotation=rot);o=bpy.context.object;o.scale=s;return fin(m)
def tor(R,r,p=(0,0,0),m=None,rot=(0,0,0),s=(1,1,1)):
    P.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=24,location=p,rotation=rot);o=bpy.context.object;o.scale=s;return fin(m)
def lathe(pts,m,p=(0,0,0),rot=(0,0,0),n=96):
    v=[];f=[]
    for i in range(n):
        a=2*pi*i/n
        for r,z in pts:v.append((r*cos(a),r*sin(a),z))
    k=len(pts)
    for i in range(n):
        for j in range(k-1):
            a=i*k+j;b=((i+1)%n)*k+j;f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;return fin(m)
def cr(p,k=8):
    o=[];n=len(p);q=[p[0]]+list(p)+[p[-1]]
    for i in range(1,n):
        a,b,c,d=q[i-1],q[i],q[i+1],q[i+2]
        for j in range(k):
            t=j/k;o.append(tuple(max(0,.5*(2*b[x]+(c[x]-a[x])*t+(2*a[x]-5*b[x]+4*c[x]-d[x])*t*t+(-a[x]+3*b[x]-3*c[x]+d[x])*t**3)) if x==0 else .5*(2*b[x]+(c[x]-a[x])*t+(2*a[x]-5*b[x]+4*c[x]-d[x])*t*t+(-a[x]+3*b[x]-3*c[x]+d[x])*t**3) for x in(0,1)))
    return o+[p[-1]]
def tube(pts,r,m,closed=False):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=8;cu.resolution_u=24;cu.use_fill_caps=True
    s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1);s.use_cyclic_u=closed
    for q,b in zip(pts,s.bezier_points):b.co=q;b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(o);cu.materials.append(m);o.parent=ROOT;return o
def poly(pts,h,m,p=(0,0,0),rot=(0,0,0),bev=.03):
    n=len(pts);v=[(x,y,0) for x,y in pts]+[(x,y,h) for x,y in pts];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;return fin(m,bev)
metal=lambda c='white',r=.22:mat(c,r,1)
X=(0,pi/2,0);Y=(pi/2,0,0)
def key():
    g=metal((.83,.55,.16));tor(.42,.1,(0,0,.75),g,Y);cyl(.09,1.35,(0,0,-.3),g);cyl(.14,.12,(0,0,.27),g)
    box((.34,.12,.15),(.2,0,-.82),g,.03);box((.25,.12,.13),(.16,0,-.55),g,.03)
    tor(.2,.028,(0,0,1.22),metal('grey'),X);box((.5,.1,.72),(.12,-.05,1.72),mat('tomato',.4,coat=.5),.12,(0,.25,0));cyl(.06,.13,(.03,-.05,1.98),mat('white'),(pi/2,.25,0))
def bx(open_=False):
    k=mat('kraft',.8,bump=.12,scale=60);box((1.6,1.3,1.1),(0,0,0),k,.025);box((1.61,.26,1.112),(0,0,0),mat('cobalt',.35),.02)
    box((.42,.01,.3),(-.45,-.652,-.2),mat('white',.7),.004);[box((.3,.012,.03),(-.45,-.655,-.12-.08*i),mat('grey',.8),0) for i in range(3)]
def lamp():
    w=mat('wood',.5,bump=.1);cyl(.5,.1,(0,0,-1),w,bev=.04);cyl(.06,1,(0,0,-.5),metal((.83,.55,.16)));sph(.2,(0,0,-.72),w)
    lathe([(.42,.85),(.72,-.05),(.705,-.05),(.405,.85)],mat('butter',.8,emit=.28));sph(.18,(0,0,.3),mat('butter',emit=4))
def cactus():
    lathe([(0,-1),(.42,-1),(.56,-.3),(.6,-.3),(.6,-.18),(.5,-.18),(.5,-.28),(0,-.28)],mat('tomato',.7,bump=.05));cyl(.5,.04,(0,0,-.27),mat('brown',.9,bump=.6))
    g=mat('leaf',.55)
    def ribbed(r,h,p,rot=(0,0,0)):
        n=20;P.primitive_uv_sphere_add(segments=120,ring_count=40,radius=1,location=p,rotation=rot);o=bpy.context.object
        for v in o.data.vertices:
            a=math.atan2(v.co.y,v.co.x);k=1+.07*cos(12*a);v.co.x*=r*k;v.co.y*=r*k;v.co.z=math.copysign(abs(v.co.z)**.7,v.co.z)*h
        fin(g)
    ribbed(.34,.75,(0,0,.4));ribbed(.15,.32,(.52,0,.62));ribbed(.15,.24,(-.5,0,.42));tube([(.2,0,.3),(.45,0,.3),(.52,0,.5)],.13,g);tube([(-.2,0,.15),(-.42,0,.15),(-.5,0,.32)],.13,g)
    for i in range(7):sph(.1,(.11*cos(i*.9),.11*sin(i*.9),1.17),mat('pink',.5),(1,.5,.8),(0,0,i*.9))
    sph(.07,(0,0,1.2),mat('butter'))
def mug():
    e=mat('cream',.25,coat=.6);lathe([(0,-.75),(.55,-.75),(.62,-.7),(.62,.72),(.59,.76),(.55,.72),(.55,-.6),(0,-.6)],e);tor(.36,.09,(.68,0,0),e,Y,(.9,1,1));cyl(.55,.02,(0,0,.52),mat('brown',.12))
    lathe([(.626,.2),(.63,.2),(.63,-.05),(.626,-.05)],mat('tomato',.3));lathe([(.626,-.12),(.63,-.12),(.63,-.2),(.626,-.2)],mat('tomato',.3))
def tape():
    lathe([(.5,-.3),(.9,-.3),(.92,-.28),(.92,.28),(.9,.3),(.5,.3)],mat('cobalt',.25,coat=.5),rot=(pi/2,0,0));lathe([(.49,-.3),(.5,-.31),(.55,-.31),(.55,.31),(.5,.31),(.49,.3),(.49,-.3)],mat('kraft',.8),rot=(pi/2,0,0));box((.75,.56,.025),(.42,0,-.915),mat('cobalt',.25,coat=.5),.008)
def roller():
    cyl(.27,1.35,(0,0,.75),mat('butter',.95,bump=.9,scale=45),X,.08);cyl(.09,1.5,(0,0,.75),metal('grey'),X)
    tube([(.74,0,.75),(.98,0,.72),(.98,0,.35),(.5,0,.2),(.05,0,.12),(0,0,-.1)],.035,metal('grey'));cyl(.13,.95,(0,0,-.6),mat('cobalt',.35,coat=.4),bev=.08)
def van():
    b=mat('sky',.25,coat=1);k=mat('black',.15)
    poly([(-1.25,-.45),(1.25,-.45),(1.25,.02),(1.02,.12),(.78,.62),(-1.25,.62)],1.05,b,(0,.525,0),Y,.09);box((2.52,1.07,.12),(0,0,-.4),mat('white',.4),.04)
    poly([(.42,.12),(.93,.12),(.72,.53),(.42,.53)],1.075,k,(0,.5375,0),Y,.03);poly([(1.035,.12),(1.045,.12),(.80,.6),(.79,.6)],.86,k,(.03,.43,0),Y,.005)
    for x in(-.75,.78):
        for y in(-.5,.5):cyl(.27,.2,(x,y,-.48),mat('black',.7),Y,.05);cyl(.13,.22,(x,y,-.48),metal('white'),Y,.02)
    box((.5,.012,.36),(-.55,-.53,.12),mat('white',.4),.004);tor(.1,.03,(-.55,-.54,.12),mat('tomato'),Y);[sph(.07,(1.24,y,-.12),mat('butter',emit=1)) for y in(-.35,.35)]
def kettle():
    e=mat('tomato',.18,coat=1);lathe([(0,-.7),(.7,-.7)]+cr([(.76,-.66),(.79,-.5),(.74,-.15),(.58,.2),(.36,.4)])+[(.37,.44),(0,.5)],e);sph(.1,(0,0,.6),mat('black'));tube([(.6,0,-.25),(.85,0,-.05),(1.0,0,.32)],.12,e)
    tube([(-.5,0,.3),(-.55,0,.85),(0,0,1.12),(.5,0,.85),(.48,0,.3)],.05,metal('white'));tube([(-.33,0,1.04),(0,0,1.12),(.33,0,1.02)],.085,mat('wood',.5))
def bulb():
    lathe(cr([(0,.95),(.25,.9),(.5,.7),(.6,.4),(.52,.05),(.32,-.25),(.24,-.45)]),mat((1,.62,.12),.12,emit=.35,coat=1));cyl(.24,.42,(0,0,-.62),metal('white',.3));[tor(.24,.035,(0,0,-.5-.1*i),metal('white',.3)) for i in range(4)];cyl(.12,.1,(0,0,-.87),mat('black'))
def umbrella():
    n=8;v=[];cs=['cobalt','white']
    for i in range(n):
        V=[];F=[];K=9
        for a in range(K):
            for r in range(K):
                th=2*pi*(i+a/(K-1))/n;q=r/(K-1);sag=1-.1*q*sin(pi*a/(K-1));V.append((1.05*q*cos(th)*sag,1.05*q*sin(th)*sag,.55*(1-q*q)+.06*sin(pi*a/(K-1))*q))
        for a in range(K-1):
            for r in range(K-1):x=a*K+r;F.append((x,x+K,x+K+1,x+1))
        me=bpy.data.meshes.new('u');me.from_pydata(V,[],F);o=bpy.data.objects.new('u',me);bpy.context.collection.objects.link(o);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;fin(mat(cs[i%2],.6))
        o.location=(0,0,.25)
    cyl(.035,1.7,(0,0,0),metal('grey'));tube([(0,0,-.8),(0,0,-1.02),(.14,0,-1.15),(.28,0,-1.02),(.28,0,-.95)],.06,mat('wood',.5));sph(.05,(0,0,.86),mat('wood'))
def duck():
    y=mat('butter',.25,coat=.7);sph(.72,(0,0,-.35),y,(1.15,.9,.75));sph(.46,(.38,0,.42),y);sph(.3,(-.72,0,-.05),y,(1,.6,.7),(0,-.7,0));sph(.4,(-.1,-.55,-.28),y,(1.1,.4,.6));sph(.4,(-.1,.55,-.28),y,(1.1,.4,.6));sph(.2,(.86,0,.36),mat('tomato',.35),(1.1,.9,.38));[sph(.06,(.72,s,.56),mat('black',.1)) for s in(-.24,.24)]
def bell():
    lathe(cr([(0,.42),(.3,.36),(.52,.12),(.63,-.22),(.72,-.32)])+[(.6,-.32)],metal((.83,.55,.16)));cyl(.08,.16,(0,0,.5),metal((.83,.55,.16)));cyl(.74,.16,(0,0,-.42),mat('black',.3),bev=.05)
def books():
    for i,(c,w,a) in enumerate([('tomato',1.5,.1),('cobalt',1.35,-.12),('butter',1.2,.2)]):
        z=-.5+.34*i;box((w,1.02,.05),(0,0,z-.13),mat(c,.5),.015,(0,0,a));box((w,1.02,.05),(0,0,z+.13),mat(c,.5),.015,(0,0,a));box((w-.08,.94,.22),(.02,.0,z),mat('cream',.9),.01,(0,0,a));q=box((.06,1.02,.3),(-w/2*cos(a),-w/2*sin(a),z),mat(c,.5),.025,(0,0,a))
def chair():
    w=mat('wood',.45,bump=.05);box((.95,.95,.12),(0,0,-.1),mat('cobalt',.8,bump=.2,scale=80),.05);[cyl(.05,.95,(x,y,-.62),w,(y*.15,-x*.15,0),r2=.06) for x in(-.4,.4) for y in(-.4,.4)]
    [cyl(.05,1.1,(x,.44,.45),w,(-.1,0,0)) for x in(-.4,.4)];[box((.85,.06,.2),(0,.47+.03*i,.45+.4*i),w,.03,(-.1,0,0)) for i in range(2)]
def frame():
    w=mat('wood',.5,bump=.05);[box((1.5,.12,.14),(0,0,z),w,.02) for z in(-.86,.86)];[box((.14,.12,1.86),(x,0,0),w,.02) for x in(-.7,.7)];box((1.3,.04,1.7),(0,.02,0),mat('cream',.8),0);box((.95,.05,1.25),(0,.0,0),mat('sky',.7),0);sph(.2,(.2,-.02,.25),mat('butter',.6),(1,.1,1));poly([(-.475,-.625),(.475,-.625),(.475,-.2),(.1,.02),(-.2,-.25),(-.475,-.05)],.03,mat('leaf',.7),(0,-.02,0),Y,0)
def hammer():
    g=metal('grey',.3);cyl(.09,1.7,(0,0,-.35),mat('wood',.45),bev=.03);cyl(.12,.8,(0,0,-.85),mat('tomato',.5),bev=.06);box((.3,.24,.3),(0,0,.55),g,.04);cyl(.17,.4,(.32,0,.55),g,X,.03);poly([(-.1,.7),(-.1,.42),(-.5,.42),(-.8,.18),(-.62,.6)],.18,g,(0,.09,0),Y,.03)
def candle():
    lathe([(0,-.8),(.5,-.8),(.55,-.75),(.55,.3),(.51,.33),(.48,.3),(.48,-.7),(0,-.7)],mat('lilac',.3,coat=.6));cyl(.48,.7,(0,0,-.3),mat('cream',.5));cyl(.02,.2,(0,0,.12),mat('black'));lathe(cr([(0,.62),(.05,.5),(.12,.3),(.1,.18),(0,.14)]),mat((1,.42,.05),emit=1.6))
def bucket():
    lathe([(0,-.7),(.48,-.7),(.68,.55),(.72,.55),(.72,.6),(.64,.6),(.46,-.62),(0,-.62)],mat('mint',.35,coat=.5));sph(.6,(0,0,.45),mat('white',.4),(1,1,.45));[sph(r,(x,y,z),mat('white',.15,coat=1)) for x,y,z,r in[(.2,-.2,.72,.16),(-.22,-.1,.76,.2),(0,.25,.74,.18),(.36,.1,.68,.12),(-.05,-.38,.66,.11)]];tube([(-.7,0,.5),(-.55,-.3,.98),(0,-.45,1.15),(.55,-.3,.98),(.7,0,.5)],.03,metal('grey'))
def plug():
    w=mat('white',.3,coat=.6);cyl(.55,.55,(0,0,0),w,bev=.16);[box((.1,.2,.5),(x,0,.5),metal((.83,.55,.16)),.02) for x in(-.22,.22)];tube([(0,0,-.25),(0,0,-.6),(.35,0,-.85),(.75,0,-.65),(.6,0,-.3)],.075,mat('cobalt',.5))
def cushion():
    P.primitive_grid_add(x_subdivisions=60,y_subdivisions=60,size=2)
    o=bpy.context.object;me=o.data
    import bmesh;bm=bmesh.new();bm.from_mesh(me);g=bmesh.ops.duplicate(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:])
    dv=set(x for x in g['geom'] if isinstance(x,bmesh.types.BMVert))
    for v in bm.verts:
        x,y=v.co.x,v.co.y;h=.5*((1-x**4)*(1-y**4))**.55;v.co.x=x*(1-.1*(1-y*y)*abs(x));v.co.y=y*(1-.1*(1-x*x)*abs(y));v.co.z=-h if v in dv else h
    bm.to_mesh(me);o.rotation_euler=(pi/2,0,0);o.scale=(.85,.85,.85);fin(mat('pink',.95,bump=.5,scale=120,sheen=.6));sph(.09,(0,-.42,0),mat('cream'),(1,.5,1))
def radio():
    box((1.7,.6,1.05),(0,0,0),mat('mint',.35,coat=.6),.14);cyl(.36,.05,(-.42,-.31,-.05),mat('cream',.6),Y,.02);[tor(.08+.08*i,.012,(-.42,-.34,-.05),mat('grey'),Y) for i in range(4)];box((.62,.04,.24),(.42,-.31,.2),mat('cream',.5),.03);box((.02,.05,.2),(.5,-.32,.2),mat('tomato'),0);[cyl(.1,.1,(.25+.36*i,-.33,-.22),metal('white',.3),Y,.02) for i in range(2)];cyl(.018,1.0,(.55,.1,.95),metal('white'),(0,.35,0));tube([(-.6,0,.5),(-.5,0,.78),(0,0,.82)],.045,mat('wood'));tube([(0,0,.82),(.35,0,.78),(.45,0,.5)],.045,mat('wood'))
def ball():
    sph(.8,(0,0,0),mat('white',.3,coat=.6))
    for i,c in enumerate(['tomato','cobalt','butter']):
        V=[];F=[];K=24
        for a in range(K):
            for r in range(K):th=2*pi*(i*2+a/(K-1))/6;ph=pi*r/(K-1);V.append((.806*sin(ph)*cos(th),.806*sin(ph)*sin(th),.806*cos(ph)))
        for a in range(K-1):
            for r in range(K-1):x=a*K+r;F.append((x,x+1,x+K+1,x+K))
        me=bpy.data.meshes.new('u');me.from_pydata(V,[],F);o=bpy.data.objects.new('u',me);bpy.context.collection.objects.link(o);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;fin(mat(c,.3,coat=.6))
        o.rotation_euler=(.4,.3,0)
    bpy.context.view_layer.update()
def router():
    box((1.5,.9,.24),(0,0,-.4),mat('mint',.35,coat=.4),.09);[cyl(.05,1.15,(x,.36,.25),mat('white',.4),(0,x*.25,0),.04) for x in(-.6,.6)];[sph(.035,(-.3+.2*i,-.455,-.4),mat('sky',emit=5)) for i in range(4)]
def pan():
    lathe([(0,-.1),(.72,-.1),(.86,.12),(.83,.12),(.7,-.05),(0,-.05)],mat('black',.35));tube([(.82,0,.06),(1.3,0,.18),(1.8,0,.2)],.08,mat('wood',.5));sph(.45,(-.05,0,-.02),mat('white',.35),(1.1,1,.12));sph(.2,(0,-.05,.05),mat('butter',.2,coat=1),(1,1,.55))
def letterbox():
    r=mat('tomato',.3,coat=.7);box((.85,1.3,.55),(0,0,.1),r,.03);cyl(.425,1.3,(0,0,.375),r,Y,.03);box((.7,.02,.55),(0,-.66,.14),mat('tomato',.45),.02);box((.4,.03,.04),(0,-.675,.48),mat('black'),0);cyl(.09,1.0,(0,0,-.65),mat('white',.5));box((.05,.35,.12),(.45,-.1,.5),mat('butter',.4),.02);box((.05,.06,.4),(.45,.05,.35),mat('butter',.4),.01)
# --- the helper: a small round felt bird ---
def bird(t=0,wing=0,squash=0,blink=0,look=0,hat=False):
    f=mat((.03,.12,.6),.95,bump=.55,scale=55,sheen=1);w=mat((.9,.82,.7),.95,bump=.5,scale=60,sheen=1);o=mat((.95,.33,.04),.55,bump=.1);z=1-squash;e=1+squash*.5
    sph(.95,(0,0,0),f,(1*e,.95*e,1.05*z));sph(.86,(0,-.17,-.12*z),w,(.86*e,.93*e,.9*z))
    # face mask: two soft white discs
    for s in(-1,1):
        sph(.4,(s*.29*e,-.62*e,.27*z),w,(1,.55,1))
        ex=s*.33*e+look*.05
        if blink>.5:tube([(ex-.09,-.845*e,.33*z),(ex,-.86*e,.37*z),(ex+.09,-.845*e,.33*z)],.022,mat('black',.4))
        else:
            sph(.092,(ex,-.80*e,.34*z),mat('black',.08,coat=1),(1,.7,1.08));sph(.026,(ex+.03,-.872*e,.385*z),mat('white',emit=1.5))
        sph(.13,(s*.55*e,-.70*e,.10*z),mat((.95,.42,.36),.95),(1,.35,.7),(0,0,s*.55))
        q=sph(.42,(s*(.93+.12*wing)*e,-.02,(-.08+.3*wing)*z),f,(.32,.62,1),(0,s*(-.25-1.5*wing),0))
        for k in(-1,0,1):sph(.13,(s*.36+k*.13,-.36,-1.02*z),o,(.75,1.5,.5),(0,0,-k*.35))
    sph(.17,(look*.03,-.93*e,.17*z),o,(1,.95,.72));tube([(0,0,.95*z),(.03,-.02,1.18*z),(.14,-.02,1.24*z)],.045,f);tube([(-.02,0,.95*z),(-.08,.0,1.14*z),(-.17,0,1.13*z)],.038,f)
def birdbox(t):   # hops on a taped box, 1 hop = 1 cycle
    h=abs(sin(pi*t));hop=.75*h;sq=max(0,.16*(1-h*3.2));wi=.25+.75*h
    global ROOT
    R=ROOT;b=bpy.data.objects.new('bb',None);bpy.context.collection.objects.link(b);b.parent=R;ROOT=b;bx();b.scale=(1.25,1.25,1.05*(1-sq*.35));b.location=(0,0,-1.35-.09*sq)
    a=bpy.data.objects.new('ba',None);bpy.context.collection.objects.link(a);a.parent=R;ROOT=a;bird(wing=wi,squash=sq,blink=1 if h>.55 else 0);a.scale=(.82,)*3;a.location=(0,0,.12+hop-.12*sq);a.rotation_euler=(0,.1*sin(2*pi*t/2),0);ROOT=R
VIEW=dict(key=(0,.35,.35),van=(0,0,-.55),bigvan=(0,0,-.4),frame=(0,0,.35),chair=(0,0,.5),tape=(0,0,.6),roller=(0,.35,.3),hammer=(0,.45,.3),umbrella=(0,.3,.3),radio=(0,0,.35),duck=(0,0,-.5),kettle=(0,0,.3),bird=(0,0,.18),birdbox=(0,0,.35),pan=(0,0,-.5),letterbox=(0,0,.6),books=(0,0,.6),router=(0,0,.45),plug=(0,.4,.3),cushion=(0,.12,.4),lamp=(0,0,.2),box=(0,0,.6),bucket=(0,0,.2),bulb=(0,.25,.2),mug=(0,0,.35))
bigvan=lambda:van()   # the same van, for one large still
def scene(size,spp):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.device='CPU';s.cycles.max_bounces=6
    s.render.resolution_x=s.render.resolution_y=size;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.exposure=-.12
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.86,.93,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.62
    for p,e,z,c in[((-4,-5,6),430,4,(1,.97,.92)),((5,-3,2),130,5,(.8,.9,1)),((2,5,5),260,3,(1,1,1))]:
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=z;l.color=c;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');c.lens=85;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);s.camera=o;return s,o
def fit(cam,name):
    # frame everything: bounding sphere of evaluated meshes
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();pts=[]
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE'):
            e=o.evaluated_get(dg);pts+=[o.matrix_world@Vector(c) for c in e.bound_box]
    lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)];ctr=Vector([(a+b)/2 for a,b in zip(lo,hi)]);r=max((p-ctr).length for p in pts)
    if name=='birdbox':ctr=Vector((0,0,-.35));r=2.35
    if name=='bird':ctr=Vector((0,0,.05));r=1.42
    d=Vector((0,-1,.34 if name not in('bird','birdbox') else .1)).normalized();cam.location=ctr+d*(r*5.0);cam.rotation_euler=(ctr-cam.location).to_track_quat('-Z','Y').to_euler();return r
if __name__=='__main__':
    out,size,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(out,exist_ok=True)
    for a in sys.argv[4:]:
        name,_,n=a.partition(':');n=int(n or 1);rad=None
        for i in range(n):
            bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();s,cam=scene(size,spp)
            ROOT=bpy.data.objects.new('root',None);bpy.context.collection.objects.link(ROOT)
            t=i/n
            if name=='box':bx()
            elif name=='bird':bird(look=sin(2*pi*t),blink=1 if n>1 and i in(n//2,n//2+1) else 0,wing=.0,squash=.03*sin(2*pi*t))
            elif name=='birdwave':bird(wing=.45+.3*sin(4*pi*t),blink=0)
            elif name=='birdbox':birdbox(t)
            else:globals()[name]()
            v=VIEW.get(name,(0,0,.4));k=sin(2*pi*t)
            ROOT.rotation_euler=(v[0],v[1]+(.06*k if n>1 else 0),v[2])
            r=fit(cam,name if name!='birdwave' else 'bird')
            if name not in('bird','birdbox','birdwave'):ROOT.rotation_euler=(v[0]+.10*cos(2*pi*t)*(n>1),v[1],v[2]+.55*k)
            s.render.filepath=f'{out}/{name}_{i:02d}.png' if n>1 else f'{out}/{name}.png';bpy.ops.render.render(write_still=True)
        print('done',a,flush=True)
