"""Builds the car, wheels and materials in Blender from the meshed shape and the flat masks."""
import bpy, numpy as np, math
from mathutils import Vector, Matrix
D=bpy.data
class Mat:
    def __init__(s,n): s.m=D.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,k,**kw):
        x=s.t.nodes.new('ShaderNode'+k); [setattr(x,a,b) for a,b in kw.items()]; return x
    def l(s,a,b): s.t.links.new(a,b)
    def f(s,op,a,b=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
    def set(s,**k): [setattr(s.b.inputs[a.replace('_',' ')],'default_value',v) for a,v in k.items()]; return s
    def mix(s,f,a,b,t='RGBA'):
        x=s.n('Mix',data_type=t); i=(6,7) if t=='RGBA' else (2,3); o=2 if t=='RGBA' else 0
        for q,v in ((0,f),(i[0],a),(i[1],b)):
            if hasattr(v,'links'): s.l(v,x.inputs[q])
            else: x.inputs[q].default_value=v
        return x.outputs[o]
def smooth(a,b): return lambda m,v:m.f('MULTIPLY_ADD',v,1/(b-a))
def link(o): bpy.context.scene.collection.objects.link(o); return o
def obj(n,v,F,nrm=None,mat=None):
    me=D.meshes.new(n); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth()
    if nrm is not None: me.normals_split_custom_set_from_vertices(nrm.tolist())
    o=link(D.objects.new(n,me)); mat and me.materials.append(mat); return o
def img(p): i=D.images.load(p,check_existing=True); i.colorspace_settings.name='Non-Color'; return i
def lathe(n,prof,mat,seg=160):
    a=np.linspace(0,2*np.pi,seg,endpoint=False); P=np.array(prof); v=np.stack([np.outer(P[:,0],np.cos(a)),np.repeat(P[:,1:2],seg,1),np.outer(P[:,0],np.sin(a))],-1).reshape(-1,3); i=np.arange(len(P)-1)[:,None]*seg; j=np.arange(seg)[None]; k=(j+1)%seg
    F=np.stack([i+j,i+k,i+seg+k,i+seg+j],-1).reshape(-1,4)[:,::-1]; o=obj(n,v.astype(np.float32),F.astype(np.int32),None,mat); return o
class Car:
    def __init__(s,npz,masks,paint=(.60,.70,.68)):
        z=np.load(npz); s.root=link(D.objects.new('car',None)); s.masks=masks; s.lamps={}; pm=s.paint(paint); gm=s.glass()
        s.body=obj('body',z['body_v'],z['body_f'],z['body_n'],pm); at=s.body.data.attributes.new('blk','FLOAT','POINT'); at.data.foreach_set('value',z['body_blk']); s.can=obj('canopy',z['canopy_v'],z['canopy_f'],z['canopy_n'],gm)
        for o in(s.body,s.can): o.parent=s.root
        s.wheels=[s.wheel(x,m,r) for x,r in((1.46,.335),(-1.50,.345)) for m in(1,-1)]
    def lamp(s,m,name,col):
        v=m.n('Value',label=name); v.name=name; v.outputs[0].default_value=0; s.lamps[name]=v.outputs[0]; return v.outputs[0]
    def proj(s,m,co,file,u0,u1,v0,v1,a,b):
        sp=m.n('SeparateXYZ'); m.l(co,sp.inputs[0]); c=m.n('CombineXYZ'); m.l(m.f('DIVIDE',m.f('SUBTRACT',sp.outputs[a],u0),u1-u0),c.inputs[0]); m.l(m.f('DIVIDE',m.f('SUBTRACT',sp.outputs[b],v0),v1-v0),c.inputs[1]); t=m.n('TexImage',interpolation='Linear',extension='CLIP'); t.image=img(f'{s.masks}/{file}.png'); m.l(c.outputs[0],t.inputs[0]); q=m.n('SeparateColor'); m.l(t.outputs[0],q.inputs[0]); return [m.f('MULTIPLY',o,1.) for o in q.outputs[:3]]
    def paint(s,col):
        m=Mat('paint'); tc=m.n('TexCoord'); co=tc.outputs['Object']; nz=m.n('SeparateXYZ'); m.l(tc.outputs['Normal'],nz.inputs[0]); ps=m.n('SeparateXYZ'); m.l(co,ps.inputs[0]); ny=m.f('ABSOLUTE',nz.outputs[1]); st=lambda v,a,b:m.f('MULTIPLY',m.f('SUBTRACT',v,a),1/(b-a),clamp=True)
        side=s.proj(m,co,'side',-3.05,2.65,0,1.2,0,2); fr=s.proj(m,co,'front',-1.1,1.1,0,1.0,1,2); re=s.proj(m,co,'rear',-1.1,1.1,0,1.2,1,2); tp=s.proj(m,co,'top',-3.05,2.65,-1.1,1.1,0,1)
        ws=st(ny,.50,.55); wf=m.f('MULTIPLY',st(ps.outputs[0],1.72,1.74),st(nz.outputs[0],.03,.06)); wr=m.f('MULTIPLY',st(ps.outputs[0],-2.45,-2.47),st(nz.outputs[0],-.03,-.06)); wt=st(nz.outputs[2],.45,.52)
        sumc=lambda i,parts:__import__('functools').reduce(lambda a,b:m.f('MAXIMUM',a,b),[m.f('MULTIPLY',p[i],w) for p,w in parts])
        P=[(side,ws),(fr,wf),(re,wr),(tp,wt)]; gr=sumc(0,P); bk=m.f('MAXIMUM',m.f('MAXIMUM',sumc(1,P),0.),0.); at=m.n('Attribute',attribute_name='blk'); bk=m.f('MAXIMUM',bk,at.outputs['Fac']); un=st(ps.outputs[2],.150,.146); bk=m.f('MAXIMUM',bk,un)
        # satin pearl paint; carbon weave on the black parts
        w=m.n('TexWave',wave_type='BANDS',bands_direction='DIAGONAL'); w.inputs['Scale'].default_value=70; w.inputs['Distortion'].default_value=0; m.l(co,w.inputs[0]); ck=m.n('TexChecker'); ck.inputs['Scale'].default_value=170; m.l(co,ck.inputs[0]); cv=m.mix(m.f('MULTIPLY',ck.outputs[1],.6),(.006,.007,.008,1),(.030,.034,.038,1))
        m.l(m.mix(m.f('MAXIMUM',bk,m.f('MULTIPLY',gr,.95)),(*col,1),cv),m.b.inputs['Base Color'])
        m.set(Metallic=.55,Coat_Weight=.9,Coat_Roughness=.035); m.l(m.mix(bk,.34,.42,'FLOAT'),m.b.inputs['Roughness']); m.l(m.mix(bk,.55,0.,'FLOAT'),m.b.inputs['Metallic'])
        pass
        # lamps
        s.lamp(m,'head',0); s.lamp(m,'tail',0); s.lamp(m,'flank',0); s.lamp(m,'sweep',0)
        sw=m.f('LESS_THAN',m.f('ABSOLUTE',ps.outputs[1]),s.lamps['sweep'])
        E=[(m.f('MULTIPLY',m.f('MULTIPLY',fr[2],wf),m.f('MULTIPLY',s.lamps['head'],sw)),(.86,.96,1,1)),(m.f('MULTIPLY',m.f('MULTIPLY',re[2],wr),m.f('MULTIPLY',s.lamps['tail'],sw)),(1,.022,.012,1)),(m.f('MULTIPLY',m.f('MULTIPLY',side[2],ws),s.lamps['flank']),(.25,.92,.95,1))]; acc=None; last=m.b.outputs[0]
        for k,c in E:
            e=m.n('Emission'); e.inputs[0].default_value=c; m.l(k,e.inputs[1]); a=m.n('AddShader'); m.l(last,a.inputs[0]); m.l(e.outputs[0],a.inputs[1]); last=a.outputs[0]
        m.l(last,m.o.inputs[0]); s.pm=m; return m.m
    def glass(s):
        m=Mat('glass'); tc=m.n('TexCoord'); co=tc.outputs['Object']; g=s.proj(m,co,'glass',-3.05,2.65,0,1.2,0,2); s.lamp(m,'outline',0); s.lamp(m,'blade',0); s.lamp(m,'cabin',0); s.lamp(m,'sweepx',0)
        m.set(Roughness=.16,Coat_Weight=1.,Coat_Roughness=.02); m.l(m.mix(g[1],(.010,.012,.014,1),(.0025,.004,.0055,1)),m.b.inputs['Base Color']); m.l(m.mix(g[1],.30,.03,'FLOAT'),m.b.inputs['Roughness'])
        ps=m.n('SeparateXYZ'); m.l(co,ps.inputs[0]); bl=m.f('MULTIPLY',m.f('LESS_THAN',ps.outputs[0],-2.94),m.f('LESS_THAN',m.f('ABSOLUTE',ps.outputs[1]),.012)); bl=m.f('MULTIPLY',bl,m.f('GREATER_THAN',ps.outputs[2],.66)); bl=m.f('MULTIPLY',bl,m.f('LESS_THAN',ps.outputs[2],.95))
        fall=m.f('MULTIPLY',g[1],m.f('POWER',m.f('MULTIPLY',m.f('SUBTRACT',.99,ps.outputs[2]),3.0,clamp=True),2.2))
        E=[(m.f('MULTIPLY',m.f('MULTIPLY',g[0],m.f('GREATER_THAN',ps.outputs[0],s.lamps['sweepx'])),s.lamps['outline']),(.10,.90,.95,1)),(m.f('MULTIPLY',bl,s.lamps['blade']),(1,.022,.012,1)),(m.f('MULTIPLY',fall,s.lamps['cabin']),(.06,.62,.66,1))]; last=m.b.outputs[0]
        for k,c in E: e=m.n('Emission'); e.inputs[0].default_value=c; m.l(k,e.inputs[1]); a=m.n('AddShader'); m.l(last,a.inputs[0]); m.l(e.outputs[0],a.inputs[1]); last=a.outputs[0]
        m.l(last,m.o.inputs[0]); return m.m
    def wheel(s,x,m,r):
        if not hasattr(s,'wm'):
            t=Mat('tyre').set(Roughness=.62); t.b.inputs['Base Color'].default_value=(.010,.011,.012,1); d=Mat('disc').set(Roughness=.24,Metallic=.9,Coat_Weight=.5); d.b.inputs['Base Color'].default_value=(.055,.062,.066,1); e=Mat('ring'); v=s.lamp(e,'ring',0); em=e.n('Emission'); em.inputs[0].default_value=(.45,.95,1,1); e.l(v,em.inputs[1]); e.l(em.outputs[0],e.o.inputs[0]); b=Mat('hubs').set(Roughness=.2,Metallic=1.); b.b.inputs['Base Color'].default_value=(.62,.70,.70,1); k=Mat('gap').set(Roughness=.6); k.b.inputs['Base Color'].default_value=(.003,.003,.004,1); s.wm=(t.m,d.m,e.m,b.m,k.m)
        T,Dk,R,H,K=s.wm; w=link(D.objects.new('wheel',None)); w.parent=s.root; yy=.925 if x>0 else .80; w.location=(x,m*yy,r); w.scale=(1,m,1); q=r-.262
        tyre=[(.262,-.235),(.262+q*.55,-.25),(r-.018,-.238),(r-.003,-.215),(r,-.18),(r,-.06),(r-.003,-.028),(r-.018,-.006),(.262+q*.55,.006),(.268,-.004),(.262,-.012)]
        disc=[(.262,-.012),(.256,-.004),(.243,-.004),(.240,-.012)]; dish=[(.226,-.014),(.21,-.018),(.13,-.040),(.075,-.046),(.066,-.036),(.052,-.030),(0.0005,-.027)]
        ps=[lathe('tyre',tyre,T),lathe('rim',disc,H),lathe('gap',[(.262,-.03),(.01,-.075)],K),lathe('ring',[(.2375,-.016),(.2335,-.0125),(.2295,-.0125),(.2265,-.016)],R),lathe('hub',[(.062,-.036),(.058,-.026),(.05,-.022),(.0005,-.020)],H)]
        # turbine vanes: thin twisted blades between hub and ring
        n=30; a=np.linspace(0,2*np.pi,n,endpoint=False); rr=np.linspace(.064,.227,14); V=[];F=[]
        for i,t in enumerate(a):
            for j,u in enumerate(rr):
                k=(u-.064)/.163; tw=.42*k*k; wd=(.011+.022*k); yb=-.044+.028*k**1.6
                for sgn,dy in((-1,-.020),(-.55,.0),(.55,.003),(1,-.004)): an=t+tw+sgn*wd/u*.5; V.append((u*np.cos(an),yb+dy,u*np.sin(an)))
            b0=i*14*4
            for j in range(13):
                for c in range(3): F.append((b0+j*4+c,b0+j*4+c+1,b0+j*4+c+5,b0+j*4+c+4))
        ps.append(obj('vane',np.array(V,np.float32),np.array(F,np.int32),None,Dk))
        for o in ps: o.parent=w
        return w
    def light(s,**k):
        for a,v in k.items(): s.lamps[a].node.outputs[0].default_value=v
def setup(w=1280,h=720,spp=64,world=(0,0,0),ws=1.):
    [D.objects.remove(o) for o in list(D.objects) if o.name in("Cube","Light","Camera")]; sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.035; sc.cycles.use_denoising=True; sc.cycles.denoising_prefilter='FAST'; sc.cycles.use_light_tree=False; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=1; sc.cycles.glossy_bounces=3; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.render.use_persistent_data=True
    sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform='Standard'; sc.render.film_transparent=False
    wd=D.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(*world,1); bg.inputs[1].default_value=ws; return sc
def area(loc,to,sx,sy,e,col=(1,1,1),vis=False,spread=180):
    l=link(D.objects.new('a',D.lights.new('a','AREA'))); l.data.shape='RECTANGLE'; l.data.size=sx; l.data.size_y=sy; l.data.energy=e; l.data.color=col; l.data.spread=math.radians(spread); l.location=loc; l.rotation_euler=(Vector(loc)-Vector(to)).to_track_quat('Z','Y').to_euler(); l.visible_camera=vis; return l
def cam(loc,to,lens=50,fst=None,focus=None,roll=0):
    sc=bpy.context.scene; c=sc.camera
    if c is None: c=link(D.objects.new('cam',D.cameras.new('cam'))); sc.camera=c; c.data.clip_start=.01
    c.location=loc; q=(Vector(loc)-Vector(to)).to_track_quat('Z','Y'); c.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); c.data.lens=lens; c.data.dof.use_dof=bool(fst)
    if fst: c.data.dof.aperture_fstop=fst; c.data.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
    return c
