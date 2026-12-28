"""objects.py <outdir> [frames] [names,comma]: renders small toy objects as transparent PNG turn sequences.
Everything is modelled here from simple shapes. Front of every object faces -Y, Z is up, each fits in about 2 units."""
import bpy, sys, os, math
from math import sin, cos, pi, radians as R
from mathutils import Vector
OUT=sys.argv[1]; NF=int(sys.argv[2]) if len(sys.argv)>2 else 24; ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
SIZE=int(os.environ.get('SIZE',512)); SPP=int(os.environ.get('SPP',40))
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; COL=S.collection
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
PAL=dict(blue='#1766ff',sky='#7db4ff',navy='#16264f',yel='#ffc629',cor='#ff6a4d',pink='#ff9ec4',grn='#2fb573',lime='#a7dd5a',crm='#fff0d6',wood='#d79a5b',brn='#8a5230',wht='#ffffff',lil='#b79cff',blk='#23262f',gry='#aab4c6',red='#ee3f46',org='#ff9330',teal='#27b8b8',gold='#ffbf3a')
MC={}
def M(c,rough=.34,metal=0,glass=False):
    k=(c,rough,metal,glass)
    if k in MC: return MC[k]
    m=bpy.data.materials.new(c); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(PAL.get(c,c)); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.18
    b.inputs['Subsurface Weight'].default_value=0
    MC[k]=m; return m
CUR=None
def add(o,c,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),**k):
    COL.objects.link(o) if o.name not in COL.objects else None
    o.location=loc; o.rotation_euler=[R(a) for a in rot]; o.scale=sc
    if c: o.data.materials.clear(); o.data.materials.append(M(c,**k))
    o.parent=CUR; return o
def ops(f,**k): f(**k); o=bpy.context.object; return o
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
    return o
def bev(o,w,seg=5):
    m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=R(40); smooth(o); return o
def box(w,d,h,c,loc=(0,0,0),rot=(0,0,0),r=.08,**k):
    o=ops(bpy.ops.mesh.primitive_cube_add,size=1); o.data.transform(__import__('mathutils').Matrix.Diagonal((w,d,h,1))); return add(bev(o,min(r,.49*min(w,d,h))),c,loc,rot,**k)
def cyl(r,h,c,loc=(0,0,0),rot=(0,0,0),r2=None,b=.05,**k):
    o=ops(bpy.ops.mesh.primitive_cone_add,vertices=64,radius1=r,radius2=r if r2 is None else r2,depth=h); return add(bev(o,b),c,loc,rot,**k)
def sph(r,c,loc=(0,0,0),sc=(1,1,1),rot=(0,0,0),**k):
    o=ops(bpy.ops.mesh.primitive_uv_sphere_add,segments=48,ring_count=24,radius=r); return add(smooth(o),c,loc,rot,sc,**k)
def tor(R_,r,c,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),**k):
    o=ops(bpy.ops.mesh.primitive_torus_add,major_radius=R_,minor_radius=r,major_segments=64,minor_segments=20); return add(smooth(o),c,loc,rot,sc,**k)
def tube(pts,r,c,loc=(0,0,0),rot=(0,0,0),cyc=False,poly=False,**k):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=6; cu.use_fill_caps=True
    if poly: s=cu.splines.new('POLY'); s.points.add(len(pts)-1); [setattr(s.points[i],'co',(*p,1)) for i,p in enumerate(pts)]
    else:
        s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
        for i,p in enumerate(pts): b=s.bezier_points[i]; b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    s.use_cyclic_u=cyc; o=add(bpy.data.objects.new('t',cu),c,loc,rot,**k)
    if not cyc:
        for p in (pts[0],pts[-1]):
            q=sph(r,c,(0,0,0),**k); q.parent=o; q.location=p
    return o
def ext(pts,d,c,loc=(0,0,0),rot=(0,0,0),b=.06,holes=(),rnd=0,**k):
    """2D shape in the x-z plane, thickness d along y, soft edges"""
    cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(.001,d/2-b); cu.bevel_depth=b; cu.bevel_resolution=5; cu.offset=-b
    for P in [pts,*holes]:
        s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=(p[0],p[1],0,1)
    o=add(bpy.data.objects.new('e',cu),c,loc,(rot[0]+90,rot[1],rot[2]),**k); return o
