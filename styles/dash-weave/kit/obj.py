# Blender models for the Dash Weave cut-outs. bv/bin/python obj.py <name|all> <size> <samples> [outdir]
import bpy, math, sys, os, random
from mathutils import Vector, Matrix
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.render.film_transparent=True
    s.cycles.use_denoising=True; s.view_settings.view_transform='Filmic'; s.view_settings.look='Very High Contrast'
    s.view_settings.exposure=.1; s.cycles.max_bounces=8
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.86,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16
def mat(n,c,r=.45,m=0,coat=0,trans=0,emit=0,bump=0,bscale=40,sheen=0):
    M=D.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    if bump:
        nt=M.node_tree; n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=bscale; n1.inputs['Detail'].default_value=6
        co=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'],n1.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02
        nt.links.new(n1.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return M
def wood():
    M=mat('wood',(.62,.36,.17),.5); nt=M.node_tree; b=nt.nodes['Principled BSDF']
    co=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,9,.8)
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=1.2
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.36,.17,.07,1); r.color_ramp.elements[1].color=(.78,.5,.26,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.62
    for a,o in ((co.outputs['Object'],mp.inputs[0]),(mp.outputs[0],n.inputs['Vector']),(n.outputs['Fac'],r.inputs[0]),(r.outputs[0],b.inputs['Base Color'])): nt.links.new(a,o)
    return M
def add(me,name,m,parent=None,smooth=True):
    o=D.objects.new(name,me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if parent: o.parent=parent
    return o
def empty(): o=D.objects.new('rig',None); bpy.context.collection.objects.link(o); return o
def bev(o,w,seg=3,ang=.6):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=ang; b.harden_normals=False
    return o
def lathe(pts,m,p=None,n=96,name='l',ribs=0,amp=0,smooth_ang=.7):
    v=[];f=[]
    for r,z in pts:
        for i in range(n):
            a=2*math.pi*i/n; rr=r*(1+amp*math.cos(ribs*a)) if ribs else r
            v.append((rr*math.cos(a),rr*math.sin(a),z))
    for j in range(len(pts)-1):
        for i in range(n):
            f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=D.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=add(me,name,m,p)
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=smooth_ang
    return o
def prof(ctrl,k=10): # smooth profile through points (Catmull-Rom)
    out=[];P=[ctrl[0]]+ctrl+[ctrl[-1]]
    for i in range(1,len(P)-2):
        for j in range(k):
            t=j/k;a,b,c,d=P[i-1],P[i],P[i+1],P[i+2]
            out.append(tuple(max(0,.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3)) if q==0 else .5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in (0,1)))
    return out+[ctrl[-1]]
def box(sx,sy,sz,loc,m,p=None,b=.05,seg=4,rot=(0,0,0)):
    x,y,z=sx/2,sy/2,sz/2
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=D.meshes.new('box'); me.from_pydata(v,[],f); o=add(me,'box',m,p); o.location=loc; o.rotation_euler=rot
    if b: bev(o,b,seg)
    return o
def smooth(pts,k=8):
    P=[pts[0]]+list(pts)+[pts[-1]]; out=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1],P[i],P[i+1],P[i+2]
        for j in range(k):
            t=j/k; out.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in range(3)))
    return out+[pts[-1]]
def tube(pts,r,m,p=None,cyc=False,res=10,kind='POLY'):
    c=D.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    s=c.splines.new(kind); 
    if kind=='POLY':
        s.points.add(len(pts)-1)
        for q,a in zip(s.points,pts): q.co=(*a,1)
        s.use_smooth=True
    s.use_cyclic_u=cyc
    c.materials.append(m); o=D.objects.new('t',c); bpy.context.collection.objects.link(o)
    if p:o.parent=p
    return o
