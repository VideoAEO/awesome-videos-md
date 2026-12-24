"""The gorge, a viaduct that builds itself span by span, and a small train.
python valley.py MODE outdir f0 f1 step [scale samples]"""
from core import *
A=args(); MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); SC=float(A[5]) if len(A)>5 else 1; SA=int(A[6]) if len(A)>6 else 24
HERE=os.path.dirname(os.path.abspath(__file__)); TX=os.environ.get('TEX',HERE+'/../tex'); exec(open(HERE+'/valley_path.py').read())
s=setup(MODE,SA,SC,trans=2); s.view_settings.look='AgX - Medium High Contrast'; I=Matrix.Identity(4)
# 1 ground, 2 river, 3 trees, 4 stone, 5 deck, 6 rails, 7 train, 8 windows, 9 train dark, 10 parapet
h=np.load(TX+'/h.npy'); N=h.shape[0]; S=260.; q=2 if MODE=='data' and SC<.5 else 1; col=np.load(TX+'/col.npy')
ax=np.linspace(-S/2,S/2,N,dtype=np.float32); X,Y=np.meshgrid(ax,ax); co=np.stack([X,Y,h],-1).reshape(-1,3).astype(np.float32); i=np.arange(N*N).reshape(N,N); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('ground'); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
at=me.color_attributes.new('col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.dstack([col,np.ones((N,N),np.float32)]).ravel())
g=mat('ground',1,(.1,.1,.1),.95); t=g.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.12
vc=t.nodes.new('ShaderNodeVertexColor'); vc.layer_name='col'; ge=t.nodes.new('ShaderNodeNewGeometry'); n1=t.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.7; n1.inputs['Detail'].default_value=8; n1.inputs['Roughness'].default_value=.68; t.links.new(ge.outputs['Position'],n1.inputs['Vector'])
mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.40; mr.inputs[4].default_value=1.6; t.links.new(n1.outputs[0],mr.inputs[0]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8; t.links.new(vc.outputs[0],mx.inputs[6]); t.links.new(mr.outputs[0],mx.inputs[7]); t.links.new(mx.outputs[2],b.inputs['Base Color'])
bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.35; t.links.new(n1.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
me.materials.append(g); gr=link(bpy.data.objects.new('ground',me)); gr.pass_index=1
w=mat('river',2,(.010,.030,.034),.06,ior=1.33); rv=obj(rbox(S,S,.02,0),'river',w,smooth=None); rv.location=(0,0,-14.35)
t=w.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=4; ge=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(ge.outputs['Position'],n.inputs['Vector']); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
# trees
T=np.load(TX+'/trees.npy'); T=T if MODE=='real' else T[::9]
bm=bmesh.new()
for z,r,hh in((.16,.235,.40),(.36,.19,.36),(.56,.14,.32),(.76,.085,.30)): bmesh.ops.create_cone(bm,cap_ends=False,segments=8,radius1=r,radius2=0,depth=hh,matrix=Matrix.Translation((0,0,z+hh/2-.02)))
tm=bpy.data.meshes.new('tree'); bm.to_mesh(tm); tree=link(bpy.data.objects.new('tree',tm)); tree.pass_index=3; tm.materials.append(mat('needles',3,(.016,.036,.015),.95))
c=T[:,:3]; sz=T[:,3]*1.9; a=T[:,4]; Q=np.array([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]]); ca,sa=np.cos(a)[:,None],np.sin(a)[:,None]; vx=c[:,0:1]+sz[:,None]*(Q[:,0]*ca-Q[:,1]*sa); vy=c[:,1:2]+sz[:,None]*(Q[:,0]*sa+Q[:,1]*ca); cc=np.stack([vx,vy,np.repeat(c[:,2:3]-.05,4,1)],-1).reshape(-1,3).astype(np.float32); n=len(T)
pm=bpy.data.meshes.new('spots'); pm.vertices.add(n*4); pm.vertices.foreach_set('co',cc.ravel()); pm.loops.add(n*4); pm.loops.foreach_set('vertex_index',np.arange(n*4,dtype=np.int32)); pm.polygons.add(n); pm.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); pm.update(calc_edges=True); sp=link(bpy.data.objects.new('spots',pm)); tree.parent=sp; sp.instance_type='FACES'; sp.use_instance_faces_scale=True; sp.instance_faces_scale=1.; sp.show_instancer_for_render=False
# viaduct: one span = a pier, an arch, deck, parapets, rails
stone=mat('stone',4,(.30,.27,.235),.85); deck=mat('deck',5,(.10,.095,.09),.9); rail=mat('rail',6,(.75,.76,.78),.18,1.); para=mat('para',10,(.36,.33,.29),.8)
if MODE=='real':
    for m_ in(stone,para):
        t=m_.node_tree; br=t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1.; br.inputs['Color1'].default_value=(.33,.30,.26,1); br.inputs['Color2'].default_value=(.20,.185,.165,1); br.inputs['Mortar'].default_value=(.07,.065,.06,1); br.inputs['Mortar Size'].default_value=.012; br.inputs['Brick Width'].default_value=.34; br.inputs['Row Height'].default_value=.14; ge=t.nodes.new('ShaderNodeNewGeometry'); x_=t.nodes.new('ShaderNodeSeparateXYZ'); y_=t.nodes.new('ShaderNodeCombineXYZ'); ad=t.nodes.new('ShaderNodeMath'); t.links.new(ge.outputs['Position'],x_.inputs[0]); t.links.new(x_.outputs[0],ad.inputs[0]); t.links.new(x_.outputs[1],ad.inputs[1]); t.links.new(ad.outputs[0],y_.inputs[0]); t.links.new(x_.outputs[2],y_.inputs[1]); t.links.new(y_.outputs[0],br.inputs['Vector']); t.links.new(br.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
SP=5.2; W=1.5; spans=[]
def span(H):
    """Arch wall outline in (along, up), pushed out to the width of the bridge."""
    r=SP/2-.62; pts=[(-SP/2,-.42),(-SP/2,-H),(-SP/2+.55,-H),(-SP/2+.62,-.95-r)]; pts+=[(-r*math.cos(pi*k/20),-.95-r+r*math.sin(pi*k/20)) for k in range(1,20)]; pts+=[(SP/2-.62,-.95-r),(SP/2-.55,-H),(SP/2,-H),(SP/2,-.42)]
    n=len(pts); v=[(x_,y_,z_) for x_ in(-W/2,W/2) for y_,z_ in pts]; f=[]; m=n//2
    # faces as strips between the outline and the top line, so the arch stays open
    top=[(y_,-.42) for y_,_ in pts]; v+=[(x_,y_,z_) for x_ in(-W/2,W/2) for y_,z_ in top]
    for q_ in range(n-1):
        for sd,o in((0,0),(1,n)): a_=o+q_; b_=a_+1; c_=2*n+o+q_+1; d_=c_-1; f.append((a_,b_,c_,d_) if sd else (d_,c_,b_,a_))
        f.append((q_,q_+1,n+q_+1,n+q_)[::-1])
    P=[(mesh(v,f),I,stone),(rbox(W+.16,SP,.12,.0),Tr(0,0,-.37),para),(rbox(W,SP,.31,0),Tr(0,0,-.17),deck)]
    for sx in(-1,1): P+=[(rbox(.10,SP,.30,0),Tr(sx*(W/2+.02),0,.12),para),(rbox(.18,SP,.06,0),Tr(sx*(W/2+.02),0,.29),para),(rbox(.035,SP,.05,0),Tr(sx*.36,0,.045),rail)]
    P+=[(rbox(1.05,.11,.05,0),Tr(0,-SP/2+.26*(k+.5),.005),stone) for k in range(20)]; P+=[(rbox(W+.34,.72,.16,0),Tr(0,yy,-1.0-(SP/2-.62)),para) for yy in(-SP/2+.18,SP/2-.18)]
    return join(P,'span')
hz=lambda x,y:float(h[int(np.clip(round((y/S+.5)*(N-1)),0,N-1)),int(np.clip(round((x/S+.5)*(N-1)),0,N-1))])
for k in range(-13,16):
    y=k*SP; x=float(dx_(y)); H=max(2.6+1.0,-min(hz(x,y-SP/2),hz(x,y+SP/2))+1.6) if abs(y-4)<62 else 3.6; me=span(H); o=obj(me,f'span{k}',smooth=None); a=math.atan2(float(dx_(y+.5)-dx_(y-.5)),1.); spans.append((o,x,y,-a))
# train: a nose car and three carriages
body=mat('train',7,(.90,.58,.03),.22,0.,coat=1.); win=mat('win',8,(.02,.02,.02),.1,emit=(1.,.72,.40),k=5.); td=mat('tdark',9,(.02,.022,.025),.35); cars=[]
def car(nose):
    L=4.1; sec=[(-.50,.16),(-.56,.34),(-.55,.78),(-.42,1.04),(-.18,1.14),(.18,1.14),(.42,1.04),(.55,.78),(.56,.34),(.50,.16)]; st=[(-L/2,1.,0),(L/2-.02,1.,0)] if not nose else [(-L/2,1.,0)]+[(L/2-1.7+1.7*math.sin(pi/2*k/12),max(math.cos(pi/2*k/12*.94)**.62,.12),k/12) for k in range(13)]
    v=[(x_*sc**.8,y_,.16+(z_-.16)*(sc if z_>.4 else 1)) for y_,sc,u in st for x_,z_ in sec]; n=len(sec); f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(st)-1) for j in range(n)]+[tuple(range(n)),tuple((len(st)-1)*n+j for j in range(n))[::-1]]
    P=[(mesh(v,f),I,body),(rbox(.9,L-.5,.16,.02),Tr(0,-.1,.14),td)]; e=L/2-.35 if not nose else .25
    for sx in(-1,1):
        P.append((rbox(.012,(e+L/2-.3),.30,.004,1),Tr(sx*.556,(e-L/2+.3)/2,.66),td)); m_=int((e+L/2-.4)/.46)
        P+=[(rbox(.014,.34,.20,.02),Tr(sx*.561,-L/2+.55+.46*k,.67),win) for k in range(m_)]; P.append((rbox(.012,L-.2 if not nose else L-1.3,.05,0),Tr(sx*.556,0 if not nose else -.5,.36),td))
    if nose: P+=[(rbox(.40,.70,.05,.02),Tr(0,1.02,.985)@Rx(-.42),td)]+[(rbox(.10,.05,.05,.01),Tr(sx*.26,1.99,.40),win) for sx in(-1,1)]
    else: P.append((rbox(.5,1.2,.10,.03),Tr(0,.4,1.16),td))
    return join(P,'car')
