"""Canary Reel film shots: a small made-up theatre, a ticket counter and a coat rail. Blender through Python, no downloads.
python hall.py <shot> <outdir> <samples> <percent> [frame,frame,...]     shots: seats stage counter hooks full"""
import bpy, sys, math, random, os
from mathutils import Vector
shot, out, smp, pct = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(out, exist_ok=True); random.seed(3)
FR = dict(seats=24, stage=26, counter=26, hooks=1, full=71)[shot]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection
def link(o): C.objects.link(o); return o
def mat(name, col, rough=.5, metal=0, noise=0, scale=8, bump=0, sheen=0, emit=0, stretch=(1,1,1), col2=None, trans=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sheen: b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Tint'].default_value = (min(1,col[0]*3+.2), col[1]*3+.1, col[2]*3+.1, 1)
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if noise or bump:
        tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 8
        l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs['Vector'])
        if noise:
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .72
            r.color_ramp.elements[0].color = (*[c*(1-noise) for c in col], 1); r.color_ramp.elements[1].color = (*(col2 or [min(1,c*(1+noise)) for c in col]), 1)
            l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
        if bump:
            u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .02
            l.new(t.outputs[0], u.inputs['Height']); l.new(u.outputs[0], b.inputs['Normal'])
    return m
RED = mat('velvet', (.32,.018,.022), .75, noise=.35, scale=30, bump=.25, sheen=.8)
WOOD = mat('wood', (.20,.095,.045), .38, noise=.55, scale=5, bump=.12, stretch=(1,9,1))
DWOOD = mat('dwood', (.075,.036,.02), .35, noise=.5, scale=4, bump=.15, stretch=(1,12,1))
IRON = mat('iron', (.03,.03,.032), .4, .9); BRASS = mat('brass', (.75,.48,.17), .25, 1)
CREAM = mat('cream', (.86,.80,.66), .7, noise=.06, scale=20); WALL = mat('wall', (.055,.10,.10), .8, noise=.3, scale=2, bump=.2)
CURT = mat('curtain', (.36,.02,.03), .8, noise=.2, scale=40, sheen=1); CHROME = mat('chrome', (.8,.8,.82), .15, 1)
def box(sz, loc, m, bev=.01, rot=(0,0,0), seg=4, name='box'):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = sz; o.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bev: d = o.modifiers.new('b','BEVEL'); d.width = bev; d.segments = seg; o.modifiers.new('w','WEIGHTED_NORMAL')
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(m); return o
def cyl(r, h, loc, m, rot=(0,0,0), v=48, bev=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=v); o = bpy.context.object
    if bev: d = o.modifiers.new('b','BEVEL'); d.width = bev; d.segments = 3
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    o.data.materials.append(m); return o
def light(kind, loc, tgt, e, col, size=.5, spot=40, blend=.6):
    d = bpy.data.lights.new('l', kind); d.energy = e; d.color = col; o = link(bpy.data.objects.new('l', d)); o.location = loc
    if kind == 'AREA': d.size = size
    elif kind == 'SPOT': d.spot_size = math.radians(spot); d.spot_blend = blend; d.shadow_soft_size = size
    else: d.shadow_soft_size = size
    o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def bulbs(a, b, n, sag=.5, e=30):
    g = mat('bulb%f' % a[0], (1,.62,.25), .3, emit=e); pts = []
    for i in range(41):
        u = i/40; pts.append(Vector(a).lerp(Vector(b), u) - Vector((0,0,sag*4*u*(1-u))))
    cu = bpy.data.curves.new('wire','CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .006; sp = cu.splines.new('POLY'); sp.points.add(40)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    cu.materials.append(IRON); link(bpy.data.objects.new('wire', cu))
    for i in range(n):
        q = pts[int((i+.5)/n*40)]; cyl(.018,.05,q-Vector((0,0,.03)),IRON,v=16)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.04, location=q-Vector((0,0,.09)), segments=20, ring_count=12); o = bpy.context.object; o.scale.z = 1.25; o.data.materials.append(g)
def camera(lens, fst): 
    c = bpy.data.cameras.new('c'); c.lens = lens; c.dof.use_dof = True; c.dof.aperture_fstop = fst; o = link(bpy.data.objects.new('c', c)); S.camera = o; return o
def aim(o, loc, tgt, focus=None): o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.data.dof.focus_distance = focus or (Vector(tgt)-Vector(loc)).length
def join(objs, name):
    dg = bpy.context.evaluated_depsgraph_get(); bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o = bpy.context.object; o.name = name; return o
def paper_mat():
    im = 'kit/tex/prog.png'; m = bpy.data.materials.new('p'); m.use_nodes = True; n = m.node_tree.nodes; t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(im))
    m.node_tree.links.new(t.outputs[0], n['Principled BSDF'].inputs['Base Color']); n['Principled BSDF'].inputs['Roughness'].default_value = .6; return m