def rnd(P,r=.12,n=7):
    out=[]
    for i,p in enumerate(P):
        p=Vector(p); a=Vector(P[i-1])-p; b=Vector(P[(i+1)%len(P)])-p; q=min(r,a.length*.48,b.length*.48); A=p+a.normalized()*q; B=p+b.normalized()*q
        for j in range(n+1): u=j/n; v=(1-u)**2*A+2*u*(1-u)*p+u*u*B; out.append((v.x,v.y))
    return out
def rr(w,h,r): return rnd([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r)
def circ(r,n=48,x=0,y=0): return [(x+r*cos(i/n*2*pi),y+r*sin(i/n*2*pi)) for i in range(n)]
def star(n,a,b,r=.1,o=pi/2): return rnd([((a if i%2==0 else b)*cos(o+i*pi/n),(a if i%2==0 else b)*sin(o+i*pi/n)) for i in range(2*n)],r)
def play(s,c,loc,d=.12): return ext(rnd([(-.45*s,-.52*s),(.55*s,0),(-.45*s,.52*s)],.16*s),d,c,loc,b=min(.045,.12*s))
def dot(r,c,loc,d=.08): return cyl(r,d,c,loc,(90,0,0),b=.02)
def heart(s): 
    P=[]
    for i in range(60): a=i/60*2*pi; P.append((s*.062*16*sin(a)**3,s*.062*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)+1.5)))
    return P
def arc(r,a,b,n=14,y=0,z0=0): return [(r*cos(R(a+(b-a)*i/n)),y,z0+r*sin(R(a+(b-a)*i/n))) for i in range(n+1)]
O={}
def ob(f): O[f.__name__]=f; return f
@ob
def video_camera():
    box(1.25,.7,.85,'blue',(-.15,0,-.15),r=.16); ext(rnd([(.5,-.12),(.95,-.42),(.95,.22),(.5,-.05+.0)],.06),.5,'navy',(0,0,-.05)); tor(.34,.12,'navy',(-.48,0,.6),(90,0,0)); tor(.27,.12,'navy',(.2,0,.55),(90,0,0)); cyl(.3,.3,'sky',(-.48,0,.6),(90,0,0)); cyl(.23,.3,'sky',(.2,0,.55),(90,0,0)); dot(.09,'red',(-.55,-.36,.05)); box(.5,.06,.12,'wht',(-.2,-.35,-.3),r=.03)
@ob
def clapper():
    box(1.6,.22,1.05,'blk',(0,0,-.25),r=.1); 
    o=box(1.6,.22,.28,'blk',(-.02,0,.55),(0,-14,0),r=.06)
    for i in range(4): ext([(-.12,-.13),(.06,-.13),(.16,.13),(-.02,.13)],.25,'wht',(-.6+.4*i,0,.41+.1*i),(0,-14,0),b=.01)
    play(.5,'yel',(0,-.13,-.25))
@ob
def mic():
    cyl(.26,.95,'navy',(0,0,-.5),r2=.17); sph(.45,'gry',(0,0,.35),rough=.5,metal=.3); tor(.44,.07,'yel',(0,0,.22)); 
    for a in (-30,0,30): tor(.45,.018,'blk',(0,0,.35),(90,0,a+15))
    for z in (.12,.38,.6): tor((.2025-(z-.35)**2)**.5,.018,'blk',(0,0,z))
@ob
def headphones():
    tube(arc(.72,0,180,12,z0=.05),.1,'cor'); 
    for s in (-1,1): cyl(.36,.3,'cor',(s*.72,0,-.25),(0,90,0),b=.1); cyl(.33,.2,'blk',(s*.53,0,-.25),(0,90,0),b=.09)
