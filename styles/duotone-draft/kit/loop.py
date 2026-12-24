"""A twisted glass loop slides over one line of type, then settles beside the name.
python loop.py MODE outdir f0 f1 step [scale samples]"""
from core import *; from page_shapes import *
A=args(); MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); SC=float(A[5]) if len(A)>5 else 1; SA=int(A[6]) if len(A)>6 else 24
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=os.environ.get('FONT',HERE+'/../fonts/AS-600.ttf'); s=setup(MODE,SA,SC,trans=28); exec(open(HERE+'/loop_path.py').read())
page=mat('page',1,(.86,.88,.90),.55); txt=mat('text',2,(.003,.003,.004),.6); gl=mat('loop',5,(1,1,1),0.,0.,1.46,1.)
obj(rbox(80,60,.1,0),'page',page,smooth=None).location=(0,0,-.05)
lo=obj(loop_mesh(),'loop',gl,smooth=None); lo.data.polygons.foreach_set('use_smooth',np.ones(len(lo.data.polygons),bool))
if MODE=='real':
    t=gl.node_tree; uv=t.nodes.new('ShaderNodeUVMap'); x=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(uv.outputs[0],x.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; cs=[(0,(.36,.90,.80)),(.22,(.30,.66,.98)),(.42,(.55,.74,1.)),(.60,(1.,.66,.28)),(.76,(.98,.60,.62)),(1,(.36,.90,.80))]
    while len(e)<len(cs): e.new(.5)
    for q,(p,c) in zip(sorted(e,key=lambda q:q.position),cs): q.position=p
    for q,(p,c) in zip(e,cs): q.position=p; q.color=(*c,1)
    t.links.new(x.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
L=[text(b,LS,(LX,LY-i*LS*1.18,.012),txt,FONT,'CENTER') for i,b in enumerate(LINES)]; nm=text('Orrelda',NS_,(NX,NY,.012),txt,FONT.replace('600','700'))
camera(cam_at,F0,F1,5.6 if MODE=='real' else None)
if MODE=='real':
    world((.80,.86,.95),.55); l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=2.3; l.data.angle=.10; l.data.color=(1,.90,.78); d=Vector((.62,.55,.80)); l.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    area((5,4,4.5),(0,0,.5),(2.2,.6),190,(1,.80,.52)); area((-5,3,3.5),(-1,0,.5),(.6,3.),160,(.65,.92,1.)); area((-1,-6,3),(0,0,.5),(5,.5),110,(.8,1.,.95)); area((0,1,9),(0,0,0),(7,5),240,(1,1,1))
    # dark strips outside the picture give the glass its black edges
    bk=mat('bk',50,(0,0,0),1.)
    for x_,y_,w_,h_,z_ in(): q=obj(rbox(w_,h_,4,0),'bk',bk,smooth=None); q.location=(x_,y_,z_); q.visible_camera=False; q.visible_shadow=False; q.visible_diffuse=False; q.visible_transmission=False
def per(t):
    l,r,k=loop_at(t); lo.location=l; lo.rotation_euler=r; lo.scale=(k,k,k)
run(MODE,OUT,F0,F1,ST,per)