def plane(w, h, loc, rot, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (w,h,1); o.data.materials.append(m); return o

def theatre(house, spot, programmes=False):
    # planked floor
    for i in range(-22, 23): box((.196, 16, .04), (i*.2, 3, -.02), DWOOD if i % 3 else WOOD, .004, name='pl')
    parts = [box((.50,.48,.11),(0,0,.44),RED,.045,(math.radians(4),0,0),6), box((.50,.10,.62),(0,-.27,.80),RED,.045,(math.radians(8),0,0),6), box((.54,.05,.66),(0,-.335,.79),WOOD,.03,(math.radians(8),0,0))]
    for s in (-1,1): parts += [box((.05,.42,.035),(s*.285,-.02,.66),WOOD,.014), box((.035,.34,.62),(s*.285,-.05,.33),IRON,.01)]
    seat = join(parts, 'seat')
    pm = paper_mat() if programmes else None
    for r in range(7):
        for c in range(-6, 7):
            if r == 0 and c == -6: o = seat
            else: o = link(bpy.data.objects.new('s', seat.data))
            o.location = (c*.60 + (.3 if r % 2 else 0), 2.0 - r*1.0, 0); o.rotation_euler = (0,0,math.radians(random.uniform(-.8,.8)))
            if programmes:
                p = plane(.15,.21,(o.location.x+random.uniform(-.05,.05), o.location.y+.03, .505),(math.radians(4),0,math.radians(random.uniform(-14,14))),pm)
    # stage, curtain, mic
    box((9.4,3.2,.7),(0,5.6,.35),WOOD,.03); 
    for i in range(-23,24): box((.196,3.2,.02),(i*.2,5.6,.71),WOOD if i%2 else DWOOD,.003)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=700, y_subdivisions=8, size=1, location=(0,6.9,2.7), rotation=(math.pi/2,0,0)); cu = bpy.context.object; cu.scale = (9.4,4,1)
    for v in cu.data.vertices:
        x = v.co.x*9.4; v.co.z = .13*math.sin(x*9.5+1.3*math.sin(x*1.7)) + .035*math.sin(x*23)
    for p in cu.data.polygons: p.use_smooth = True
    cu.data.materials.append(CURT)
    box((.1,16,5),(-4.7,3,2.5),WALL,0); box((.1,16,5),(4.7,3,2.5),WALL,0); box((9.4,.1,5),(0,7.15,2.5),WALL,0); box((9.4,.1,5),(0,-4.75,2.5),WALL,0)
    cyl(.17,.03,(0,5.2,.735),IRON,bev=.01); cyl(.012,1.35,(0,5.2,1.4),CHROME); cyl(.022,.16,(0,5.13,2.10),IRON,(math.radians(62),0,0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.042, location=(0,5.045,2.145)); bpy.context.object.data.materials.append(mat('mesh',(.55,.55,.57),.35,1,bump=1,scale=300))
    if shot != 'stage': bulbs((-4.6,3.9,3.55),(0,4.3,3.7),13); bulbs((0,4.3,3.7),(4.6,3.9,3.55),13)
    light('SPOT',(0,-1.5,5.2),(0,5.6,1.75),spot,(1,.82,.58),.08,20,.4)
    light('AREA',(-3.8,1,4.2),(0,0,.5),house*.55,(1,.66,.38),1.6); light('AREA',(3.9,-2,4.2),(0,1,.5),house*.4,(.45,.75,1),1.6)

W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.02,.035,.05,1); W.node_tree.nodes['Background'].inputs[1].default_value = .35
if shot == 'seats':
    theatre(420, 1800); cam = camera(45, 2.0); pos = lambda u: ((-3.3+.6*u, 3.1, 1.28), (-.5+.6*u, .3, .62), 2.7)
elif shot == 'stage':
    theatre(260, 3600); cam = camera(35, 2.8); pos = lambda u: ((.9-.15*u, -.6+.6*u, 1.36), (.12, 5.2, 1.72), 5.4)
elif shot == 'full':
    theatre(620, 1600, True); cam = camera(28, 5.6); pos = lambda u: ((-.4+.5*u, 5.3-.15*u, 3.0), (.0+.1*u, -.9, .3), 5.2)