@ob
def bulb():
    sph(.62,'yel',(0,0,.28),rough=.15); cyl(.4,.42,'yel',(0,0,-.28),r2=.5,rough=.15,rot=(0,0,0)); 
    for i in range(3): tor(.3,.075,'gry',(0,0,-.5-.13*i),metal=.6)
    sph(.2,'navy',(0,0,-.88),(1,1,.6))
@ob
def magnifier():
    tor(.55,.12,'navy',(-.2,0,.25),(90,0,0)); cyl(.5,.08,'sky',(-.2,0,.25),(90,0,0),rough=.08); tube([(.22,0,-.17),(.75,0,-.7)],.13,'yel',poly=True); tube([(-.5,-.06,.35),(-.42,-.06,.5),(-.25,-.06,.6)],.035,'wht')
@ob
def bubble():
    ext(rr(1.7,1.15,.4),.4,'blue',(0,0,.12),b=.12); ext(rnd([(-.5,-.3),(-.6,-.85),(0,-.4)],.05),.3,'blue',b=.08)
    for x in (-.4,0,.4): sph(.13,'wht',(x,-.22,.12))
@ob
def envelope():
    box(1.7,.2,1.1,'crm',r=.09); ext(rnd([(-.82,.5),(.82,.5),(0,-.12)],.1),.1,'#ffe0ae',(0,-.12,0),b=.03); ext(heart(.22)[2:-1],.1,'red',(0,-.2,-.02),b=.012)
@ob
def notebook():
    box(1.2,.24,1.6,'grn',r=.09); box(1.12,.2,1.52,'wht',(.05,.03,0),r=.04); box(.09,.27,1.61,'yel',(.38,-.005,0),r=.03); ext(rr(.5,.32,.06),.05,'crm',(-.12,-.13,.35),b=.02)
@ob
def pencil():
    cyl(.17,1.3,'yel',(0,0,.05),(0,0,0),b=.02); cyl(.17,.34,'crm',(0,0,-.77),(180,0,0),r2=.05,b=.005); cyl(.07,.13,'navy',(0,0,-.95),(180,0,0),r2=.01,b=.003); cyl(.18,.16,'gry',(0,0,.76),metal=.7); cyl(.17,.2,'pink',(0,0,.93),b=.07); CUR.rotation_mode='XYZ'
@ob
def mug():
    cyl(.55,1.05,'cor',(-.12,0,0),b=.1); cyl(.47,.05,'brn',(-.12,0,.51),b=.01); tor(.55-.06,.06,'cor',(-.12,0,.52)); tor(.3,.095,'cor',(.5,0,0),(90,0,0)); 
@ob
def clock():
    cyl(.75,.32,'lil',(0,0,.05),(90,0,0),b=.12); cyl(.6,.34,'wht',(0,-.01,.05),(90,0,0),b=.02); tube([(0,-.2,.05),(0,-.2,.45)],.045,'navy',poly=True); tube([(0,-.2,.05),(.28,-.2,-.08)],.045,'navy',poly=True); dot(.08,'cor',(0,-.23,.05)); 
    for s in(-1,1): sph(.2,'yel',(s*.45,0,.8),(1,1,.75),(0,s*32,0)); tube([(s*.4,0,-.6),(s*.55,0,-.85)],.07,'yel',poly=True)
@ob
def calendar():
    box(1.35,.26,1.3,'wht',(0,0,-.05),r=.12); box(1.36,.27,.38,'red',(0,0,.5),r=.12); 
    for x in(-.35,.35): tube([(x,-.1,.62),(x,-.1,.85)],.055,'navy',poly=True)
    for i in range(4):
        for j in range(3): box(.17,.05,.17,'blue' if (i,j)==(2,1) else '#dbe3f2',(-.42+.28*i,-.14,.12-.25*j),r=.02)
@ob
def cactus():
    cyl(.38,.5,'org',(0,0,-.65),(180,0,0),r2=.5,b=.05); cyl(.5,.14,'org',(0,0,-.4)); 
    tube([(0,0,-.3),(0,0,.62)],.26,'grn',poly=True); tube([(.1,0,-.05),(.52,0,.0),(.56,0,.35)],.13,'grn'); tube([(-.1,0,.12),(-.48,0,.18),(-.52,0,.5)],.12,'grn'); 
    for i in range(5): sph(.09,'pink',(.1*cos(i*1.257),.1*sin(i*1.257)-.03,.9))
