"""python land.py SCENE out.png [cam x offset]   (Cycles on the CPU). Env: SAMP RX RY."""
import bpy, sys, os, math, numpy as np
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
SC,OUT=A[0],A[1]; E=os.environ.get; ROOT=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=sc.render; R.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'
cy.samples=int(E('SAMP','24')); cy.use_denoising=True; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=0; cy.caustics_reflective=False; cy.use_adaptive_sampling=True
R.resolution_x=int(E('RX','960')); R.resolution_y=int(E('RY','540'))
D=np.load(f'{ROOT}/tex/{SC}.npz'); st=int(E('STEP','1')); H=D['h'][::st,::st]; Wt=D['w'][::st,::st]; ys=D['y'][::st]; NY,NX=H.shape
X=(np.linspace(0,1,D['h'].shape[1])[::st]-.5)[None,:]*float(D['W'])*(ys[:,None]+30); Y=np.repeat(ys[:,None],NX,1)
def link(o): sc.collection.objects.link(o); return o
def grid(z,name,keep=None):
    co=np.stack([X,Y,z],-1).reshape(-1,3).astype('f4'); i=np.arange(NX*NY).reshape(NY,NX); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    if keep is not None: q=q[keep[:-1,:-1].ravel()]
    me=bpy.data.meshes.new(name); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel().astype('i4')); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i4')); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); return link(bpy.data.objects.new(name,me))
class M:
    def __init__(s,n): s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,k,**kw):
        x=s.t.nodes.new('ShaderNode'+k); [setattr(x,a,v) for a,v in kw.items()]; return x
    def l(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=None):
        x=s.n('Math',operation=op)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
    def ramp(s,fac,stops):
        r=s.n('ValToRGB'); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1)
        s.l(fac,r.inputs[0]); return r.outputs[0]
    def noise(s,vec,sc_,det=6,ro=.6,**k):
        x=s.n('TexNoise'); x.inputs['Scale'].default_value=sc_; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=ro; s.l(vec,x.inputs['Vector']); return x.outputs[0]
HAZE=(.38,.60,.86)
def haze(g,shader,dist,mx=.9):
    """air between us and far things: mix to sky blue with distance"""
    cd=g.n('CameraData'); f=g.math('SUBTRACT',1.,g.math('POWER',2.718,g.math('DIVIDE',cd.outputs['View Distance'],-dist))); f=g.math('MULTIPLY',f,mx)
    em=g.n('Emission'); em.inputs[0].default_value=(*HAZE,1); em.inputs[1].default_value=.78; mi=g.n('MixShader'); g.l(f,mi.inputs[0]); g.l(shader,mi.inputs[1]); g.l(em.outputs[0],mi.inputs[2]); g.l(mi.outputs[0],g.o.inputs[0])
