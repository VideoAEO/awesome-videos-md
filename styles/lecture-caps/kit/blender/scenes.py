# Lecture Caps: the four filmed-looking scenes, built in Blender (free). No people, no photos.
# python scenes.py <stack|pencils|mugs|clock> <outdir> <frames: a-b | n,n> [width] [samples]
import bpy,sys,os,math,random
from mathutils import Vector
S,OUT,FR=sys.argv[1:4]; W=int(sys.argv[4]) if len(sys.argv)>4 else 1600; SP=int(sys.argv[5]) if len(sys.argv)>5 else 64
os.makedirs(OUT,exist_ok=True); random.seed(7); R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=SP; c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.seed=3
c.caustics_reflective=c.caustics_refractive=False
sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; sc.render.fps=30; sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='PNG'
def mat(n,col,rough=.6,metal=0,noise=0,scale=8,stretch=(1,1,1),col2=None,bump=0,trans=0,coat=0,emit=0):
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    if trans: b.inputs['Subsurface Weight'].default_value=trans
    if noise or bump:
        t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=scale; z.inputs['Detail'].default_value=8
        L.new(t.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],z.inputs[0])
        if noise:
            r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*col,1); r.color_ramp.elements[1].color=(*(col2 or [x*(1-noise) for x in col]),1); L.new(z.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
        if bump:
            u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.01; L.new(z.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    return m
WOOD=lambda:mat('wood',(.30,.15,.07),.42,noise=1,scale=3,stretch=(1,14,1),col2=(.13,.055,.025),bump=.12)
def add(o,m,smooth=False,bev=0):
    o.data.materials.clear(); o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    return o
def box(x,y,z,sx,sy,sz,m,rot=(0,0,0),bev=0): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False); return add(o,m,bev=bev)
def cyl(p,r,h,m,rot=(0,0,0),v=64,bev=0,smooth=True,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=p,rotation=rot); o=bpy.context.object; add(o,m,False,bev)
    if smooth:
        for q in o.data.polygons:q.use_smooth=len(q.vertices)==4
    return o
def lathe(prof,m,loc=(0,0,0),n=96):
    vs=[];fs=[]
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in prof: vs.append((r*math.cos(a),r*math.sin(a),z))
    k=len(prof)
    for i in range(n):
        for j in range(k-1): a=i*k+j; b=((i+1)%n)*k+j; fs.append((a,b,b+1,a+1))
    me=D.meshes.new('l'); me.from_pydata(vs,[],fs); o=D.objects.new('l',me); sc.collection.objects.link(o); o.location=loc; return add(o,m,True)
def area(loc,to,size,power,col=(1,1,1)):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=D.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def world(col,s): w=D.worlds.new('w'); w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; sc.world=w
cam=D.objects.new('cam',D.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
def shot(keys,lens,fst):       # keys: (frame, camera place, looks at, focus point)
    cam.data.lens=lens; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=fst
    for f,p,t,foc in keys:
        p,t,foc=map(Vector,(p,t,foc)); d=t-p; cam.location=p; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=d.to_track_quat('-Z','Y'); cam.data.dof.focus_distance=(foc-p).dot(d.normalized())
        cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f); cam.data.keyframe_insert('dof.focus_distance',frame=f)
    for a in (cam.animation_data.action,cam.data.animation_data.action):
        for fc in a.layers[0].strips[0].channelbags[0].fcurves:
            for k in fc.keyframe_points:k.interpolation='LINEAR' if len(keys)==2 else 'BEZIER'
def text(s,loc,size,m,rot,ext=.0005,font=None):
    cu=D.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=ext
    if font: cu.font=D.fonts.load(font)
    o=D.objects.new('t',cu); o.location=loc; o.rotation_euler=rot; o.data.materials.append(m); sc.collection.objects.link(o); return o

if S=='stack':       # a leaning tower of reports, one more page drifting down onto it
    box(0,0,-.03,4,1.6,.06,WOOD(),bev=.008)
    pap=[mat(f'p{i}',(.86-.05*i,.84-.06*i,.79-.08*i),.75) for i in range(4)]; cov=[mat('c1',(.02,.10,.32),.5),mat('c2',(.55,.06,.08),.5),mat('c3',(.03,.03,.04),.45),mat('c4',(.10,.38,.55),.5)]
    tab=[mat('t1',(.95,.62,.05),.6),mat('t2',(.9,.12,.22),.6),mat('t3',(.12,.5,.8),.6)]; clip=mat('cl',(.05,.05,.06),.3,.6)
    BK={}          # thousands of sheets: gathered into one mesh per material, so the scene builds in seconds
    def sheet(x,y,z,sx,sy,sz,m,rot):
        V,F=BK.setdefault(m.name,([],[])); n=len(V); ca,sa=math.cos(rot[2]),math.sin(rot[2])
        for k in range(8): a=(k&1)*sx-sx/2; b=(k>>1&1)*sy-sy/2; V.append((x+a*ca-b*sa,y+a*sa+b*ca,z+(k>>2)*sz-sz/2))
        F.extend([tuple(n+i for i in q) for q in ((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))])
    def tower(x0,y0,H,seed):
        random.seed(seed); z=0; x=y=a=0
        while z<H:
            n=random.randint(5,16); x+=R(-.012,.012); y+=R(-.01,.01); a=R(-.13,.13); x*=.93; q=random.random()
            for i in range(n):
                h=R(.0012,.0034); sheet(x0+x+R(-.0035,.0035),y0+y+R(-.003,.003),z+h/2,.297,.21,h*.93,pap[min(3,int(abs(random.gauss(0,1.1))))],(0,0,a+R(-.014,.014))); z+=h
            if q<.32: sheet(x0+x,y0+y,z+.0012,.303,.216,.0022,random.choice(cov),(0,0,a)); z+=.0025
            if q>.45: 
                for k in range(random.randint(1,3)): sheet(x0+x+R(-.11,.11),y0+y-.108,z-R(.003,.012),.014,.03,.0006,random.choice(tab),(0,0,a+R(-.1,.1)))
            if .32<q<.42: sheet(x0+x+R(-.05,.05),y0+y-.104,z-.008,.035,.02,.02,clip,(0,0,a))
        return x0+x,y0+y,z
    tx,ty,top=tower(0,0,.95,4); tower(-.52,.33,.62,9); tower(.55,.42,.78,12); tower(.98,.2,.3,21); tower(-1.05,.5,.9,30)
    for n,(V,F) in BK.items(): me=D.meshes.new(n); me.from_pydata(V,[],F); me.materials.append(D.materials[n]); sc.collection.objects.link(D.objects.new(n,me))
    # the falling page
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=30,y_subdivisions=20,size=1); pg=bpy.context.object; pg.scale=(.297,.21,1); bpy.ops.object.transform_apply(scale=True); add(pg,mat('page',(.9,.89,.86),.7,trans=.2),True)
    base=[v.co.copy() for v in pg.data.vertices]; ink=mat('ink',(.05,.05,.07),.8)
    def pose(f):
        t=min(1,max(0,f/62)); e=1-(1-t)**1.6; k=(1-t)
        pg.location=(tx+.16*math.sin(t*7.5)*k+.10*k,ty-.05*k,top+.004+.52*(1-e)); pg.rotation_euler=(.55*math.sin(t*9+1)*k,.6*math.sin(t*7.5+.6)*k,.5*k-.05)
        for v,b in zip(pg.data.vertices,base): v.co.z=.07*k*math.sin(b.x*12+t*9)+.035*k*math.cos(b.y*15-t*6)+.002*(b.x*6)**2
        pg.data.update()
    # window wall behind and a shelf, both far out of focus
    box(0,3.2,1.2,9,.1,5,mat('wall',(.20,.23,.29),.9)); win=mat('win',(.75,.87,1),1,emit=7)
    for i in range(3): box(-1.9+i*1.02,3.1,1.55,.86,.05,1.5,win)
    for z in (.55,1.0,1.45): 
        box(2.1,2.7,z,1.9,.3,.03,WOOD()); random.seed(int(z*100)); xx=1.25
        while xx<3: w=R(.03,.07); box(xx,2.7,z+.15+R(-.02,.02),w,.2,.28,random.choice(cov+pap),(0,R(-.06,.06),0)); xx+=w+.008
    area((-2.2,-.6,2.4),(0,0,.6),1.3,95,(1,.95,.88)); area((1.6,1.6,1.8),(0,0,.7),1,38,(.7,.84,1)); world((.45,.55,.7),.22)
    shot([(0,(.34,-1.05,.66),(.05,0,.72),(0,-.1,.7)),(95,(-.10,-1.62,1.02),(.0,0,.93),(0,-.1,.95))],38,3.2)