@ob
def rocket():
    sph(.42,'wht',(0,0,.1),(1,1,2)); sph(.425,'red',(0,0,.105),(1,1,2)); 
    cut=box(2,2,2,None,(0,0,-.55),r=.001); cut.hide_render=True; m=[o for o in COL.objects if o.type=='MESH'][-2].modifiers.new('c','BOOLEAN'); m.object=cut; m.operation='DIFFERENCE'
    dot(.2,'navy',(0,-.4,.2)); dot(.14,'sky',(0,-.43,.2)); 
    for a in (0,120,240): ext(rnd([(.3,-.15),(.72,-.6),(.72,-.85),(.25,-.55)],.08),.12,'blue',(0,0,0),(0,0,a-90+30),b=.04)
    cyl(.2,.4,'org',(0,0,-.92),(180,0,0),r2=.02,b=.02)
@ob
def trophy():
    cyl(.28,.75,'gold',(0,0,.35),r2=.55,metal=.75,rough=.2); tor(.53,.05,'gold',(0,0,.72),metal=.75,rough=.2); 
    for s in(-1,1): tor(.24,.06,'gold',(s*.58,0,.42),(90,0,0),metal=.75,rough=.2)
    cyl(.09,.4,'gold',(0,0,-.2),metal=.75,rough=.2); cyl(.36,.12,'gold',(0,0,-.4),metal=.75,rough=.2); box(.85,.65,.35,'navy',(0,0,-.65)); ext(star(5,.2,.1,.03),.08,'wht',(0,-.5,.42),(-14,0,0),b=.02)
@ob
def gift():
    box(1.15,1.15,.9,'pink',(0,0,-.3),r=.07); box(1.27,1.27,.28,'pink',(0,0,.22),r=.07); box(.24,1.17,.91,'blue',(0,0,-.3),r=.03); box(1.17,.24,.91,'blue',(0,0,-.3),r=.03); box(.24,1.29,.29,'blue',(0,0,.22),r=.03); box(1.29,.24,.29,'blue',(0,0,.22),r=.03)
    for s in(-1,1): tor(.22,.085,'blue',(s*.24,0,.54),(90,s*25,0),(1.15,.8,1))
@ob
def key():
    tor(.38,.13,'gold',(0,0,.5),(90,0,0),metal=.6,rough=.25); tube([(0,0,.15),(0,0,-.85)],.11,'gold',poly=True,metal=.6,rough=.25); box(.36,.18,.15,'gold',(.22,0,-.5),r=.04,metal=.6,rough=.25); box(.28,.18,.15,'gold',(.2,0,-.76),r=.04,metal=.6,rough=.25)
@ob
def padlock():
    tube([(-.36,0,0),(-.36,0,.45),(0,0,.8),(.36,0,.45),(.36,0,0)],.1,'gry',metal=.7); box(1.15,.5,.95,'teal',(0,0,-.35),r=.16); dot(.13,'navy',(0,-.26,-.27)); box(.1,.06,.3,'navy',(0,-.26,-.45),r=.03)
@ob
def paper_plane():
    def tri(a,b,c,col):
        me=bpy.data.meshes.new('p'); me.from_pydata([a,b,c],[],[(0,1,2)]); o=add(bpy.data.objects.new('p',me),col); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.035; m.offset=0
    n=(.95,-.2,.6); tri(n,(-.95,-.35,.15),(-.35,-.1,-.12),'wht'); tri(n,(-.35,-.1,-.12),(-.12,.1,-.28),'sky'); tri(n,(-.12,.1,-.28),(.35,.35,-.75),'wht'); tri(n,(-.35,-.1,-.12),(-.42,.05,-.7),'blue')
@ob
def books():
    for i,(c,w,x) in enumerate([('blue',1.5,0),('yel',1.35,.05),('cor',1.45,-.05)]):
        z=-.5+.4*i; box(w,1.05,.34,c,(x,0,z),(0,0,[4,-6,8][i]),r=.06); box(w-.06,1.02,.22,'crm',(x+.05,-.04,z),(0,0,[4,-6,8][i]),r=.02)
