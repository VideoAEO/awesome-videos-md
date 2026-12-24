# Silver Macro: the Orvane D4, a made-up control dial, modelled and lit in Blender (pip install bpy, Cycles on the CPU).
#   python dial.py <shot> <outdir> [frames: 0-99 or 0,20,40]      shots: band knurl rim field stat parts core word wmask top
#   SPP=64 (samples)  W=1280 H=720 (size)
import bpy,bmesh,sys,math,os
import numpy as np
from mathutils import Vector,Matrix
shot,out=sys.argv[1:3]; E=os.environ.get; SPP=int(E('SPP','64')); W,H=int(E('W','1280')),int(E('H','720')); HERE=os.path.dirname(os.path.abspath(__file__))
os.makedirs(out,exist_ok=True); R=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
c=sc.cycles; sc.render.engine='CYCLES'; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.sample_clamp_indirect=4
c.denoising_quality=E('DQ','HIGH'); c.max_bounces=int(E('MB','6')); c.use_denoising=not E('ND')
sc.render.use_persistent_data=True; sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.55
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
def link(o,p=None):
    sc.collection.objects.link(o)
    if p: o.parent=p
    return o
def empty(p=None): return link(bpy.data.objects.new('e',None),p)
def mat(col,rough,metal=1,grain=0,scale=60,coat=0,emit=0,aniso=0,wave=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs; col=(col,)*3 if isinstance(col,(int,float)) else col
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
    if emit: I['Emission Color'].default_value=(*col,1); I['Emission Strength'].default_value=emit
    if aniso:
        I['Anisotropic'].default_value=aniso; t=nt.nodes.new('ShaderNodeTangent'); t.direction_type='RADIAL'; t.axis='Z'; nt.links.new(t.outputs[0],I['Tangent'])
    if grain:
        g=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=2; nt.links.new(g.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=grain; bp.inputs['Distance'].default_value=.004; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    m['bsdf']=1; return m
SILVER=mat(.60,.36,grain=.30,scale=170); BLACK=mat(.035,.36,metal=.6,grain=.28,scale=170); KNURL=mat(.17,.25); CHROME=mat(.86,.07); BRUSH=mat(.10,.30,aniso=.85); INK=mat(.012,.5,metal=0); PAINT=mat(.82,.5,metal=0); STEEL=mat(.45,.18); BOARD=mat((.006,.026,.02),.3,metal=0,coat=.6); COIL=mat(.5,.22,aniso=.6); MINT=mat((.25,1,.68),.4,metal=0,emit=0.0); RUB=mat(.012,.6,metal=0)
def mesh(v,f,m,p=None,smooth=True):
    me=bpy.data.meshes.new('o'); me.from_pydata([tuple(map(float,x)) for x in v],[],f); me.materials.append(m); me.polygons.foreach_set('use_smooth',[smooth]*len(f)); me.update(); return link(bpy.data.objects.new('o',me),p)
def rnd(p,k=6):   # round the corners of an outline [(r,z,corner)]
    o=[]
    for i,q in enumerate(p):
        if i in(0,len(p)-1) or len(q)<3: o.append(q[:2]); continue
        a,b,d=Vector(p[i-1][:2]),Vector(q[:2]),Vector(p[i+1][:2]); r=q[2]; s=b+(a-b).normalized()*min(r,(a-b).length*.49); e=b+(d-b).normalized()*min(r,(d-b).length*.49)
        o+=[tuple(s*(1-t)**2+b*2*t*(1-t)+e*t*t) for t in np.linspace(0,1,k+1)]
    return o
def lathe(p,m,par=None,N=256,mod=None):
    p=rnd(p); v=[]; a=np.arange(N)*2*math.pi/N
    for r,z in p:
        rr=np.full(N,r) if mod is None else mod(r,z,a); v+=list(zip(rr*np.cos(a),rr*np.sin(a),np.full(N,z)))
    f=[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(p)-1) for j in range(N)]
    o=mesh(v,f,m,par); md=o.modifiers.new('n','EDGE_SPLIT'); md.split_angle=R(38); return o
def text(s,size,m,par=None,font='Outfit-700.ttf',sp=1.0,align='CENTER'):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.font=bpy.data.fonts.load(HERE+'/fonts/'+font); cu.align_x=align; cu.align_y='CENTER'; cu.space_character=sp; cu.resolution_u=10; t=link(bpy.data.objects.new('t',cu)); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(t.evaluated_get(dg)); bpy.data.objects.remove(t); me.materials.clear(); me.materials.append(m); return me
def wrap(me,r,z,ang,par):      # bend flat text round the band
    bm=bmesh.new(); bm.from_mesh(me); xs=[v.co.x for v in bm.verts]
    for x in np.arange(min(xs),max(xs),.05): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0))
    for v in bm.verts: a=ang+v.co.x/r; v.co=(r*math.cos(a),r*math.sin(a),z+v.co.y)
    bm.to_mesh(me); return link(bpy.data.objects.new('t',me),par)