elif S=='pencils':   # long pencils in a row, one used right down
    box(0,0,-.02,3,3,.04,mat('desk',(.55,.52,.46),.55,noise=.25,scale=5,stretch=(1,9,1),bump=.05))
    ws=mat('w',(.78,.55,.32),.6,noise=.35,scale=40,stretch=(1,8,1)); lead=mat('ld',(.03,.03,.035),.35,.3); fer=mat('fe',(.75,.72,.62),.28,1); er=mat('er',(.75,.32,.3),.8); pt=mat('pt',(.09,.30,.25),.3,coat=.6); pt2=mat('pt2',(.88,.66,.10),.3,coat=.6)
    def pencil(x,y0,L,m,rz,rl):
        g=D.objects.new('g',None); sc.collection.objects.link(g); r=.0042; H=(math.pi/2,0,0); ob=[]
        ob.append(cyl((0,-L/2,0),r,L,m,(math.pi/2,rl,0),6,.0004,False)); ob.append(cyl((0,-L-.0095,0),r*.93,.019,ws,H,32,r2=.0011)); ob.append(cyl((0,-L-.0215,0),.0011,.0052,lead,H,20,r2=.0003)); ob.append(cyl((0,.006,0),r*.96,.013,fer,H,40,.0003))
        for k in range(4): ob.append(cyl((0,.002+k*.0028,0),r*1.02,.0009,fer,H,40,.0003))
        ob.append(cyl((0,.0165,0),r*.88,.009,er,H,40,.0012))
        for o in ob:o.parent=g
        g.location=(x,y0,r*.9); g.rotation_euler=(0,0,rz)
    for i in range(-9,10):
        if i==0: pencil(0,.012,.021,pt2,.07,.3)
        else: pencil(i*.0118+R(-.0005,.0005),.085+R(-.004,.004),.155+R(-.012,.006),pt,R(-.012,.012),R(0,1))
    for i in range(16):   # shavings
        a=R(0,6.3); rr=R(.012,.04); bpy.ops.mesh.primitive_torus_add(major_radius=R(.0022,.004),minor_radius=.0009,location=(R(-.012,.016),-.052+R(-.035,.012),.0012),rotation=(R(-.5,.5),R(-.5,.5),a)); o=bpy.context.object; o.scale.z=.35; add(o,ws,True)
    area((-.35,.15,.22),(0,0,0),.12,2.4,(1,.96,.9)); area((.3,-.3,.4),(0,0,0),.4,1.0,(.8,.9,1)); world((.6,.7,.7),.12)
    shot([(0,(.055,-.185,.112),(.004,-.004,0),(0,-.018,0)),(60,(.022,-.168,.104),(.0,-.006,0),(0,-.018,0))],50,6.5)
