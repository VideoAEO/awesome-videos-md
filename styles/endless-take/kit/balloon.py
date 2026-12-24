# The balloon: one shape, one place, four materials.
BC=Vector(BALLOON); PR=[(0,.0,1.0),(.10,.30,.965),(.22,.56,.86),(.36,.78,.66),(.50,.93,.38),(.62,1.0,.08),(.74,.985,-.22),(.84,.88,-.52),(.92,.66,-.86),(.97,.42,-1.16),(1.0,.20,-1.42)]
RAD=.62; prs=np.array(PR); CO_A,CO_B=(.80,.17,.07),(.93,.78,.52)
def bob(f): return BC+Vector((0,0,.035*math.sin(f/24*1.1)))
def prof(t): return np.interp(t,prs[:,0],prs[:,1]),np.interp(t,prs[:,0],prs[:,2])
def envelope(G,V,sub,puff,name):
    bm=bmesh.new(); rows=[]; n=G*sub; ly=bm.faces.layers.int.new('g')
    from numpy import interp
    ts=np.linspace(0,1,V+1); r=np.interp(ts,prs[:,0],prs[:,1]); z=np.interp(ts,prs[:,0],prs[:,2])
    if V>12:
        ker=np.ones(5)/5; r[2:-2]=np.convolve(r,ker,'same')[2:-2]; z[2:-2]=np.convolve(z,ker,'same')[2:-2]
    for q in range(V+1):
        row=[]
        for i in range(n):
            a=i/n*6.28318; u=(i%sub)/sub; b=1+puff*math.sin(math.pi*u); row.append(bm.verts.new((r[q]*b*math.cos(a)*RAD,r[q]*b*math.sin(a)*RAD,z[q]*RAD)))
        rows.append(row)
    for q in range(V):
        for i in range(n):
            try: f=bm.faces.new((rows[q][i],rows[q+1][i],rows[q+1][(i+1)%n],rows[q][(i+1)%n]))
            except ValueError: continue
            f.material_index=((i//sub)+(1 if .47<(q+.5)/V<.60 else 0))%2; f.smooth=puff>0
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); return link(bpy.data.objects.new(name,me))
def bmat(n,col,rough,glow=0,paper=False):
    m=Mat(n); m.b.inputs['Base Color'].default_value=(*col,1); m.b.inputs['Roughness'].default_value=rough
    if glow: m.b.inputs['Emission Color'].default_value=(col[0],col[1]*.75,col[2]*.6,1); m.b.inputs['Emission Strength'].default_value=glow
    if paper: grain(m)
    return m.m
if MODE in ('real','paper','wire'):
    if MODE=='wire':
        M1=solid('bw',(.10,.42,.85),.55,.5); env=envelope(16,16,1,0,'env'); env.data.materials.append(M1); env.data.materials.append(M1)
        for p in env.data.polygons: p.material_index=0
        wl=env.copy(); wl.data=env.data.copy(); link(wl); wl.data.materials.clear(); e=Mat('bl'); em=e.n('Emission'); em.inputs[0].default_value=(.45,.85,1,1); em.inputs[1].default_value=1.25; e.l(em.outputs[0],e.o.inputs[0]); wl.data.materials.append(e.m); md=wl.modifiers.new('w','WIREFRAME'); md.thickness=.010; parts=[env,wl]; rope=basket=e.m
    elif MODE=='real':
        env=envelope(20,44,6,.028,'env'); env.data.materials.append(bmat('fa',CO_A,.55,.10)); env.data.materials.append(bmat('fb',CO_B,.55,.10)); parts=[env]; rope=bmat('rope',(.05,.04,.03),.8); basket=bmat('bask',(.22,.12,.05),.85)
    else:
        env=envelope(14,9,1,0,'env'); env.data.materials.append(bmat('fa',(.86,.20,.10),.95,0,True)); env.data.materials.append(bmat('fb',(.97,.86,.64),.95,0,True)); parts=[env]; rope=bmat('rope',(.35,.22,.14),.9); basket=bmat('bask',(.55,.34,.18),.95,0,True)
    zb=-1.42*RAD
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,zb-.33)); k=bpy.context.object; k.scale=(.17,.17,.14); k.data.materials.append(basket); parts.append(k)
    for sx in(-1,1):
        for sy in(-1,1):
            p,q=Vector((sx*.078,sy*.078,zb-.27)),Vector((sx*.10,sy*.10,zb+.02)); d=q-p; bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=.004,depth=d.length,location=(p+q)/2,rotation=d.to_track_quat('Z','Y').to_euler()); c=bpy.context.object; c.data.materials.append(rope); parts.append(c)
    root=link(bpy.data.objects.new('balloon',None))
    for o in parts: o.parent=root
    for f in range(F0-2,F1+3): root.location=bob(f); root.rotation_euler=(0,0,f/24*.05); root.keyframe_insert('location',frame=f); root.keyframe_insert('rotation_euler',frame=f)