@ob
def donut():
    tor(.55,.3,'wood',(0,0,0),(70,0,0)); tor(.55,.29,'pink',(0,-.07,.03),(70,0,0),(1.0,1.0,.98)); 
    import random; g=random.Random(3)
    for i in range(22):
        a=i/22*2*pi+g.random()*.2; q=R(70); rr_=.55+g.uniform(-.13,.13); x,y,z=rr_*cos(a),rr_*sin(a),.285*math.sqrt(max(0,1-((rr_-.55)/.29)**2))
        Y=y*cos(q)-z*sin(q)-.07; Z=y*sin(q)+z*cos(q)+.03; b=box(.13,.05,.05,['blue','yel','wht','grn'][i%4],(x,Y,Z),(70,g.random()*180,0),r=.02)
@ob
def icecream():
    cyl(.42,1.0,'wood',(0,0,-.45),(180,0,0),r2=.04,b=.03); tor(.4,.07,'wood',(0,0,.05)); sph(.45,'pink',(0,0,.25)); sph(.38,'crm',(0,0,.68)); sph(.12,'red',(.05,-.05,1.08))
@ob
def mushroom():
    cyl(.32,.8,'crm',(0,0,-.45),r2=.24,b=.1); sph(.75,'red',(0,0,.05),(1,1,.95)); m=COL.objects[-1]
    c=box(3,3,1.5,None,(0,0,-.85),r=.001); c.hide_render=True; b=m.modifiers.new('c','BOOLEAN'); b.object=c; cyl(.72,.06,'crm',(0,0,-.09),b=.02)
    for x,y,z,r in((-.3,-.52,.35,.13),(.25,-.6,.2,.1),(.05,-.35,.62,.13),(.5,-.35,.4,.1),(-.6,-.2,.33,.08)): sph(r,'wht',(x,y,z),(1,1,1))
@ob
def umbrella():
    sph(.85,'yel',(0,0,.1),(1,1,.85)); m=COL.objects[-1]; c=box(3,3,1.5,None,(0,0,-.65),r=.001); c.hide_render=True; b=m.modifiers.new('c','BOOLEAN'); b.object=c
    for a in range(0,360,60): tube([(.86*cos(R(a+t))*cos(R(e)),.86*sin(R(a+t))*cos(R(e)),.1+.735*sin(R(e))) for e,t in((2,0),(30,0),(60,0),(88,0))],.02,'org')
    tube([(0,0,.2),(0,0,-.75),(.12,0,-.9),(.25,0,-.78)],.05,'navy'); sph(.08,'navy',(0,0,.88))
@ob
def bell():
    P=cyl(.6,.95,'gold',(0,0,.0),r2=.32,b=.12,rough=.25); sph(.36,'gold',(0,0,.42),rough=.25); tor(.6,.1,'gold',(0,0,-.46),rough=.25); sph(.16,'navy',(0,0,-.62)); tor(.11,.05,'navy',(0,0,.85),(90,0,0)); sph(.2,'red',(.5,-.35,.45))
@ob
def palette():
    ext([(p[0]*1.0,p[1]*.8) for p in circ(.95,60)],.18,'wood',b=.05,holes=[circ(.16,24,.45,-.3)])
    for x,z,c in((-.55,.2,'red'),(-.2,.47,'yel'),(.25,.45,'blue'),(.6,.15,'grn'),(-.5,-.25,'lil')): sph(.16,c,(x,-.1,z),(1,.6,1))
@ob
def film_reel():
    for y in(-.16,.16): ext(circ(.85,64),.08,'gry',(0,y,0),b=.025,holes=[circ(.2,28,.47*cos(R(a)),.47*sin(R(a))) for a in range(18,378,72)],metal=.5)
    cyl(.62,.3,'blk',(0,0,0),(90,0,0)); dot(.12,'red',(0,-.22,0))
