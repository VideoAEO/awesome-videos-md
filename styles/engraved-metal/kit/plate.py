"""Films the engraved plate in Blender, one see-through picture per frame, 60 a second.

    python plate.py intro                 every frame, into plate/intro/
    python plate.py outro 0,30,60         only those frames
    SC=40 SPP=16 python plate.py intro 0,30,60     small and quick, for checking

Frames that are already there are skipped, so delete the folder after a change. TH sets the processor threads."""
import bpy,sys,os,math
from math import sin,cos,pi,radians as R
from mathutils import Vector,Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import shapes
W,H=1920,1080   # the size of the clip, the same as in common.js
MODE={'intro':'in','outro':'out'}[sys.argv[1]];OUT='plate/'+sys.argv[1];FR=sys.argv[2] if len(sys.argv)>2 else {'in':'0:131:1','out':'0:125:1'}[MODE];SC=int(os.environ.get('SC',100));SPP=int(os.environ.get('SPP',22))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def lin(h): return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in[int(h[i:i+2],16)/255 for i in(1,3,5)]]+[1]
tile,tc,mark,mc=shapes.load()
root=bpy.data.objects.new('plate',None);C.objects.link(root)
def rings(g): return [r for p in(g.geoms if hasattr(g,'geoms') else[g]) for r in[p.exterior,*p.interiors]]
def curve(name,g,z0,z1,b,mat):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=(z1-z0)/2-b;cu.bevel_depth=b;cu.bevel_resolution=3;cu.offset=-b
    for r in rings(g.simplify(.0008)):
        p=list(r.coords)[:-1];s=cu.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for i,q in enumerate(p): s.points[i].co=(q[0],q[1],0,1)
    o=bpy.data.objects.new(name,cu);o.location.z=(z0+z1)/2;o.parent=root;cu.materials.append(mat);C.objects.link(o);return o
