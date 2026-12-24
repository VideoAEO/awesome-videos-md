# The same valley as cut paper, or as toy bricks.
def grain(m,s=.16):
    ge=m.n('NewGeometry'); a=m.n('TexNoise'); a.inputs['Scale'].default_value=60; a.inputs['Detail'].default_value=3; m.l(ge.outputs['Position'],a.inputs['Vector']); b=m.n('Bump'); b.inputs['Strength'].default_value=s; b.inputs['Distance'].default_value=.01; m.l(a.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.b.inputs['Normal']); m.b.inputs['Roughness'].default_value=.95; m.b.inputs['Specular IOR Level'].default_value=.1
def plastic(n,c):
    m=Mat(n); m.b.inputs['Base Color'].default_value=(*c,1); m.b.inputs['Roughness'].default_value=.22; m.b.inputs['Coat Weight'].default_value=.25; return m.m
def flat(n,c,g=True):
    m=Mat(n); m.b.inputs['Base Color'].default_value=(*c,1); g and grain(m); return m.m
rg=np.random.default_rng(2); LK=.35
hz=lambda x,y:float(h[int(round((y/S+.5)*(N-1))),int(round((x/S+.5)*(N-1)))])
if MODE=='paper':
    import numpy as _n
    def blur(a,k):
        ker=_n.exp(-(_n.arange(-3*k,3*k+1)/k)**2/2); ker/=ker.sum(); a=_n.apply_along_axis(lambda v:_n.convolve(_n.pad(v,3*k,'edge'),ker,'valid'),0,a); return _n.apply_along_axis(lambda v:_n.convolve(_n.pad(v,3*k,'edge'),ker,'valid'),1,a)
    c0,c1,r0,r1=N//2-560,N//2+560,int(.02*N),int(.93*N); H2=blur(h,13); st=.62; lv=_n.floor((H2-LK)/st); hq=_n.where(H2<LK,LK-.12,LK+.06+lv*st)
    ter=grid(hq.astype(_n.float32),'paper'); ter.data.polygons.foreach_set('use_smooth',_n.zeros((N-1)**2,bool)); g=Mat('paper'); grain(g); ge=g.n('NewGeometry'); sp=g.n('SeparateXYZ'); g.l(ge.outputs['Position'],sp.inputs[0]); mr=g.math('DIVIDE',sp.outputs[2],14.); cr=g.n('ValToRGB'); cr.color_ramp.interpolation='CONSTANT'; el=cr.color_ramp.elements
    stops=[(0,(.05,.25,.34)),(.030,(.90,.72,.44)),(.064,(.52,.60,.22)),(.108,(.28,.47,.20)),(.152,(.15,.36,.21)),(.24,(.10,.29,.23)),(.33,(.36,.31,.30)),(.46,(.58,.50,.47)),(.60,(.95,.93,.88))]
    el[0].position=0; el[0].color=(*stops[0][1],1); el[1].position=stops[1][0]; el[1].color=(*stops[1][1],1)
    for p,c in stops[2:]: e=el.new(p); e.color=(*c,1)
    g.l(mr,cr.inputs[0]); nz_=g.n('SeparateXYZ'); g.l(ge.outputs['True Normal'],nz_.inputs[0]); mx=g.n('Mix',data_type='RGBA'); g.l(g.math('MULTIPLY',g.math('SUBTRACT',1.,nz_.outputs[2]),.22),mx.inputs[0]); g.l(cr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.97,.94,.87,1); g.l(mx.outputs[2],g.b.inputs['Base Color']); ter.data.materials.append(g.m)
    T=np.load(ROOT+'/tex/trees.npy'); T=T[rg.random(len(T))<.07]; mats=[flat('t1',(.10,.30,.17)),flat('t2',(.20,.42,.19)),flat('t3',(.80,.52,.16))]
    for q,m in enumerate(mats):
        bm=bmesh.new()
        for x,y,_,s,a in T[q::3]:
            zz=float(hq[int(round((y/S+.5)*(N-1))),int(round((x/S+.5)*(N-1)))]); bmesh.ops.create_cone(bm,cap_ends=False,segments=4,radius1=s*.85,radius2=0,depth=s*3.2,matrix=Matrix.Translation((x,y,zz+s*1.6))@Matrix.Rotation(a,4,'Z'))
        me_=bpy.data.meshes.new('pt'); bm.to_mesh(me_); me_.materials.append(m); link(bpy.data.objects.new('pt',me_))
    # cut-out clouds and a paper sun hung behind the hills
    def cut(n,pts,loc,m,s=1.):
        cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='2D'; cu.extrude=.05; cu.fill_mode='BOTH'
        for cx,cy,r in pts:
            sp_=cu.splines.new('NURBS'); sp_.points.add(11); sp_.use_cyclic_u=True; sp_.order_u=4
            for i in range(12): a=i/12*6.28318; sp_.points[i].co=((cx+math.cos(a)*r)*s,(cy+math.sin(a)*r)*s,0,1)
        for i,sp_ in enumerate(cu.splines): pass
        o=link(bpy.data.objects.new(n,cu)); o.location=loc; o.rotation_euler=(math.pi/2,0,.38); cu.materials.append(m); return o
    wh=flat('cw',(.97,.95,.90)); pk=flat('cp',(.96,.80,.68)); 
    def cloud(x,y,z,s,m):
        for i,(cx,cy,r) in enumerate([(-2.2,0,.8),(-1.1,.45,1.15),(.3,.75,1.45),(1.6,.35,1.1),(2.6,0,.7),(0,-.2,1.0),(-1.0,-.25,.8),(1.1,-.25,.85)]): cut('c',[(cx,cy,r)],(x,y+i*.03,z),m,s)
    for a in((-17,-6,9.2,1.1,wh),(-9.5,6,12.6,1.35,pk),(-24,10,13.5,1.7,wh),(-1,14,15.5,1.3,wh),(-13,-14,7.0,.55,pk),(-6.6,-16,8.9,.5,wh)): cloud(*a)
    cut('s',[(0,0,3.3)],(-19,24,12.4),flat('sun',(.98,.60,.20)))
    white=flat('tw',(.97,.95,.92)); BG=(.86,.76,.62); SUNC=(1,.93,.82); SUNP_,ANG,FILL=4.3,3,.62; SDIR=(-.62,-.50,.78)
