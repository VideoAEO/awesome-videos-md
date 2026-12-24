"""The workshop film, made in Blender (Cycles). Run with a Python that has bpy:
   python mill.py <shot> <outdir> [frame numbers | a:b]     shots: vats cones loom spindles cloth
1280x720, 30 fps. No pictures or models are loaded: every shape is made here."""
import bpy,sys,math,random,os
import numpy as np
from mathutils import Vector
LEN=dict(vats=66,cones=42,loom=66,spindles=48,cloth=84)
FIRE=['FFCB1F','FFA216','FF7A14','EE4B17','D11D10'];PINK='F08CC4'
def lin(h,k=1.):
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return tuple(k*(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4) for x in v)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP',24));c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.08
    c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=3;c.sample_clamp_indirect=4
    r=s.render;r.resolution_x,r.resolution_y=int(os.environ.get('RW',1280)),int(os.environ.get('RW',1280))*9//16;r.fps=30;r.image_settings.file_format='PNG';r.use_persistent_data=True
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def world(col,k): b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=lin(col);b.inputs[1].default_value=k
def mat(n,col=None,rough=.5,metal=0.,emit=None,ek=1.,**kw):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    if col: b.inputs['Base Color'].default_value=lin(col)
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=lin(emit);b.inputs['Emission Strength'].default_value=ek
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m
def bump(m,kind='noise',scale=8.,dist=.02,strength=.6,obj=True,w=None,stretch=None,detail=6):
    t=m.node_tree;b=t.nodes['Principled BSDF'];x=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');t.links.new(x.outputs['Object' if obj else 'Generated'],mp.inputs[0])
    if stretch: mp.inputs['Scale'].default_value=stretch
    if kind=='noise': n=t.nodes.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Detail'].default_value=detail
    else: n=t.nodes.new('ShaderNodeTexWave');n.bands_direction='Z';n.inputs['Distortion'].default_value=.6
    n.inputs['Scale'].default_value=scale;t.links.new(mp.outputs[0],n.inputs['Vector'])
    if w: n.inputs['W'].default_value=w[0];n.inputs['W'].keyframe_insert('default_value',frame=0);n.inputs['W'].default_value=w[1];n.inputs['W'].keyframe_insert('default_value',frame=100)
    u=t.nodes.new('ShaderNodeBump');u.inputs['Distance'].default_value=dist;u.inputs['Strength'].default_value=strength;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);return n
def mottle(m,a,b_,scale=2.,lo=.35,hi=.65):
    t=m.node_tree;x=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=8
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[1].position=hi;r.color_ramp.elements[0].color=lin(a);r.color_ramp.elements[1].color=lin(b_)
    t.links.new(x.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
def add(me,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),m=None):
    o=bpy.data.objects.new(me.name,me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc
    if m:
        if not me.materials: me.materials.append(m)
        o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    return o
def mesh(n,v,f,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(p) for p in v],[],f);me.update()
    if smooth: me.shade_smooth()
    return me
def lathe(n,prof,seg=48,wob=0,seed=0):
    rr=random.Random(seed);v=[];f=[];ph=[rr.random()*6 for _ in range(4)]
    for r,z in prof:
        for i in range(seg):
            a=i/seg*math.tau;k=1+wob*(math.sin(2*a+ph[0])+.6*math.sin(3*a+ph[1])+.4*math.sin(7*a+ph[2]));v.append((r*k*math.cos(a),r*k*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg): a=j*seg+i;b=j*seg+(i+1)%seg;f.append((a,b,b+seg,a+seg))
    return mesh(n,v,f)
def box(n='box'):
    v=[(x,y,z) for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)];return mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],False)
def curves(n,lines,rad,m,cyc=False):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=rad;c.bevel_resolution=2
    for pts in lines:
        s=c.splines.new('POLY');s.points.add(len(pts)-1);s.points.foreach_set('co',np.c_[np.asarray(pts,float),np.ones(len(pts))].ravel());s.use_smooth=True
    c.materials.append(m);o=bpy.data.objects.new(n,c);bpy.context.collection.objects.link(o);return o
