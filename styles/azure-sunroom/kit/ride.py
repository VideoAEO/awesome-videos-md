"""The toy cable car crossing a sunny room.  python ride.py <shot> <outdir> [frame,frame,...] [scale]"""
import bpy, bmesh, sys, os, math
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); shot,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
FPS=30
SHOTS={ # seconds, cable (x0,z0,x1,z1,sag), car x at start/end, camera from/to, target from/to, lens, sun turn
 'climb':dict(s=3.3,cable=(-9,1.2,9,8.6,.9),car=(-2.0,1.3),cam=((-.2,-13,2.5),(1.5,-12.4,3.3)),tgt=((.3,0,3.15),(2.2,0,3.95)),lens=40,cars=(0,-3.6,-7.2)),
 'close':dict(s=2.6,cable=(-9,5.2,9,7.4,1.0),car=(.1,1.9),cam=((-.6,-8.2,3.3),(.9,-8.9,3.5)),tgt=((.35,0,3.75),(1.5,0,4.05)),lens=40,cars=(0,-3.7)),
 'down':dict(s=3.0,cable=(-10,9.4,10,2.4,.8),car=(-2.9,.2),cam=((5.6,-10.8,5.0),(6.4,-10.4,4.4)),tgt=((-.4,0,4.5),(.8,0,4.0)),lens=36,cars=(0,-3.9,3.9)),
 'home':dict(s=3.8,cable=(-11,4.6,9,4.15,.5),car=(-4.6,.9),cam=((.3,-10.8,2.6),(.3,-10.5,2.6)),tgt=((.3,0,2.62),(.3,0,2.62)),lens=31,cars=(0,-3.9)),
}
S=SHOTS[shot]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [((v+.055)/1.055)**2.4 if v>.04 else v/12.92 for v in c]+[1]
def mat(n,col,rough=.5,sss=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.12,.07,.05)
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12
    return m