def extr(outline,h,m,p=None,holes=(),b=.03):
    c=D.curves.new('x','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=h/2; c.bevel_depth=b; c.bevel_resolution=3
    for ol in (outline,*holes):
        s=c.splines.new('POLY'); s.points.add(len(ol)-1); s.use_cyclic_u=True
        for q,a in zip(s.points,ol): q.co=(a[0],a[1],0,1)
    c.materials.append(m); o=D.objects.new('x',c); bpy.context.collection.objects.link(o)
    if p:o.parent=p
    return o
def circ(r,n=48,cx=0,cy=0): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def ball(r,loc,m,p=None,sc=(1,1,1)):
    n=24; pts=[(r*math.sin(math.pi*i/n),-r*math.cos(math.pi*i/n)) for i in range(n+1)]
    o=lathe(pts,m,p,48); o.location=loc; o.scale=sc; return o
def text(s,size,loc,rot,m,p,ex=.004):
    c=D.curves.new('tx','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ex; c.materials.append(m)
    o=D.objects.new('tx',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=p; return o
def area(loc,tgt,sx,sy,e,c=(1,1,1)):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=c
    o=D.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,tgt,ortho=None,lens=85):
    c=D.cameras.new('c'); o=D.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o
    o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=lens
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    return o
def lights(k=1):
    area((-5,-4,7),(0,0,0),4,4,620*k); area((6,-2,3),(0,0,0),1.2,5,330*k); area((1,5,5),(0,0,0),6,1.5,420*k); area((0,-7,-1),(0,0,0),6,1,70*k)
steel=lambda:mat('steel',(.72,.73,.75),.2,1)
black=lambda r=.38:mat('blk',(.018,.019,.021),r,coat=.25)

def whisk(R):
    s=steel(); 
    W=smooth([(.09,0,0),(.2,0,-.45),(.44,0,-1.1),(.62,0,-1.7),(.56,0,-2.15),(.3,0,-2.38),(0,0,-2.45)],10); W=W+[(-x,0,z) for x,y,z in W[-2::-1]]
    for k in range(6):
        a=math.pi*k/6+.1; h=1-.012*k; tube([(x*math.cos(a),x*math.sin(a),z*h) for x,y,z in W],.024,s,R,res=6)
    lathe(prof([(0,-.05),(.15,-.05),(.17,.1),(.14,.3),(.16,.9),(.19,1.5),(.15,1.9),(0,1.96)]),mat('h',(.05,.05,.055),.4,coat=.3),R)
    lathe([(.18,-.12),(.18,.1),(.165,.12)],s,R)
    tube([(.0+.12*math.cos(a/12*math.pi*2),0,2.05+.12*math.sin(a/12*math.pi*2)) for a in range(24)],.02,s,R)
def pin(R):
    w=wood(); lathe([(0,-1.5),(.42,-1.5),(.46,-1.46),(.47,-1.4),(.47,1.4),(.46,1.46),(.42,1.5),(0,1.5)],w,R)
    for s in (1,-1): lathe([(r,s*z) for r,z in prof([(.0,1.5),(.13,1.5),(.13,1.62),(.2,1.8),(.2,2.2),(.12,2.42),(0,2.46)])],mat('hd',(.82,.12,.07),.3,coat=.6),R)
def cake(R):
    st=mat('st',(.62,.72,.92),.15,coat=.7); lathe(prof([(0,-1.1),(.75,-1.1),(.72,-1.02),(.25,-.8),(.16,-.45),(.3,-.12)],8)+[(1.5,-.1),(1.55,-.06),(1.55,.0),(1.5,.02),(0,.02)],st,R)
    fr=mat('fr',(.96,.90,.84),.5,bump=.15,bscale=8); sp=mat('sp',(.93,.33,.42),.35,coat=.4)
    lathe([(0,.02),(1.1,.02),(1.14,.06),(1.14,.95),(1.08,1.03),(0,1.05)],fr,R)
    n=160; v=[];f=[];random.seed(4); L=[random.uniform(.2,.7) for _ in range(18)]
    rows=16
    for j in range(rows+1):
        for i in range(n):
            a=2*math.pi*i/n; q=i/n*18; k=int(q); fr_=q-k; bump=math.sin(math.pi*fr_)**.7; d=.12+L[k]*bump*.9
            u=j/rows
            if u<.4: r=1.15*u/.4*.97; z=1.09
            elif u<.55: t=(u-.4)/.15*math.pi/2; r=1.115+.08*math.sin(t); z=1.01+.08*math.cos(t)
            else: t=(u-.55)/.45; r=1.195-.03*t**4; z=1.01-d*t
            v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(rows):
        for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    me=D.meshes.new('d'); me.from_pydata(v,[],f); add(me,'d',sp,R)
    for i in range(8):
        a=i/8*2*math.pi+.2; x,y=.82*math.cos(a),.82*math.sin(a)
        c=lathe(prof([(.0,0),(.2,0),(.21,.07),(.13,.16),(.14,.2),(.05,.3),(0,.33)]),fr,R,ribs=8,amp=.08); c.location=(x,y,1.09)
        ball(.105,(x,y,1.47),mat('ch',(.55,.01,.03),.12,coat=1),R)
def timer(R):
    red=mat('r',(.82,.05,.03),.18,coat=.9); 
    def P(z0,z1): return [(1.02*math.sqrt(max(0,1-(z/.86)**2))**.8,z) for z in [z0+(z1-z0)*i/24 for i in range(25)]]
    lathe([(0,-.75)]+P(-.75,-.05)+[(0,-.05)],red,R,n=160,ribs=8,amp=.035); lathe([(0,-.02)]+P(-.02,.84)+[(0,.78)],red,R,n=160,ribs=8,amp=.035)
    lathe([(1.03,-.13),(1.06,-.12),(1.06,-.02),(1.03,-.01)],mat('w',(.95,.95,.93),.4),R)
    k=black()
    for i in range(60):
        a=2*math.pi*i/60; box(.012 if i%5 else .022,.01,.05 if i%5 else .09,(1.058*math.sin(a),-1.058*math.cos(a),-.07),k,R,b=0,rot=(0,0,a))
    g=mat('g',(.06,.28,.07),.4)
    for i in range(5):
        a=i/5*2*math.pi; tube([(t*.62*math.cos(a+t*.3),t*.62*math.sin(a+t*.3),.84-.0*t+.09*math.sin(t*3)-.12*t*t) for t in [j/12 for j in range(13)]],.055,g,R)
    tube([(0,0,.8),(.02,0,.98),(.08,0,1.12)],.05,g,R)
def cupcake(R):
    lathe([(0,-.8),(.62,-.8),(.88,.05),(.86,.05)],mat('ln',(.1,.33,.85),.5),R,n=240,ribs=36,amp=.03,smooth_ang=1.2)
    fr=mat('f',(.97,.86,.72),.42,coat=.2)
    pts=[]
    for i in range(420):
        t=i/419; a=t*3.6*2*math.pi; r=.72*(1-t)**.85; pts.append((r*math.cos(a),r*math.sin(a),.12+1.05*t))
    tube(pts,.23,fr,R); lathe([(0,.0),(.86,.02),(.8,.2),(.5,.6),(.1,1.1),(0,1.1)],fr,R)
    ball(.2,(0,0,1.5),mat('c',(.6,.01,.03),.1,coat=1),R); tube(smooth([(0,0,1.65),(.05,0,1.85),(.18,0,2.02)]),.016,mat('s',(.1,.2,.04),.5),R)
def bowl(R):
    m=mat('b',(.93,.66,.14),.2,coat=.8); lathe(prof([(0,-.75),(.5,-.75),(.52,-.7),(.9,-.4),(1.2,.1),(1.3,.55)])+[(1.36,.58),(1.36,.64),(1.3,.66),(1.24,.6)]+prof([(1.24,.55),(1.12,.1),(.8,-.35),(0,-.55)]),m,R)
    lathe([(0,.12),(1.12,.12)],mat('mx',(.95,.85,.66),.4,coat=.4),R)
    s=lathe(prof([(0,-1.6),(.24,-1.5),(.3,-1.2),(.12,-.85),(.07,-.6),(.07,1),(.09,1.5),(0,1.58)]),wood(),R); s.location=(.15,.1,1.2); s.rotation_euler=(-.25,.6,0); 
def wheel(R):
    k=black(.7); s=steel()
    tube([(1.5*math.cos(a/96*2*math.pi),0,1.5*math.sin(a/96*2*math.pi)) for a in range(96)],.13,k,R,True)
    tube([(1.36*math.cos(a/96*2*math.pi),0,1.36*math.sin(a/96*2*math.pi)) for a in range(96)],.06,mat('rim',(.85,.27,.06),.25,.2,coat=.6),R,True)
    h=lathe([(0,-.3),(.05,-.3),(.05,-.22),(.17,-.22),(.17,-.17),(.08,-.15),(.08,.15),(.17,.17),(.17,.22),(.05,.22),(.05,.3),(0,.3)],s,R); h.rotation_euler=(math.pi/2,0,0)
    for i in range(32):
        a=2*math.pi*i/32; sd=1 if i%2 else -1; b=a+(.55 if (i//2)%2 else -.55)
        tube([(.14*math.cos(b),sd*.19,.14*math.sin(b)),(1.33*math.cos(a),0,1.33*math.sin(a))],.0085,s,R,res=2)
    for i in range(96):
        a=2*math.pi*i/96; o=box(.05,.2,.035,(1.625*math.cos(a),0,1.625*math.sin(a)),k,R,b=.008,seg=1); o.rotation_euler=(0,-a+math.pi/2,0)
def spanner(R):
    s=mat('cr',(.66,.67,.69),.24,1)
    def end(cy,r,a0,flip):
        out=[]
        for i in range(41):
            a=a0+math.radians(38)+(2*math.pi-math.radians(76))*i/40; out.append((r*math.cos(a),cy+r*math.sin(a)))
        return out
    top=[]; ang=math.radians(105); r=.52
    for i in range(41):
        a=ang+math.radians(40)+(2*math.pi-math.radians(80))*i/40; top.append((r*math.cos(a),1.7+r*math.sin(a)))
    d=(math.cos(ang),math.sin(ang)); n=(-d[1],d[0]); g=.27
    jaw=[(d[0]*q+n[0]*w,1.7+d[1]*q+n[1]*w) for q,w in ((.42,-g),(-.08,-g),(-.24,-g*.5),(-.24,g*.5),(-.08,g),(.42,g))]
    extr(top+jaw,.14,s,R,b=.05)
    extr([(-.2,-1.5),(.2,-1.5),(.16,-.9),(.15,1),(.24,1.35),(-.24,1.35),(-.15,1),(-.16,-.9)],.1,s,R,b=.045)
    hexa=[(.27*math.cos(math.pi/6*i)*(1 if i%2 else .92),-1.75+.27*math.sin(math.pi/6*i)*(1 if i%2 else .92)) for i in range(12)]
    extr(circ(.46,64,0,-1.75),.16,s,R,[hexa],b=.05)
def cog(R):
    s=mat('cg',(.05,.05,.055),.28,.9,coat=.3); n=34; o=[]
    for i in range(n*8):
        a=2*math.pi*i/(n*8); u=(i%8)/8; r=1.4+.11*(math.cos(2*math.pi*u)*.5+.5)**.7; o.append((r*math.cos(a),r*math.sin(a)))
    holes=[]
    for k in range(5):
        a0=2*math.pi*k/5+.17; a1=2*math.pi*(k+1)/5-.17; h=[(1.15*math.cos(a0+(a1-a0)*i/20),1.15*math.sin(a0+(a1-a0)*i/20)) for i in range(21)]+[(.55*math.cos(a1-.12-(a1-a0-.24)*i/12),.55*math.sin(a1-.12-(a1-a0-.24)*i/12)) for i in range(13)]; holes.append(h)
    holes.append(circ(.16)); extr(o,.05,s,R,holes,b=.02)
    for k in range(5):
        a=2*math.pi*k/5; b=lathe([(0,-.1),(.07,-.1),(.07,.1),(.05,.12),(0,.12)],mat('gd',(.85,.55,.15),.2,1),R); b.location=(.85*math.cos(a),.85*math.sin(a),0)
def oilcan(R):
    g=mat('gr',(.03,.22,.16),.22,coat=.8); s=steel()
    lathe(prof([(0,-1),(.95,-1),(.97,-.94)],4)+[(.97,-.3)]+prof([(.95,-.25),(.7,0),(.25,.16),(.2,.2)]),g,R); lathe([(.985,-.9),(1.0,-.88),(.985,-.86)],s,R)
    lathe([(0,.55),(.2,.55),(.22,.5),(.22,.18),(.2,.16)],s,R); lathe([(.99,-.36),(1.0,-.33),(.98,-.3)],s,R)
    pts=[(0,0,.4),(.3,0,.75),(.8,0,1.25),(1.35,0,1.72),(1.75,0,1.86),(2.0,0,1.8)]
    c=tube(smooth(pts),.05,s,R)
    tube(smooth([(-.95,0,-.6),(-1.35,0,-.5),(-1.5,0,-.1),(-1.35,0,.35),(-.9,0,.5),(-.25,0,.42)]),.05,s,R)
def bottle(R):
    lathe(prof([(0,-1.5),(.55,-1.5),(.6,-1.42)],4)+prof([(.6,-1.3),(.6,.0),(.5,.2),(.5,.4),(.6,.6),(.6,.85),(.5,1.05)]),mat('bt',(.93,.36,.05),.4,coat=.2),R)
    k=black(); lathe([(.5,1.05),(.53,1.05),(.53,1.3),(.48,1.36),(.2,1.42),(.18,1.62),(.0,1.62)],k,R,ribs=0); lathe([(0,1.9),(.13,1.9),(.15,1.86),(.15,1.7),(.12,1.62)],mat('nz',(.9,.9,.88),.4),R)
    lathe([(.605,-1),(.606,-1),(.606,-.4),(.605,-.4)],mat('band',(.97,.94,.88),.4),R)
def ulock(R):
    k=black(.45); tube([(-.62,0,-.8),(-.62,0,.7)]+[(-.62*math.cos(math.pi*i/24),0,.7+.62*math.sin(math.pi*i/24)) for i in range(25)]+[(.62,0,-.8)],.13,k,R)
    b=lathe([(0,-1.05),(.25,-1.05),(.28,-1.02),(.28,1.02),(.25,1.05),(0,1.05)],mat('lk',(.95,.72,.06),.35,coat=.5),R); b.rotation_euler=(0,math.pi/2,0); b.location=(0,0,-.9)
    for x in (-1,1):
        c=lathe([(.285,-.12),(.3,-.1),(.3,.1),(.285,.12)],k,R); c.rotation_euler=(0,math.pi/2,0); c.location=(x*.92,0,-.9)
    q=lathe([(0,0),(.13,0),(.13,.03),(0,.03)],steel(),R); q.rotation_euler=(math.pi/2,0,0); q.location=(.25,-.27,-.9); box(.02,.02,.14,(.25,-.31,-.9),k,R,b=0)
def clock(R):
    b=mat('cb',(.04,.12,.5),.25,coat=.8); s=steel(); Q=empty(); Q.parent=R; Q.rotation_euler=(math.pi/2,0,0)
    lathe([(0,-.4),(.95,-.4),(1.1,-.3),(1.14,.1),(1.14,.3),(1.06,.36),(1.0,.36),(1.0,.26)],b,Q); lathe([(0,.25),(1.01,.25)],mat('fc',(.96,.95,.92),.5),Q)
    k=black()
    for i in range(12):
        a=2*math.pi*i/12; box(.05,.17 if i%3 else .26,.02,(.82*math.sin(a),.82*math.cos(a),.265),k,Q,b=0,rot=(0,0,-a))
    def hand(a,l,w,z,m): o=box(w,l,.02,(math.sin(a)*(l/2-.08),math.cos(a)*(l/2-.08),z),m,Q,b=.008,rot=(0,0,-a))
    hand(2*math.pi*(14/720),.55,.07,.29,k); hand(2*math.pi*14/60,.82,.045,.31,k); hand(2*math.pi*.58,.9,.018,.33,mat('se',(.9,.2,.05),.4)); lathe([(0,.35),(.06,.35),(.06,.28)],k,Q)
    for x in (-1,1):
        o=lathe([(.4,0),(.42,0),(.41,.12),(.3,.27),(.12,.35),(0,.36)],s,R); o.location=(x*.68,0,1.02); o.rotation_euler=(0,x*.6,0)
        tube([(x*.7,0,-.85),(x*.9,0,-1.3)],.07,s,R); tube([(x*.5,0,.95),(x*.72,0,1.15)],.04,s,R)
    tube([(0,0,1.1),(0,0,1.45)],.03,s,R); ball(.09,(0,0,1.48),s,R); tube([(-.92+1.84*i/24,0,1.27+.5*math.sin(math.pi*i/24)**.8) for i in range(25)],.04,s,R)
def lamp(R):
    k=mat('lp',(.02,.021,.023),.35,coat=.4); g=mat('br',(.8,.5,.2),.22,1)
    lathe([(0,-1.6),(.8,-1.6),(.83,-1.57),(.83,-1.5),(.78,-1.46),(0,-1.45)],k,R)
    tube([(0,0,-1.5),(-.55,0,-.1)],.045,k,R); tube([(-.55,0,-.1),(.35,0,1.15)],.045,k,R)
    for l in ((-.55,0,-.1),(.35,0,1.15)):
        o=lathe([(0,-.1),(.11,-.1),(.11,.1),(0,.1)],g,R); o.rotation_euler=(math.pi/2,0,0); o.location=l
    o=lathe(prof([(0,.62),(.17,.6),(.2,.42),(.32,.3),(.6,-.1),(.72,-.32)])+[(.7,-.32)]+prof([(.58,-.1),(.3,.26),(0,.3)]),k,R); o.location=(.75,0,1.05); o.rotation_euler=(0,-.55,0)
    b=ball(.2,(.68,0,.93),mat('bl',(1,.96,.86),.3),R)
def keys(R):
    st=steel(); br=mat('ky',(.83,.58,.2),.24,1); tag=mat('tg',(.86,.2,.07),.4,coat=.5)
    tube([(.5*math.cos(a/40*2*math.pi),0,1.15+.5*math.sin(a/40*2*math.pi)) for a in range(40)],.045,st,R,cyc=True)
    def key(m,rot,y,teeth):
        Q=empty(); Q.parent=R; Q.location=(0,y,.68); Q.rotation_euler=(0,rot,0)
        ol=[(.52*math.sin(a),-.42-.46*math.cos(a)) for a in [math.radians(28+k*(304/30)) for k in range(31)]]
        ol=[(-x,y_) for x,y_ in ol]
        sh=[(-.15,-.86),(-.15,-2.2),(0,-2.36)]; z=-2.2
        for k,d in enumerate(teeth): sh+=[(.17-d,z),(.17-d,z+.1),(.17,z+.16)]; z+=.22
        sh+=[(.17,-.86)]
        o=extr([(.17,-.82)]+[(.46*math.sin(math.radians(155-a)),-.42+.46*math.cos(math.radians(155-a))) for a in range(0,311,10)]+[(-.15,-.86),(-.15,-2.2),(0,-2.36)]+sh[3:-1],.07,m,Q,holes=[circ(.13,24,0,-.2)],b=.02); o.rotation_euler=(math.pi/2,0,0)
    key(br,.42,.05,[.1,.04,.12,.06]); key(st,-.32,-.12,[.05,.12,.04,.1])
    t=box(.62,.1,1.0,(.02,-.3,-.3),tag,R,b=.05,rot=(0,.05,0))
def jar(R): # jam jar
    gl=mat('jg',(.62,.02,.04),.08,coat=1); lid=mat('jl',(.93,.92,.88),.35,coat=.4); lb=mat('jb',(.96,.93,.84),.6)
    lathe(prof([(0,-1.1),(.8,-1.1),(.9,-1.0),(.92,-.6),(.92,.5),(.86,.72),(.74,.82)],8)+[(.74,.95),(0,.95)],gl,R); lathe([(0,1.24),(.8,1.24),(.84,1.2),(.84,.88),(.8,.86)],lid,R,ribs=48,amp=.008)
    lathe([(.93,-.62),(.935,-.6),(.935,.32),(.93,.34)],lb,R); lathe([(.937,-.2),(.94,-.2),(.94,-.08),(.937,-.08)],mat('js',(.82,.1,.1),.5),R); lathe([(.937,.2),(.94,.2),(.94,.25),(.937,.25)],mat('js',(.82,.1,.1),.5),R)
def bell(R): # bicycle bell
    s=steel(); k=black(); lathe(prof([(1.12,-.1),(1.1,.08),(.95,.42),(.6,.7),(.18,.8),(0,.81)],10),s,R); lathe([(0,-.1),(1.0,-.1),(1.04,-.02)],k,R)
    lathe([(0,.79),(.16,.79),(.17,.86),(.1,.92),(0,.93)],mat('bs',(.86,.3,.06),.3,coat=.5),R); lathe([(0,-.55),(.42,-.55),(.45,-.5),(.45,-.12),(0,-.1)],k,R)
    tube([(.95,-.1,-.16),(1.25,-.2,-.16),(1.5,-.3,-.05)],.07,k,R); ball(.15,(1.54,-.31,0),k,R)
def pump(R): # hand pump
    b=mat('pb',(.08,.3,.62),.25,.4,coat=.6); k=black(); s=steel()
    lathe([(0,-1.5),(.24,-1.5),(.25,-1.46),(.25,.7),(.24,.74),(0,.74)],b,R); lathe([(0,.72),(.29,.72),(.3,.76),(.3,.92),(.28,.96),(0,.96)],k,R); lathe([(.09,.9),(.09,1.7)],s,R)
    lathe(prof([(0,1.62),(.2,1.62),(.25,1.75),(.22,2.0),(.25,2.25),(.2,2.4),(0,2.42)],8),k,R); lathe([(0,-1.72),(.17,-1.72),(.19,-1.68),(.19,-1.5),(0,-1.5)],k,R)
    tube(smooth([(0,-.15,-1.62),(0,-.5,-1.6),(.25,-.62,-1.2),(.5,-.5,-.7),(.52,-.4,-.1)],8),.05,k,R); lathe([(.255,.2),(.258,.2),(.258,.5),(.255,.5)],mat('pw',(.92,.92,.9),.4),R)
# hero objects ------------------------------------------------------
def till(R,open=0):
    k=mat('tk',(.024,.025,.028),.42,coat=.15,bump=.05,bscale=300); k2=black(.3); s=mat('al',(.62,.63,.65),.3,1); key=mat('ky',(.74,.745,.75),.4,coat=.2); cor=mat('co',(.93,.25,.08),.35,coat=.4)
    box(3.5,3.1,.16,(0,0,-1.0),k2,R,b=.05); box(3.5,3.1,.12,(0,0,-.17),k,R,b=.05)
    for x in(-1.7,1.7): box(.1,3.1,.8,(x,0,-.58),k,R,b=.03)
    box(3.4,.1,.8,(0,1.48,-.58),k,R,b=.03)
    d=empty(); d.parent=R; d.location=(0,-open,0)
    box(3.26,.14,.64,(0,-1.5,-.58),k,d,b=.05); box(3.2,2.6,.06,(0,-.2,-.86),k2,d,b=.02); box(.9,.05,.05,(0,-1.59,-.42),s,d,b=.02)
    for i in range(6): box(.04,1.5,.36,(-1.6+i*.64,-.7,-.7),k2,d,b=.01)
    box(3.2,.04,.36,(0,-1.0,-.7),k2,d,b=.01); box(3.2,.04,.4,(0,.05,-.7),k2,d,b=.01)
    coin=mat('cn',(.85,.6,.25),.25,1); note=mat('nt',(.45,.62,.5),.7); random.seed(2)
    for i in range(5):
        for j in range(9):
            c=lathe([(0,0),(.12,0),(.12,.025),(0,.025)],coin if i%2 else s,d,32); c.location=(-1.28+i*.64+random.uniform(-.12,.12),-1.22+random.uniform(-.08,.08),-.8+j*.03); c.rotation_euler=(random.uniform(-.2,.2),random.uniform(-.2,.2),0)
        box(.5,.85,.12,(-1.28+i*.64,-.5,-.74),note,d,b=.01)
    # sloped body
    v=[(-1.6,-1.35,-.1),(1.6,-1.35,-.1),(1.6,1.3,-.1),(-1.6,1.3,-.1),(-1.6,-1.35,.18),(1.6,-1.35,.18),(1.6,.62,1.0),(-1.6,.62,1.0),(1.6,1.3,1.0),(-1.6,1.3,1.0)]
    f=[(0,1,5,4),(4,5,6,7),(7,6,8,9),(9,8,2,3),(0,3,2,1),(1,2,8,6,5),(0,4,7,9,3)]
    me=D.meshes.new('bd'); me.from_pydata(v,[],f); o=add(me,'bd',k,R); bev(o,.09,5)
    sl=empty(); sl.parent=R; sl.location=(0,-.365,.59); sl.rotation_euler=(math.atan2(.82,1.97),0,0)
    box(3.0,1.9,.03,(0,0,.01),k2,sl,b=.01)
    for r in range(5):
        for c in range(4): box(.27,.23,.12,(-1.25+c*.34,.68-r*.33,.06),key,sl,b=.035); 
        for c in range(3): box(.27 if c<2 else .3,.23,.12,(.3+c*.36,.68-r*.33,.06),k if (r+c)%3 else key,sl,b=.035)
    box(.32,.56,.14,(1.36,-.48,.07),cor,sl,b=.04); box(.32,.9,.12,(1.36,.36,.06),key,sl,b=.035)
    t=text
    lab=mat('lb',(.05,.05,.055),.6)
    for r in range(4):
        for c in range(3): text(['7','8','9','4','5','6','1','2','3','0','00','.'][r*3+c],.13,(-1.25+c*.34,.35-r*.33,.123),(0,0,0),lab,sl,.001)
    lathe([(0,.95),(.12,.95),(.12,1.35),(0,1.35)],k2,R).location=(0,.95,0)
    p=empty(); p.parent=R; p.location=(0,.92,1.62); p.rotation_euler=(math.radians(78),0,0)
    box(2.3,.8,.22,(0,0,0),k,p,b=.1,seg=6); box(2.06,.58,.02,(0,0,.112),mat('sc',(.01,.015,.02),.5),p,b=.005)
    text('CLOSED',.36,(0,.0,.13),(0,0,0),mat('em',(1,.27,.05),.5,emit=1.5),p,.001)
def till_foot(R): pass
def printer(R,out=2.4,tex=None):
    k=mat('pk',(.83,.83,.82),.42,coat=.15); d=black(.35); 
    box(2.1,2.3,1.25,(0,0,-.35),k,R,b=.22,seg=8); rr=[(sx*(1.055-.22)+.22*math.cos(a0+q*math.pi/16),sy*(1.155-.22)+.22*math.sin(a0+q*math.pi/16)) for sx,sy,a0 in ((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,1.5*math.pi)) for q in range(9)]
    extr(rr,.02,d,R,b=.012).location=(0,0,-.6)
    box(1.75,.9,.1,(0,-.45,.27),d,R,b=.05); box(1.55,.16,.12,(0,.12,.27),mat('sl',(.005,.005,.005),.8),R,b=.02)
    box(1.8,.06,.05,(0,.22,.33),steel(),R,b=.015)
    lathe([(0,0),(.09,0),(.09,.03),(0,.04)],mat('bt',(.93,.25,.08),.3,coat=.5),R).location=(.62,-.55,.32)
    for i in range(3): ball(.028,(-.7+i*.14,-.55,.325),mat('ld%d'%i,((.2,.9,.4),(.1,.5,1),(1,.5,.1))[i],.3,emit=4),R)
    box(.5,.02,.06,(0,-1.16,-.2),steel(),R,b=.01)
    # paper: a strip that comes out of the slot and curls forward
    W=1.36; n=60; L=3.1; v=[];uv=[];f=[]
    def at(s): # s from the slot, along the paper
        k_=.62; a=max(0,s-.7)*k_; 
        y=.12;z=.2
        N=40;ds=s/N
        for i in range(N):
            q=(i+.5)*ds; th=.02+max(0,q-.5)*.3; y+=ds*math.sin(th); z+=ds*math.cos(th)
        return y,z
    for i in range(n+1):
        s=out*i/n; y,z=at(s)
        for x in (-W/2,W/2): v.append((x,y,z))
    for i in range(n): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=D.meshes.new('pp'); me.from_pydata(v,[],f); ul=me.uv_layers.new()
    for p_ in me.polygons:
        for li in p_.loop_indices:
            vi=me.loops[li].vertex_index; i=vi//2; ul.data[li].uv=(vi%2,1-(out-out*i/n)/L)
    M=mat('pap',(.97,.965,.95),.7); 
    if tex:
        nt=M.node_tree; im=nt.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(tex); nt.links.new(im.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    o=add(me,'pp',M,R); sm=o.modifiers.new('s','SOLIDIFY'); sm.thickness=.008
# name: (fn, rotation xyz degrees, ortho scale, centre z)
O={'whisk':(whisk,(12,38,0),4.4,-.1),'pin':(pin,(20,58,10),5,0),'cake':(cake,(24,0,20),3.6,.25),'timer':(timer,(18,-10,10),2.7,.1),'cupcake':(cupcake,(14,10,0),3.3,.5),'bowl':(bowl,(30,-6,0),4.3,.6),
 'wheel':(wheel,(8,-6,38),3.9,0),'spanner':(spanner,(62,0,-32),5,0),'cog':(cog,(64,18,0),3.5,0),'oilcan':(oilcan,(10,-4,0),4.4,.35),'bottle':(bottle,(14,18,0),4.1,.15),'ulock':(ulock,(8,-16,24),3.8,0),
 'clock':(clock,(4,8,22),4.0,.2),'lamp':(lamp,(6,0,-16),4.3,0),'keys':(keys,(6,-8,14),4.3,-.2),
 'jar':(jar,(22,-8,0),3.1,.1),'bell':(bell,(24,14,10),3.4,.1),'pump':(pump,(14,40,0),4.7,.35)}
def still(name,size,samp,out):
    fn,rot,sc,cz=O[name]; reset(); R=empty(); fn(R)
    R.matrix_world=Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X')@Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Translation((0,0,-cz))
    lights(); cam((0,-14,0),(0,0,0),ortho=sc*1.12)
    s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=size; s.cycles.samples=samp; s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    n,size,samp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); out=os.path.abspath(sys.argv[4] if len(sys.argv)>4 else 'obj'); os.makedirs(out,exist_ok=True)
    for k in (O if n=='all' else n.split(',')): still(k,size,samp,out)
