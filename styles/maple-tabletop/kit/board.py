# One still of the wood-framed chalkboard (see-through background). Prints the board corners in px for the chalk layer.
from mt import *; from PIL import Image,ImageDraw,ImageFilter
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',48)),table=False); S.render.film_transparent=True
c=cam((0,0)); c.location=(0,-24,1); c.data.angle=math.radians(43.6); aim(c,(0,0,0))
r=np.random.default_rng(4); from scipy.ndimage import gaussian_filter as G
n=G(r.standard_normal((700,900)),(26,60)); n/=n.std(); m2=G(r.standard_normal((700,900)),(3,40)); m2/=m2.std(); a=np.clip(44+n*4+m2*.7+r.normal(0,1.6,(700,900)),20,90)
slate=Image.fromarray(np.stack([a*.93,a*1.0,a*.96],2).astype('u1'))
e=bpy.data.objects.new('B',None); S.collection.objects.link(e); w,h=7.7,8.7
sl=paper('slate',w,h,slate,thick=.05,curl=0,rough=.95); sl.parent=e
wd=mat('fr',img=bpy.data.images.load(D+'/wood.jpg'),rough=.45,spec=.35)
def bar(n,cx,cy,sx,sy,z,sz,v):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True); o.location=(cx,cy,z); o.data.materials.append(wd); b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=3
    u=o.data.uv_layers.active.data
    for p in o.data.polygons:
        for li in p.loop_indices: q=o.data.vertices[o.data.loops[li].vertex_index].co; A,B=(q.x,q.y) if sx>sy else (q.y,q.x); u[li].uv=(.5+A/24,v+B/13.5+q.z/13.5)
    o.parent=e; return o
f=.42; bar('t',0,h/2+f/2,w+2*f,f,.1,.32,.30); bar('b',0,-h/2-f/2,w+2*f,f,.1,.32,.71); bar('l',-w/2-f/2,0,f,h,.1,.30,.46); bar('r',w/2+f/2,0,f,h,.1,.30,.862); bar('ledge',0,-h/2-f+.06,w+2*f,.14,.45,.75,.2)
for i,(x,col,L) in enumerate(((1.2,'#F4F2EA',.9),(2.35,'#F0B94A',.7),(3.2,'#6FC3D6',.8))):
    k=lathe(f'ch{i}',rnd([(.001,0),(.085,0),(.085,L),(.001,L)],.02),[mat(f'cm{i}',col,rough=.95)],24); k.rotation_euler=(0,math.pi/2,.06*i-.05); k.location=(x-.5,-h/2-f+.22,.55); k.parent=e
bar('er',-2.6,-h/2-f+.36,1.5,.46,.52,.36,.05)
e.rotation_mode='XYZ'; e.rotation_euler=(math.radians(90),0,math.radians(13)); e.location=(-5.35,0,-.55)
light('key',(-6,-14,9),4,2300,(1,.92,.82),(-5,0,0)); light('rim',(6,-3,4),4,420,(.55,.45,1),(-4,0,0)); S.world.node_tree.nodes['Background'].inputs[1].default_value=.35
from bpy_extras.object_utils import world_to_camera_view as wc
bpy.context.view_layer.update()
import json; C=[wc(S,c,e.matrix_world@Vector((x*w/2,y*h/2,.05))) for x,y in((-1,1),(1,1),(1,-1),(-1,-1))]; json.dump([[v.x*1920,1080-v.y*1080] for v in C],open(sys.argv[1]+'.json','w')); print('PROG',[[round(v.x*1920),round(1080-v.y*1080)] for v in C])
R=S.render; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; R.filepath=sys.argv[1]+'.png'; bpy.ops.render.render(write_still=True)
