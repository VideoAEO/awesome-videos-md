# Shared Blender helpers: your logo as a 3D object, materials, timing curves, the render loop.
# Your logo comes from mark.png and brand.json. film.py writes both from brand.js.
import bpy,bmesh,math,random,sys,os,time,json
import numpy as np
from mathutils import Vector as V,Matrix as M,Quaternion as Q,Euler
FPS=60
cl=lambda x,a=0,b=1:min(b,max(a,x))
P=lambda t,a,b:cl((t-a)/(b-a))
L=lambda a,b,p:a+(b-a)*p
oC=lambda p:1-(1-p)**3
oQ=lambda p:1-(1-p)**5
iC=lambda p:p**3
iQ=lambda p:p*p
oE=lambda p:1 if p>=1 else 1-2**(-10*p)
ioC=lambda p:4*p**3 if p<.5 else 1-(-2*p+2)**3/2
ioS=lambda p:.5-.5*math.cos(math.pi*p)
back=lambda p,s=1.4:1+(s+1)*(p-1)**3+s*(p-1)**2
def lin(h):
    h=h.lstrip('#');return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4)))+(1,)
HERE=os.path.dirname(os.path.abspath(__file__))
BRAND=json.load(open(HERE+'/brand.json'))
def mix(a,b,p):   # a colour between two others
    a,b=a.lstrip('#'),b.lstrip('#');return '#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-p)+int(b[i:i+2],16)*p) for i in(0,2,4))
TILE=BRAND['tile'];BLUE=lin(TILE);RAD=BRAND['corner']/64
LIGHT,PALE,DEEP,DARK=mix(TILE,'#ffffff',.42),mix(TILE,'#ffffff',.65),mix(TILE,'#141437',.62),mix(TILE,'#0a0c26',.80)
def pixels(name):   # a picture as rows of 0 to 1, bottom row first
    im=bpy.data.images.load(f'{HERE}/{name}.png');im.colorspace_settings.name='Non-Color';w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);bpy.data.images.remove(im);return a.reshape(h,w,4)[...,0]
def outlines():
    """the mark's edges as closed lists of points, tile size 1. Works for lines, solid shapes and pictures"""
    from skimage import measure
    a=pixels('mark');n=a.shape[0];o=[]
    for c in measure.find_contours(np.pad(a,1),.5):
        c=measure.approximate_polygon(c,.22)[:-1]
        if len(c)>5:o.append([((x-.5)/n-.5,(y-.5)/n-.5) for y,x in c])
    return o
def reset(w=1920,h=1080,samples=32,blur=.5):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=samples;c.use_adaptive_sampling=True;c.adaptive_threshold=.05
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.caustics_reflective=c.caustics_refractive=False
    c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.fps=FPS;s.render.use_persistent_data=True
    s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.compression=15
    s.render.use_motion_blur=blur>0;s.render.motion_blur_shutter=blur
    try:s.cycles.motion_blur_position='START'
    except Exception:s.render.motion_blur_position='START'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
    return s
def world(col,k=1):
    b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=col;b.inputs[1].default_value=k
def obj(name,me,mat=None,parent=None):
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.rotation_mode='QUATERNION'
    if mat:me.materials.append(mat)
    if parent:o.parent=parent
    return o
def empty(name):
    o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.rotation_mode='QUATERNION';return o
def bmobj(name,bm,mat=None,smooth=True,parent=None):
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    if smooth:
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return obj(name,me,mat,parent)
def curve_shape(name,loops,depth,bevel,mat,parent=None,z=0,res=5):
    """extruded, bevelled flat shape. loops = list of point lists (outer first, holes after)"""
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for lp in loops:
        s=cu.splines.new('POLY');s.points.add(len(lp)-1);s.use_cyclic_u=True
        for p,q in zip(s.points,lp):p.co=(q[0],q[1],0,1)
    cu.extrude=max(depth/2-bevel,.0001);cu.bevel_depth=bevel;cu.bevel_resolution=res;cu.offset=-bevel
    o=bpy.data.objects.new(name,cu);bpy.context.collection.objects.link(o);o.rotation_mode='QUATERNION'
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    for v in me.vertices:v.co.z+=z
    me.materials.clear();o=obj(name,me,mat,parent)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=math.radians(40))
    return o
