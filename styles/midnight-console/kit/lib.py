"""Shared Blender (bpy) helpers and the made-up product: Tarrow One, a small projector. Units are centimetres."""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=os.path.join(HERE,'..','tex')
FPS=30
def reset(samples=32,res=(1280,720),blur=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03
    s.cycles.max_bounces=6; s.cycles.glossy_bounces=4; s.cycles.transmission_bounces=6; s.cycles.transparent_max_bounces=8; s.cycles.diffuse_bounces=2
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.sample_clamp_indirect=4
    s.render.resolution_x,s.render.resolution_y=res; s.render.resolution_percentage=100; s.render.fps=FPS
    s.render.use_motion_blur=blur; s.render.motion_blur_shutter=.5; s.render.use_persistent_data=True
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
    return s
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def empty(name,parent=None):
    return link(bpy.data.objects.new(name,None),parent)
# ---------- materials
def mat(name,base=(.5,.5,.5),metal=0,rough=.4,spec=.5,emit=None,es=0,coat=0,trans=0,ior=1.45,aniso=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; i=b.inputs
    i['Base Color'].default_value=(*base,1); i['Metallic'].default_value=metal; i['Roughness'].default_value=rough
    i['Specular IOR Level'].default_value=spec; i['Coat Weight'].default_value=coat; i['Transmission Weight'].default_value=trans; i['IOR'].default_value=ior
    i['Anisotropic'].default_value=aniso
    if emit: i['Emission Color'].default_value=(*emit,1); i['Emission Strength'].default_value=es
    return m
def grain(m,scale=60,bump=.05,dist=.01,rough=(.36,.5)):
    """Bead-blasted metal: a very fine bump plus a little change in roughness."""
    t=m.node_tree; b=t.nodes['Principled BSDF']; co=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=3; t.links.new(co.outputs['Object'],n.inputs['Vector'])
    bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=dist
    t.links.new(n.outputs['Fac'],bu.inputs['Height']); t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
    r=t.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=rough[0]; r.inputs['To Max'].default_value=rough[1]
    t.links.new(n.outputs['Fac'],r.inputs['Value']); t.links.new(r.outputs['Result'],b.inputs['Roughness']); return m
MATS={}
def M(k):
    if k in MATS:
        try: MATS[k].name; return MATS[k]
        except ReferenceError: MATS.clear()
    d={
     'body':lambda:grain(mat('body',(.115,.135,.205),1,.42)),
     'bodydark':lambda:grain(mat('bodydark',(.055,.066,.10),1,.5),rough=(.42,.58)),
     'gloss':lambda:mat('gloss',(.004,.005,.007),0,.06,.6,coat=1),
     'rubber':lambda:mat('rubber',(.008,.008,.01),0,.55,.3),
     'hole':lambda:mat('hole',(.002,.002,.003),0,.7,.1),
     'steel':lambda:mat('steel',(.42,.44,.48),1,.28),
     'blade':lambda:mat('blade',(.30,.32,.36),1,.30,aniso=.7),
     'black':lambda:mat('black',(.012,.013,.016),0,.35,.5),
     'chip':lambda:mat('chip',(.018,.02,.026),0,.32,.5),
     'solder':lambda:mat('solder',(.75,.77,.8),1,.22),
     'ceramic':lambda:mat('ceramic',(.35,.30,.24),0,.4),
     'copper':lambda:mat('copper',(.62,.55,.52),1,.25),
     'glass':lambda:mat('glass',(1,1,1),0,.0,.5,trans=1,ior=1.5),
     'white':lambda:mat('white',(.86,.86,.88),0,.28,.5),
    }[k]
    MATS[k]=d(); return MATS[k]
def emit(name,col=(1,1,1),s=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=s; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
# ---------- meshes
def mesh(name,verts,faces,m=None,smooth=30,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.validate()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); link(o,parent)
    if m: me.materials.append(m)
    if smooth: smoothby(o,smooth)
    return o
def smoothby(o,deg=30):
    me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(deg))
def rrect(w,h,r,n=14):
    p=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1):
            a=math.radians(a0+90*k/n); p.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return p
def loft(name,rings,m,smooth=30,parent=None,cap=(True,True)):
    """rings: list of (outline points, z). Joined into one solid."""
    n=len(rings[0][0]); v=[]; f=[]
    for pts,z in rings: v+=[(x,y,z) for x,y in pts]
    for i in range(len(rings)-1):
        for k in range(n):
            a=i*n+k; b=i*n+(k+1)%n; f.append((a,b,b+n,a+n))
    if cap[0]: f.append(tuple(range(n))[::-1])
    if cap[1]: f.append(tuple(range((len(rings)-1)*n,len(rings)*n)))
    return mesh(name,v,f,m,smooth,parent)
def slab(name,w,d,z0,z1,r,ch,m,parent=None,n=14,steps=5,chb=None):
    """Rounded slab with a rounded edge of radius ch on top and chb below."""
    chb=ch if chb is None else chb; R=[]
    for k in range(steps+1):
        a=math.pi/2*k/steps; i=chb*(1-math.sin(a)); R.append((rrect(w-2*i,d-2*i,max(r-i,.01),n),z0+chb*(1-math.cos(a))))
    for k in range(steps+1):
        a=math.pi/2*k/steps; i=ch*(1-math.cos(a)); R.append((rrect(w-2*i,d-2*i,max(r-i,.01),n),z1-ch*(1-math.sin(a))))
    return loft(name,R,m,35,parent)
def cyl(name,r,z0,z1,m,ch=.03,n=64,parent=None,axis='z'):
    c=[(math.cos(2*math.pi*k/n),math.sin(2*math.pi*k/n)) for k in range(n)]
    R=[([(x*(r-ch),y*(r-ch)) for x,y in c],z0),([(x*r,y*r) for x,y in c],z0+ch),([(x*r,y*r) for x,y in c],z1-ch),([(x*(r-ch),y*(r-ch)) for x,y in c],z1)]
    o=loft(name,R,m,35,parent)
    if axis=='y': o.data.transform(Matrix.Rotation(math.radians(90),4,'X'))
    if axis=='x': o.data.transform(Matrix.Rotation(math.radians(90),4,'Y'))
    return o
def ring(name,prof,m,n=128,parent=None,smooth=35):
    """Lathe a closed profile of (radius, z) round z."""
    v=[];f=[];p=len(prof)
    for k in range(n):
        a=2*math.pi*k/n; v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for k in range(n):
        for j in range(p):
            a=k*p+j;b=k*p+(j+1)%p;c=((k+1)%n)*p; f.append((a,b,c+(j+1)%p,c+j))
    return mesh(name,v,f,m,smooth,parent)
def cut(o,cutters):
    for c in cutters:
        md=o.modifiers.new('b','BOOLEAN'); md.operation='DIFFERENCE'; md.object=c; md.solver='EXACT'; md.material_mode='TRANSFER'
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    for c in cutters: bpy.data.objects.remove(c)
    smoothby(o,35)
def prism(pts,depth,axis,at,m):
    """Extruded outline used as a cutter. axis x: outline is (y,z). axis y: outline is (x,z)."""
    v=[];n=len(pts)
    for s in (-depth/2,depth/2):
        for a,b in pts: v.append((s+at[0],a+at[1],b+at[2]) if axis=='x' else (a+at[0],s+at[1],b+at[2]) if axis=='y' else (a+at[0],b+at[1],s+at[2]))
    f=[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    return mesh('cut',v,f,m,0)
# ---------- the product
W,D,H=23.0,15.0,4.6
def mark_pts(s=1.0,n=24):
    """Own logo: a ring made of three slanted leaves, like a lens iris. Outer arc, then inner arc back."""
    out=[]
    for k in range(3):
        a0=90+120*k; arc=lambda r,o:[(s*r*math.cos(math.radians(a0+o+100*j/n)),s*r*math.sin(math.radians(a0+o+100*j/n))) for j in range(n+1)]
        out.append(arc(1.2,0)+arc(.62,34)[::-1])
    return out
def device(parent=None,inside=False):
    """Front faces -y. Lens is left of centre on the front. Ports are on the +x side... all z from 0.45 (feet below)."""
    root=empty('tarrow',parent); z0=.45; zs=z0+H*.62
    b=M('body'); hole=M('hole')
    tong=[]
    low=slab('low',W,D,z0,zs-.05,2.5,.10,b,None,24,6,chb=.75); 
    lens=(-5.6,-D/2,z0+H*.50)
    cs=[]
    sx=W/2; pz=z0+1.62
    cs.append(prism([(-.80,-.24),(-.62,-.33),(.62,-.33),(.80,-.24),(.80,.33),(-.80,.33)],1.3,'x',(sx,-3.6,pz),hole))
    for y in (-1.3,.55): cs.append(prism(rrect(.95,.36,.179,8),1.3,'x',(sx,y,pz),hole))
    cs.append(prism([(.19*math.cos(a*math.pi/16),.19*math.sin(a*math.pi/16)) for a in range(32)],1.3,'x',(sx,2.15,pz),hole))
    for k in range(13): cs.append(prism(rrect(.17,1.5,.084,6),1.2,'y',(1.6+k*.46,-D/2,z0+1.6),hole))
    cut(low,cs)
    top=slab('top',W,D,zs+.05,z0+H,2.5,.32,b,None,24,8,chb=.10)
    seam=slab('seam',W-.35,D-.35,zs-.2,zs+.2,2.35,.02,M('hole'),None,24,2)
    core=slab('core',W-1.4,D-1.4,z0+.3,z0+H-.25,2.0,.1,M('hole'),None,16,2)
    for y in (-1.3,.55): parts0=slab('tong',.62,.09,-.35,.25,.04,.01,M('steel')); parts0.data.transform(Matrix.Translation((sx-.34,y,pz))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(90),4,'Z')); tong.append(parts0)
    # lens hole through both halves, then the barrel
    for o in (low,top,seam,core):
        c=cyl('cut',1.98,-2.6,2.6,hole,.01,96,axis='y'); c.data.transform(Matrix.Translation(lens)); cut(o,[c])
    parts=[low,top,seam,core]+tong
    L=empty('lens'); L.location=lens; L.rotation_euler=(math.radians(90),0,0)
    ring('bez',[(1.97,-.6),(1.97,.10),(1.90,.17),(1.76,.17),(1.70,.10),(1.62,-.5),(1.62,-.6)],M('steel'),160,L)
    for k in range(5): ring(f'baf{k}',[(1.63,-.55-k*.14),(1.63,-.48-k*.14),(1.42-.09*k,-.50-k*.14),(1.42-.09*k,-.53-k*.14)],M('black'),128,L)
    cyl('back',1.6,-2.4,-1.5,M('hole'),.02,64,L)
    g=[] ; n=24
    prof=[(1.45*math.sin(a*.55/n)/math.sin(.55),(math.cos(a*.55/n)-math.cos(.55))*2.0-.62) for a in range(n+1)]
    v=[];f=[];K=96
    for k in range(K):
        an=2*math.pi*k/K; v+=[(max(r,1e-4)*math.cos(an),max(r,1e-4)*math.sin(an),z) for r,z in prof]
    for k in range(K):
        for j in range(n): a=k*(n+1)+j;c=((k+1)%K)*(n+1)+j; f.append((a,a+1,c+1,c))
    gl=mesh('gl',v,f,mat('coat',(.006,.008,.016),0,.02,.9,coat=1),60,L)
    lamp=cyl('lamp',.9,-1.45,-1.40,emit('lamp',(.86,.92,1),0),.005,64,L); lamp.hide_render=True
    # logo: glossy inlay on the lid
    for p in mark_pts(.95):
        N=len(p); h=N//2; v=[(x+4.2,y,z0+H+dz) for dz in (-.1,.006) for x,y in p]
        f=[(j+o,j+1+o,N-2-j+o,N-1-j+o) for o in (0,N) for j in range(h-1)]+[(j,(j+1)%N,(j+1)%N+N,j+N) for j in range(N)]
        parts.append(mesh('mk',v,f,M('gloss'),0))
    for x in (-1,1):
        for y in (-1,1): parts.append(cyl('foot',1.0,.0,.8,M('rubber'),.12,48)); parts[-1].location=(x*(W/2-3),y*(D/2-3),0)
    for o in parts+[L]: o.parent=root
    root['lens']=L.name; return root
def area(loc,look,size,power,col=(1,1,1),shape='RECTANGLE',spread=180,parent=None):
    l=bpy.data.lights.new('a','AREA'); l.shape=shape; l.size=size[0]; l.size_y=size[1]; l.energy=power; l.color=col; l.spread=math.radians(spread)
    o=link(bpy.data.objects.new('a',l),parent); o.visible_camera=False; o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(lens=50,fstop=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_width=36; c.clip_start=.02; c.clip_end=2000; o=link(bpy.data.objects.new('c',c)); bpy.context.scene.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop
    return o
def aim(o,loc,look,roll=0,focus=None):
    o.location=loc; q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Euler((0,0,math.radians(roll))).to_quaternion()
    if focus is not None: o.data.dof.focus_distance=(Vector(focus)-Vector(loc)).length if hasattr(focus,'__len__') else focus
def ease(x,p=3): x=min(1,max(0,x)); return 4*x**3 if (x<.5 and p==3) else 1-(-2*x+2)**3/2
def outc(x,p=3): x=min(1,max(0,x)); return 1-(1-x)**p
def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*t
def bake(n,fn,objs):
    """Key every frame so Cycles can blur the motion."""
    for f in range(-1,n+1):
        fn(f/FPS)
        for o,paths in objs:
            for p in paths: o.keyframe_insert(p,frame=f)
def render(shot,frames,outdir):
    s=bpy.context.scene; os.makedirs(outdir,exist_ok=True)
    import time
    for f in frames:
        p=os.path.join(outdir,f'{f:04d}.png')
        if os.path.exists(p): continue
        t=time.time(); s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FRAME',shot,f,round(time.time()-t,1),flush=True)