# chalk
g=M('chalk'); geo=g.n('NewGeometry'); P=geo.outputs['Position']; sN=g.n('SeparateXYZ'); g.l(geo.outputs['Normal'],sN.inputs[0]); sP=g.n('SeparateXYZ'); g.l(P,sP.inputs[0])
k=float({'pools':1,'flat':.35}[SC]); n1=g.noise(P,1.6*k,9,.66); n2=g.noise(P,.22*k,5,.6)
mp=g.n('Mapping'); mp.inputs['Scale'].default_value=(1,1,.10); g.l(P,mp.inputs[0]); streak=g.noise(mp.outputs[0],1.5*k,6,.6)
flatc=g.ramp(n2,[(.30,(.62,.54,.46)),(.52,(.78,.72,.65)),(.72,(.87,.83,.78))]); wallc=g.ramp(streak,[(.32,(.33,.28,.24)),(.5,(.62,.54,.46)),(.68,(.82,.75,.67))])
sl=g.n('MapRange'); sl.inputs[1].default_value=.62; sl.inputs[2].default_value=.90; g.l(sN.outputs[2],sl.inputs[0]); mx=g.n('Mix',data_type='RGBA'); g.l(sl.outputs[0],mx.inputs[0]); g.l(wallc,mx.inputs[6]); g.l(flatc,mx.inputs[7])
fr=g.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); fr.inputs[0].default_value=.5; g.l(mx.outputs[2],fr.inputs[6]); g.l(g.ramp(n1,[(.34,(.62,.60,.60)),(.6,(1,1,1))]),fr.inputs[7])
g.l(fr.outputs[2],g.b.inputs['Base Color']); g.b.inputs['Roughness'].default_value=.95; g.b.inputs['Specular IOR Level'].default_value=.1
bp=g.n('Bump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.10/k; g.l(g.math('ADD',n1,g.math('MULTIPLY',streak,.8)),bp.inputs['Height']); g.l(bp.outputs[0],g.b.inputs['Normal']); haze(g,g.b.outputs[0],{'pools':900.,'flat':2100.}[SC])
grid(H,'ground').data.materials.append(g.m)
# water: a shallow turquoise film, darker where deeper, mirror at low angles
dep=np.clip(Wt-H,0,None); wet=(Wt>H-.03); wo=grid(Wt,'water',wet|np.roll(wet,1,0)|np.roll(wet,1,1)|np.roll(wet,-1,0)|np.roll(wet,-1,1)); at=wo.data.attributes.new('dep','FLOAT','POINT'); at.data.foreach_set('value',dep.ravel().astype('f4'))
w=M('water'); a=w.n('Attribute',attribute_name='dep'); mxd={'pools':.36,'flat':.9}[SC]; c=w.ramp(w.math('DIVIDE',a.outputs['Fac'],mxd),[(0.,(.62,.72,.70)),(.30,(.22,.55,.60)),(1.,(.045,.32,.42))]); w.l(c,w.b.inputs['Base Color']); w.b.inputs['Roughness'].default_value=.06; w.b.inputs['IOR'].default_value=1.33
gp=w.n('NewGeometry'); mw=w.n('Mapping'); mw.inputs['Scale'].default_value=(.8,2.6,1); w.l(gp.outputs['Position'],mw.inputs[0]); b=w.n('Bump'); b.inputs['Strength'].default_value=.12; b.inputs['Distance'].default_value=.05; w.l(w.noise(mw.outputs[0],1.2,4),b.inputs['Height']); w.l(b.outputs[0],w.b.inputs['Normal']); haze(w,w.b.outputs[0],{'pools':900.,'flat':2100.}[SC]); wo.data.materials.append(w.m)
# far blue mountains
sys.path.insert(0,ROOT); from noise import ridge,fbm
def range_(dist,hgt,seed,n=700,m=60):
    xs=np.linspace(-1.1,1.1,n)*dist; v=[];
    for r in range(m):
        for x in xs: v.append((x,dist+r*dist*.012,hgt*np.sin(math.pi*min(1,(r+1)/m*.62))*(.25+1.1*ridge(x/dist*2.3+seed,r*.03,seed,6,.42))-2))
    i=np.arange(n*m).reshape(m,n); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new('r'); me.from_pydata(v,[],f.tolist()); [setattr(p,'use_smooth',True) for p in me.polygons]; o=link(bpy.data.objects.new('range',me)); r=M('range%d'%seed); r.b.inputs['Base Color'].default_value=(.16,.19,.27,1); r.b.inputs['Roughness'].default_value=1; haze(r,r.b.outputs[0],2300.,.90); me.materials.append(r.m)
range_(1500,210,3); range_(2300,400,8)
# light
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
e=rp.color_ramp.elements; e.new(.5); e.new(.2)
for q,(p,c) in zip(e,[(0.,(.50,.72,.93)),(.10,(.33,.60,.90)),(.32,(.13,.38,.78)),(1.,(.07,.24,.60))]): q.position=p; q.color=(*c,1)
bg.inputs[1].default_value=.7
l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=4.2; l.data.angle=math.radians(1.2); l.data.color=(1,.90,.78); az,el=math.radians({'pools':-68,'flat':-74}[SC]),math.radians(34); l.rotation_euler=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el)*.4,math.sin(el))).to_track_quat('Z','Y').to_euler()
cam=link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam'))); sc.camera=cam; cam.data.clip_end=6000
p,at,lens={'pools':((0,0,9.0),(5,60,8.6),28),'flat':((0,-1,5.2),(0,100,9.5),30)}[SC]
dx=float(A[2]) if len(A)>2 else 0; cam.location=(p[0]+dx,p[1],p[2]); cam.rotation_euler=(Vector(at)-Vector(cam.location)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=float(E('EXP','.35'))
R.filepath=OUT; bpy.ops.render.render(write_still=True)
