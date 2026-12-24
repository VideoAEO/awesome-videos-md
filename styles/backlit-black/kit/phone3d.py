"""Models the made-up phone in Blender and renders its body (the screen is added later, so its text stays sharp).
python3 phone3d.py turn <outdir>   frames of the phone rising and turning to face us, plus corners.json
python3 phone3d.py plate <outdir>  one large straight-on still for the close shots"""
import bpy,bmesh,sys,os,math,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
PW,PH,PD,R=7.15,15.0,.82,1.18            # body, cm
BZ=.30                                   # frame + black border round the screen
SW,SH,SR=PW-2*BZ,PH-2*BZ,R-BZ            # screen
TURN=1.9; YAW=-38; RISE=.9; FPS=30
DIST=62; LENS=100
sc=None
def ease(x,p=3): x=min(max(x,0),1); return 1-(1-x)**p
def outline(w,h,r,n=28,e=2.35):          # rounded rectangle with continuous (squircle) corners
    pts=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); c,s=math.cos(a),math.sin(a)
            pts.append((cx+r*math.copysign(abs(c)**(2/e),c),cy+r*math.copysign(abs(s)**(2/e),s)))
    return pts
def loft(name,rings,mat,capf=True):
    """rings: [(outline points, y)], front first. y is depth, the front faces -y."""
    bm=bmesh.new(); vs=[[bm.verts.new((x,y,z)) for x,z in o] for o,y in rings]; n=len(vs[0])
    for a,b in zip(vs,vs[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if capf: bm.faces.new(vs[0]); bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); o=bpy.data.objects.new(name,me)
    sc.collection.objects.link(o); me.materials.append(mat)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return o
def material(name,col,metal,rough,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; return m
def light(loc,size,sy,power,col=(1,1,1),look=(0,0,0)):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=size; l.size_y=sy; l.energy=power; l.color=col
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
def build(w,h,spp):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
    sc.render.resolution_percentage=int(os.environ.get('PCT',100)); sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
    sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.004,.005,.007,1)
    metal=material('metal',(.10,.34,.40),1,.36); glass=material('glass',(.002,.002,.003),0,.12); band=material('band',(.05,.16,.19),.4,.5)
    # the frame: a rounded side profile, 14 rings from the front lip to the back
    rings=[]; c=.24
    for i in range(8):
        a=math.radians(90*i/7); rings.append((outline(PW-2*c*(1-math.sin(a)),PH-2*c*(1-math.sin(a)),R-c*(1-math.sin(a))),-PD/2+c*(1-math.cos(a))))
    rings+=[(o,-y) for o,y in rings[::-1]]
    root=loft('frame',rings,metal)
    g=.075; gl=loft('glass',[(outline(PW-2*(c-.045)-g,PH-2*(c-.045)-g,R-c+.02),-PD/2-.028),(outline(PW-2*(c-.045),PH-2*(c-.045),R-c+.045),-PD/2+.0)],glass)
    parts=[gl]
    for x,z,l in((-1,3.9,.62),(-1,2.35,1.15),(-1,.95,1.15),(1,2.0,1.9)):
        o=loft('button',[([(p[0]*.99,p[1]) for p in outline(.16,l,.075,8)],-.13),(outline(.16,l,.075,8),-.09),(outline(.16,l,.075,8),.13)],metal)
        o.location=(x*(PW/2+.0),0,z); parts.append(o)
    for x,z in((-1,5.55),(1,5.55),(-1,-5.55),(1,-5.55)):
        bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(.024,PD*.5,.09); o.location=(x*(PW/2-.011),0,z); o.data.materials.append(band); parts.append(o)
    for o in parts: o.parent=root
    # light only comes from the sides, above and behind: bright edges, black stage
    light((-17,-7,3),7,26,1900,(.86,.95,1)); light((17,-5,0),6,26,1500,(1,.93,.86)); light((0,-9,19),16,7,1500); light((0,-9,-19),16,7,1100)
    light((-14,11,6),6,22,1500,(.7,.9,1)); light((14,11,-4),6,22,1500,(1,.85,.75))
    cam=bpy.data.cameras.new('c'); cam.lens=LENS; cam.clip_end=500; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); co.location=(0,-DIST,0); co.rotation_euler=(math.radians(90),0,0); sc.camera=co
    return root,co
def corners(root,co):
    bpy.context.view_layer.update(); y=-PD/2-.03; r=[]
    for x,z in((-SW/2,SH/2),(SW/2,SH/2),(SW/2,-SH/2),(-SW/2,-SH/2)):
        v=w2c(sc,co,root.matrix_world@Vector((x,y,z))); r.append((v.x*sc.render.resolution_x,(1-v.y)*sc.render.resolution_y))
    return r
if __name__=='__main__':
    mode,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True)
    if mode=='plate':
        root,co=build(1700,3400,int(os.environ.get('SPP',64))); co.data.sensor_fit='VERTICAL'; co.data.sensor_height=DIST/LENS*0+LENS*16.4/DIST
        json.dump(corners(root,co),open(o+'/plate.json','w')); sc.render.filepath=o+'/plate.png'; bpy.ops.render.render(write_still=True)
    else:
        root,co=build(1920,1080,int(os.environ.get('SPP',32))); co.data.sensor_fit='VERTICAL'; co.data.sensor_height=LENS*17.2/DIST
        cs={}; fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(round(TURN*FPS)+1)
        for f in fs:
            t=f/FPS; root.rotation_euler=(math.radians(5*(1-ease(t/TURN))),0,math.radians(YAW*(1-ease(t/TURN,2.6)))); root.location=(0,0,-2.6*(1-ease(t/RISE)))
            cs[f]=corners(root,co); sc.render.filepath=f'{o}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
        if len(sys.argv)<4: json.dump(cs,open(o+'/corners.json','w'))
        else: json.dump(cs,open(o+'/corners-test.json','w'))
