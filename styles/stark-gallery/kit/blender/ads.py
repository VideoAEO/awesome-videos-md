# Stark Gallery ad pictures in Blender (pip install bpy, Cycles on the CPU, no paid tools).
# Made-up hot sauce brand "Yowl". The headline is a picture on the wall behind the bottle, so real light and shadow fall on it.
#   python3 ads.py <scene> <out.png>          scenes: burst nine flat lineup crate spill macro duo drip
#   SPP=128 (samples)  W=1200 H=1500 (size)
import bpy,bmesh,sys,math,random,os
from mathutils import Vector
scene,out=sys.argv[1:3]; E=os.environ.get; SPP=int(E('SPP','128')); W,H=int(E('W','1200')),int(E('H','1500'))
R=math.radians; random.seed(4)
hx=lambda h:tuple(int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))
lin=lambda h:tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in hx(h))+(1,)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; ob=bpy.ops
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.cycles.caustics_refractive=False; sc.cycles.caustics_reflective=False
sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.02
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=float(E('EXP','-.28'))
FL=dict(red=('#C4140A','#E3230F','#2B0A12'),green=('#2E8F12','#3FB51E','#0B3B22'),mango=('#F28A00','#FFA51F','#4A1500'),pink=('#D3126E','#F0288C','#3A0838'))  # sauce, highlight, cap
MS={}
def mat(col='#ffffff',rough=.4,img=None,coat=0,sss=0,trans=0,metal=0,emit=0,ior=1.45,bump=0):
    k=(col,rough,img,coat,sss,trans,metal,emit,bump)
    if k in MS: return MS[k]
    m=MS[k]=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.04
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.3,.08,.04); I['Transmission Weight'].default_value=trans; I['Metallic'].default_value=metal; I['IOR'].default_value=ior
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(img)); nt.links.new(t.outputs[0],I['Base Color']); nt.links.new(t.outputs[1],I['Alpha'])
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    return m
def obj(bm,m,smooth=True):
    me=bpy.data.meshes.new('o'); bm.to_mesh(me); o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=smooth
    return o
def lathe(prof,m,N=96,uv=False,a0=0,a1=2*math.pi):
    bm=bmesh.new(); full=abs(a1-a0-2*math.pi)<1e-6; n=N if full else N+1
    rings=[[bm.verts.new((r*math.cos(a0+(a1-a0)*i/N),r*math.sin(a0+(a1-a0)*i/N),z)) for i in range(n)] for r,z in prof]; L=bm.loops.layers.uv.new()
    for a in range(len(rings)-1):
        for i in range(N):
            j=(i+1)%n; f=bm.faces.new((rings[a][i],rings[a][j],rings[a+1][j],rings[a+1][i]))
            for l,(u,v) in zip(f.loops,[(i/N,a/(len(rings)-1)),((i+1)/N,a/(len(rings)-1)),((i+1)/N,(a+1)/(len(rings)-1)),(i/N,(a+1)/(len(rings)-1))]): l[L].uv=(u,v)
    return obj(bm,m)
def smoothprof(p,k=8):          # round the corners of a lathe outline
    out=[]
    for i in range(len(p)):
        if i in (0,len(p)-1): out.append(p[i][:2]); continue
        a,b,c=[Vector(q[:2]) for q in p[i-1:i+2]]; r=p[i][2] if len(p[i])>2 else .05
        s=b+(a-b).normalized()*min(r,(a-b).length*.49); e=b+(c-b).normalized()*min(r,(c-b).length*.49)
        for t in range(k+1): t/=k; out.append(tuple(s*(1-t)**2+b*2*t*(1-t)+e*t*t))
    return out