else:
    # toy bricks: a hollow shell of studded cubes that can fly apart
    u=.104; pos=[];cid=[]
    for iz in range(-16,9):
        z=iz*u; w=z/RAD
        if w<-1.45 or w>.97: continue
        r=np.interp(-w,-prs[:,2],prs[:,1])*RAD; r2=np.interp(-(w+u/RAD),-prs[:,2],prs[:,1])*RAD if w+u/RAD<1 else 0
        for ix in range(-8,9):
            for iy in range(-8,9):
                x,y=ix*u,iy*u; d=math.hypot(x,y)
                if d<=r+u*.03 and (d>r-u*1.4 or iz>=5 or r2<d): pos.append((x,y,z)); cid.append(((iz+17)//3)%2)
    nb0=len(pos)
    for ix in(-1,0,1):
        for iy in(-1,0,1):
            for iz in(0,1): pos.append((ix*u,iy*u,-1.42*RAD-.36+iz*u)); cid.append(2)
    for sx in(-1,1):
        for sy in(-1,1): pos.append((sx*u,sy*u,-1.42*RAD-.36+2*u)); cid.append(2)
    pos=np.array(pos);cid=np.array(cid); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=.965); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.045,segments=1,affect='EDGES'); bmesh.ops.create_cone(bm,cap_ends=True,segments=14,radius1=.30,radius2=.30,depth=.2,matrix=Matrix.Translation((0,0,.57))); bk=bpy.data.meshes.new('brick'); bm.to_mesh(bk)
    bv=np.array([v.co[:] for v in bk.vertices])*u; loops=np.array([l.vertex_index for l in bk.loops],np.int32); ls=np.array([p.loop_start for p in bk.polygons],np.int32); nv,nl,npoly=len(bv),len(loops),len(ls); n=len(pos)
    me=bpy.data.meshes.new('bricks'); me.vertices.add(n*nv); me.loops.add(n*nl); me.loops.foreach_set('vertex_index',(loops[None]+np.arange(n)[:,None]*nv).ravel().astype(np.int32)); me.polygons.add(n*npoly); me.polygons.foreach_set('loop_start',(ls[None]+np.arange(n)[:,None]*nl).ravel().astype(np.int32)); me.polygons.foreach_set('material_index',np.repeat(cid,npoly).astype(np.int32))
    for nm,c in(('r',(.80,.035,.03)),('y',(1.0,.47,.015)),('b',(.23,.09,.035))): me.materials.append(plastic(nm,c))
    me.vertices.foreach_set('co',(pos[:,None]+bv[None]).ravel().astype(np.float32)); me.update(calc_edges=True); me.shade_flat(); ob=link(bpy.data.objects.new('bricks',me))
    rg=np.random.default_rng(4); vel=pos/np.linalg.norm(pos,axis=1)[:,None]*rg.uniform(1.2,3.6,n)[:,None]+rg.normal(0,.7,(n,3)); axs=rg.normal(size=(n,3)); axs/=np.linalg.norm(axs,axis=1)[:,None]; spin=rg.uniform(3,11,n); cp=np.array(cam_at(BURST_T+.4)[0]); tw=cp-np.array(BC); tw/=np.linalg.norm(tw); vel+=tw*rg.uniform(.4,5.2,n)[:,None]
    def fly(f):
        t=max(0.,f/FPS-BURST_T); e=t*(.35+.9*min(1,t/.35)); a=(spin*t)[:,None,None]; x=np.repeat(bv[None],n,0); k=axs[:,None]; x=x*np.cos(a)+np.cross(np.broadcast_to(k,x.shape),x)*np.sin(a)+k*(k*x).sum(-1,keepdims=True)*(1-np.cos(a))
        b=np.array(bob(f)); th=0; me.vertices.foreach_set('co',(x+(pos+vel*e)[:,None]+b).ravel().astype(np.float32)); me.update()
    anim.append(fly)
