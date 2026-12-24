# Every shot: N frames at 30 fps and frame(i), which sets camera, light and parts for that frame.
if shot=='band':        # light rakes across the engraved side
    N=50; L=strip((-9,-7,3),(0,-3.5,1),1.2,7,430); strip((7,-3,7),(1,-3,1.6),.5,6,160)
    def frame(i):
        t=i/N; shoot((-1.3+.5*t,-10.5,.75),(-.75+.5*t,-3.5,1.32),95,2.0,(-.4,-3.56,1.1)); L.location=mix((-10,-3.2,3.4),(-5.5,-9.5,3.6),ease(t*1.15)); look(L,(-.2,-3.5,1.1)); D.rotation_euler.z=R(-6+5*t)
if shot=='knurl':       # ridges turning past a thin slice of focus
    N=50; strip((-6,-3,6),(0,-3.4,2.4),1.0,6,1500); strip((5,-8,3),(1,-3.6,2.2),.8,5,900)
    def frame(i):
        t=i/N; shoot((-2.6,-6.2,4.0+.12*t),(-.55+.1*t,-3.3,2.45),100,1.1,(-.6,-3.6,2.55),roll=-14); D.rotation_euler.z=R(26*ease(t))
if shot=='rim':         # low over the top, dish and ring out of focus behind
    N=75; strip((-2,9,4.5),(0,1,2.7),5,.35,240); strip((-8,-2,5),(-1,0,2.7),.6,5,260)
    def frame(i):
        t=i/N; shoot((3.9-.5*t,-5.6,3.95),(.55-.35*t,-.2,2.55),70,1.6,(.9,-2.2,2.75),roll=5); D.rotation_euler.z=R(40+16*t)
if shot in('field','word'):       # the dial in a bed of steel beads; each click sends a ring out
    N=125 if shot=='field' else 90
    rg=np.random.default_rng(3); q=.115; X,Y=np.meshgrid(np.arange(-24,24,q),np.arange(-13,20,q*.866)); X=X+(np.arange(X.shape[0])%2)[:,None]*q/2; X=X.ravel()+rg.normal(0,.018,X.size); Y=Y.ravel()+rg.normal(0,.018,Y.size); r=np.hypot(X,Y); ok=(r>3.55)&(r<24); X,Y,r=X[ok],Y[ok],r[ok]; j=rg.random(len(X))*.05; ang=np.arctan2(Y,X)
    me=bpy.data.meshes.new('pts'); me.vertices.add(len(X)); P=link(bpy.data.objects.new('pts',me)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.052); s=bpy.context.object; s.data.shade_smooth(); s.data.materials.append(mat(.42,.2)); s.parent=P; P.instance_type='VERTS'; P.show_instancer_for_render=False
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,-.55)); bpy.context.object.data.materials.append(RUB)
    BEAT=30*60/144
    def beads(f):
        z=.30*np.sin(r*2.1+ang*0)*np.exp(-((r-3.5)/9)**2)*.55
        for k in range(-2,12):     # a wave leaves on every second beat
            a=(f-k*2*BEAT)/30
            if a>0: d=r-3.5-a*9; z=z+.62*np.exp(-(d/.75)**2)*np.exp(-a*1.1)
        me.vertices.foreach_set('co',np.stack([X,Y,z+j-.02],1).astype(np.float32).ravel()); me.update()
    def turn(d): G['ring'].rotation_euler.z=G['cap'].rotation_euler.z=R(d)
    def click(f): k=int(f//(2*BEAT)); return 30*(k+ease((f-k*2*BEAT)/5))
    if shot=='field':
        L=strip((-7,8,5),(0,0,1.5),1.4,8,1500); K=strip((9,6,3),(0,0,1.5),.8,6,500); strip((0,-9,9),(0,0,2),6,1,300)
        def frame(i):
            t=i/N; shoot((0,-22+1.5*t,7.0),(0,0,1.75),32); D.rotation_euler.z=R(-16+12*t); turn(click(i)); beads(i); L.location=mix((-10,4,4),(-3,11,6),t); look(L,(0,0,1.5))
    else:
        sc.render.film_transparent=True; L=strip((-6,9,5.5),(0,0,1.5),1.2,8,1500); K=strip((8,-3,6),(1,0,2),.5,6,240); F_=strip((-5,-8,4),(-1,-3,1.5),1,4,0)
        def frame(i):
            t=i/N; shoot((0,-19+.8*t,5.0),(0,0,2.55),50); D.rotation_euler.z=R(-10+8*t); turn(click(i)); beads(i); F_.data.energy=260+1900*max(0,1-abs(i-70)/6)
if shot=='stat':        # dark, wide, mostly shadow: a stage for a number
    N=75; strip((0,10,5),(0,0,2.7),8,.7,1300); strip((-9,0,4.2),(-2,0,2.7),.6,6,700)
    def frame(i):
        t=i/N; shoot((0,-3.3-.3*t,8.6),(0,.55,2.7),52,2.2,(0,2.0,2.76)); D.rotation_euler.z=R(-24*ease((i-8)/12)-3*t)
if shot=='parts':       # the stack comes together
    N=75; sc.render.film_transparent=True; strip((-9,-3,7),(0,0,2),1,9,1300); strip((9,3,4),(0,0,2),.7,9,900); strip((0,-10,-2),(0,0,1.5),7,.6,160)
    GAP=dict(foot=-3.5,board=-2.5,coil=-1.5,bearing=-.5,band=.6,ring=1.9,cap=3.1)
    def frame(i):
        t=i/N; D.rotation_euler=(R(0),0,R(-34+30*t)); k=1-sm((i-34)/14)**1.6; k=k*(1+.05*t); [setattr(G[g].location,'z',v*k) for g,v in GAP.items()]; glow(MINT,.5+1.6*sm(i/30)); shoot((0,-24,7.2-1.6*t),(0,0,1.25),48)
if shot=='core':        # macro inside: magnets, windings and one mint ring
    N=63; [bpy.data.objects.remove(o) for g in('ring','cap','band') for o in list(G[g].children)]; strip((-5,-2,5),(0,-1.5,1),.5,5,420); strip((6,1,3),(0,-1,1),.4,5,300)
    def frame(i):
        t=i/N; D.rotation_euler.z=R(10+14*t); glow(MINT,.2+1.1*max(0,sm((i-12)/10)-.45*sm((i-26)/25))); shoot((-1.6+.5*t,-6.4,3.3),(-.35+.3*t,-1.5,1.15),88,1.2,(-.3,-1.95,1.2),roll=-6)
if shot=='top':         # straight down; three stills, one per light, mixed later in code
    N=3; sc.render.film_transparent=True; cam.data.type='ORTHO'; cam.data.ortho_scale=7.6; ls=[strip((-9,5,6),(0,0,2.5),1.2,9,1500),strip((9,-4,5),(0,0,2.5),1.2,9,1500),strip((0,0,16),(0,0,2.5),5,5,700)]; glow(MINT,1.6)
    def frame(i): shoot((0,0,20),(0,.0001,0),50); cam.data.type='ORTHO'; [setattr(l,'hide_render',k!=i) for k,l in enumerate(ls)]

if shot=='wmask':       # the dial alone, same camera as 'word': tells the page where the big outline word must hide
    N=90; sc.render.film_transparent=True; c.samples=4; c.use_denoising=False; c.max_bounces=0
    def frame(i): t=i/N; shoot((0,-19+.8*t,5.0),(0,0,2.55),50)