nm,cm=car(True),car(False); cars=[(obj(nm if k==0 else cm,f'car{k}',smooth=40),k) for k in range(4)]
if MODE=='real':
    l=link(bpy.data.objects.new('head',bpy.data.lights.new('head','SPOT'))); l.data.energy=2600; l.data.spot_size=.7; l.data.color=(1,.88,.7); cars.append((l,-1))
    wd=s.world.node_tree; bg=wd.nodes['Background']; sky=wd.nodes.new('ShaderNodeTexSky'); sky.sky_type='MULTIPLE_SCATTERING'; sky.sun_elevation=math.radians(16); sky.sun_rotation=math.radians(SUN_AZ); sky.altitude=900; sky.sun_disc=False; wd.links.new(sky.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.36
    l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=6.8; l.data.angle=math.radians(1.2); l.data.color=(1,.74,.50); az,el=math.radians(SUN_AZ),math.radians(27); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); l.rotation_euler=d.to_track_quat('Z','Y').to_euler()
camera(cam_at,F0,F1)
def per(t):
    ny=train_y(t)
    for o,k in cars:
        if k<0: y=ny+2.2; x=float(dx_(y)); o.location=(x,y,.5); o.rotation_euler=(pi/2-.06,0,-math.atan2(float(dx_(y+.5)-dx_(y-.5)),1.)); continue
        y=ny-4.25*k; x=float(dx_(y)); o.location=(x,y,.0); o.rotation_euler=(0,0,-math.atan2(float(dx_(y+1.5)-dx_(y-1.5)),3.))
    for o,x,y,a in spans:
        u=ease(0,.8,t-build_t(y)) if MODE=='data' or t<4 else 1.; o.location=(x,y,-9.*(1-u)); o.rotation_euler=(0,0,a); o.hide_render=u<=0
run(MODE,OUT,F0,F1,ST,per)