def rrect(w,h,r,n=14,cx=0,cy=0):
    o=[]
    for (x,y,a) in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            t=math.radians(a+90*i/n);o.append((cx+x+r*math.cos(t),cy+y+r*math.sin(t)))
    return o
def circle(r,cx=0,cy=0,n=48):return[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def capsule(a,b,r,n=14):
    """rounded line from a to b"""
    d=V((b[0]-a[0],b[1]-a[1]));an=math.atan2(d.y,d.x);o=[]
    for i in range(n+1):
        t=an-math.pi/2+math.pi*i/n;o.append((b[0]+r*math.cos(t),b[1]+r*math.sin(t)))
    for i in range(n+1):
        t=an+math.pi/2+math.pi*i/n;o.append((a[0]+r*math.cos(t),a[1]+r*math.sin(t)))
    return o
def mat(name,col,rough=.5,emit=0,ecol=None,coat=0,metal=0,spec=.5):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=col;i['Roughness'].default_value=rough;i['Metallic'].default_value=metal;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.06;i['Specular IOR Level'].default_value=spec
    i['Emission Color'].default_value=ecol or col;i['Emission Strength'].default_value=emit
    return m
def inp(m,n):return m.node_tree.nodes['Principled BSDF'].inputs[n]
def logo(depth=.16,parent=None,emit=.75,raise_=.03):
    """the 3D logo, tile size 1, front face at z=depth/2"""
    g=empty('logo');g.parent=parent;w=lin(BRAND['mark'])
    blue=mat('tile',tuple(c*(1-emit) for c in BLUE[:3])+(1,),.25,emit,BLUE,spec=.25)
    white=mat('mark',tuple(c*(1-emit*.92) for c in w[:3])+(1,),.35,emit*.92,w,spec=.2)
    curve_shape('tile',[rrect(1,1,min(RAD,.4999),24)],depth,.018,blue,g)
    curve_shape('mark',outlines(),raise_*2,.006,white,g,z=depth/2)
    return g,blue,white
def area(loc,size,power,col=(1,1,1),target=(0,0,0),sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=col[:3];l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(fov):
    c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.angle=math.radians(fov);c.clip_start=.01;c.clip_end=200
    o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;o.rotation_mode='QUATERNION';return o
def look(o,loc,tgt,roll=0,up=(0,1,0)):
    f=(V(loc)-V(tgt)).normalized();r=V(up).cross(f).normalized();uu=f.cross(r)
    R=M((r,uu,f)).transposed();o.location=loc;o.rotation_quaternion=(R@M.Rotation(roll,3,'Z')).to_quaternion()
def setm(o,mx):
    l,q,s=mx.decompose();o.location=l
    if o.rotation_quaternion.dot(q)<0:q=-q
    o.rotation_quaternion=q;o.scale=s
def bake(update,objs,n0,n1,sub=1):
    """call update(t) on every frame and key the listed objects, so Cycles gets real motion blur.
    sub=4 also keys the moments between frames, so fast turns blur along a curve instead of a straight line"""
    times=[f+(i/sub if sub>1 else 0) for f in range(n0,n1+2) for i in range(sub)]
    if sub>1:
        for o in bpy.data.objects:o.cycles.motion_steps=3
    for f in times:
        update(f/FPS)
        for o in objs:
            for p in('location','rotation_quaternion','scale'):o.keyframe_insert(p,frame=f)
def keyval(sock,f,v):sock.default_value=v;sock.keyframe_insert('default_value',frame=f)
def linear():
    for a in bpy.data.actions:
        for la in a.layers:
            for st in la.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points:k.interpolation='LINEAR'
def render(out,frames,post=None,size=100):
    linear();s=bpy.context.scene;s.render.resolution_percentage=size;os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/{f:04d}.png'
        if os.path.exists(p) and os.path.getsize(p):continue
        open(p,'w').close();T=time.time()
        if post:post(f)
        s.frame_set(f);s.render.filepath=p;bpy.ops.render.render(write_still=True)
        print('FRAME',f,round(time.time()-T,1),flush=True)
def cli():
    """python scene3d.py intro stills 0.2,0.8   small test pictures in stills3d/
    python scene3d.py intro all              every frame, in frames3d/intro/. Safe to stop and start again
    python scene3d.py intro only 0.2,0.8     full size, only the frames at those seconds"""
    a=sys.argv[1:];which=a[0];mode=a[1]
    return which,mode,a[2] if len(a)>2 else '100'