# --- metal: dark brushed steel that turns to the logo's own colour behind a moving line
WIPE=[]
def metal(name,dark,colour,rough,brush,bump,white=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;b=N['Principled BSDF']
    co=N.new('ShaderNodeTexCoord');geo=N.new('ShaderNodeNewGeometry');vt=N.new('ShaderNodeVectorTransform');vt.vector_type='POINT';vt.convert_from='WORLD';vt.convert_to='OBJECT'
    K.new(geo.outputs['Position'],vt.inputs[0]);sep=N.new('ShaderNodeSeparateXYZ');K.new(vt.outputs[0],sep.inputs[0])
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';K.new(sep.outputs[1],a.inputs[0]);a.inputs[1].default_value=-.45;K.new(sep.outputs[0],a.inputs[2])
    v=N.new('ShaderNodeValue');WIPE.append(v);d=N.new('ShaderNodeMath');d.operation='SUBTRACT';K.new(v.outputs[0],d.inputs[0]);K.new(a.outputs[0],d.inputs[1])
    r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=0;r.inputs['From Max'].default_value=.45;K.new(d.outputs[0],r.inputs['Value'])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';K.new(r.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(*dark,1);mx.inputs[7].default_value=lin(colour);K.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=rough;b.inputs['Anisotropic'].default_value=brush
    # fine scratches along x
    mp=N.new('ShaderNodeMapping');K.new(vt.outputs[0],mp.inputs[0]);mp.inputs['Scale'].default_value=(1.6,210,1);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1;nz.inputs['Detail'].default_value=5;K.new(mp.outputs[0],nz.inputs['Vector'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;K.new(nz.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal'])
    rr=N.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=rough*.8;rr.inputs['To Max'].default_value=rough*1.25;K.new(nz.outputs[0],rr.inputs['Value']);K.new(rr.outputs[0],b.inputs['Roughness'])
    tx=N.new('ShaderNodeCombineXYZ');tx.inputs[0].default_value=1;tv=N.new('ShaderNodeVectorTransform');tv.vector_type='VECTOR';tv.convert_from='OBJECT';tv.convert_to='WORLD';K.new(tx.outputs[0],tv.inputs[0]);K.new(tv.outputs[0],b.inputs['Tangent'])
    # its own light once coloured, so the plate meets the flat logo softly
    e=N.new('ShaderNodeMath');e.operation='MULTIPLY';K.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=.5 if not white else .8;b.inputs['Emission Color'].default_value=lin(colour);K.new(e.outputs[0],b.inputs['Emission Strength']);return m
top=metal('top',(.17,.18,.21),tc,.25,.75,.45);parts=shapes.load(parts=True)
curve('top',tile.difference(mark),-.075,0,.011,top);curve('floor',tile.buffer(-.012),-.3,-.07,.02,top)
for i,(g,c) in enumerate(parts):   # the floor of the engraving, one piece for each colour of the mark
    g=g.buffer(.02)
    for j,(h,_) in enumerate(parts): g=g if i==j else g.difference(h)
    curve(f'inlay{i}',g.intersection(tile),-.078,-.058-.0005*i,.001,metal(f'floor{i}',(.4,.43,.5),c,.42,.2,.25,1))
# --- light: a long soft strip that always sits where the camera would see it mirrored, and slides across
def area(n,e,sx,sy,col=(1,1,1),spread=180):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;l.spread=R(spread);o=bpy.data.objects.new(n,l);C.objects.link(o);o.visible_camera=False;return o
LAMP=135 if MODE=='in' else 95;strip=area('strip',LAMP,.5,7,(1,.97,.93));edge=area('edge',60,.3,5,(.45,.65,1));rim=area('rim',55,5,.5,(.6,.75,1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.012
cam=bpy.data.cameras.new('c');cam.lens=60;cam.sensor_width=36;co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co;foc=bpy.data.objects.new('f',None);C.objects.link(foc);cam.dof.focus_object=foc
cl=lambda x:min(1,max(0,x));P=lambda t,a,b:cl((t-a)/(b-a));L=lambda a,b,p:a+(b-a)*p
ioC=lambda p:4*p**3 if p<.5 else 1-(-2*p+2)**3/2;ioS=lambda p:.5-.5*cos(pi*p);ioQ=lambda p:16*p**5 if p<.5 else 1-(-2*p+2)**5/2;oC=lambda p:1-(1-p)**3
dist=lambda px:2*60/36*max(W,H)/px   # camera distance that makes the plate px wide
def pose(t):
    if MODE=='in':
        p=ioQ(P(t,.72,1.8));g=ioS(P(t,-.5,1.3))
        tgt=Vector((L(-.42,.12,g),L(-.30,.12,g),0)).lerp(Vector((0,0,0)),p);D=math.exp(L(math.log(2.45),math.log(dist(330)),p))
        el=L(R(38),R(90),p);az=L(R(-118),R(-90),p)+L(0,R(26),g)*(1-p);roll=L(R(-14),0,p)
        sw=L(-1.75,1.9,ioS(P(t,-.05,1.05))) if t<1.12 else L(-2.6,3.2,ioS(P(t,1.12,2.1)));wipe=L(-1.9,2.1,ioS(P(t,1.42,2.02)));rot=Matrix.Identity(4);fs=L(4,32,p)
    else:
        p=ioC(P(t,.78,1.72));tgt=Vector((0,0,0));D=dist(L(L(700,760,P(t,0,.8)),300,p));el=R(90);az=R(-90);roll=0
        rot=Matrix.Rotation(L(R(L(-15,-9,P(t,0,.8))),0,p),4,'X')@Matrix.Rotation(L(R(L(22,14,P(t,0,.8))),0,p)+2*pi*p,4,'Y')@Matrix.Rotation(L(R(16),0,p),4,'Z')
        sw=L(-2.3,2.0,ioS(P(t,-.1,.86))) if t<.95 else L(-3.0,3.2,ioS(P(t,1.25,2.02)));wipe=L(-1.9,2.1,ioS(P(t,1.38,1.98)));fs=32
    return tgt,D,el,az,roll,sw,wipe,rot,fs
def look(o,at,up=Vector((0,1,0)),roll=0):
    z=(o.location-at).normalized();x=up.cross(z)
    x=x.normalized() if x.length>1e-4 else Vector((1,0,0));y=z.cross(x);m=Matrix((x,y,z)).transposed()@Matrix.Rotation(roll,3,'Z');o.rotation_mode='QUATERNION';q=m.to_quaternion()
    if o.name in Q and Q[o.name].dot(q)<0:q.negate()
    Q[o.name]=q.copy();o.rotation_quaternion=q
Q={}
def frame_plate():   # only render the part of the picture that holds the plate
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update();p=[wc(S,co,root.matrix_world@Vector((x,y,z))) for x in(-1,1) for y in(-1,1) for z in(0,-.3)]
    r=S.render;near=any(q.z<=.2 for q in p);m=.03;r.use_border=True;r.use_crop_to_border=False
    a,b,c,d=(0,1,0,1) if near else (min(q.x for q in p)-m,max(q.x for q in p)+m,min(q.y for q in p)-m,max(q.y for q in p)+m)
    r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[cl(v) for v in(a,b,c,d)];return cl(b)-cl(a),cl(d)-cl(c)
def setf(f,t):
    tgt,D,el,az,roll,sw,wipe,rot,fs=pose(t);v=Vector((cos(el)*cos(az),cos(el)*sin(az),sin(el)));co.location=tgt+v*D
    look(co,tgt,Vector((0,1,0)),roll);foc.location=tgt;cam.dof.use_dof=True;cam.dof.aperture_fstop=fs*.35
    root.matrix_world=rot;n=(rot@Vector((0,0,1,0))).to_3d()
    if n.z<0:n=-n
    m=(2*n.dot(v)*n-v).normalized();side=Vector((cos(R(-24)),sin(R(-24)),0));base=Vector((0,0,0)) if MODE=='out' else tgt.lerp(Vector((0,0,0)),P(t,1.0,1.5))
    strip.location=base+m*(2.6 if MODE=='in' else 1.6)+side*sw;look(strip,base+side*sw,Vector((-side.y,side.x,0)))
    edge.location=base+Vector((-4,2.2,1.1));look(edge,base,Vector((0,0,1)));rim.location=base+Vector((1.5,4.5,.8));look(rim,base,Vector((0,0,1)))
    for o,ps in((co,['location','rotation_quaternion']),(foc,['location']),(root,['location','rotation_quaternion']),(strip,['location','rotation_quaternion'])):
        if o is root:o.rotation_mode='QUATERNION';o.location,q,_=rot.decompose();(q.negate() if 'root' in Q and Q['root'].dot(q)<0 else 0);Q['root']=q.copy();o.rotation_quaternion=q
        for p in ps:o.keyframe_insert(p,frame=f)
    for x in WIPE:x.outputs[0].default_value=wipe
    a,b,c=(.96,1.12,1.28) if MODE=='in' else (.76,.95,1.12)   # the lamp fades out before it goes back for its second pass, then fades in
    strip.data.energy=LAMP*(1-ioS(P(t,a,b)) if t<b else ioS(P(t,b,c)))
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.max_bounces=6;S.cycles.sample_clamp_indirect=4;S.render.film_transparent=True;S.render.use_persistent_data=True
S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=W,H,SC;S.view_settings.view_transform='Standard';S.render.image_settings.color_mode='RGBA';S.render.use_motion_blur=True;S.render.motion_blur_shutter=.6;S.render.fps=60
if 'TH' in os.environ:S.render.threads_mode='FIXED';S.render.threads=int(os.environ['TH'])
os.makedirs(OUT,exist_ok=True)
fr=[int(x) for x in FR.split(',')] if ',' in FR or ':' not in FR else list(range(*[int(x) for x in FR.split(':')]))
for f in fr:
    p=f'{OUT}/{f:04d}.png'
    if os.path.exists(p):continue
    for k in(f-1,f+1,f):setf(k,k/60)
    for o in(co,foc,root,strip):
        for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    S.frame_set(f);u,v=frame_plate();S.render.resolution_percentage=int(SC*(.75 if u*v>.45 else 1));S.render.filepath=p;   # very close up: three quarter size is enough, the page scales it
    bpy.ops.render.render(write_still=True)