def flat(me,x,y,z,rot,par): o=link(bpy.data.objects.new('t',me),par); o.location=(x,y,z); o.rotation_euler=(0,0,rot); return o
def box(sx,sy,sz,loc,m,par,rot=0,bev=.02):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((sx,sy,sz,1))); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,.3*min(sx,sy,sz)),segments=2,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); me.materials.append(m); o=link(bpy.data.objects.new('b',me),par); o.location=loc; o.rotation_euler=(0,0,rot); return o
# ---- the dial, bottom to top. Each group can move on its own (for the exploded view)
D=empty(); G={k:empty(D) for k in('foot','board','coil','bearing','band','ring','cap')}
NT=132
lathe([(0,.0),(3.25,.0,.05),(3.32,.16,.05),(3.32,.30,.03),(3.0,.32)],RUB,G['foot']); lathe([(3.30,.30),(3.46,.31,.02),(3.50,.40,.03),(3.46,.47,.02),(2.9,.48),(2.9,.3)],CHROME,G['foot'])
b=G['board']; lathe([(.55,.50),(2.95,.50,.01),(2.95,.60,.01),(.55,.60),(.55,.50)],BOARD,b,N=128); rg=np.random.default_rng(5)
for i in range(74):
    a=rg.random()*6.283; r=1.2+rg.random()*1.6; s=.06+.2*rg.random()**2; box(s*1.7,s,.05+.1*rg.random(),(r*math.cos(a),r*math.sin(a),.66),STEEL if i%3 else INK,b,a+(i%2)*1.571)
for i in range(3): a=i*2.094+.4; box(.62,.62,.14,(2.15*math.cos(a),2.15*math.sin(a),.68),INK,b,a); [box(.03,.10,.03,((2.15+dx)*math.cos(a)-s_*.36*math.sin(a),(2.15+dx)*math.sin(a)+s_*.36*math.cos(a),.62),CHROME,b,a,.005) for dx in np.linspace(-.24,.24,6) for s_ in(-1,1)]
for r in(1.0,1.12,2.72,2.80,2.88): lathe([(r,.603),(r+.035,.603)],STEEL,b,N=160)
k=G['coil']; lathe([(1.0,.8),(1.0,1.35),(1.1,1.35,.02),(1.1,.8)],STEEL,k)
for i in range(24):        # magnets and windings round the hub
    a=i*2*math.pi/24; box(.34,.20,.42,(2.35*math.cos(a),2.35*math.sin(a),1.06),CHROME if i%2 else STEEL,k,a,.03)
    if i%2==0:
        for q in range(7): bpy.ops.mesh.primitive_torus_add(major_radius=.21,minor_radius=.026,major_segments=28,minor_segments=8,location=((1.28+q*.085)*math.cos(a),(1.28+q*.085)*math.sin(a),1.06),rotation=(0,math.pi/2,a)); o=bpy.context.object; o.data.materials.append(COIL); o.data.shade_smooth(); o.parent=k
GL=lathe([(2.02,.98),(2.10,.98,.01),(2.10,1.14,.01),(2.02,1.14),(2.02,.98)],MINT,k)
b=G['bearing']; lathe([(.5,1.45),(.5,1.85,.02),(.72,1.85,.03),(.72,1.45,.03),(.5,1.45)],CHROME,b); lathe([(1.08,1.45),(1.08,1.85,.03),(1.34,1.85,.03),(1.34,1.45,.03),(1.08,1.45)],CHROME,b)
for i in range(14): a=i*2*math.pi/14; bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.17,location=(.90*math.cos(a),.90*math.sin(a),1.65)); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(CHROME); o.parent=b
lathe([(0,.6),(.42,.6,.02),(.42,2.3,.05),(0,2.3)],STEEL,b,N=96)
b=G['band']; lathe([(3.30,.50),(3.52,.50,.05),(3.56,.60,.04),(3.56,1.62,.05),(3.50,1.70,.03),(3.30,1.70),(3.30,.50)],SILVER,b)
wrap(text('D4',1.02,INK,font='Outfit-600.ttf'),3.5615,1.09,R(-90),b); wrap(text('ORVANE',.22,INK,sp=1.25),3.5615,1.09,R(-38),b)
for q in range(9): wrap(text('I',.16,INK,font='Outfit-300.ttf'),3.5615,.78,R(-128-q*4),b)
b=G['ring']; dep=.075
def teeth(r,z,a):
    if r<3.55: return np.full(len(a),r)
    x=np.abs(((a*NT/(2*math.pi))%1)-.5)*2; w=np.clip((x-.22)/.5,0,1); w=w*w*(3-2*w); e=min(1,max(0,min(z-1.80,2.66-z)/.07)); return r-dep*w*e