@ob
def lamp():
    cyl(.42,.1,'blue',(0,0,-.85)); tube([(0,0,-.8),(-.35,0,-.1),(.12,0,.5)],.06,'gry',poly=True,metal=.6); cyl(.42,.5,'blue',(.32,0,.5),(0,-55,0),r2=.16,b=.04); sph(.22,'yel',(.48,0,.4),rough=.2); sph(.09,'yel',(-.35,0,-.1))
@ob
def laptop():
    box(1.6,1.0,.1,'gry',(0,0,-.5),r=.04,metal=.4); box(1.3,.45,.03,'blk',(0,.12,-.445),r=.01); box(1.6,.09,1.05,'gry',(0,.55,.02),(-12,0,0),r=.04,metal=.4); box(1.46,.03,.9,'blue',(0,.49,.03),(-12,0,0),r=.01); play(.45,'wht',(0,.46,.03),.06)
@ob
def phone():
    box(.9,.16,1.75,'navy',r=.12); box(.79,.03,1.62,'sky',(0,-.08,0),r=.01); ext(rr(.6,.42,.08),.06,'wht',(0,-.11,.4),b=.015); play(.25,'red',(0,-.15,.4),.04)
    for i in range(3): ext(rr(.6-.15*(i==2),.09,.04),.04,'wht',(-.075*(i==2),-.11,.02-.17*i),b=.01)
    ext(rr(.4,.17,.08),.05,'blue',(0,-.11,-.58),b=.015)
@ob
def globe():
    sph(.62,'blue',(0,0,.15)); 
    for x,y,z,s in((-.3,-.45,.4,(.3,.12,.22)),(.25,-.55,.15,(.2,.1,.3)),(-.2,-.55,-.1,(.17,.1,.2)),(.45,-.2,.5,(.2,.2,.14))): sph(1,'grn',(x,y,z),s)
    tube(arc(.78,-75,75,12,z0=.15),.05,'gold',metal=.6); tube([(.0,0,-.62),(0,0,-.8)],.06,'gold',poly=True,metal=.6); cyl(.4,.12,'wood',(0,0,-.85))
@ob
def bars():
    for i,(h,c) in enumerate([(.55,'sky'),(.95,'blue'),(1.5,'yel')]): box(.42,.42,h,c,(-.52+.52*i,0,-.75+h/2),r=.08)
@ob
def heart3():
    ext([p for i,p in enumerate(heart(.92)) if 2<=i<=58 and not 27<=i<=33],.5,'red',(0,0,-.05),b=.1)
@ob
def coin():
    cyl(.8,.2,'gold',(0,0,0),(90,0,0),metal=.6,rough=.25); tor(.68,.05,'gold',(0,-.1,0),(90,0,0),metal=.6,rough=.25); ext(star(5,.42,.2,.06),.1,'gold',(0,-.12,0),b=.03,metal=.6,rough=.2)
@ob
def star3():
    ext(star(5,1.02,.56,.26),.42,'yel',(0,0,-.05),b=.08)
@ob
def cloud():
    for x,z,r in((-.55,-.15,.36),(-.12,.12,.5),(.42,.02,.4),(.75,-.2,.28)): sph(r,'wht',(x,0,z))
    box(1.6,.5,.36,'wht',(.08,0,-.33),r=.18); 
    for x in(-.4,.1,.55): tube([(x,-.1,-.65),(x-.05,-.1,-.82)],.05,'blue',poly=True)
@ob
def dice():
    box(1.15,1.15,1.15,'wht',r=.2); 
    for x,z in((-.28,.28),(.28,.28),(0,0),(-.28,-.28),(.28,-.28)): sph(.1,'blue',(x,-.56,z),(1,.35,1))
    for x,y in((-.25,-.25),(.25,.25)): sph(.1,'blue',(x,y,.56),(1,1,.35))
    for y,z in((-.25,.25),(0,0),(.25,-.25)): sph(.1,'blue',(.56,y,z),(.35,1,1)); sph(.1,'blue',(-.56,y,z),(.35,1,1))