elif shot == 'counter':
    for i in range(-6,7): box((.24,3,.05),(i*.242,0,-.025),WOOD if i%2 else DWOOD,.006)
    T = bpy.data.materials.new('t'); T.use_nodes = True; n = T.node_tree.nodes; im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath('kit/tex/ticket.png')); T.node_tree.links.new(im.outputs[0], n['Principled BSDF'].inputs['Base Color']); n['Principled BSDF'].inputs['Roughness'].default_value = .7
    # roll of tickets with a tail
    for k in range(22): cyl(.115+.0046*k,.10,(-.24,.18,.051),mat('e%d'%k,(.80,.30,.12) if k%2 else (.92,.55,.30),.8),v=96) if k==21 else None
    for k in range(20):
        bpy.ops.mesh.primitive_torus_add(major_radius=.035+.0088*k, minor_radius=.0016, location=(-.24,.18,.102), major_segments=96, minor_segments=6); bpy.context.object.data.materials.append(mat('r%d'%k,(.55,.16,.06),.8))
    cyl(.03,.006,(-.24,.18,.101),mat('hole',(.03,.015,.01),.9))
    me = bpy.data.meshes.new('strip'); V=[];F=[];UV=[]; N=150
    for i in range(N+1):
        u=i/N; x=-.05+.95*u; y=.03-.24*u+.035*math.sin(u*7); z=.004+.022*max(0,math.sin(u*9.4))**2
        V += [(x+.018*math.cos(u*7)*0, y+.05, z),(x, y-.05, z)]
        if i<N: F.append((2*i,2*i+1,2*i+3,2*i+2))
    me.from_pydata(V,[],F); uv=me.uv_layers.new()
    for f in me.polygons:
        for li,vi in zip(f.loop_indices,f.vertices): uv.data[li].uv=((vi//2)/N*4.6, 1-vi%2)
        f.use_smooth=True
    st=link(bpy.data.objects.new('strip',me)); me.materials.append(T); st.modifiers.new('s','SOLIDIFY').thickness=.0015
    cyl(.055,.09,(.38,.36,.045),mat('cup',(.12,.25,.25),.25),bev=.006); cyl(.048,.002,(.38,.36,.0905),mat('tea',(.10,.035,.012),.08))
    box((.34,.10,.006),(.02,-.30,.004),BRASS,.003,(0,0,.5)) if False else None
    light('AREA',(-.9,.9,.9),(0,0,0),34,(1,.76,.48),.25); light('AREA',(1.2,-.4,1.1),(0,0,0),9,(.5,.75,1),.5)
    cam = camera(60, 3.2); pos = lambda u: ((.02+.10*u,-.98,.62), (.03+.08*u,.02,.03), 1.13)
elif shot == 'hooks':
    box((3,.1,3),(0,.05,1.4),mat('plaster',(.62,.50,.38),.85,noise=.12,scale=3,bump=.3),0)
    box((2.4,.035,.17),(0,-.018,1.72),WOOD,.012)
    for i in range(-3,4):
        x=i*.30; cyl(.034,.012,(x,-.04,1.72),BRASS,(math.pi/2,0,0),bev=.004); cyl(.009,.10,(x,-.085,1.715),BRASS,(math.radians(78),0,0)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,location=(x,-.135,1.728)); o=bpy.context.object; o.data.materials.append(BRASS); [setattr(p,'use_smooth',True) for p in o.data.polygons]
    # one scarf over one hook: cloth sheet, gathered at the hook, hanging in folds
    SC = mat('scarf',(.80,.42,.02),.9,noise=.12,scale=90,bump=.7,sheen=.6); 
    for side,ln,dx in ((-1,.78,-.055),(1,.60,.06)):
        me=bpy.data.meshes.new('sc');V=[];F=[];nu,nv=80,120
        for j in range(nv+1):
            v=j/nv
            for i in range(nu+1):
                a=i/nu-.5; spread=.045+.075*min(1,v*1.8)
                V.append((dx*min(1,v*2.2)+a*spread*2, -.135-.03*math.sin(min(1,v*5)*math.pi/2)*(.4+.6*(side>0))+.022*math.sin(a*15+side+v*1.2)*min(1,v*3+.25)-.012*(1-min(1,v*6)), 1.745-ln*v-.05*a*a*4*(1-min(1,v*4))))
        for j in range(nv):
            for i in range(nu): k=j*(nu+1)+i; F.append((k,k+1,k+nu+2,k+nu+1))
        me.from_pydata(V,[],F); [setattr(p,'use_smooth',True) for p in me.polygons]; o=link(bpy.data.objects.new('sc',me)); me.materials.append(SC); o.modifiers.new('s','SOLIDIFY').thickness=.007
        for i in range(26):
            x0=dx+(i/25-.5)*.232; y0=-.165+.022*math.sin((i/25-.5)*15+side+1.2); cyl(.0032,.075,(x0,y0,1.745-ln-.035),SC,(random.uniform(-.12,.12),random.uniform(-.12,.12),0),v=8)
    light('AREA',(-1.6,-1.7,2.7),(0,0,1.5),62,(1,.82,.60),.35); light('AREA',(1.8,-2,1),(0,0,1.4),9,(.55,.75,1),1)
    cam = camera(55, 4); pos = lambda u: ((.22,-2.15,1.42),(.06,0,1.38),2.05)
S.render.engine='CYCLES'; S.cycles.samples=smp; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=3; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.08
S.render.resolution_x,S.render.resolution_y=(1280,720) if shot!='hooks' else (900,1125); S.render.resolution_percentage=pct
S.render.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='PNG'; S.render.image_settings.compression=15
fr=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(FR)
for i in fr:
    aim(cam,*pos(i/max(1,FR-1))); S.render.filepath=f'{os.path.abspath(out)}/{i:04d}.png'; bpy.ops.render.render(write_still=True)