def light(kind,loc,to,e,col,size=1.,sy=None):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=lin(col)[:3]
    if kind=='AREA':
        l.size=size
        if sy: l.shape='RECTANGLE';l.size_y=sy
    elif kind=='SUN': l.angle=size
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(keys,lens=35,f=None,roll=(0,0)):
    """keys: [(frame, position, target)], straight, steady moves"""
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o
    if f: c.dof.use_dof=True;c.dof.aperture_fstop=f
    a,b=keys[0],keys[-1]
    def at(fr):
        k=(fr-a[0])/(b[0]-a[0]);p=Vector(a[1]).lerp(Vector(b[1]),k);t=Vector(a[2]).lerp(Vector(b[2]),k)
        q=(t-p).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix().to_4x4()@__import__('mathutils').Matrix.Rotation(roll[0]+(roll[1]-roll[0])*k,4,'Z')).to_euler();o.location=p;c.dof.focus_distance=(t-p).length
    return at
def vats():
    s=reset();world('5F7E9C',.35);R=random.Random(4)
    t=s.world.node_tree;x=t.nodes.new('ShaderNodeTexCoord');nn=t.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=9;nn.inputs['Detail'].default_value=3;rr=t.nodes.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].position=.5;rr.color_ramp.elements[1].position=.62;rr.color_ramp.elements[0].color=lin('3A5068');rr.color_ramp.elements[1].color=lin('FFE9CC',4.5)
    t.links.new(x.outputs['Generated'],nn.inputs['Vector']);t.links.new(nn.outputs[0],rr.inputs[0]);t.links.new(rr.outputs[0],t.nodes['Background'].inputs[0])
    light('SUN',(-9,5,5.2),(0,0,0),4.6,'FFD3A0',.03)
    g=mat('ground','3A332E',.9);mottle(g,'2A2522','6A5B4D',1.1,.3,.7);bump(g,'noise',3,.12,.9);add(mesh('g',[(-20,-14,0),(20,-14,0),(20,14,0),(-20,14,0)],[(0,1,2,3)]),m=g)
    st=mat('stone','8A7866',.85);mottle(st,'5C4C40','A8937B',2.2,.3,.7);bump(st,'noise',7,.06,.9)
    cols=['F2A51C','E8641A','C92A14','F2C32A','7C1A12','E27FB2','1E6E78','F0E3C8','D9481A','233A63','F29018','8E2415','2F8C84','F5B52A']
    ms=[]
    for i,c in enumerate(cols):
        m=mat('dye%d'%i,c,.06,Coat_Weight=1.,Coat_Roughness=.03);n=bump(m,'noise',2.6,.07,.45,w=(i*3,i*3+4),detail=2);ms.append(m)
    k=0;sk=mat('skein','D85A1B',.95);bump(sk,'wave',26,.03,.9)
    for j in range(-4,5):
        for i in range(-6,7):
            x=i*2.35+(j%2)*1.17+R.uniform(-.08,.08);y=j*2.05+R.uniform(-.08,.08);r=R.uniform(.86,.98)
            add(lathe('rim',[(r+.24,0),(r+.21,.16),(r+.12,.23),(r+.02,.2),(r-.03,.08),(r-.04,-.3)],56,.012,k),(x,y,0),m=st)
            c=R.choice(range(len(ms))) if R.random()<.5 else R.choice([0,1,2,8,10,13,4])
            add(lathe('liq',[(.001,0),(r*.5,0),(r+.05,0)],48),(x,y,.03),(0,0,R.random()*6),m=ms[c]);k+=1
    wood=mat('wood','6B4A2E',.7);bump(wood,'noise',5,.03,.6,stretch=(1,14,14))
    for (x,y,a,L) in [(-2.4,1.0,.12,5.5),(4.7,-2.2,-.2,5.2),(-6.0,-3.4,.35,4.5),(6.8,3.6,.5,4.6)]:
        add(lathe('pole',[(.001,-L/2),(.06,-L/2),(.05,L/2),(.001,L/2)],12),(x,y,.42),(math.pi/2,0,a+math.pi/2),m=wood)
        for q in range(9):
            u=(q-4)*.24;lp=[(math.sin(t)*.09,math.cos(t)*(.5+R.random()*.08)) for t in np.linspace(0,math.tau,24)]
            pts=[(x+math.cos(a)*u+ -math.sin(a)*p[1]*1.1+math.cos(a)*p[0]*.2,y+math.sin(a)*u+math.cos(a)*p[1]*1.1,.47-.34*(abs(p[1])/.55)**2+.03*p[0]) for p in lp]
            for z in range(5): curves('sk',[[(px+R.uniform(-.05,.05),py+R.uniform(-.04,.04),pz+R.uniform(0,.05)) for px,py,pz in pts]],.045,sk)
    return camera([(0,(-1.2,-.5,12.6),(-1.2,-.45,0)),(59,(.6,.3,10.9),(.6,.35,0))],32,roll=(.10,-.04))
