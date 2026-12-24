"""Every picture inside the lenses, rendered in Blender (Cycles, no image models).
python scenes.py <lake|winter|reef|wool|candy|china|donut|cactus|light|shroom|boat> <outdir> [start end step samples scale]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import *
import random
from mathutils import Matrix, Euler
SHOT,OUT=sys.argv[1],sys.argv[2]; A=sys.argv[3:]
N={'lake':84,'winter':84,'reef':120,'wool':42,'candy':42,'china':50}.get(SHOT,1)
st,en,step=[int(x) for x in A[:3]] if len(A)>2 else (0,N,1); SMP=int(A[3]) if len(A)>3 else {'candy':40}.get(SHOT,16); SC=float(A[4]) if len(A)>4 else 1
R=random.Random(7); rn=np.random.default_rng(5)
s,cam=reset(int(1280*SC),int(720*SC),SMP); COL=s.collection; s.view_settings.look='AgX - Punchy'
eio=lambda x:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(min(1,max(0,x)))

def vnoise(x,y,seed=0):
    xi=np.floor(x).astype(np.int64); yi=np.floor(y).astype(np.int64); fx=x-xi; fy=y-yi; fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy)
    h=lambda i,j:((np.sin(i*127.1+j*311.7+seed*74.7)*43758.5453)%1.0)
    return (h(xi,yi)*(1-fx)+h(xi+1,yi)*fx)*(1-fy)+(h(xi,yi+1)*(1-fx)+h(xi+1,yi+1)*fx)*fy
def fbm(x,y,o=6,seed=0,ridge=False):
    t=0;a=.5;tot=0
    for k in range(o):
        n=vnoise(x*2**k+k*17.3,y*2**k-k*9.1,seed+k); n=1-abs(2*n-1) if ridge else n; t+=a*n*(n if ridge else 1); tot+=a; a*=.5
    return t/tot
def grid(name,xs,ys,z,m):
    ny,nx=z.shape; v=np.stack([np.broadcast_to(xs,(ny,nx)),np.broadcast_to(ys[:,None],(ny,nx)),z],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); f=np.stack([i,i+1,i+nx+1,i+nx],1)
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel().astype(np.float32)); me.loops.add(len(f)*4); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype=np.int32)*4); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.materials.append(m)
    o=bpy.data.objects.new(name,me); COL.objects.link(o); return o
def inst(me,loc,sc=1,rot=(0,0,0),parent=None):
    o=bpy.data.objects.new('i',me); o.location=loc; o.scale=(sc,)*3 if np.isscalar(sc) else sc; o.rotation_euler=rot; COL.objects.link(o)
    if parent: o.parent=parent
    return o
def link(m,a,b): m.node_tree.links.new(a,b)
def bump(m,kind='noise',scale=5,strength=.3,detail=6,dist=.1,coord='Object',stretch=None):
    N_=m.node_tree.nodes; tc=N_.new('ShaderNodeTexCoord'); t=N_.new({'noise':'ShaderNodeTexNoise','vor':'ShaderNodeTexVoronoi','wave':'ShaderNodeTexWave'}[kind]); t.inputs['Scale'].default_value=scale
    if kind!='vor': t.inputs['Detail'].default_value=detail
    src=tc.outputs[coord]
    if stretch: mp=N_.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; link(m,src,mp.inputs[0]); src=mp.outputs[0]
    link(m,src,t.inputs['Vector']); b=N_.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    link(m,t.outputs['Distance' if kind=='vor' else 0],b.inputs['Height']); link(m,b.outputs[0],N_['Principled BSDF'].inputs['Normal']); return t,b
def upmix(m,color,lo=.55,hi=.75,amount=1):
    """paint upward faces with a second colour (snow, light)"""
    N_=m.node_tree.nodes; b=N_['Principled BSDF']; g=N_.new('ShaderNodeNewGeometry'); sp=N_.new('ShaderNodeSeparateXYZ'); link(m,g.outputs['Normal'],sp.inputs[0]); r=N_.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=lo; r.inputs['From Max'].default_value=hi; r.inputs['To Max'].default_value=amount; link(m,sp.outputs['Z'],r.inputs[0])
    mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; link(m,r.outputs[0],mx.inputs['Factor']); i=b.inputs['Base Color']
    if i.links: link(m,i.links[0].from_socket,mx.inputs['A'])
    else: mx.inputs['A'].default_value=i.default_value
    mx.inputs['B'].default_value=(*color,1); link(m,mx.outputs['Result'],i)
def fogify(near,far,ramp,power=1.0,maxf=1.0):
    """fade every surface into the sky colour with distance (camera rays only)"""
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree; N_=nt.nodes; out=next(n for n in N_ if n.type=='OUTPUT_MATERIAL'); 
        if not out.inputs['Surface'].links: continue
        src=out.inputs['Surface'].links[0].from_socket; cd=N_.new('ShaderNodeCameraData'); mr=N_.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=near; mr.inputs['From Max'].default_value=far; mr.inputs['To Max'].default_value=maxf; mr.interpolation_type='SMOOTHERSTEP' if power==1 else 'LINEAR'; link(m,cd.outputs['View Distance'],mr.inputs[0])
        lp=N_.new('ShaderNodeLightPath'); mu=N_.new('ShaderNodeMath'); mu.operation='MULTIPLY'; link(m,mr.outputs[0],mu.inputs[0]); link(m,lp.outputs['Is Camera Ray'],mu.inputs[1])
        ge=N_.new('ShaderNodeNewGeometry'); sp=N_.new('ShaderNodeSeparateXYZ'); link(m,ge.outputs['Incoming'],sp.inputs[0]); mr2=N_.new('ShaderNodeMapRange'); mr2.inputs['From Min'].default_value=1; mr2.inputs['From Max'].default_value=-1; link(m,sp.outputs['Z'],mr2.inputs[0]); cr=N_.new('ShaderNodeValToRGB'); setramp(cr,ramp); link(m,mr2.outputs[0],cr.inputs[0])
        em=N_.new('ShaderNodeEmission'); link(m,cr.outputs[0],em.inputs[0]); mx=N_.new('ShaderNodeMixShader'); link(m,mu.outputs[0],mx.inputs[0]); link(m,src,mx.inputs[1]); link(m,em.outputs[0],mx.inputs[2]); link(m,mx.outputs[0],out.inputs['Surface'])
def setramp(cr,ramp):
    e=cr.color_ramp.elements
    while len(e)<len(ramp): e.new(.5)
    for q,(p,c) in zip(e,ramp): q.position=p
    for q,(p,c) in zip(e,ramp): q.color=(*c,1)
def world(ramp,strength=1,light=None):
    """ramp over view height -1..1 (0..1). light: brighter fill for the scene only"""
    nt=s.world.node_tree; N_=nt.nodes; bg=N_['Background']; tc=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); mr=N_.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-1; nt.links.new(sp.outputs['Z'],mr.inputs[0]); cr=N_.new('ShaderNodeValToRGB'); setramp(cr,ramp); nt.links.new(mr.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength
    if light:
        lp=N_.new('ShaderNodeLightPath'); m=N_.new('ShaderNodeMapRange'); m.inputs['To Min'].default_value=light; m.inputs['To Max'].default_value=strength; nt.links.new(lp.outputs['Is Camera Ray'],m.inputs[0]); nt.links.new(m.outputs[0],bg.inputs[1])
    return bg,tc,cr
FR=[]  # per-frame callbacks: f(i, t)

def lake(winter):
    ramp=[(0,(.55,.68,.82)),(.5,(.80,.87,.93)),(.56,(.50,.70,.92)),(.75,(.13,.32,.72))] if not winter else [(0,(.10,.16,.34)),(.5,(.42,.40,.62)),(.55,(.16,.22,.50)),(.75,(.015,.03,.12))]
    bg,tc,cr=world(ramp,1.0,light=1.15 if not winter else 1.5)
    if winter: # aurora curtains and stars
        nt=s.world.node_tree; N_=nt.nodes; mp=N_.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.55); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); no=N_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=3; no.inputs['Distortion'].default_value=1.2; nt.links.new(mp.outputs[0],no.inputs['Vector'])
        r=N_.new('ShaderNodeValToRGB'); setramp(r,[(.50,(0,0,0)),(.60,(.05,.75,.45)),(.68,(.35,.25,.8)),(.8,(0,0,0))]); nt.links.new(no.outputs['Fac'],r.inputs[0]); ad=N_.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'
        sp=N_.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); hh=N_.new('ShaderNodeValToRGB'); setramp(hh,[(.08,(0,0,0)),(.2,(.85,)*3),(.5,(0,0,0))]); nt.links.new(sp.outputs['Z'],hh.inputs[0]); nt.links.new(hh.outputs[0],ad.inputs['Factor']); nt.links.new(cr.outputs[0],ad.inputs['A']); nt.links.new(r.outputs[0],ad.inputs['B']); nt.links.new(ad.outputs['Result'],bg.inputs[0])
    sun((math.radians(56),0,math.radians(38)),6.2 if not winter else .9,(1,.90,.72) if not winter else (.62,.72,1),.012)
    if not winter: s.view_settings.exposure=.42
    c=s.cycles; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2
    # mountains and shore. camera looks along +Y
    xs=np.linspace(-420,420,560); ys=np.linspace(60,620,360); X,Y=np.meshgrid(xs,ys); rise=np.clip((Y-150-30*np.sin(X/60))/260,0,1)**1.15
    z=rise*(112*fbm(X/170+3,Y/170,7,3,True)+46*fbm(X/40,Y/40,5,8))*(.75+.55*np.cos((X+70)/150)**2); shore=np.clip((Y-118-16*np.sin(X/38)-9*np.sin(X/13))/40,-1,1); z=z*1.15+shore*6+np.clip(shore,0,1)*8*fbm(X/14,Y/14,4,2)-1.9
    rock=mat('rock',(.20,.19,.19),.9); N_=rock.node_tree.nodes; b=N_['Principled BSDF']; ge=N_.new('ShaderNodeNewGeometry'); sp=N_.new('ShaderNodeSeparateXYZ'); link(rock,ge.outputs['Position'],sp.inputs[0]); no=N_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.045; no.inputs['Detail'].default_value=9; link(rock,ge.outputs['Position'],no.inputs['Vector'])
    ad=N_.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=70; link(rock,no.outputs['Fac'],ad.inputs[0]); link(rock,sp.outputs['Z'],ad.inputs[2]); sn=N_.new('ShaderNodeSeparateXYZ'); link(rock,ge.outputs['Normal'],sn.inputs[0]); a2=N_.new('ShaderNodeMath'); a2.operation='MULTIPLY_ADD'; a2.inputs[1].default_value=45; link(rock,sn.outputs['Z'],a2.inputs[0]); link(rock,ad.outputs[0],a2.inputs[2])
    mr=N_.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=240; link(rock,a2.outputs[0],mr.inputs[0]); cr2=N_.new('ShaderNodeValToRGB')
    setramp(cr2,[(.30,(.075,.12,.035)),(.40,(.10,.115,.055)),(.50,(.19,.18,.175)),(.64,(.30,.29,.29)),(.68,(.93,.95,1))] if not winter else [(.18,(.45,.52,.66)),(.30,(.86,.90,.98)),(.45,(.20,.21,.26)),(.50,(.9,.93,1)),(.68,(.93,.95,1))]); link(rock,mr.outputs[0],cr2.inputs[0]); link(rock,cr2.outputs[0],b.inputs['Base Color']); bp=N_.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=3; n3=N_.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=.22; n3.inputs['Detail'].default_value=8; link(rock,ge.outputs['Position'],n3.inputs['Vector']); link(rock,n3.outputs['Fac'],bp.inputs['Height']); link(rock,bp.outputs[0],b.inputs['Normal'])
    grid('mount',xs,ys,z,rock)
    # pines
    pine=mat('pine',(.022,.060,.028),.85); 
    if winter: upmix(pine,(.85,.9,1),.12,.45,.92)
    v=[];f=[]
    for k in range(7):
        z0=.8+k*1.05; r0=1.75*(1-k/7.6); n=11; base=len(v)
        for i in range(n): a=2*math.pi*i/n+k; q=r0*(1 if i%2 else .72); v.append((q*math.cos(a),q*math.sin(a),z0-(.35 if i%2 else 0)))
        v.append((0,0,z0+1.75)); f+=[(base+i,base+(i+1)%n,base+n) for i in range(n)]
    pm=mesh('pine',v,f,pine,smooth=False); pme=pm.data; pm.location=(0,-900,0)
    from bisect import bisect
    k=0
    for _ in range(9000):
        x=R.uniform(-300,300); y=R.uniform(108,250); i=int((x+420)/840*559); j=int((y-60)/560*359); h=z[j,i]
        if h<-.6 or h>52 or R.random()>math.exp(-max(0,h-6)/26): continue
        if float(vnoise(np.array([x/22]),np.array([y/22]),4)[0])<.32: continue
        inst(pme,(x,y,h-.4),R.uniform(.9,1.75),(0,0,R.uniform(0,6))); k+=1
        if k>2300: break
    # cabin with lit windows
    wood=mat('wood',(.16,.07,.03),.7); roofm=mat('roofm',(.09,.05,.045),.7); lit=mat('lit',(1,.6,.25),emis=(1,.50,.16),es=1.2 if not winter else 14)
    if winter: upmix(roofm,(.9,.93,1),.1,.3)
    cx,cy=58,116; cz=1.0; bpy.ops.mesh.primitive_cube_add(size=1,location=(cx,cy,cz+2.4)); o=bpy.context.object; o.scale=(11,7,5); o.data.materials.append(wood)
    mesh('roof',[(-6.6,-4.6,4.4),(6.6,-4.6,4.4),(6.6,4.6,4.4),(-6.6,4.6,4.4),(-6.6,0,8.4),(6.6,0,8.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],roofm,smooth=False).location=(cx,cy,cz)
    for dx in (-3.4,0,3.4): bpy.ops.mesh.primitive_cube_add(size=1,location=(cx+dx,cy-3.55,cz+2.7)); o=bpy.context.object; o.scale=(1.5,.1,1.7); o.data.materials.append(lit)
    # jetty
    for i in range(16): bpy.ops.mesh.primitive_cube_add(size=1,location=(cx-10-.2*i,cy-6-1.15*i,-.8)); o=bpy.context.object; o.scale=(3,1.0,.18); o.data.materials.append(roofm if winter else wood)
    # water
    w=mat('water',(.008,.045,.055) if not winter else (.02,.035,.075),.045 if not winter else .09,0); w.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.36; t1,b1=bump(w,'noise',.9 if not winter else .5,.30 if not winter else .10,5,.35,'Object',(1,2.1,1))
    bpy.ops.mesh.primitive_plane_add(size=1600,location=(0,300,-1.93)); wo=bpy.context.object; wo.data.materials.append(w)
    if winter: # ice sheets with snow
        ice=mat('ice',(.80,.87,.97),.6); bump(ice,'noise',.8,.25,6,.2)
        for _ in range(46):
            x,y=R.uniform(-75,90),R.uniform(-6,100)
            if abs(x)<9 and y<9: continue
            n=R.randint(6,10); r=R.uniform(1.4,4.8)*(1+y/60); q=[(r*R.uniform(.72,1.1)*math.cos(2*math.pi*i/n)*1.35,r*R.uniform(.72,1.1)*math.sin(2*math.pi*i/n)) for i in range(n)]
            mesh('floe',[(a,b_,.10) for a,b_ in q]+[(a*1.03,b_*1.03,-.12) for a,b_ in q],[range(n)]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],ice,smooth=False,bevel=.05).location=(x,y,-1.9)
    P=build(); root=P['root']; root.rotation_euler=(0,0,math.radians(-28)); 
    if winter:
        for m in bpy.data.materials:
            if m.name.split('.')[0] in ('paint','wing','float'): upmix(m,(.93,.95,1),.72,.86,.96)
        wl=bpy.data.lights.new('cab','POINT'); wl.energy=120; wl.color=(1,.6,.28); wl.shadow_soft_size=.3; o=bpy.data.objects.new('cab',wl); o.parent=root; o.location=(.2,0,1.0); COL.objects.link(o)
        gm=next(m for m in bpy.data.materials if m.name=='glass'); b=gm.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.5,.16,1); b.inputs['Emission Strength'].default_value=1.6
        area((-14,-16,9),(0,0,0),10,1500,(.75,.82,1))
    else: area((-12,-18,8),(0,0,0),12,1100,(1,.95,.88))
    fogify(70,900,[(0,ramp[1][1]),(1,ramp[1][1])],2,.40 if not winter else .45)
    def fr(i,t):
        root.location=(-1.6+.035*i,0,.045*math.sin(t*2.1)); root.rotation_euler=(.018*math.sin(t*1.7),.012*math.sin(t*2.3+1),math.radians(-28)); P['prop'].rotation_euler=(i*.93,0,0)
        t1.inputs['Vector']; mp=w.node_tree.nodes['Mapping']; mp.inputs['Location'].default_value=(t*.35,t*.5,t*.25)
        u=i/83; look(cam,(-3.2+3.4*u,-19.5+1.1*u,1.7+.35*u),(.3+.6*u,0,1.75),39)
    FR.append(fr)

def curve(name,lines,m,res=3):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True
    for pts in lines:
        sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
        for p,(x,y,z,r) in zip(sp.points,pts): p.co=(x,y,z,1); p.radius=r
        sp.use_smooth=True
    o=bpy.data.objects.new(name,c); COL.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); COL.objects.unlink(o); return me
def coral(seed,depth=5,spread=.62,flat=1.0,r0=.12,ln=.62):
    q=random.Random(seed); out=[]
    def go(p,d,r,k):
        pts=[(*p,r)]; n=4
        for _ in range(n): d=(d+Vector((q.gauss(0,.16),q.gauss(0,.16)*flat,.07))).normalized(); p=p+d*ln*(.82**(depth-k))/n; pts.append((*p,r)); r*=.955
        out.append(pts)
        if k<=0: pts[-1]=(*pts[-1][:3],r*.8); return
        for j in range(q.choice((2,2,3))): e=(d+Vector((q.uniform(-1,1),q.uniform(-1,1)*flat,q.uniform(-.1,.7)))*spread).normalized(); go(p,e,r*.80,k-1)
    for _ in range(3): go(Vector((0,0,0)),Vector((q.uniform(-.6,.6),q.uniform(-.6,.6)*flat,1)).normalized(),r0,depth)
    return out
def reef():
    c=s.cycles; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3
    ramp=[(0,(.004,.05,.12)),(.42,(.012,.16,.30)),(.55,(.04,.36,.52)),(.72,(.16,.66,.76)),(.95,(.70,.97,.96))]
    world(ramp,1,light=.7); sun((math.radians(18),math.radians(12),0),2.6,(.80,1,.96),.02); area((9,-14,3),(0,0,0),9,800,(.85,.97,1)); area((-10,10,8),(0,0,0),8,500,(.4,.9,1))
    sand=mat('sand',(.42,.36,.24),.9); bump(sand,'wave',.55,.5,3,.18,'Object',(1,.45,1))
    G=bpy.data.objects.new('ground',None); COL.objects.link(G)
    xs=np.linspace(-60,95,420); ys=np.linspace(-45,60,300); X,Y=np.meshgrid(xs,ys); side=np.clip((np.abs(Y-2)-7)/26,0,1); z=-5.2+side*9*fbm(X/14,Y/14,5,3)+.7*fbm(X/5,Y/5,4,6); g=grid('bed',xs,ys,z,sand); g.parent=G
    hz=lambda x,y:z[min(299,max(0,int((y+45)/105*299))),min(419,max(0,int((x+60)/155*419)))]
    C=lambda n,c,r=.55:mat(n,c,r,coat=.25)
    reds=[C('c1',(.86,.10,.11)),C('c2',(.95,.34,.06)),C('c3',(.93,.20,.42)),C('c4',(.98,.66,.12)),C('c5',(.45,.20,.72)),C('c6',(.92,.86,.74)),C('c7',(.12,.55,.48))]
    for m in reds: bump(m,'noise',26,.35,3,.03); upmix(m,(1,.93,.80),.35,1.0,.28)
    kinds=[]
    for k in range(4): kinds.append(curve('br',coral(k,4,.72,1,.135,.85),reds[[0,1,5,2][k]]))
    for k in range(3): kinds.append(curve('fan',coral(20+k,6,.62,.10,.075,.80),reds[[4,2,3][k]],2))
    for k in range(2): # tube sponges
        L=[]
        for j in range(8): a=R.uniform(0,6.3); d=R.uniform(.05,.45); h=R.uniform(.7,1.9); r=R.uniform(.11,.19); L.append([(d*math.cos(a)*(1+u*.5),d*math.sin(a)*(1+u*.5),h*u,r*(.8+.45*u)) for u in np.linspace(0,1,7)])
        kinds.append(curve('tube',L,reds[[3,6][k]],4))
    bm=C('brain',(.55,.62,.20)); bump(bm,'vor',5,.9,2,.12); bm2=C('brain2',(.86,.45,.40)); bump(bm2,'vor',7,.9,2,.1); rk=mat('rk',(.20,.23,.25),.95); bump(rk,'noise',2.4,.9,8,.3); balls=[]
    for m,seed in ((bm,1),(bm2,2),(rk,3),(rk,4)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1,location=(0,-900,0)); o=bpy.context.object; co=np.array([v.co[:] for v in o.data.vertices]); a=.10 if m is not rk else .55; d=1+a*(2*fbm(co[:,0]*1.3+seed*9+co[:,2],co[:,1]*1.3+co[:,2]*.7,4,seed)-1)
        for v,q in zip(o.data.vertices,d): v.co*=q
        o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); balls.append(o.data)
    for _ in range(620):
        x,y=R.uniform(-40,80),R.choice((-1,1))*R.uniform(3.4,34)+1
        if y<0 and R.random()<.35: continue
        c=float(vnoise(np.array([x/7.]),np.array([y/7.]),9)[0])
        if c<.36: continue
        near=1.0 if abs(y)<9 else 1.5; h=hz(x,y)
        if R.random()<.30: k=R.choice(balls); sc=R.uniform(.4,1.5)*near; inst(k,(x,y,h),(sc,sc,sc*R.uniform(.55,.85)),(0,0,R.uniform(0,6)),G)
        else: k=R.choice(kinds); inst(k,(x,y,h-.1),R.uniform(.55,1.25)*near,(R.uniform(-.15,.15),R.uniform(-.15,.15),R.uniform(0,6)),G)
    # fish
    fm=[mat('f1',(1,.62,.03),.3,0,.6),mat('f2',(.12,.28,.95),.3,.1,.6),mat('f3',(.95,.93,.86),.3,.2,.6)]; fish=[]
    fo=loft('fish',[(.5,.01,.02,0,0),(.42,.06,.11,0,0),(.2,.10,.22,0,0),(-.1,.085,.20,0,0),(-.35,.035,.07,0,0),(-.45,.02,.06,0,0)],fm[0],sub=2,n=20)
    tl=mesh('tail',[(-.42,0,.05),(-.42,0,-.05),(-.78,0,-.24),(-.68,0,0),(-.78,0,.24),(.1,0,.2),(-.2,0,.34),(-.28,0,.12)],[(0,1,3),(1,2,3),(0,3,4),(5,6,7)],fm[0]); bpy.context.view_layer.objects.active=fo; fo.select_set(True); tl.select_set(True); bpy.context.view_layer.update(); 
    bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); base=fo.data; fo.location=(0,-900,0)
    for k in range(95):
        me=base.copy(); me.materials.clear(); g_=k%3; me.materials.append(fm[g_]); o=inst(me,(0,0,0),R.uniform(.45,.95)); fish.append((o,g_,R.gauss(0,1),R.gauss(0,1),R.gauss(0,1),R.uniform(0,6)))
    bub=mat('bub',(.9,1,1),.02,0,0,1,1.05,emis=(.6,.95,1),es=.10); bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1,location=(0,-900,0)); bme=bpy.context.object.data; bme.materials.append(bub); bme.polygons.foreach_set('use_smooth',np.ones(len(bme.polygons),bool)); bs=[(inst(bme,(0,0,0),1),R.uniform(0,1),R.uniform(0,6.3),R.uniform(.3,1.5),R.uniform(.025,.10)) for _ in range(130)]
    P=build(); root=P['root']
    # moving water light on every surface that faces up
    for m in bpy.data.materials:
        b=m.node_tree.nodes.get('Principled BSDF')
        if not b or m.name.startswith(('bub','glass')): continue
        N_=m.node_tree.nodes; ge=N_.new('ShaderNodeNewGeometry'); mp=N_.new('ShaderNodeMapping'); mp.name='caus'; mp.inputs['Scale'].default_value=(.55,.55,.12); link(m,ge.outputs['Position'],mp.inputs[0]); vo=N_.new('ShaderNodeTexVoronoi'); vo.feature='SMOOTH_F1'; vo.inputs['Scale'].default_value=1.5; vo.inputs['Smoothness'].default_value=.35; no=N_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.2; va=N_.new('ShaderNodeMix'); va.data_type='RGBA'; va.inputs['Factor'].default_value=.22; link(m,mp.outputs[0],no.inputs['Vector']); link(m,mp.outputs[0],va.inputs['A']); link(m,no.outputs['Color'],va.inputs['B']); link(m,va.outputs['Result'],vo.inputs['Vector'])
        cr=N_.new('ShaderNodeValToRGB'); setramp(cr,[(.42,(0,0,0)),(.80,(1,1,1))]); link(m,vo.outputs['Distance'],cr.inputs[0]); sn=N_.new('ShaderNodeSeparateXYZ'); link(m,ge.outputs['Normal'],sn.inputs[0]); mu=N_.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.use_clamp=True; link(m,cr.outputs[0],mu.inputs[0]); link(m,sn.outputs['Z'],mu.inputs[1]); m2=N_.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.42; link(m,mu.outputs[0],m2.inputs[0]); link(m,m2.outputs[0],b.inputs['Emission Strength'])
        i=b.inputs['Base Color']; mm=N_.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs['Factor'].default_value=1; mm.inputs['B'].default_value=(.75,1,.95,1)
        if i.links: link(m,i.links[0].from_socket,mm.inputs['A'])
        else: mm.inputs['A'].default_value=i.default_value
        link(m,mm.outputs['Result'],b.inputs['Emission Color'])
    fogify(9,62,ramp,1,1)
    def fr(i,t):
        root.location=(0,0,.12*math.sin(t*1.5)); root.rotation_euler=(.10*math.sin(t*1.1+.4),.05*math.sin(t*1.4),0); P['prop'].rotation_euler=(i*.93,0,0); G.location=(-2.6*t,0,0)
        for m in bpy.data.materials:
            n=m.node_tree.nodes.get('caus') if m.use_nodes else None
            if n: n.inputs['Location'].default_value=(t*.5,t*.32,t*.5)
        for o,g_,a,b,c,ph in fish:
            cx,cy,cz=[(1.5,7.5,2.2),(-6,5.5,-1.2),(5.5,-4.6,-2.4)][g_]; sp=[.5,.8,1.1][g_]; o.location=(cx+a*2.6+sp*t+.2*math.sin(t*2+ph),cy+b*1.3,cz+c*.8+.15*math.sin(t*1.3+ph)); o.rotation_euler=(0,.1*c,.22*math.sin(t*9+ph)+.1*b)
        for o,p0,a,r,sz in bs:
            u=(p0+t*.55)%1; o.location=(3.9-10*u+.2*math.sin(a+t*5),r*(.4+u)*math.cos(a+t*3+u*7),r*(.4+u)*math.sin(a+t*3+u*7)+3.0*u*u); o.scale=(sz*(.5+u),)*3
        u=i/119; an=math.radians(205+108*(.35*u+.65*eio(u*1.12))); d=17.2-2.6*u; look(cam,(d*math.cos(an),d*math.sin(an),1.6+1.4*(1-u)),(.1,0,.12),42)
    FR.append(fr)

def turntable(kind):
    def tex(name,arr):
        im=bpy.data.images.new(name,arr.shape[1],arr.shape[0],float_buffer=False); a=np.ones((*arr.shape[:2],4),np.float32); a[...,:3]=arr[...,:3] if arr.ndim==3 else arr[...,None]; im.pixels.foreach_set(a.ravel()); im.pack(); return im
    def uvtex(m,im,scale,color=True):
        N_=m.node_tree.nodes; tc=N_.new('ShaderNodeTexCoord'); mp=N_.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(*scale,1); link(m,tc.outputs['UV'],mp.inputs[0]); t=N_.new('ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'
        if not color: im.colorspace_settings.name='Non-Color'
        link(m,mp.outputs[0],t.inputs[0]); return t
    base=0
    if kind=='wool':
        world([(0,(.93,.48,.13)),(1,(1,.70,.28))],1,light=.95); s.view_settings.view_transform='Standard'; s.view_settings.look='None'
        n=128; yy,xx=np.mgrid[0:n,0:n]/n; h=np.zeros((n,n)) # one knit stitch: two leaning loops
        for sgn,cx in ((1,.27),(-1,.73)):
            for off in (-1,0,1):
                u=(xx-cx)-sgn*(.17-.34*(yy+off-.0))*.55; v=yy+off-.5; dd=(u/.215)**2+(v/.72)**2; h=np.maximum(h,np.sqrt(np.clip(1-dd,0,1))*(.88+.12*np.sin((u*1.2+v*sgn*.5)*60)))
        him=tex('knit',h)
        def wm(name,c,sc,c2=None,stripe=0):
            m=mat(name,c,.95,sheen=.12); N_=m.node_tree.nodes; b=N_['Principled BSDF']; t=uvtex(m,him,sc,False); bp=N_.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.09; link(m,t.outputs[0],bp.inputs['Height']); link(m,bp.outputs[0],b.inputs['Normal'])
            mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs['A'].default_value=(*[q*.30 for q in c],1); mx.inputs['B'].default_value=(*c,1); mr=N_.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.0; mr.inputs['From Max'].default_value=.75; link(m,t.outputs[0],mr.inputs[0]); link(m,mr.outputs[0],mx.inputs['Factor']); link(m,mx.outputs['Result'],b.inputs['Base Color']); return m
        M=dict(body=wm('w1',(.80,.10,.07),(44,64)),wing=wm('w2',(.10,.30,.42),(26,72)),float=wm('w3',(.94,.86,.70),(26,62)),cowl=wm('w4',(.94,.86,.70),(48,44)),trim=wm('w5',(.96,.62,.10),(16,60)),metal=wm('w6',(.94,.86,.70),(10,20)),glass=wm('w7',(.05,.10,.16),(40,60)),prop=wm('w8',(.96,.62,.10),(10,60)),spin=wm('w9',(.96,.62,.10),(20,60)),dark=mat('d',(.05,.03,.03),.9),band=wm('w10',(.96,.62,.10),(26,60)))
        bgm=wm('floor',(.97,.62,.28),(1,1)); area((8,-14,11),(0,0,0),7,2300,(1,.95,.88)); area((-12,-6,6),(0,0,0),8,500,(1,.75,.6)); area((-3,12,9),(0,0,0),6,900,(1,.9,.8)); base=0
    if kind=='candy':
        s.view_settings.view_transform='Standard'; s.view_settings.look='None'; world([(0,(.95,.20,.36)),(.46,(1,.42,.48)),(.56,(1,.70,.55)),(1,(.45,.85,.80))],1.0); G=lambda n,c,r=.03:mat(n,c,r,trans=1,ior=1.36)
        M=dict(body=G('g1',(1,.17,.30)),wing=G('g2',(1,.62,.10)),float=G('g3',(.30,.88,.72)),cowl=G('g4',(1,.62,.10)),trim=G('g5',(.55,.40,1)),metal=G('g6',(1,.95,.98)),glass=G('g7',(.55,.40,1)),prop=G('g8',(.30,.88,.72)),spin=G('g9',(1,.25,.45)),dark=G('g10',(1,.6,.7)),band=G('g11',(1,.17,.30)))
        s.cycles.max_bounces=s.cycles.transmission_bounces=9; s.cycles.transparent_max_bounces=8; area((9,-10,11),(0,0,0),5,1700); area((-11,-9,4),(0,0,0),3,1500); area((0,12,4),(0,0,0),7,2600,(1,.9,.9)); base=0
        for o in list(bpy.data.objects):
            if o.type=='LIGHT': o.visible_transmission=False   # or the glass body shows a big white patch
    if kind=='china':
        world([(0,(.012,.045,.24)),(.5,(.03,.12,.52)),(1,(.10,.28,.80))],1,light=1.2); n=768; yy,xx=np.mgrid[0:n,0:n]/n
        def motif(seed,cells=3): # flower medallions, vines and dots, tileable
            a=np.zeros((n,n)); q=random.Random(seed)
            for i in range(cells):
                for j in range(cells):
                    for ox in (-1,0,1):
                        for oy in (-1,0,1):
                            cx=(i+.5+.5*(j%2))/cells+ox; cy=(j+.5)/cells+oy; dx=(xx-cx)*cells*2; dy=(yy-cy)*cells*2; r=np.hypot(dx,dy); th=np.arctan2(dy,dx); pet=.66+.16*np.cos(8*th)
                            a=np.maximum(a,np.clip((pet-r)*22,0,1)*(r>.26)*np.clip((np.abs(((th*8/(2*np.pi))%1)-.5)-.07)*30,0,1)*np.clip(1.15-r*.9,.35,1)); a=np.maximum(a,np.clip((.15-r)*30,0,1)); a=np.maximum(a,np.clip((.03-np.abs(r-.88))*50,0,1)*.9)
                            for k in range(10): b_=2*np.pi*(k+.5)/10; a=np.maximum(a,np.clip((.055-np.hypot(dx-1.04*np.cos(b_),dy-1.04*np.sin(b_)))*40,0,1))
            return a
        mo=motif(1); white=np.array([.93,.94,.93]); cob=np.array([.010,.045,.36]); im=tex('delft',(1-mo[...,None])*white+mo[...,None]*cob)
        st_=np.clip((.32-np.abs(yy*4%1-.5))*30,0,1); im2=tex('band',(1-st_[...,None])*white+st_[...,None]*cob)
        def cm(name,sc,i_=im): m=mat(name,(.93,.94,.93),.10,0,1,sss=.05); t=uvtex(m,i_,sc); link(m,t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); return m
        plain=mat('pl',(.93,.94,.93),.09,0,1); cobm=mat('cob',(.010,.045,.36),.09,0,1); gold=mat('gold',(.95,.66,.22),.16,1)
        M=dict(body=cm('p1',(3,2.6)),wing=cm('p2',(1,1.75)),float=cm('p3',(2,2.2)),cowl=plain,trim=cobm,metal=gold,glass=cobm,prop=cobm,spin=gold,dark=gold,band=gold)
        area((9,-13,11),(0,0,0),6,2600); area((-12,-8,5),(0,0,0),4,1200,(.8,.9,1)); area((-2,13,7),(0,0,0),7,2200,(.6,.8,1)); base=0
    P=build(M); root=P['root']; j0={'wool':0,'candy':34,'china':68}[kind]
    # soft shapes behind, so each world has its own sky
    if kind=='wool':
        cl=wm('cl',(1,.97,.90),(34,30)); b=cl.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.90,.78,1); b.inputs['Emission Strength'].default_value=.10
        for _ in range(5):
            x,z,y=R.uniform(-15,15),R.uniform(-4,6),R.uniform(9,16)
            for k in range(6):
                rr=R.uniform(1.0,1.9); loft('puff',[(rr*math.cos(a),max(.02,rr*math.sin(a)),max(.02,rr*math.sin(a)),0,0) for a in np.linspace(.05,3.09,12)],cl,sub=1).location=(x+k*1.35-3.5,y,z+R.uniform(-.6,.8)-abs(k-2.5)*.3)
    if kind=='candy':
        for _ in range(17):
            m=R.choice([M['wing'],M['float'],M['trim'],M['body']]); bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=R.uniform(.35,1.5),location=(R.uniform(-15,15),R.uniform(7,14),R.uniform(-6,7))); o=bpy.context.object; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
    if kind=='china':
        L=[]
        for cx,cw in ((-1.5,1.0),(0,1.45),(1.6,1.1)): L.append([(cx+cw*(1-.80*q)*math.cos(math.pi*.15+q*9.6),0,cw*(1-.80*q)*math.sin(math.pi*.15+q*9.6),.085) for q in np.linspace(0,1,70)])
        L+=[[(-3.6,0,-1.25,.085),(3.9,0,-1.25,.085)],[(-2.6,0,-1.6,.085),(2.7,0,-1.6,.085)]]; cl=curve('cloud',L,plain,4)
        for x,z,y in ((-11,4.6,12),(9.5,5.4,14),(-13.5,-3.6,13),(12.5,-2.2,11),(-1,8.6,17),(1.5,-6.6,13)): inst(cl,(x,y,z),R.uniform(.8,1.15))
    def fr(i,t):
        u=(i+j0)/118; root.rotation_euler=(.12*math.sin(u*6),-.10+.05*math.sin(u*5),math.radians(-62+88*u)); root.location=(0,0,.12*math.sin(u*9)); P['prop'].rotation_euler=(i*.93,0,0); look(cam,(0,-17.4+1.2*u,.9),(0,0,.12),44)
    FR.append(fr)

def small(kind):
    if kind=='donut':
        s.view_settings.view_transform='Standard'; s.view_settings.look='None'; world([(0,(.30,.62,.82)),(1,(.50,.78,.90))],.8); do=mat('do',(.78,.47,.20),.75,sss=.1); bump(do,'noise',9,.3,5,.05); ic=mat('ic',(.96,.36,.52),.22,0,.6,sss=.15); bpy.ops.mesh.primitive_torus_add(major_radius=2,minor_radius=1,major_segments=96,minor_segments=48); o=bpy.context.object; o.data.materials.append(do)
        v=[];f=[]; n1,n2=120,24
        for i in range(n1):
            a=2*math.pi*i/n1; lim=1.62+.28*math.sin(a*5)+.17*math.sin(a*9+1)
            for j in range(n2): b=math.pi/2+(j/(n2-1)*2-1)*lim*.86; r=1.10-.05*abs(j/(n2-1)*2-1)**6*1.6; v.append(((2+r*math.cos(b))*math.cos(a),(2+r*math.cos(b))*math.sin(a),r*math.sin(b)))
        for i in range(n1):
            for j in range(n2-1): p=i*n2+j; q=((i+1)%n1)*n2+j; f.append((p,q,q+1,p+1))
        io=mesh('ic',v,f,ic); sm=[mat('s%d'%k,c,.3,0,.5) for k,c in enumerate([(1,.85,.2),(.2,.65,.9),(1,1,1),(.4,.8,.4),(.95,.3,.15)])]
        for _ in range(170):
            a=R.uniform(0,6.28); b=math.pi/2+R.uniform(-1.05,1.05); r=1.12; p=Vector(((2+r*math.cos(b))*math.cos(a),(2+r*math.cos(b))*math.sin(a),r*math.sin(b))); q=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.4))).normalized()*.13; rod(p-q,p+q,.05,R.choice(sm),None)
        fl=mat('fl',(.22,.55,.78),.6); bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-1)); bpy.context.object.data.materials.append(fl); sun((.7,.4,.3),2.2,(1,.95,.88),.15); look(cam,(0,-10.5,6.6),(0,0,-.15),50)
    if kind=='cactus':
        s.view_settings.view_transform='Standard'; s.view_settings.look='None'; world([(0,(.92,.36,.20)),(1,(1,.56,.32))],.8); g=mat('g',(.10,.36,.20),.6,sss=.05); pot=mat('pot',(.80,.26,.13),.55); bump(pot,'noise',12,.15); wh=mat('wh',(.98,.92,.80),.6); pk=mat('pk',(.98,.20,.42),.5,sss=.2)
        def rib(pts,r):
            n=48; rings=[]; v=[];f=[]
            for k,(p,w) in enumerate(pts):
                for i in range(n): a=2*math.pi*i/n; q=r*w*(1+.13*abs(math.sin(a*6))**.7*1); v.append((p[0]+q*math.cos(a),p[1]+q*math.sin(a),p[2]))
            for k in range(len(pts)-1):
                for i in range(n): a=k*n+i;b=k*n+(i+1)%n; f.append((a,b,b+n,a+n))
            f.append(range((len(pts)-1)*n,len(pts)*n)); mesh('rib',v,f,g,sub=1)
        dome=lambda h,x,y,z0:[((x,y,z0+h*u),((1-max(0,(u-.72)/.28)**2.4)*(1-max(0,(.2-u)/.2)**2.4 if z0>1 else 1))**.5 if .001<u<.999 else .06 if z0>1 or u>.5 else 1) for u in np.linspace(0,1,24)]
        rib(dome(4.6,0,0,.6),.95); rib(dome(2.1,1.75,0,2.0),.48); rib(dome(1.7,-1.6,.1,1.5),.44); rod((.7,0,2.2),(1.75,0,2.25),.40,g,None,n=32); rod((-.7,0,1.7),(-1.6,.1,1.75),.36,g,None,n=32)
        loft('pot',[(-1.4,.02,.02,0,0),(-1.38,1.1,1.1,0,0),(.3,1.5,1.5,0,0),(.32,1.72,1.72,0,0),(.86,1.76,1.76,0,0),(.88,1.5,1.5,0,0),(.7,1.4,1.4,0,0)],pot,sub=1,n=64).rotation_euler=(0,-math.pi/2,0)
        for a in range(8): b=a*math.pi/4; bpy.ops.mesh.primitive_uv_sphere_add(radius=.3,location=(.33*math.cos(b),.33*math.sin(b),5.3)); o=bpy.context.object; o.scale=(1.2,.45,.6); o.rotation_euler=(0,-.5,b); o.data.materials.append(pk)
        bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-1.4)); bpy.context.object.data.materials.append(mat('fl',(.88,.30,.14),.8)); sun((.9,.1,.7),2.6,(1,.88,.72),.03); look(cam,(0,-17,3.2),(0,0,2.1),44)
    if kind=='light':
        world([(0,(.10,.08,.26)),(.5,(1,.42,.20)),(.60,(.80,.20,.42)),(.8,(.12,.10,.35))],1); w=mat('w',(.03,.05,.14),.08); bump(w,'noise',.7,.5,5,.4); bpy.ops.mesh.primitive_plane_add(size=900,location=(0,0,-1)); bpy.context.object.data.materials.append(w); rk=mat('rk',(.09,.08,.11),.9); bump(rk,'noise',1.2,1,8,.5)
        for k in range(16): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=R.uniform(1,2.4),location=(R.gauss(0,2.6),R.gauss(0,1.4),-1)); o=bpy.context.object; o.scale=(1.4,1,.7); o.rotation_euler=(R.random(),R.random(),R.random()*6); o.data.materials.append(rk)
        re=mat('re',(.80,.08,.06),.4); wh=mat('wh',(.95,.92,.88),.4)
        for k in range(5): h0=.2+k*1.5; r=lambda h:1.25-.075*h; bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r(h0),radius2=r(h0+1.5),depth=1.5,location=(0,0,h0+.75)); bpy.context.object.data.materials.append(re if k%2==0 else wh)
        rod((0,0,7.7),(0,0,7.95),1.15,re,None,n=48); lit=mat('lit',(1,.8,.4),emis=(1,.75,.35),es=22); rod((0,0,7.95),(0,0,9.0),.55,lit,None,n=32); bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.95,radius2=.05,depth=.9,location=(0,0,9.45)); bpy.context.object.data.materials.append(re); sun((1.35,0,2.3),2.2,(1,.5,.35),.03); area((-10,-14,5),(0,0,4),8,700,(1,.6,.6)); look(cam,(0,-25,2.2),(0,0,4.6),42)
    if kind=='shroom':
        world([(0,(.01,.05,.06)),(1,(.02,.10,.11))],1); mo=mat('mo',(.03,.13,.05),.95); bump(mo,'noise',14,1,8,.2); xs=np.linspace(-14,14,200); ys=np.linspace(-6,18,180); X,Y=np.meshgrid(xs,ys); grid('m',xs,ys,1.2*fbm(X/4,Y/4,5,3)-.8,mo); cap=mat('cap',(.90,.20,.10),.25,0,.7,sss=.3,emis=(1,.25,.08),es=.35); ste=mat('ste',(.95,.88,.74),.6,sss=.3,emis=(1,.6,.3),es=.25); dot=mat('dot',(.98,.95,.88),.6)
        for x,y,sc in ((0,0,1.5),(2.6,1.2,1.0),(-2.7,.8,1.15),(4.6,3.5,.8),(-1.1,-2.2,.55),(-5,4,.9),(1.4,-2.0,.45)):
            e=bpy.data.objects.new('e',None); COL.objects.link(e); e.location=(x,y,-.4); e.scale=(sc,)*3; e.rotation_euler=(R.uniform(-.12,.12),R.uniform(-.12,.12),0); o=loft('st',[(0,.34,.34,0,0),(.8,.24,.24,0,0),(2.0,.20,.20,0,0)],ste,parent=e); o.rotation_euler=(0,-math.pi/2,0); o=loft('cp',[(1.72,.1,.1,0,0),(1.62,.9,.9,0,0),(1.6,1.12,1.12,0,0),(1.8,1.10,1.10,0,0),(2.25,.80,.80,0,0),(2.55,.38,.38,0,0),(2.62,.03,.03,0,0)],cap,parent=e,n=48,sub=2); o.rotation_euler=(0,-math.pi/2,0)
            for _ in range(15): a=R.uniform(0,6.3); q=R.uniform(.12,.9); zz=2.60-.70*q**2.1; bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=R.uniform(.05,.12),location=(q*math.cos(a),q*math.sin(a),zz)); o=bpy.context.object; o.parent=e; o.data.materials.append(dot); o.scale=(1,1,.5)
        area((4,-6,8),(0,0,1),4,650,(.75,1,.85)); area((-8,6,4),(0,0,1),4,500,(.3,.8,1)); look(cam,(0,-11.5,2.6),(0,0,1.15),42,fstop=1.4,focus=11.8)
    if kind=='boat':
        s.view_settings.view_transform='Standard'; s.view_settings.look='None'; world([(0,(.98,.62,.08)),(1,(1,.72,.14))],.8); pa=mat('pa',(.97,.97,.95),.85); y1=mat('y',(.95,.55,.05),.8); xs=np.linspace(-26,26,500); ys=np.linspace(-9,30,300); X,Y=np.meshgrid(xs,ys); grid('p',xs,ys,.55*np.sin(X*.9+.6*np.sin(Y*.4))*np.cos(Y*.33)-1.2,y1)
        L=3.6; v=[(-L,0,1.35),(L,0,1.35),(-1.5,-1.0,-1),(1.5,-1.0,-1),(-1.5,1.0,-1),(1.5,1.0,-1),(-2.0,-1.35,.55),(2.0,-1.35,.55),(-2,1.35,.55),(2,1.35,.55),(0,0,3.1),(-1.55,-.08,-.2),(1.55,-.08,-.2),(-1.55,.08,-.2),(1.55,.08,-.2)]
        o=mesh('b',v,[(0,2,3,1),(0,4,5,1),(2,4,5,3),(0,6,7,1),(0,8,9,1),(0,2,6),(1,3,7),(0,4,8),(1,5,9),(10,11,12),(10,13,14)],pa,smooth=False); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; o.rotation_euler=(.05,-.06,.32); o.location=(0,0,.2); sun((.75,.25,.5),2.4,(1,.97,.9),.02); look(cam,(0,-14.5,3.6),(0,0,.75),46)
    FR.append(lambda i,t:None)

{'lake':lambda:lake(0),'winter':lambda:lake(1),'reef':reef}.get(SHOT,(lambda:turntable(SHOT)) if SHOT in('wool','candy','china') else (lambda:small(SHOT)))()
os.makedirs(OUT,exist_ok=True); import time
for i in range(st,en,step):
    p=f'{OUT}/{i:04d}.png'
    if os.path.exists(p) and not os.environ.get('FORCE'): continue
    for f in FR: f(i,i/30)
    s.render.filepath=p; t=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',SHOT,i,round(time.time()-t,1),flush=True)