elif S=='mugs':      # one plain mug between two loud ones
    box(0,0,-.03,4,1.4,.06,WOOD(),bev=.006); box(0,1.9,.8,8,.05,4,mat('wall',(.34,.20,.17),.9))
    cer=mat('cer',(.88,.86,.82),.22,coat=.7); red=mat('red',(.55,.05,.05),.25,coat=.6); drk=mat('dk',(.05,.05,.08),.25,coat=.6); tea=mat('tea',(.09,.03,.012),.08)
    P=[(0,.004),(.036,.004),(.041,.009),(.043,.02),(.043,.092),(.0418,.0945),(.040,.092),(.040,.012),(.036,.008),(0,.008)]
    def mug(x,y,st,rz):
        g=D.objects.new('g',None); sc.collection.objects.link(g); ob=[lathe(P,cer)]; ob.append(cyl((0,0,.0785),.0400,.001,tea))
        me=D.curves.new('h','CURVE'); me.dimensions='3D'; sp=me.splines.new('BEZIER'); pts=[(.041,.078),(.066,.078),(.074,.052),(.062,.028),(.040,.024)]; sp.bezier_points.add(4)
        for b,(a,z) in zip(sp.bezier_points,pts): b.co=(a,0,z); b.handle_left_type=b.handle_right_type='AUTO'
        me.bevel_depth=.0052; me.bevel_resolution=6; h=D.objects.new('h',me); h.data.materials.append(cer); sc.collection.objects.link(h); ob.append(h)
        if st==1:
            for k in range(5): z=.016+k*.0155; ob.append(lathe([(.0432,z),(.04335,z+.0004),(.04335,z+.0074),(.0432,z+.0078)],red))
        if st==2:
            for r in range(5):
                for i in range(14):
                    a=2*math.pi*(i+(r%2)/2)/14; z=.018+r*.0155; o=cyl((.0431*math.cos(a),.0431*math.sin(a),z),.0043,.0007,drk,(0,math.pi/2,a),24); ob.append(o)
        for o in ob:o.parent=g
        g.location=(x,y,0); g.rotation_euler=(0,0,rz)
    mug(-.118,.025,1,2.5); mug(.0,-.02,0,-.55); mug(.120,.03,2,.35); mug(-.30,.24,2,1); mug(.30,.26,1,1.2)
    # steam
    for k in range(9): pass
    lp=mat('lamp',(1,.62,.3),1,emit=14); random.seed(3)
    for i in range(12): bpy.ops.mesh.primitive_uv_sphere_add(radius=.018,location=(R(-1,1),R(1.1,1.7),R(.18,.75))); add(bpy.context.object,lp)
    area((-.5,-.35,.55),(0,0,.04),.25,7,(1,.78,.55)); area((.55,.5,.5),(0,0,.05),.3,9,(1,.55,.35)); world((.5,.3,.25),.15)
    shot([(0,(-.05,-.50,.165),(.0,0,.055),(0,-.06,.05)),(60,(.03,-.46,.15),(.0,0,.055),(0,-.06,.05))],50,2.4)