def cones():
    s=reset();world('16202E',.5);R=random.Random(7)
    light('AREA',(-3,-3.2,4.2),(1,0,1),260,'9FC4FF',3);light('AREA',(5.5,.6,1.2),(1,0,1),190,'FF9A4A',1.2,3);light('AREA',(-.5,-2.6,2.6),(1,.3,1),60,'FFC58A',.6);light('AREA',(1,-5,-1),(1,0,1),24,'BFD3F0',4)
    wall=mat('w','1B2027',.8);bump(wall,'noise',4,.02,.4);add(box(),(2,.75,1),(0,0,0),(14,.1,8),wall)
    prof=[(.001,0),(.27,0),(.29,.03),(.28,.07)]+[(.275-.13*t,.07+.62*t) for t in np.linspace(0,1,10)]+[(.10,.71),(.075,.71),(.07,.80),(.05,.80),(.045,.6)]
    me=lathe('cone',prof,48);steel=mat('steel','9AA6B4',.28,1.)
    cols=['E9E1D2','D9CDB8','E9E1D2','FFB01E','F07A1A','D9431A','B22414','EFA9CC','2A5E73','C9BCA4'];ms=[]
    for i,c in enumerate(cols):
        m=mat('y%d'%i,c,.85,Sheen_Weight=.5);bump(m,'wave',52,.007,.8);ms.append(m)
    peg=lathe('peg',[(.001,-.2),(.03,-.2),(.03,.95),(.001,.97)],12)
    for j in range(-3,6):
        add(box(),(2,.36,j*.72-.36+1),(0,0,0),(14,.05,.05),steel)
        for i in range(-10,18):
            p=(i*.68,.55,j*.72+1);rot=(math.pi/2+.18,0,0)
            c=ms[int((i*2+j*3+R.choice([0,0,1]))%len(ms))];add(me,p,(rot[0],R.uniform(-.05,.05),R.random()*0),m=c);add(peg,p,rot,m=steel)
    return camera([(0,(-1.0,-1.55,1.15),(.35,.1,1.0)),(47,(.25,-1.6,1.25),(1.6,.1,1.05))],42,1.6)