else:
    cs=.8; xs=np.arange(-44,46,cs); ys=np.arange(-72,64,cs); bm=None; V=[];Fm=[]; q=.4; H=np.array([[hz(x,y) for x in xs] for y in ys]); lk=H<LK; Hq=np.where(lk,LK-.25,LK+np.ceil((H-LK)/q)*q); X,Y=np.meshgrid(xs,ys)
    wn=rg.random(H.shape); lev=H+wn*1.5-.75; ci=np.select([lk,H<.85,lev<2.6,lev<6.2,lev<9.8],[0,1,2,3,4],5); ci=np.where((ci==0)&(wn>.86),6,ci); cols=[(.015,.20,.62),(.86,.66,.30),(.16,.50,.07),(.045,.28,.06),(.30,.30,.32),(.90,.91,.93),(.04,.32,.78)]
    b=cs/2*.975; cube=np.array([[-b,-b,0],[b,-b,0],[b,b,0],[-b,b,0],[-b,-b,1],[b,-b,1],[b,b,1],[-b,b,1]]); fc=np.array([[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]); n=X.size; co=np.repeat(cube[None],n,0); zt=Hq.ravel(); co[:,:,2]=np.where(co[:,:,2]>0,zt[:,None],zt[:,None]-6); co[:,:,0]+=X.ravel()[:,None]; co[:,:,1]+=Y.ravel()[:,None]
    me=bpy.data.meshes.new('col'); me.vertices.add(n*8); me.vertices.foreach_set('co',co.ravel().astype(np.float32)); F=(fc[None]+np.arange(n)[:,None,None]*8).reshape(-1,4); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('material_index',np.repeat(ci.ravel(),5).astype(np.int32)); pm=[plastic('p%d'%i,c) for i,c in enumerate(cols)]; [me.materials.append(m) for m in pm]; me.update(calc_edges=True); me.shade_flat(); link(bpy.data.objects.new('col',me))
    # studs: one little cylinder per quarter column, instanced
    for k,m in enumerate(pm):
        w=np.argwhere(ci==k); 
        if not len(w): continue
        P=np.array([(xs[i]+dx*cs/4,ys[j]+dy*cs/4,Hq[j,i]) for j,i in w for dx in(-1,1) for dy in(-1,1)]); e=.05; qd=np.array([[-e,-e,0],[e,-e,0],[e,e,0],[-e,e,0]]); c=(P[:,None]+qd[None]).reshape(-1,3).astype(np.float32); pm_=bpy.data.meshes.new('sp'); pm_.vertices.add(len(c)); pm_.vertices.foreach_set('co',c.ravel()); pm_.loops.add(len(c)); pm_.loops.foreach_set('vertex_index',np.arange(len(c),dtype=np.int32)); pm_.polygons.add(len(P)); pm_.polygons.foreach_set('loop_start',np.arange(0,len(c),4,dtype=np.int32)); pm_.update(calc_edges=True)
        s_=link(bpy.data.objects.new('sp',pm_)); bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=cs*.15,depth=cs*.12,location=(0,0,cs*.05)); st_=bpy.context.object; bpy.ops.object.transform_apply(location=True); st_.data.materials.append(m); st_.parent=s_; s_.instance_type='FACES'; s_.show_instancer_for_render=False
    # brick trees
    T=np.load(ROOT+'/tex/trees.npy'); T=T[rg.random(len(T))<.035]; bm=bmesh.new(); seen=set()
    for x,y,_,s,a in T:
        i,j=int(round((x-xs[0])/cs)),int(round((y-ys[0])/cs))
        if (i,j) in seen: continue
        seen.add((i,j))
        if 0<=i<len(xs) and 0<=j<len(ys):
            for l,w in enumerate((.60,.44,.26)): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((xs[i],ys[j],Hq[j,i]+.17+l*.26))@Matrix.Diagonal((w,w,.24,1)))
    me=bpy.data.meshes.new('bt'); bm.to_mesh(me); me.shade_flat(); me.materials.append(plastic('bt',(.03,.34,.07))); link(bpy.data.objects.new('bt',me))
    wc=plastic('wc',(.93,.94,.96)); bm=bmesh.new()
    for x,y,z,s in((-17,-6,9.0,.9),(-9,8,12.6,1.1),(-25,12,13,1.3),(-1,14,15.2,1.1),(-13,-15,7.0,.5)):
        for dx,dz,w in((-3,0,1),(-2,0,1),(-1,0,1),(0,0,1),(1,0,1),(2,0,1),(-1.5,1,1),(-.5,1,1),(.5,1,1),(0,2,1),(3,0,1)):
            bmesh.ops.create_cube(bm,size=s*.97,matrix=Matrix.Translation((x+dx*s,y+dx*s*.38,z+dz*s)))
    me=bpy.data.meshes.new('bc'); bm.to_mesh(me); me.shade_flat(); me.materials.append(wc); link(bpy.data.objects.new('bc',me)); white=wc; BG=(.20,.52,.92); SUNC=(1,.95,.86); SUNP_,ANG,FILL=4.0,2,.75; SDIR=(-.62,-.50,.78)
def cone(r1,r2,d,loc,rot=(0,0,0),seg=10):
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r1,radius2=r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(white); return o
for i,(x,y) in enumerate(TURB):
    z=max(hz(x,y),LK); k=1.55; cone(.055*k,.035*k,k,(x,y,z+.5*k),seg=4 if MODE=='paper' else 12); r=link(bpy.data.objects.new('r',None)); r.location=(x,y-.09*k,z+1.02*k); d=r.driver_add('rotation_euler',1).driver; d.expression=f'{i*.7}+frame*{.085+.012*(i%3)}'
    for q in range(3): bpy.ops.mesh.primitive_cube_add(size=1); b_=bpy.context.object; b_.data.materials.append(white); b_.parent=r; b_.matrix_local=Matrix.Rotation(q*2.0944,4,'Y')@Matrix.Translation((0,0,.31*k))@Matrix.Diagonal((.075*k,.02*k,.62*k,1))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']; bg.inputs[0].default_value=(*BG,1); bg.inputs[1].default_value=FILL
l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=SUNP_; l.data.angle=math.radians(ANG); l.data.color=SUNC; l.rotation_euler=Vector(SDIR).to_track_quat('Z','Y').to_euler()