@ob
def ball():
    sph(.8,'wht'); 
    for i,c in enumerate(['blue','yel','red']): 
        o=ops(bpy.ops.mesh.primitive_uv_sphere_add,segments=48,ring_count=24,radius=.806); me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me)
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not (i*120<=math.degrees(math.atan2(f.calc_center_median().y,f.calc_center_median().x))%360<i*120+60)],context='FACES'); bm.to_mesh(me); add(smooth(o),c,(0,0,0),(25,20,0))
    cyl(.16,.06,'wht',(.27,-.36*.0-.33,.7),(25,20,0),b=.02)
@ob
def sneaker():
    ext(rnd([(-.9,-.45),(.85,-.45),(.95,-.25),(-.9,-.22)],.1),.62,'wht',b=.09); ext(rnd([(-.85,-.28),(.88,-.28),(.8,-.02),(.25,.12),(-.12,.5),(-.8,.55)],.16),.56,'blue',b=.13); ext(rnd([(-.65,.5),(-.18,.5),(-.18,.62),(-.65,.62)],.05),.4,'navy',b=.05)
    for i in range(3): tube([(-.02+.16*i,-.28,.27-.1*i),(.13+.16*i,0,.42-.1*i),(-.02+.16*i,.28,.27-.1*i)],.035,'wht')
    ext(rnd([(-.6,-.1),(.1,-.15),(.05,-.02),(-.55,.12)],.04),.05,'yel',(0,-.29,0),b=.02)
@ob
def avocado():
    P=[(.55*cos(a)*(1-.28*max(0,sin(a))),.62*sin(a)*(1.25 if sin(a)>0 else .8)-.1) for a in[i/60*2*pi for i in range(60)]]
    ext([(1.25*x,1.25*y) for x,y in P],.5,'#2f6b3a',b=.2); ext([(1.08*x,1.08*y) for x,y in P],.1,'#d9e87a',(0,-.24,0),b=.04); sph(.3,'brn',(0,-.26,-.22),(1,.8,1),rough=.2)
@ob
def boat():
    ext(rnd([(-.9,-.35),(.9,-.35),(.55,-.8),(-.6,-.8)],.1),.5,'red',b=.1); tube([(0,0,-.35),(0,0,.9)],.05,'wood',poly=True); ext(rnd([(.08,-.2),(.75,-.2),(.08,.85)],.06),.08,'wht',b=.03); ext(rnd([(-.08,-.2),(-.6,-.2),(-.08,.6)],.06),.08,'sky',b=.03)
@ob
def camera():
    box(1.5,.6,1.0,'crm',(0,0,-.1),r=.16); box(1.51,.61,.45,'cor',(0,0,-.17),r=.05); box(.55,.5,.25,'crm',(0,0,.47),r=.08); cyl(.42,.4,'blk',(0,-.4,-.12),(90,0,0)); cyl(.3,.42,'navy',(0,-.42,-.12),(90,0,0),b=.02); sph(.22,'sky',(0,-.55,-.12),(1,.5,1),rough=.08); cyl(.13,.12,'red',(.5,0,.44)); dot(.09,'yel',(-.52,-.31,.22))
@ob
def megaphone():
    cyl(.6,1.0,'blue',(.15,0,.15),(0,-90,0),r2=.2,b=.04); tor(.58,.08,'wht',(.65,0,.15),(0,90,0)); cyl(.5,.05,'sky',(.63,0,.15),(0,90,0)); cyl(.24,.3,'wht',(-.45,0,.15),(0,90,0),b=.08); box(.18,.2,.55,'navy',(-.15,0,-.4),(0,12,0),r=.07)
@ob
def telly():
    box(1.5,.7,1.15,'org',(0,0,-.05),r=.2); ext(rr(1.0,.8,.18),.1,'blk',(-.17,-.33,-.05),b=.04); ext(rr(.86,.66,.14),.1,'sky',(-.17,-.36,-.05),b=.03); play(.36,'wht',(-.2,-.43,-.05),.06)
    for z in(.2,-.08): dot(.09,'crm',(.54,-.37,z)); 
    for s in(-1,1): tube([(0,0,.5),(s*.4,0,.98)],.04,'gry',poly=True,metal=.5); sph(.08,'yel',(s*.4,0,.98)); tube([(s*.45,0,-.6),(s*.52,0,-.82)],.07,'brn',poly=True)