def bottle(fl,loc=(0,0,0),rot=(0,0,0),face=0,cap=True,scale=1):
    sauce,hi,capc=FL[fl]
    e=bpy.data.objects.new('b',None); sc.collection.objects.link(e); parts=[]
    glass=smoothprof([(0,.03),(.62,.03,.1),(.64,.10,.06),(.64,2.55,.5),(.27,3.12,.35),(.25,3.78,.05),(.25,3.80)])
    g=lathe(glass,mat('#ffffff',.0,trans=1,ior=1.45)); g.visible_shadow=False; parts.append(g)   # no shadow: light reaches the sauce
    ins=smoothprof([(0,.10),(.585,.10,.1),(.585,2.53,.5),(.215,3.10,.35),(.205,3.5,.03),(0,3.5)]); parts.append(lathe(ins,mat(sauce,.18,coat=1,sss=.25)))
    # paper label: a hair outside the glass, picture's middle faces the camera (-Y)
    lab=lathe([(.652,.42),(.652,2.28)],mat('#ffffff',.42,img=f'L-{fl}.png',coat=.12),N=128); lab.rotation_euler=(0,0,R(90+face)); parts.append(lab)
    if cap:
        cp=smoothprof([(0,4.42),(.29,4.42,.06),(.315,3.62,.03),(.30,3.60)]); c=lathe(cp,mat(capc,.28,coat=.5)); parts.append(c)
        for i in range(36):
            a=i*2*math.pi/36; ob.mesh.primitive_cube_add(size=1,location=(.305*math.cos(a),.305*math.sin(a),4.0),rotation=(0,0,a)); q=bpy.context.object; q.scale=(.022,.022,.56); q.data.materials.append(mat(capc,.28,coat=.5)); parts.append(q)
        parts.append(lathe(smoothprof([(.285,3.36),(.30,3.40,.02),(.30,3.58,.02),(.28,3.60)]),mat('#F4EEE4',.35,coat=.3)))
    for p in parts: p.parent=e
    e.location=loc; e.rotation_euler=[R(x) for x in rot]; e.scale=(scale,)*3; return e
def chilli(loc,rot,s=1,col='#D8140C',bend=1.1):
    bm=bmesh.new(); N,M=20,28; rings=[]; Lh=1.5
    for k in range(M+1):
        t=k/M; a=bend*t*t; x=Lh*math.sin(a)/max(a,1e-4)*t*math.sin(a)*.8; z=-Lh*t*(1-.18*t*bend)
        r=.17*(1-(1-min(t/.10,1))**2)**.5*(1-t**2.4)**.8+.004; r*=1+.05*math.sin(9*t+rot[0])
        rings.append([bm.verts.new((x+r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z)) for i in range(N)])
    for a,b in zip(rings,rings[1:]):
        for i in range(N): bm.faces.new((a[i],b[i],b[(i+1)%N],a[(i+1)%N]))
    o=obj(bm,mat(col,.16,coat=1,sss=.08)); st=lathe(smoothprof([(.01,-.12),(.135,-.10,.04),(.12,.02,.06),(.04,.08,.05),(.032,.5,.02),(.045,.54),(0,.55)]),mat('#3E8A22',.4,coat=.3),N=20)
    e=bpy.data.objects.new('c',None); sc.collection.objects.link(e); o.parent=st.parent=e; e.location=loc; e.rotation_euler=[R(x) for x in rot]; e.scale=(s,)*3; return e
def lime(loc,rot,s=.7,half=True):
    ob.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=s); o=bpy.context.object; o.data.materials.append(mat('#4FA81E',.3,coat=.4,bump=.12)); ob.object.shade_smooth()
    if half:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_outer=True); bm.to_mesh(o.data)
        ob.mesh.primitive_plane_add(size=2*s*1.0,location=(0,0,.004)); d=bpy.context.object; d.data.materials.append(mat('#ffffff',.12,img='lime.png',coat=.9)); d.parent=o
    o.location=loc; o.rotation_euler=[R(x) for x in rot]; return o
def blob(pts,col,res=.05):
    mb=bpy.data.metaballs.new('m'); mb.resolution=mb.render_resolution=res; o=bpy.data.objects.new('m',mb); sc.collection.objects.link(o); mb.materials.append(mat(col,.06,coat=1))
    for (x,y,z,r,fz) in pts:
        e=mb.elements.new(type='ELLIPSOID'); e.co=(x,y,z); e.radius=r*1.5; e.size_x=e.size_y=1; e.size_z=fz
    return o
def plane(w,h,loc,rot,m):
    ob.mesh.primitive_plane_add(size=1,location=loc,rotation=[R(x) for x in rot]); o=bpy.context.object; o.scale=(w,h,1); o.data.materials.append(m); return o
def star(n,r1,r2,loc,col,rot=0):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new(((r1 if i%2==0 else r2)*math.sin(math.pi*i/n+R(rot)),0,(r1 if i%2==0 else r2)*math.cos(math.pi*i/n+R(rot)))) for i in range(2*n)][::-1]); o=obj(bm,mat(col,.8),False); o.location=loc; return o
def cyc(col,y=3,floor=None):
    m=mat(col,.85); plane(60,40,(0,y,18),(90,0,0),m); plane(60,40,(0,y-20,0),(0,0,0),mat(floor,.7) if floor else m)
