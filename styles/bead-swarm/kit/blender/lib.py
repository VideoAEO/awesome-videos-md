import bpy,math,random,sys,os
from mathutils import Vector,Matrix
import bmesh
sc=bpy.context.scene
def reset():
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'; c=sc.cycles; c.samples=48; c.use_adaptive_sampling=True; c.adaptive_threshold=.06
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transmission_bounces=5; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
    sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.render.use_persistent_data=True; sc.render.fps=24
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; return sc
def hexc(h):
    h=h.lstrip('#'); h=h if len(h)==6 else ''.join(x*2 for x in h); f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))
C=lambda c:hexc(c) if isinstance(c,str) else c
def world(c,s=1): b=sc.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*C(c),1); b.inputs[1].default_value=s
def mat(n,c,r=.5,m=0,spec=.5,em=0,emc=None,trans=0,bump=0,bs=40,coat=0,vary=0,ior=1.45,wood=False):
    M=bpy.data.materials.new(n); M.use_nodes=True; t=M.node_tree; b=t.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=(*C(c),1); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Specular IOR Level'].default_value=spec
    I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
    if em: I['Emission Color'].default_value=(*C(emc or c),1); I['Emission Strength'].default_value=em
    if bump or vary or wood:
        g=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); t.links.new(g.outputs['Object'],mp.inputs[0])
        if wood: mp.inputs['Scale'].default_value=(.35,5,5)
        z=t.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=bs; z.inputs['Detail'].default_value=6; t.links.new(mp.outputs[0],z.inputs['Vector'])
        if bump: B=t.nodes.new('ShaderNodeBump'); B.inputs['Strength'].default_value=bump; B.inputs['Distance'].default_value=.02; t.links.new(z.outputs[0],B.inputs['Height']); t.links.new(B.outputs[0],I['Normal'])
        if vary or wood:
            v=vary or .5; R=t.nodes.new('ShaderNodeValToRGB'); e=R.color_ramp.elements; k=C(c); e[0].position=.3; e[1].position=.7; e[0].color=(*[x*(1-v) for x in k],1); e[1].color=(*[min(1,x*(1+v)) for x in k],1); t.links.new(z.outputs[0],R.inputs[0]); t.links.new(R.outputs[0],I['Base Color'])
    return M
def img(n,path,em=0,r=.6):
    M=mat(n,(1,1,1),r); t=M.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path); t.links.new(i.outputs[0],b.inputs['Base Color'])
    if em: t.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em; b.inputs['Base Color'].default_value=(0,0,0,1)
    return M
def shade(n,c,glow=0,gc='#FFB46A',fabric=True,edge=1.):
    """lamp shade: diffuse + translucent, glows evenly when lit"""
    M=bpy.data.materials.new(n); M.use_nodes=True; t=M.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes['Material Output']
    b.inputs['Base Color'].default_value=(*C(c),1); b.inputs['Roughness'].default_value=.7 if fabric else .18; b.inputs['Coat Weight'].default_value=0 if fabric else .4
    tr=t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(*C(c),1); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.45
    t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); last=mx
    if glow:
        k=[a*b_ for a,b_ in zip(C(c),C(gc))]; e=t.nodes.new('ShaderNodeEmission'); e.name='glow'; e.inputs[0].default_value=(*k,1)
        g=t.nodes.new('ShaderNodeTexCoord'); s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Generated'],s.inputs[0]); R=t.nodes.new('ShaderNodeMapRange'); R.inputs[1].default_value=0; R.inputs[2].default_value=1; R.inputs[3].default_value=glow*.62; R.inputs[4].default_value=glow*.2; t.links.new(s.outputs[2],R.inputs[0]); t.links.new(R.outputs[0],e.inputs[1])
        a=t.nodes.new('ShaderNodeAddShader'); t.links.new(mx.outputs[0],a.inputs[0]); t.links.new(e.outputs[0],a.inputs[1]); last=a
    t.links.new(last.outputs[0],o.inputs[0]); return M
def add(o,m=None,loc=None,rot=None,sm=True):
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if loc is not None:o.location=loc
    if rot is not None:o.rotation_euler=rot
    if sm and o.type=='MESH': o.data.shade_smooth()
    return o
def lathe(p,m,loc=(0,0,0),seg=96,pleat=0,s=1,sm=True,caps=False):
    """p=[(radius,z)...] ; pleat = depth of vertical folds"""
    q=[]; 
    for a,b in zip(p,p[1:]): q+=[(a[0]+(b[0]-a[0])*i/3,a[1]+(b[1]-a[1])*i/3) for i in range(3)]
    q.append(p[-1]); V=[];F=[]
    for r,z in q:
        for i in range(seg):
            a=2*math.pi*i/seg; rr=max(1e-4,r*(1-(pleat if i%2 else 0))); V.append((rr*math.cos(a)*s,rr*math.sin(a)*s,z*s))
    for j in range(len(q)-1):
        for i in range(seg): F.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.update(); return add(bpy.data.objects.new('l',me),m,loc,sm=sm and not pleat)
def smooth(pts,n=8):
    out=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n; out.append(tuple(max(0,.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3)) for j in(0,1)))
    return out+[pts[-1]]