def img_mat(n,f,scale=1,emit=0,rough=.4):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/{f}')
    if emit:
        e=nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=emit; nt.links.new(t.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    else:
        c=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3
        nt.links.new(c.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
        b.inputs['Coat Weight'].default_value=.25; b.inputs['Coat Roughness'].default_value=.18
    return m
SHELL=mat('shell','#f1ece6',.46,.12); GREY=mat('grey','#a9a59f',.42); DARK=mat('dark','#4b4a4c',.5); WOOD=mat('wood','#94602f',.5); WOOD2=mat('wood2','#805026',.55)
BLUE=mat('blue','#1f5fe6',.3,0,.5); SUN=mat('sun','#ffb300',.3,0,.5); CORAL=mat('coral','#ff4a2a',.3,0,.5); CREAM=mat('cream','#fff6e4',.35,0,.4)
LEAF=mat('leaf','#4f8a35',.45)
def obj(n,me,m,parent=None,smooth=True):
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); o.parent=parent
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def bevel(o,w,seg=4,ang=40):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(ang); return o
def box(n,size,loc,m,bv=.05,parent=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    me=bpy.data.meshes.new(n); bm.to_mesh(me); o=obj(n,me,m,parent); o.location=loc; return bevel(o,bv,3)
def cyl(n,r,h,loc,m,axis='Z',bv=.03,parent=None,seg=48):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h); me=bpy.data.meshes.new(n); bm.to_mesh(me); o=obj(n,me,m,parent); o.location=loc
    if axis=='Y': o.rotation_euler=(math.pi/2,0,0)
    if axis=='X': o.rotation_euler=(0,math.pi/2,0)
    return bevel(o,bv,3)
def prism(n,pts,y0,y1,m,bv,parent=None,seg=5):
    bm=bmesh.new(); a=[bm.verts.new((x,y0,z)) for x,z in pts]; b=[bm.verts.new((x,y1,z)) for x,z in pts]; k=len(pts)
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(k): bm.faces.new((a[i],b[i],b[(i+1)%k],a[(i+1)%k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); return bevel(obj(n,me,m,parent),bv,seg,50)
def tube(n,pts,r,m,parent=None):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    c.materials.append(m); o=bpy.data.objects.new(n,c); sc.collection.objects.link(o); o.parent=parent; return o
def rrect(w,h,r,cx=0,cz=0,n=10):
    P=[]
    for sx,sz,a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); P.append((cx+sx*(w/2-r)+r*math.cos(a),cz+sz*(h/2-r)+r*math.sin(a)))
    return P
# ---- the car: a white tub under a basket handle, hanging from two wheels
def tub_profile(w,h,lip,inset=0):
    P=[]; n=26; a=w/2-inset; b=h-inset
    for i in range(n+1):
        t=math.pi*i/n; c,s=math.cos(t),math.sin(t); P.append((-a*math.copysign(abs(c)**.55,c),-b*abs(s)**.62))
    if inset: return P+[(a,2),(-a,2)]
    ss=lambda v:(lambda q:q*q*(3-2*q))(max(0,min(1,v)))
    for k in range(1,48):                                    # soft dip in the rim, higher at the tail
        u=k/48; x=a-2*a*u; edge=min(1,u/.05,(1-u)/.05); edge=1-(1-edge)**2
        P.append((x,(.03+lip*.62*(1-ss((u-.08)/.3))+lip*1.05*ss((u-.60)/.3))*edge))
    return P
def car(i,mark):
    e=bpy.data.objects.new(f'car{i}',None); sc.collection.objects.link(e)
    t=prism('tub',tub_profile(2.35,1.05,.55),-.72,.72,SHELL,.16,e,6)
    cut=prism('cut',tub_profile(2.35,1.05,.55,.2),-.5,.5,SHELL,.1,e,4); cut.hide_render=True; cut.display_type='WIRE'
    bo=t.modifiers.new('cut','BOOLEAN'); bo.object=cut; bo.operation='DIFFERENCE'; bo.solver='EXACT'; bevel(t,.03,2,55)
    h=[]                                                   # handle, from tail to nose, over the top
    for k in range(41):
        a=math.pi*k/40; h.append((-1.02*math.copysign(abs(math.cos(a))**.5,math.cos(a)),0,.15+1.75*math.sin(a)**.62))
    tube('handle',h,.075,SHELL,e)
    cyl('pin',.11,.34,(0,0,1.93),GREY,'Y',.03,e); box('hang',(.2,.16,.62),(0,0,2.22),SHELL,.06,e); box('bogie',(1.0,.2,.24),(0,0,2.55),SHELL,.09,e)
    for x in (-.36,.36):
        cyl('wh',.215,.16,(x,0,2.70),DARK,'Y',.04,e); cyl('hub',.10,.22,(x,0,2.70),SHELL,'Y',.03,e)
    for z in (-.38,): box('stripe',(1.2,1.47,.07),(.0,0,z),BLUE,.03,e)
    if mark:
        m=bpy.data.objects.new('mark',None); sc.collection.objects.link(m); m.parent=e; m.location=(-.05,0,.68); m.rotation_euler=(0,math.radians(-7),0)
        prism('tile',rrect(1.36,1.36,.36),-.2,.2,BLUE,.07,m)
        for w,x,z,c in ((.80,-.11,.33,SUN),(.80,.11,0,CREAM),(.50,-.26,-.33,CORAL)): prism('bar',rrect(w,.23,.11,x,z),-.28,0,c,.045,m)   # three staggered bookings
    return e
# ---- cable, posts
x0,z0,x1,z1,sag=S['cable']
def cz(x): u=(x-x0)/(x1-x0); return z0+(z1-z0)*u-sag*4*u*(1-u)
CAB=bpy.data.materials.new('cable'); CAB.use_nodes=True; nt=CAB.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin('#b4b0aa'); b.inputs['Roughness'].default_value=.38
geo=nt.nodes.new('ShaderNodeNewGeometry'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); val=nt.nodes.new('ShaderNodeValue'); sub=nt.nodes.new('ShaderNodeMath'); sub.operation='SUBTRACT'
rmp=nt.nodes.new('ShaderNodeMapRange'); rmp.interpolation_type='SMOOTHSTEP'; ab=nt.nodes.new('ShaderNodeMath'); ab.operation='ABSOLUTE'
nt.links.new(geo.outputs['Position'],sep.inputs[0]); nt.links.new(sep.outputs[0],sub.inputs[0]); nt.links.new(val.outputs[0],sub.inputs[1]); nt.links.new(sub.outputs[0],ab.inputs[0]); nt.links.new(ab.outputs[0],rmp.inputs['Value'])
rmp.inputs['From Min'].default_value=.7; rmp.inputs['From Max'].default_value=1.75; rmp.inputs['To Min'].default_value=1; rmp.inputs['To Max'].default_value=0
em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=lin('#0058ff'); em.inputs[1].default_value=2.6; mx=nt.nodes.new('ShaderNodeMixShader')
nt.links.new(rmp.outputs[0],mx.inputs[0]); nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
N=120
for dy,r in ((0,.075),): tube('cable',[(x0+(x1-x0)*i/N,dy,cz(x0+(x1-x0)*i/N)) for i in range(N+1)],r,CAB)
tube('cable2',[(x0+(x1-x0)*i/N,1.5,cz(x0+(x1-x0)*i/N)+.35) for i in range(N+1)],.05,GREY)
def post(x):
    y=1.05; top=cz(x)+.55
    cyl('post',.17,top+.2,(x,y,(top)/2),GREY); cyl('foot',.42,.16,(x,y,.08),GREY,bv=.05)
    for z in (top*.55,top-.7): cyl('collar',.225,.14,(x,y,z),GREY)
    box('arm',(.24,2.0,.2),(x,y-.32,top),GREY,.06); box('drop',(.16,.12,.5),(x,-.0+.16,top-.22),GREY,.04); box('clamp',(.62,.2,.12),(x,.08,cz(x)-.12),GREY,.05)
POSTS={'climb':(-5.6,4.7),'close':(-3.6,4.9),'down':(-6.8,3.4),'home':(-7.2,4.6)}[shot]
for p in POSTS: post(p)
# ---- the room
fl=box('floor',(100,40,.4),(0,6,-.2),img_mat('boards','boards.png',.11,rough=.33),.01)
WY=11.5
def window(cx,w=6.4,z0=1.6,h=10.5):
    for sx in (-1,1): box('jamb',(.55,.7,h+1),(cx+sx*w/2,WY,z0+h/2),WOOD,.08)
    box('sill',(w+1.4,1.6,.38),(cx,WY-.5,z0-.1),WOOD,.1); box('head',(w+1,.8,.6),(cx,WY,z0+h),WOOD,.08); box('mid',(.42,.5,h),(cx,WY,z0+h/2),WOOD,.06)
    for sx in (-1,1): box('mun',(.16,.26,h),(cx+sx*w/4,WY,z0+h/2),WOOD,.04)
    for k in (.36,.7): box('rail',(w,.26,.18),(cx,WY,z0+h*k),WOOD,.04)
for c in (-34.4,-24.8,-15.2,-5.6,4.0,13.6,23.2): window(c)
for c in (-39.2,-29.6,-20,-10.4,-.8,8.8,18.4): box('pier',(2.6,.6,14),(c,WY+.22,7),WOOD2,.05)
box('dado',(100,.6,1.7),(0,WY+.1,.75),WOOD2,.05); box('lintel',(100,.7,4),(0,WY,14.6),WOOD2,.05)
bpy.ops.mesh.primitive_plane_add(size=1,location=(3,34,8)); bk=bpy.context.object; bk.scale=(130,40,1); bk.rotation_euler=(math.pi/2,0,0); bk.data.materials.append(img_mat('garden','garden.png',emit=2.1)); bk.visible_shadow=False
# a leafy plant, soft at the edge of the room
def plant(cx,cy,cz_,n,seed):
    import random; R=random.Random(seed)
    for i in range(n):
        a=R.uniform(0,2*math.pi); L=R.uniform(1.0,1.9); P=[]
        for k in range(13):
            u=k/12; P.append((L*u,.34*L*math.sin(math.pi*u**.8)))
        bm=bmesh.new(); rows=[]
        for x,w in P:
            dz=-.35*L*(x/L)**2; rows.append([bm.verts.new((x,s*w,dz+.12*abs(s)*w)) for s in (-1,-.5,0,.5,1)])
        for r0,r1 in zip(rows,rows[1:]):
            for j in range(4): bm.faces.new((r0[j],r0[j+1],r1[j+1],r1[j]))
        me=bpy.data.meshes.new('lf'); bm.to_mesh(me); o=obj('lf',me,LEAF); o.location=(cx+.3*math.cos(a),cy+.3*math.sin(a),cz_+R.uniform(0,2.6)); o.rotation_euler=(R.uniform(-.4,.4),R.uniform(-1.0,.2),a)
if shot in('close','down'): plant(8.2 if shot=='close' else -8.5,6.0,3.2,34,3)
# ---- light: low warm sun through the panes, soft room fill
su=bpy.data.lights.new('sun','SUN'); su.energy=10; su.angle=math.radians(1.6); su.color=(1,.83,.62); so=bpy.data.objects.new('sun',su); sc.collection.objects.link(so)
d=Vector({'climb':(-.55,-1,-.62),'close':(-.5,-1,-.66),'down':(.62,-1,-.7),'home':(-.72,-1,-.62)}[shot]); so.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def area(loc,tgt,size,e,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-7,-11,11),(0,0,4),6,1300,(1,.94,.88)); area((9,-6,7),(0,0,4),6,420,(.9,.95,1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.93,.84,1); w.node_tree.nodes['Background'].inputs[1].default_value=.26
# ---- camera
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.lens=S['lens']; cd.dof.use_dof=True; cd.dof.aperture_fstop=.05
cars=[car(i,i==0) for i in range(len(S['cars']))]
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=20; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.08; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=1; cy.caustics_reflective=False
sc.render.use_persistent_data=True; sc.render.use_motion_blur=False
sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.render.resolution_percentage=int(sys.argv[4]) if len(sys.argv)>4 else 100
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=97
n=int(round(S['s']*FPS)); fr=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3] else range(n)
mix=lambda a,b,u:Vector(a).lerp(Vector(b),u)
for f in fr:
    p=f'{out}/{f:04d}.jpg'
    if os.path.exists(p) and not(len(sys.argv)>3 and sys.argv[3]): continue
    u=f/(n-1); t=f/FPS
    g=u if shot!='home' else 1-(1-u)**2.6
    cx=S['car'][0]+(S['car'][1]-S['car'][0])*g; val.outputs[0].default_value=cx
    for i,(e,off) in enumerate(zip(cars,S['cars'])):
        x=cx+off; slope=math.atan((cz(x+.1)-cz(x-.1))/.2)
        e.location=(x,0,cz(x)-2.70+.075-.235+.02 if False else cz(x)+.29-2.70)
        k=1 if shot!='home' else (1-u)**2
        e.rotation_euler=(k*math.radians(1.2)*math.sin(t*2.1+i),k*math.radians(2.6)*math.sin(t*2.6+i*1.3),0)
        for c in e.children:
            if c.name.startswith('bogie'): c.rotation_euler=(0,-slope-e.rotation_euler[1],0)
    us=u*u*(3-2*u)*.5+u*.5
    cam.location=mix(*S['cam'],us); tg=mix(*S['tgt'],us); cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler()
    cd.dof.focus_distance=(Vector((cx,-.3,cz(cx)-2.1))-cam.location).length
    sc.render.filepath=p; bpy.ops.render.render(write_still=True)