def area(loc,tgt,size,power,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sun(frm,power,angle=1.0,col=(1,.95,.86)):
    l=bpy.data.lights.new('s','SUN'); l.energy=power; l.angle=R(angle); l.color=col; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(-Vector(frm)).to_track_quat('-Z','Y').to_euler()
def world(col,s):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=lin(col); b.inputs[1].default_value=s
def camera(loc,tgt,lens=70,f=None,roll=0):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=30; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.location=loc
    q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler()
    if f: c.dof.use_dof=True; c.dof.focus_distance=(Vector(tgt)-Vector(loc)).length; c.dof.aperture_fstop=f
def cards(p=1):                 # two tall white cards: the long clean highlights on glass
    area((-5,-3,3.5),(0,0,2.2),1.2,420*p,sy=6); area((5.5,-2.5,3),(0,0,2.2),.8,260*p,sy=6)
if scene=='burst':
    cyc('#00B8B0',2.2); star(18,3.5,2.7,(0,2.1,2.75),'#FFE03A',4); plane(4.5,4.5*.25,(-.05,2.0,5.2),(90,-5,0),mat(img='T-burst.png',rough=.9)); world('#A8FFF8',.55); sun((-3,-5,5.5),3.4,1.2); cards(.8)
    bottle('red',(.5,0,.0),(0,-13,0),face=4,scale=.97)
    for a in [((-2.35,-.6,4.1),(20,60,30),1.0),((2.3,-.9,4.0),(10,-130,60),.9),((-2.15,-1.0,1.9),(30,150,0),1.05),((2.35,-.5,1.55),(-10,40,120),1.0),((-1.45,.7,3.5),(0,100,70),.7),((1.9,.8,3.2),(40,20,200),.65),((.2,-2.2,.35),(0,86,20),.75)]: chilli(*a)
    camera((0,-15,2.9),(0,0,2.75),68)
elif scene=='nine':             # nine bottles, set up like bowling pins
    cyc('#6A24FF',4.6); world('#C9B0FF',.55); sun((-3.4,-4.6,5.0),3.6,.9); cards(1.1)
    for y,xs in ((-1.9,(0,)),(-.55,(-.8,.8)),(.8,(-1.6,0,1.6)),(2.15,(-2.4,-.8,.8))): 
        for x in xs: bottle('mango',(x+(.4 if y>2 else 0)*0,y,0),(0,0,0),face=-x*3)
    plane(6.4,6.4*.36,(0,4.4,6.05),(90,0,0),mat(img='T-nine.png',rough=.9)); camera((0,-17,5.6),(0,0,3.05),63)
elif scene=='flat':             # from straight above, chillies fanned round the bottle
    plane(5.6,5.6*.36,(0,-2.55,.01),(0,0,0),mat(img='T-flat.png',rough=.9))
    plane(40,40,(0,0,0),(0,0,0),mat('#FFD51F',.8)); world('#FFF2C0',.55); sun((-3.4,3.2,4.2),4.4,.8); area((3,-3,6),(0,0,0),2,150)
    bottle('green',(-1.5,-1.15,.66),(-90,0,-40))
    for k in range(11):
        t=R(-78+k*31.5); q=(1.0+.06*(k%2)); chilli((-.1+2.15*math.cos(t),.75+2.35*math.sin(t),.17),(90,0,math.degrees(t)+90),q*.92,col='#37A81E' if k%3 else '#D8140C',bend=.9)
    camera((0,0,17),(0,0.0001,0),67)
elif scene=='lineup':
    cyc('#1E2BFF',3); world('#8FA0FF',.5); sun((-3.5,-5,5.2),3.2,1.0); cards(1.1)
    for i,(f,y) in enumerate([('green',.15),('red',-.35),('mango',-.35),('pink',.15)]): bottle(f,((i-1.5)*1.42,y,0),(0,0,0),face=(i-1.5)*-7)
    plane(6.1,6.1*.36,(0,2.9,5.75),(90,0,0),mat(img=E('HEAD','T-lineup')+'.png',rough=.9)); camera((0,-17,3.35),(0,0,3.15),66)
elif scene=='spill':            # from above: the open bottle and a glossy pool running off the bottom edge
    plane(40,40,(0,0,0),(0,0,0),mat('#FF62AE',.8)); world('#FFD0E8',.45); sun((-3.4,3.2,4.2),3.6,.8); area((-2.5,1,7),(0,-1,0),1.2,260,sy=5); area((3,-2,7),(0,-1,0),.7,200,sy=4)
    bottle('red',(1.75,2.85,.66),(90,0,-36.9),face=180,cap=False,scale=.92)
    P=[(-.50-.10*i,-.02-.14*i,.05,.24+.035*i,.5) for i in range(7)]+[(-1.0,-1.5,0,.8,.3),(-1.9,-1.75,0,.62,.32),(-2.5,-1.95,0,.42,.36),(-.2,-1.75,0,.7,.32),(.55,-2.05,0,.55,.34),(-1.2,-2.3,0,.9,.28),(-2.0,-2.9,0,.85,.28),(-.6,-3.1,0,1.0,.26),(.6,-3.0,0,.75,.3),(1.25,-3.3,0,.6,.32),(-2.7,-3.3,0,.7,.3)]
    P+=[(1.45,-1.35,0,.26,.5),(2.05,-1.95,0,.17,.5),(-2.5,-.6,0,.22,.5),(2.3,-.75,0,.11,.5)]
    blob(P,'#A80A04',.04); plane(3.0,3.0*.62,(-1.45,2.35,.01),(0,0,0),mat(img='T-spill.png',rough=.9)); camera((0,0,17),(0,.0001,0),67)
elif scene=='crate':            # open box holding four bottles
    cyc('#FF5A1F',3.2); world('#FFC9A0',.5); sun((-3.6,-4.6,5.2),3.3,1.0); cards(1)
    for i,f in enumerate(['mango','pink','red','green']): bottle(f,((i-1.5)*1.40,.1,.10),(0,0,0),face=(i-1.5)*-5)
    plane(5.9,2.0,(0,-.72,1.0),(90,0,0),mat(img='T-crate.png',rough=.6))
    for x in (-2.95,2.95): plane(1.64,2.0,(x,.1,1.0),(90,0,90),mat('#FFE45C',.6))
    plane(5.9,2.4,(0,.92,1.2),(90,0,0),mat('#E8C93A',.7)); plane(6.2,6.2*.36,(0,3.1,6.1),(90,0,0),mat(img='T-litter.png',rough=.9)); camera((0,-17,3.9),(0,0,3.35),61)
elif scene=='macro':            # shoulder and label, very close, cold drops on the glass
    cyc('#12C25B',4); world('#B8FFD4',.5); sun((-4,-4,5),2.8,1.5); cards(1.2)
    bottle('green',(0,0,0),(0,9,0),face=0); chilli((-1.35,-1.2,3.3),(20,70,20),1.0,'#37A81E'); chilli((1.55,.9,2.6),(0,-60,120),1.2,'#37A81E'); chilli((1.25,-1.5,1.0),(0,-120,20),1.0,'#37A81E')
    camera((0,-11,2.4),(.28,0,2.05),82,f=2.2)
elif scene=='duo':              # two bottles squaring up
    cyc('#B9E813',3); world('#F0FFB0',.5); sun((-3.4,-4.6,5.2),3.0,1.0); cards(.9)
    bottle('pink',(-1.62,0,.05),(0,17,0),face=-8,scale=.95); bottle('red',(1.62,-.1,.05),(0,-17,0),face=8,scale=.95)
    plane(6.0,6.0*.25,(0,2.9,5.75),(90,0,0),mat(img='T-duo.png',rough=.9)); camera((0,-16,3.1),(0,0,2.95),69)
elif scene=='drip':             # upside down, one thick string of sauce
    cyc('#3A0838',3.2); world('#8A4A90',.45); sun((-3.2,-4.8,5.0),3.2,1.0); cards(1.2)
    bottle('pink',(0,0,6.75),(180,0,0),face=180,cap=False,scale=.98)
    blob([(.012*math.sin(k*1.3),0,2.85-.085*k,.17-.0022*k,1.0) for k in range(31)]+[(0,0,.0,.95,.28),(-.55,-.15,0,.75,.24),(.6,.1,0,.8,.24),(1.25,-.25,0,.5,.26),(-1.3,.1,0,.45,.26),(0,0,.2,.42,.6)],'#D3126E',.045)
    plane(5.6,5.6*.36,(0,3.1,2.55),(90,0,0),mat(img='T-drip.png',rough=.9)); camera((0,-16,3.6),(0,0,2.9),64)
if E('TOP'):                    # TOP=.4 draws only the top 40% of the frame (the headline), to paste over the English picture
    sc.render.use_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=0,1,1-float(E('TOP')),1
sc.render.filepath=os.path.abspath(out); ob.render.render(write_still=True)