def box(sz,loc,m,bev=.0,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); me=bpy.data.meshes.new('b'); bmesh.ops.scale(bm,vec=sz,verts=bm.verts); bm.to_mesh(me); o=add(bpy.data.objects.new('b',me),m,loc,rot,sm=False)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=4; me.shade_smooth()
    return o
def ball(r,loc,m,seg=48):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r); me=bpy.data.meshes.new('s'); bm.to_mesh(me); return add(bpy.data.objects.new('s',me),m,loc)
def plane(w,h,loc,m,rot=(0,0,0)):
    me=bpy.data.meshes.new('p'); x,y=w/2,h/2; me.from_pydata([(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=c
    return add(bpy.data.objects.new('p',me),m,loc,rot,sm=False)
def tube(pts,r,m,cyc=False):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; s=cu.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=3; s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    return add(bpy.data.objects.new('t',cu),m)
def light(kind,loc,e,c='#FFFFFF',size=1,to=None,spot=1.2,vis=False):
    l=bpy.data.lights.new('L',kind); l.energy=e; l.color=C(c)
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=spot; l.spot_blend=.8
    o=bpy.data.objects.new('L',l); sc.collection.objects.link(o); o.location=loc; o.visible_camera=vis
    if to is not None: o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(loc,to,lens=50,f=0,foc=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.lens=lens; aim(o,loc,to)
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(foc or to)-Vector(loc)).length
    return o
def aim(o,loc,to): o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def terrain(sz,n,f,m,loc=(0,0,0)):
    V=[(sz*(i/(n-1)-.5),sz*(j/(n-1)-.5),0) for j in range(n) for i in range(n)]; V=[(x,y,f(x,y)) for x,y,_ in V]
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); me.update(); return add(bpy.data.objects.new('g',me),m,loc)
# ---- the lamps. every lamp stands on z=0, about 1 unit high
_k=[0]
def lamp(kind,loc=(0,0,0),s=1,base='#D9C9B0',sh='#F3E2C4',lit=0,rough=.25,metal=0,gc='#FFB46A',power=1):
    _k[0]+=1; n=str(_k[0]); X,Y,Z=loc; L=lambda z:(X,Y,Z+z*s)
    B=mat('base'+n,base,rough,metal,coat=.5 if not metal else 0,bump=.06 if not metal else 0,bs=9); S=shade('shade'+n,sh,lit,gc,fabric=kind in(0,3,5)); br=mat('br'+n,'#C79A54',.28,1); hz=.7
    if kind==0:   # cone shade on a round pot
        lathe(smooth([(.0,0),(.17,.0),(.2,.03),(.27,.16),(.24,.3),(.1,.4),(.05,.46),(.04,.52)]),B,loc,s=s); lathe([(.03,.5),(.03,.62)],br,loc,s=s); lathe([(.36,.53),(.355,.53),(.19,.98),(.2,.98)],S,loc,s=s); hz=.72
    if kind==1:   # globe on a block
        lathe(smooth([(0,0),(.2,0),(.21,.02),(.21,.2),(.19,.22),(.08,.23)],5),B,loc,s=s); lathe([(.09,.22),(.09,.27),(.07,.28)],br,loc,s=s); ball(.3*s,L(.55),S); hz=.55
    if kind==2:   # mushroom
        lathe(smooth([(0,0),(.2,0),(.2,.02),(.09,.08),(.06,.25),(.055,.5),(.07,.62)]),B,loc,s=s); lathe(smooth([(.40,.56),(.39,.6),(.33,.76),(.2,.88),(.06,.92),(0,.925)]),S,loc,s=s); lathe([(.40,.56),(.07,.6)],S,loc,s=s); hz=.52
    if kind==3:   # pleated drum on stacked balls
        for z,r in((.09,.13),(.27,.1),(.41,.075)): ball(r*s,L(z+.01),B)
        lathe([(.03,.45),(.03,.6)],br,loc,s=s); lathe([(.3,.52),(.3,.94)],S,loc,s=s,pleat=.07,seg=120); hz=.72
    if kind==4:   # tall ribbed column of glass
        lathe([(0,0),(.19,0),(.19,.07),(.0,.07)],br,loc,s=s,sm=False); pts=[(.13+.035*(1-((i%8)/4-1)**2),.07+i*.9/64) for i in range(65)]; lathe(pts+[(0,.975)],S,loc,s=s); hz=.5
    if kind==5:   # wide hat on a thin bent arm
        lathe([(0,0),(.2,0),(.2,.045),(.0,.05)],B,loc,s=s); tube([L(.04),(X-.02*s,Y,Z+.4*s),(X-.05*s,Y,Z+.95*s),(X+.18*s,Y,Z+1.06*s),(X+.3*s,Y,Z+.92*s),(X+.3*s,Y,Z+.8*s)],.016*s,br); lathe([(.27,.58),(.1,.8),(.03,.82)],S,(X+.3*s,Y,Z),s=s); hz=.62; X+=.3*s
    if lit: light('POINT',(X,Y,Z+hz*s-(.0 if kind not in(1,4) else 0)),14*lit*s*s*power,gc,.06*s)
    return B
def render(p,w=None,h=None,spp=None):
    if w: sc.render.resolution_x,sc.render.resolution_y=w,h
    if spp: sc.cycles.samples=spp
    sc.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True)