@ob
def flower():
    for i in range(6): a=i*pi/3; sph(.3,'lil',(.42*cos(a),0,.35+.42*sin(a)),(1,.5,1))
    sph(.27,'yel',(0,-.1,.35),(1,.7,1)); tube([(0,0,-.1),(.06,.05,-.55),(0,.05,-.95)],.06,'grn'); sph(.25,'grn',(.25,.05,-.6),(1,.3,.5),(0,-30,0))
@ob
def scissors():
    for s in(-1,1): tor(.26,.09,'cor',(s*.33,0,-.6),(90,0,0)); ext(rnd([(-.1,-.55),(.1,-.55),(.09,.55),(0,.95),(-.1,.6)],.05),.09,'gry',(s*-.13,s*.05,.2),(0,s*-16,0),b=.03,metal=.7,rough=.25)
    dot(.09,'navy',(0,-.12,.02))
@ob
def pin():
    sph(.55,'red',(0,0,.35)); cyl(.5,.95,'red',(0,0,-.32),(180,0,0),r2=.05,b=.03); sph(.24,'wht',(0,-.42,.38),(1,.6,1))
@ob
def gamepad():
    ext(rnd([(-.75,.42),(.75,.42),(1.0,-.3),(.75,-.6),(.4,-.25),(-.4,-.25),(-.75,-.6),(-1.0,-.3)],.25),.45,'lil',b=.16); box(.36,.08,.12,'wht',(-.48,-.23,.1),r=.03); box(.12,.08,.36,'wht',(-.48,-.23,.1),r=.03)
    for x,z,c in((.36,.1,'yel'),(.6,.1,'cor'),(.48,.22,'grn'),(.48,-.02,'blue')): dot(.08,c,(x,-.24,z))
@ob
def lighthouse():
    for i in range(4): r=.46-.055*i; cyl(r,.34,['wht','red'][i%2],(0,0,-.75+.34*i),r2=r-.055,b=.01)
    cyl(.34,.08,'navy',(0,0,.5)); cyl(.2,.28,'yel',(0,0,.66),rough=.15); cyl(.32,.3,'navy',(0,0,.92),r2=.03,b=.02)
YAW=dict(pencil=0,paper_plane=8); TILT=dict(pencil=38,mic=28,key=30,scissors=-18,rocket=24,magnifier=0,icecream=14,umbrella=16)
def main():
    global CUR
    S.render.engine='CYCLES'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH',4)); S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.film_transparent=True
    S.render.resolution_x=S.render.resolution_y=SIZE; S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.78,.86,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.62
    def area(loc,e,s,c=(1,1,1)):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('a',l); COL.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.2,-4.5,5.5),330,2.6,(1,.97,.92)); area((4.5,-2.5,1.5),70,3); area((1,4,4),160,3)
    cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); COL.objects.link(co); co.location=(0,-7.2,2.5); co.rotation_euler=(Vector((0,0,0))-co.location).to_track_quat('-Z','Y').to_euler(); S.camera=co
    base=set(COL.objects); os.makedirs(OUT,exist_ok=True)
    for n,f in O.items():
        if ONLY and n not in ONLY: continue
        top=bpy.data.objects.new('top',None); COL.objects.link(top); CUR=bpy.data.objects.new('g',None); COL.objects.link(CUR); CUR.parent=top; CUR.rotation_euler=(0,R(TILT.get(n,0)),0); f()
        for i in range(NF):
            u=i/(NF-1) if NF>1 else .3
            top.rotation_euler=(0,0,R(YAW.get(n,-4)+L(-34,34,u))); S.render.filepath=f'{OUT}/{n}_{i:02d}.png'
            if not os.path.exists(S.render.filepath): bpy.ops.render.render(write_still=True)
        for o in [o for o in COL.objects if o not in base]: bpy.data.objects.remove(o,do_unlink=True)
        print('DONE',n,flush=True)
L=lambda a,b,u:a+(b-a)*u
main()