else:                # clock: a twin-bell alarm clock in low morning sun
    box(0,.1,-.03,4,.9,.06,mat('sill',(.62,.55,.45),.5,noise=.3,scale=3,stretch=(1,12,1),bump=.08),bev=.006)
    br=mat('br',(.80,.55,.24),.22,1); fc=mat('fc',(.92,.89,.80),.55); bk=mat('bk',(.03,.03,.035),.35); en=mat('en',(.05,.16,.17),.28,coat=.8); X=(math.pi/2,0,0); Z=.068
    def ring(prof,m): o=lathe(prof,m,(0,0,Z)); o.rotation_euler=X; return o
    ring([(0,-.028),(.044,-.028),(.052,-.018),(.0535,0),(.0535,.012),(.052,.016)],en); ring([(.0475,.0125),(.0485,.0185),(.0515,.020),(.0545,.0175),(.055,.013),(.053,.010)],br); ring([(0,.0125),(.0485,.0125)],fc)
    f=os.environ.get('CLOCKFONT')
    for h in range(1,13):
        a=math.pi/2-h*math.pi/6; text(str(h),(.0375*math.cos(a),-.0130,Z+.0375*math.sin(a)),.0098,bk,X,font=f)
    for k in range(60):
        a=k*math.pi/30; L=.0024 if k%5 else .0038; box(.0452*math.cos(a),-.0129,Z+.0452*math.sin(a),L,.0003,.0005 if k%5 else .001,bk,(0,-a,0))
    def hand(L,w,a,y,m): box(L*.42*math.cos(a),y,Z+L*.42*math.sin(a),L,.0008,w,m,(0,-a,0))
    hand(.026,.0030,math.pi/2-math.radians(182),-.0142,bk); hand(.036,.0021,math.pi/2-math.radians(24),-.0152,bk); cyl((0,-.0152,Z),.0025,.004,br,X)
    sec=D.objects.new('s',None); sc.collection.objects.link(sec); sec.location=(0,-.0164,Z); o=box(.012,0,0,.040,.0005,.0007,mat('sr',(.8,.08,.06),.4)); o.parent=sec
    for s in (-1,1):
        b=lathe([(0,.0165),(.008,.0155),(.0165,.0105),(.0205,.003),(.0212,0),(.0200,0),(.0155,.0095),(0,.0145)],br); b.location=(s*.0285,0,Z+.0535); b.rotation_euler=(0,s*.48,0)
        cyl((s*.0262,0,Z+.050),.0018,.014,br,(0,s*.48,0)); cyl((s*.032,0,.0085),.0032,.024,br,(0,-s*.5,0),r2=.0045); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0042,location=(s*.0395,0,.0042)); add(bpy.context.object,br,True)
    cyl((0,0,Z+.062),.0016,.018,br); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0046,location=(0,0,Z+.072)); add(bpy.context.object,br,True)
    bpy.ops.mesh.primitive_torus_add(major_radius=.014,minor_radius=.0016,location=(0,0,Z+.080),rotation=X); add(bpy.context.object,br,True)
    # window frame, sun and far trees out of focus
    fr=mat('fr',(.55,.50,.43),.6)
    for x in (-.62,-.02+.20,.92): box(x,.52,.8,.045,.06,1.9,fr,bev=.004)
    box(0,.52,.62,3,.05,.035,fr,bev=.004); sky=mat('sky',(1,.72,.38),1,emit=1.7); box(0,7,2,24,.1,12,sky)
    tr=mat('tr',(.05,.06,.03),.9); random.seed(5)
    for i in range(60): bpy.ops.mesh.primitive_uv_sphere_add(radius=R(.25,.7),location=(R(-6,6),R(4.5,6),R(-1.4,.35)),segments=16,ring_count=8); add(bpy.context.object,tr)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.28,location=(-1.15,6.6,1.0)); add(bpy.context.object,mat('sun',(1,.85,.55),1,emit=60))
    for i,(x,y,h,m) in enumerate([(-.19,.05,.024,en),(-.187,.052,.02,fc),(-.192,.047,.028,mat('bo',(.42,.12,.08),.6))]): box(x,y,.012+sum((.024,.02,.028)[:i])+h/2-.012,.15-.008*i,.105,h*.97,m,(0,0,.1-.09*i),.0015)
    s=D.lights.new('s','SUN'); s.energy=4.2; s.angle=.02; s.color=(1,.72,.42); so=D.objects.new('so',s); so.rotation_euler=Vector((.42,-.9,-.30)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(so)
    area((-.35,-.6,.4),(0,0,.07),.5,2.6,(1,.86,.7)); world((.9,.7,.5),.22)
    shot([(0,(.09,-.40,.085),(-.012,0,.072),(0,-.015,.07)),(60,(.045,-.36,.08),(-.012,0,.072),(0,-.015,.07))],50,2.6)
LOCK=int(os.environ['LOCK']) if 'LOCK' in os.environ else None
if 'CROP' in os.environ:      # left,right,top,bottom as shares of the frame: re-render only where something moves
    a,b,t_,b_=map(float,os.environ['CROP'].split(',')); r=sc.render; r.use_border=True; r.border_min_x=a; r.border_max_x=b; r.border_min_y=1-b_; r.border_max_y=1-t_
fs=range(*(lambda a,b:(a,b+1))(*map(int,FR.split('-')))) if '-' in FR else map(int,FR.split(','))
for f in fs:
    p=f'{OUT}/{f:04d}.png'
    if os.path.exists(p): continue
    open(p,'w').close(); sc.frame_set(LOCK if LOCK is not None else f)   # LOCK=n holds the camera still, so only the page moves
    if S=='stack': pose(f)
    if S=='clock': sec.rotation_euler=(0,math.radians(-(f//15)*6-190),0)
    sc.render.filepath=p; bpy.ops.render.render(write_still=True)