z=[(3.2,1.74),(3.50,1.74,.02),(3.60,1.80,.02)]+[(3.66,1.80+x) for x in np.linspace(.04,.82,14)]+[(3.60,2.66,.02),(3.50,2.72,.02),(3.42,2.72)]
lathe(z,KNURL,b,N=NT*14,mod=teeth); lathe([(3.44,2.70),(3.44,2.765,.02),(3.36,2.80,.02),(3.22,2.80,.01),(3.20,2.74)],CHROME,b,N=360)
b=G['cap']; lathe([(3.20,2.70),(3.18,2.76,.02),(2.12,2.76,.01)],BLACK,b,N=360); lathe([(2.12,2.76),(2.10,2.80,.015),(2.02,2.80,.015),(1.98,2.74)],CHROME,b,N=360)
lathe([(1.98,2.74)]+[(1.98*s,2.74-.20*(1-s*s)) for s in np.linspace(.97,0,40)],BRUSH,b,N=256)
for i in range(60):
    a=i*math.pi/30; L=.20 if i%5==0 else .10; o=box(L,.018 if i%5 else .03,.004,((3.08-L/2)*math.cos(a),(3.08-L/2)*math.sin(a),2.762),PAINT,b,a,.001)
for i in range(12): a=R(90-i*30); flat(text(str(i*300) if i else '0',.17,PAINT),2.70*math.cos(a),2.70*math.sin(a),2.763,a-R(90),b)
flat(text('ORVANE',.115,PAINT,sp=1.3),0,-2.34,2.763,0,b); flat(text('D4',.20,PAINT),0,2.36,2.763,0,b)
DOT=lathe([(.0,2.79),(.05,2.79,.01),(.06,2.765)],MINT,b,N=32); DOT.location=(0,1.45,-.118)
for g in('foot','board','coil','bearing','band','ring','cap'):
    pass
# ---- lights and camera
def look(o,to): o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
def strip(loc,to,sx,sy,p):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=p; o=link(bpy.data.objects.new('l',l)); o.location=loc; look(o,to); return o
cam=link(bpy.data.objects.new('c',bpy.data.cameras.new('c'))); sc.camera=cam; cam.data.clip_start=.01
def shoot(loc,to,lens,f=None,focus=None,roll=0):
    cam.location=loc; look(cam,to); cam.rotation_euler=(cam.rotation_euler.to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler(); cam.data.lens=lens; cam.data.dof.use_dof=f is not None
    if f: cam.data.dof.aperture_fstop=f; cam.data.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
ease=lambda t:1-(1-min(max(t,0),1))**3
sm=lambda t:(lambda x:x*x*(3-2*x))(min(max(t,0),1))
mix=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*t
def glow(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.25,1,.68,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
exec(open(HERE+'/shots.py').read())
fr=sys.argv[3] if len(sys.argv)>3 else f'0-{N-1}'
fr=list(range(int(fr.split('-')[0]),int(fr.split('-')[1])+1)) if '-' in fr else [int(x) for x in fr.split(',')]
step=int(E('STEP','1')); off=int(E('OFF','0')); fr=fr[off::step]
png=sc.render.film_transparent; I_=sc.render.image_settings; I_.file_format='PNG' if png else 'JPEG'; I_.color_mode='RGBA' if png else 'RGB'; I_.quality=95; I_.compression=20
for i in fr:
    p=f'{out}/{i:04d}.'+('png' if png else 'jpg')
    if os.path.exists(p) and not E('FORCE'): continue
    frame(i); sc.render.filepath=p; bpy.ops.render.render(write_still=True)