def loom():
    s=reset();world('0C1420',.4);n=150;W=3.2
    light('AREA',(0,7.5,2.0),(0,0,.4),520,'A9CCFF',5,2.2);light('AREA',(-3.4,-.4,2.6),(0,.8,.2),120,'FFB067',1);light('AREA',(3.6,1.2,1.2),(0,1,.2),60,'7FB0FF',1)
    th=mat('t','E8E2D6',.6,Sheen_Weight=.4);to=mat('to','F0701A',.6,Sheen_Weight=.4)
    st=mat('st','8D99A8',.25,1.);wd=mat('wd','8A5A30',.35,Coat_Weight=.5);bump(wd,'noise',6,.01,.5,stretch=(1,16,16));dk=mat('dk','20262E',.5,.6)
    rail=add(box(),(0,-.62,-.12),(0,0,0),(4.4,.18,.2),wd)
    # cloth already woven: a fine over-under sheet with a zigzag in fire colours
    N,M_=300,60;v=[];f=[];cols=[]
    for j in range(M_+1):
        for i in range(N+1): v.append((-W/2+W*i/N,-1.6+1.5*j/M_,.012*(1 if (i//2+j)%2 else -1)))
    for j in range(M_):
        for i in range(N): a=j*(N+1)+i;f.append((a,a+1,a+N+2,a+N+1))
    cl=mesh('cl',v,f);pal=['E8E2D6']+FIRE
    for c in pal: cl.materials.append(mat('c'+c,c,.8,Sheen_Weight=.3))
    mi=np.zeros(len(f),int);idx=0
    for j in range(M_):
        for i in range(N): z=(abs((i//2)%24-12)+j)%18;mi[idx]=(z//2+1 if z<10 else 0);idx+=1
    cl.polygons.foreach_set('material_index',mi.astype(np.int32));cl.update();add(cl)
    G=[]
    for g in (0,1):
        o1=curves('w%d'%g,[[(0,0,0),(1,1,1)]],.0052,th);G.append(o1)
    fr=[add(box(),(0,1.55+.16*g,0),(0,0,0),(3.7,.035,.06),st) for g in (0,1) for _ in (0,1)]
    hed=[curves('h%d'%g,[[(-W/2+W*(i+.5*g)/(n/2),1.55+.16*g,-1.1),(-W/2+W*(i+.5*g)/(n/2),1.55+.16*g,1.1)] for i in range(n//2)],.0035,st) for g in (0,1)]
    reed=curves('reed',[[(-W/2+W*i/n,0,-.16),(-W/2+W*i/n,0,.26)] for i in range(n+1)],.003,st);rt=add(box(),(0,0,.27),(0,0,0),(3.7,.035,.035),st)
    prof=[(.001,-.34),(.022,-.30),(.05,-.2),(.062,-.08),(.062,.08),(.05,.2),(.022,.30),(.001,.34)];sh=add(lathe('sh',prof,24),(0,.55,.02),(0,math.pi/2,0),m=wd);tip=add(lathe('tp',[(.001,.355),(.012,.33),(.025,.295)],16),(0,.55,.02),(0,math.pi/2,0),m=st);tip2=add(lathe('tp',[(.001,-.355),(.012,-.33),(.025,-.295)],16),(0,.55,.02),(0,math.pi/2,0),m=st)
    weft=curves('wf',[[(0,0,0),(1,0,0)]],.012,to)
    add(box(),(0,4.2,.1),(math.pi/4,0,0),(4.2,.5,.5),dk)
    cam=camera([(0,(-1.05,-1.55,1.02),(.10,.62,.0)),(65,(-.40,-1.42,.86),(.22,.62,.0))],30,2.8)
    ph=lambda t:max(-1,min(1,1.9*math.sin(t*math.tau/2.05+.9)))
    def at(fr_):
        cam(fr_);t=fr_/30;a=ph(t)
        for g in (0,1):
            z=.24*a*(1 if g else -1);sp=[[(-W/2+W*(i+.5*g)/(n/2),-.12,0),(-W/2+W*(i+.5*g)/(n/2),1.55+.16*g,z),(-W/2+W*(i+.5*g)/(n/2),4.1,.12)] for i in range(n//2)]
            c=G[g].data
            while c.splines: c.splines.remove(c.splines[0])
            for p in sp: q=c.splines.new('POLY');q.points.add(2);q.points.foreach_set('co',np.c_[np.array(p),np.ones(3)].ravel())
            hed[g].location.z=z;fr[2*g].location.z=z+.95;fr[2*g+1].location.z=z-.95
        k=(t*1.0+.12)%1.025/1.025*2.05/2;ps=(t+.2)%1.025;d=1 if int((t+.2)/1.025)%2==0 else -1
        x=d*(-2.3+4.6*min(1,ps/.62));xs=x;
        for o in (sh,tip,tip2): o.location.x=x
        weft.location=(d*-1.8,.55,0);weft.scale.x=x+d*1.8
        by=.42 if ps<.68 else .42-.5*math.sin((ps-.68)/.345*math.pi);reed.location.y=by;rt.location.y=by
    return at
def spindles():
    s=reset();world('101A2A',.5);R=random.Random(2)
    light('AREA',(-2,-3,3),(1,1,.3),210,'A7C8FF',2.5);light('AREA',(3,5,2.4),(1,1,.3),330,'CFE2FF',4,1);light('AREA',(-1.2,2.5,.5),(1,1,.3),80,'FF8A35',.8)
    st=mat('st','AEB9C6',.18,1.);dk=mat('dk','1A2028',.45,.7);bump(dk,'noise',30,.002,.4);y=mat('y','EDE4D3',.85,Sheen_Weight=.5);bump(y,'wave',44,.01,1.);yo=mat('yo','F0761B',.85,Sheen_Weight=.5);bump(yo,'wave',44,.01,1.)
    led=mat('led','000000',.5,emit='39F0B0',ek=14)
    bob=lathe('b',[(.001,0),(.15,0),(.16,.03),(.15,.06),(.19,.12)]+[(.19+.01*math.sin(q*3),.12+q*.09) for q in range(1,7)]+[(.15,.78),(.07,.98),(.05,1.),(.04,1.12),(.001,1.13)],40)
    ring=lathe('r',[(.26,0),(.32,0),(.32,.05),(.26,.05),(.26,0)],40);spi=[]
    for row in (0,1):
        for i in range(-4,16):
            p=(i*.62+row*.31,row*1.35,0);o=add(bob,p,m=yo if (i+row*2)%5==2 else y);spi.append(o);add(ring,(p[0],p[1],.42),m=st);add(box(),(p[0],p[1]-.42,.02),(0,0,0),(.07,.04,.05),led)
            curves('yn',[[(p[0]+.29,p[1],.46),(p[0]+.1,p[1]+.02,1.35),(p[0],p[1]+.1,2.4)]],.006,y)
            o2=add(box(),(p[0],p[1],0),m=st,sc=(.12,.012,.012));o2.location=(p[0]+.29,p[1],.48);
        add(box(),(4,row*1.35,.42),(0,0,0),(15,.70,.03),dk);add(box(),(4,row*1.35,-.1),(0,0,0),(15,.9,.2),dk);add(box(),(4,row*1.35+.1,2.4),(0,0,0),(15,.1,.05),st)
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
    cam=camera([(0,(-1.7,-1.35,1.25),(.5,.1,.72)),(47,(-1.0,-1.45,1.1),(1.1,.1,.70))],38,2.)
    for o in spi:
        for fr in (0,60): o.rotation_euler.z=fr*2.3;o.keyframe_insert('rotation_euler',frame=fr)
        ad=o.animation_data.action
        for fc in (ad.fcurves if hasattr(ad,'fcurves') else ad.layers[0].strips[0].channelbags[0].fcurves):
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    return cam
def cloth():
    s=reset();t=s.world.node_tree;b=t.nodes['Background'];x=t.nodes.new('ShaderNodeTexCoord');se=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp
    e.elements[0].position=0;e.elements[0].color=lin('FF8A2E',1.3);e.elements[1].position=.6;e.elements[1].color=lin('26303F',.6);q=e.elements.new(.10);q.color=lin('E98A5A');q=e.elements.new(.26);q.color=lin('8C6A72',.8)
    t.links.new(x.outputs['Generated'],se.inputs[0]);t.links.new(se.outputs[2],r.inputs[0]);t.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=.8
    light('SUN',(3,20,5.6),(0,0,.4),4.2,'FF9048',.02)
    em=mat('sun','000000',emit='FFC26A',ek=26);bpy.ops.mesh.primitive_uv_sphere_add(radius=4.2,location=(34,190,13));bpy.context.object.data.materials.append(em)
    R=random.Random(5);rng=np.random.default_rng(1)
    # ground with rolling hills
    n=140;X=np.linspace(-120,120,n);Y=np.linspace(-6,185,n);v=[];f=[]
    for yy in Y:
        for xx in X: d=max(0,(yy-18)/150);v.append((xx,yy,d*(7*math.sin(xx*.035+yy*.02)+5*math.sin(xx*.08+1+yy*.05)+3)-d*3+.04*math.sin(xx*3+yy*2)))
    for j in range(n-1):
        for i in range(n-1): a=j*n+i;f.append((a,a+1,a+n+1,a+n))
    g=mat('g','2B2A1C',.95);mottle(g,'17170F','4A3B1E',.5,.3,.7);bump(g,'noise',3,.25,1.);add(mesh('g',v,f),m=g)
    wd=mat('wd','3A2A1E',.8);C=[];cols=['F2A51C','D9431A','E9861C','B22414','F0C22E','E58AB8','EFE3CC','C9361A','F29018']
    cm=[]
    for c in cols:
        m=mat('c'+c,c,.9,Sheen_Weight=.4);t2=m.node_tree;pb=t2.nodes['Principled BSDF'];tr=t2.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=lin(c);mx=t2.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.72
        t2.links.new(pb.outputs[0],mx.inputs[1]);t2.links.new(tr.outputs[0],mx.inputs[2]);t2.links.new(mx.outputs[0],t2.nodes['Material Output'].inputs[0]);bump(m,'noise',160,.004,.3);cm.append(m)
    k=0
    for row,(yy,h) in enumerate([(3.2,3.1),(7.5,3.1),(12.5,3.2),(18.5,3.2),(26,3.3)]):
        sp=11+row*5;curves('ln',[[(-sp,yy,h),(0,yy,h-.10),(sp,yy,h)]],.012,wd)
        for px in np.arange(-sp,sp+.1,5.4): add(lathe('po',[(.05,0),(.04,h+.12),(.001,h+.13)],10),(px+row*.9,yy,0),m=wd)
        xx=-sp+.5+row*.3
        while xx<sp-1:
            w=R.uniform(1.0,1.5);L=R.uniform(1.9,2.6)
            if R.random()<.86: C.append((xx,yy,h-.06,w,L,R.random()*6,R.uniform(.8,1.2),add(mesh('cl',[(0,0,0)]*(25*31),[(j*25+i,j*25+i+1,(j+1)*25+i+1,(j+1)*25+i) for j in range(30) for i in range(24)]),m=cm[k%len(cm)])))
            xx+=w+R.uniform(.08,.3);k+=1
    cam=camera([(0,(-2.6,-2.6,1.35),(1.6,14,2.4)),(83,(-1.2,-1.5,1.55),(2.4,14,2.35))],28,5.6)
    U,V=np.meshgrid(np.linspace(0,1,25),np.linspace(0,1,31))
    def at(fr):
        cam(fr);t=fr/30
        for (x0,y0,z0,w,L,p,sp,o) in C:
            a=V**1.3;ph=3.2*t*sp+p;gust=.6+.4*math.sin(.9*t+x0*.2)
            y=y0-gust*a*(.42+.16*np.sin(ph-V*4+U*3)+.07*np.sin(2.1*ph-V*7+U*9))+.05*np.sin(U*22+p)*(1-.5*V)
            z=z0-V*L*(1-.10*gust*a)+.02*np.cos(U*22+p);x=x0+U*w+.05*a*np.sin(ph*.8+V*3)
            o.data.vertices.foreach_set('co',np.stack([x,y,z],-1).astype(np.float32).ravel());o.data.update()
    return at
if __name__=='__main__':
    n,O=sys.argv[1:3];at=globals()[n]();os.makedirs(O,exist_ok=True);s=bpy.context.scene;fr=[]
    for a in sys.argv[3:]: fr+=list(range(*[int(q) for q in a.split(':')])) if ':' in a else [int(a)]
    for f in fr or range(LEN[n]):
        p=f'{O}/{f:03d}.png'
        if os.path.exists(p): continue
        s.frame_set(f);at(f);s.render.filepath=p;bpy.ops.render.render(write_still=True)
