"""Pearl Meridian: the salt works, modelled and lit in Blender (Cycles).
python pans.py <shot> <out.png> [state 0..1] [samples] [scale%]
shots: dusk (time states), aerial, cones, mill, mask_sky, mask_water"""
import bpy, sys, math, random
import numpy as np
shot, out = sys.argv[1], sys.argv[2]
st = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
spp = int(sys.argv[4]) if len(sys.argv) > 4 else 48
pct = int(sys.argv[5]) if len(sys.argv) > 5 else 100
rng = np.random.default_rng(4); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'CYCLES'; C = S.cycles
C.samples = spp; C.use_denoising = True; C.max_bounces = 6; C.device = 'CPU'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
dusk = shot in ('dusk', 'mask_sky', 'mask_water', 'mill')

def noise(x, y, f, seed=0, octs=4):
    r = np.zeros_like(x); a = 1.; g = np.random.default_rng(seed)
    for _ in range(octs):
        for _ in range(5):
            th = g.uniform(0, 6.283); p = g.uniform(0, 6.283); r += a*np.sin((x*math.cos(th)+y*math.sin(th))*f*g.uniform(.7, 1.3)+p)/5
        f *= 2.03; a *= .5
    return r

def mat(name, col, rough=.8, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
    return m
def bump(m, scale, strength, dist=.05, detail=6, stretch=None):
    n = m.node_tree.nodes; l = m.node_tree.links; t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail
    c = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); l.new(c.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs['Vector'])
    if stretch: mp.inputs['Scale'].default_value = stretch
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = dist
    l.new(t.outputs[0], b.inputs['Height']); l.new(b.outputs[0], n['Principled BSDF'].inputs['Normal']); return t
def mesh(name, v, f, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(a) for a in v], [], [tuple(a) for a in f]); o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return o
def grid(xs, ys, zf):
    X, Y = np.meshgrid(xs, ys); Z = zf(X, Y); n = len(xs); V = np.stack([X, Y, Z], -1).reshape(-1, 3)
    i = np.arange(n-1)[None]+np.arange(len(ys)-1)[:, None]*n; i = i.ravel(); return V, np.stack([i, i+1, i+1+n, i+n], 1)

# ---- pans: warped grid of ponds with clay dykes
PW, PL = 11., 8.
def warp(X, Y): return X+1.1*np.sin(Y*.055+1)+.35*np.sin(Y*.19), Y+.9*np.sin(X*.06)+.3*np.sin(X*.23+2)
def dyke(X, Y):
    U, W = warp(X, Y); a = np.abs((U/PW+.5) % 1-.5)*PW; b = np.abs((W/PL+.5) % 1-.5)*PL
    # every third line is a wide path
    wide = np.where(np.round(U/PW) % 3 == 0, 1.05, .42); wide2 = np.where(np.round(W/PL) % 4 == 0, .85, .36)
    da = np.clip(1-(a/wide)**2, 0, None); db = np.clip(1-(b/wide2)**2, 0, None); d = np.maximum(np.sqrt(da), np.sqrt(db))
    return -.25+.55*np.clip(d*1.25, 0, 1)+.035*noise(X, Y, 1.6, 3)*(d > .05)
far = 260 if dusk else 130
def axis(lo, hi, near, far_):  # finer close to the camera
    r = [lo]
    while r[-1] < hi: r.append(r[-1]+near+(far_-near)*min(1, max(0, (r[-1]-lo)/(hi-lo)))**1)
    return np.array(r)
if dusk: V, F = grid(np.arange(-150, 150, .22), axis(-14, far, .1, .55), dyke)
elif shot == 'cones': V, F = grid(np.arange(-30, 30, .08), np.arange(-6, 60, .08), dyke)
else: V, F = grid(np.arange(-80, 80, .16), np.arange(-60, 100, .16), dyke)
clay = mat('clay', (.23, .17, .13) if dusk else (.62, .50, .40), .9); bump(clay, 3.2, .5, .08, 9)
mesh('dykes', V, F, clay)
# ponds: one colour per cell
water = mat('water', (.05, .06, .07), .03 if dusk else .05, IOR=1.33); n = water.node_tree.nodes; l = water.node_tree.links
at = n.new('ShaderNodeVertexColor'); at.layer_name = 'c'
bump(water, 1.1, .045 if dusk else .03, .03, 3, (1, .35, 1) if dusk else None); l.new(at.outputs[0], n['Principled BSDF'].inputs['Base Color'])
xs = np.arange(-160, 160, 1.) if dusk else np.arange(-84, 84, .5); ys = np.arange(-16, 270, 1.) if dusk else np.arange(-64, 104, .5)
V, F = grid(xs, ys, lambda X, Y: X*0+.03); o = mesh('water', V, F, water)
U, W = warp(V[:, 0], V[:, 1]); cu = np.floor(U/PW).astype(int); cw = np.floor(W/PL).astype(int)
PAL = np.array([[.80, .38, .36], [.88, .55, .47], [.92, .72, .60], [.30, .58, .56], [.52, .72, .68], [.93, .86, .76], [.74, .30, .36], [.86, .80, .70]])
idx = ((cu*7349+cw*9151) ^ (cu*cw*31)) % len(PAL); idx = np.where((cu//3+cw//4) % 2 == 0, np.array([0, 1, 2, 6, 1, 5, 0, 7])[idx], np.array([3, 4, 5, 3, 4, 7, 4, 2])[idx])
col = PAL[idx]*(.12 if dusk else .9); col = np.c_[col, np.ones(len(col))]
if not dusk:   # a pale salt crust creeping in from the dykes, and slow colour drift
    d = dyke(V[:, 0], V[:, 1]); sh = np.clip((d+.25)/.3, 0, 1); q = np.minimum(np.abs((U/PW+.5) % 1-.5)*PW, np.abs((W/PL+.5) % 1-.5)*PL)
    k = np.clip(1-(q-.4)/(1.1+.9*noise(V[:, 0], V[:, 1], .7, 5)), 0, 1)**1.6*.75; col[:, :3] = col[:, :3]*(1-k[:, None])+np.array([.95, .90, .85])*k[:, None]
    col[:, :3] *= (1+.10*noise(V[:, 0], V[:, 1], .35, 8))[:, None]
a = o.data.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', col.astype(np.float32).ravel())
# ---- salt cones in rows on the wide paths
salt = mat('salt', (.90, .88, .86), .75, Subsurface_Weight=.25); bump(salt, 26, .55, .03, 8)
def cone(x, y, r, h, seed):
    na, nr = 56, 22; th = np.linspace(0, 2*np.pi, na, endpoint=False); v = [(x, y, .24+h)]; g = np.random.default_rng(seed); ph = g.uniform(0, 6.28, 6)
    for i in range(1, nr+1):
        q = i/nr; R = r*q*(1+.05*np.sin(3*th+ph[0])+.03*np.sin(7*th+ph[1])*q); z = h*(1-q)**.93*(1+0*th)+.02*np.sin(9*th+ph[2]+q*9)
        if q < .15: z = z-h*.05*(1-q/.15)
        v += [(x+a*math.cos(t), y+a*math.sin(t), .2+b) for a, t, b in zip(R, th, z)]
    f = [(0, 1+j, 1+(j+1) % na) for j in range(na)]
    for i in range(nr-1): f += [(1+i*na+j, 1+(i+1)*na+j, 1+(i+1)*na+(j+1) % na, 1+i*na+(j+1) % na) for j in range(na)]
    mesh('cone', v, f, salt)
def path_x(k, y): return k*PW-(1.1*math.sin(y*.055+1)+.35*math.sin(y*.19))
if dusk:
    for j in range(16): y = 9+j*5.2; cone(path_x(3, y)+random.uniform(-.2, .2), y, 1.25, 1.15, j)
    for j in range(9): y = 40+j*6; cone(path_x(-3, y), y, 1.25, 1.15, 40+j)
elif shot == 'cones':
    for j in range(9): cone(path_x(0, 2+j*3.2)+random.uniform(-.06, .06), 2+j*3.2, .98, 1.0, j)
else:
    for k in (-3, 0, 3):
        for j in range(13): y = -30+j*5.4+k; cone(path_x(k, y), y, 1.2, 1.1, j+(k+3)*20)
# ---- windmill and salt house
def windmill(x, y, s=1., ang=.35):
    wall = mat('wall', (.78, .72, .66), .85); bump(wall, 5, .25); roof = mat('roof', (.32, .10, .07), .7); wood = mat('wood', (.10, .06, .04), .7)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=2.7*s, radius2=2.0*s, depth=7.2*s, location=(x, y, 3.7*s)); bpy.context.object.data.materials.append(wall)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=2.35*s, radius2=0, depth=2.4*s, location=(x, y, 8.45*s)); bpy.context.object.data.materials.append(roof)
    hub = (x-.9*s, y-2.5*s, 7.0*s)
    for i in range(6):
        t = ang+i*math.pi/3
        def P(r, w): return (hub[0]+s*(r*math.cos(t)-w*math.sin(t)), hub[1]-.05, hub[2]+s*(r*math.sin(t)+w*math.cos(t)))
        def bar(p, q, w):
            d = np.array(q)-np.array(p); L = np.linalg.norm(d); bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=w*s, depth=L, location=tuple((np.array(p)+np.array(q))/2)); ob = bpy.context.object
            import mathutils; ob.rotation_euler = mathutils.Vector(d).to_track_quat('Z', 'Y').to_euler(); ob.data.materials.append(wood)
        bar(P(0, 0), P(4.3, 0), .07)
        bar(P(1.1, .75), P(4.2, .75), .035)
        for r in np.linspace(1.1, 4.2, 8): bar(P(r, 0), P(r, .75), .025)
    return hub
glow = bpy.data.materials.new('glow'); glow.use_nodes = True; nt = glow.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .52, .18, 1); oo = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], oo.inputs[0])
night = math.sin(math.pi*st)**.8
e.inputs[1].default_value = 6+22*night
def house(x, y, w, d, h, windows=2):
    wall = mat('hw', (.70, .62, .55), .9); roof = mat('hr', (.26, .10, .08), .8); r = h*.5
    v = [(x, y, 0), (x+w, y, 0), (x+w, y+d, 0), (x, y+d, 0), (x, y, h), (x+w, y, h), (x+w, y+d, h), (x, y+d, h)]
    mesh('h', v+[(x, y+d/2, h+r), (x+w, y+d/2, h+r)], [(0, 1, 5, 4), (1, 2, 6, 9, 5), (2, 3, 7, 6), (3, 0, 4, 8, 7)], wall, False)
    q = .3; mesh('r', [(x-q, y-q, h-.1), (x+w+q, y-q, h-.1), (x+w+q, y+d/2, h+r+.12), (x-q, y+d/2, h+r+.12), (x-q, y+d+q, h-.1), (x+w+q, y+d+q, h-.1)], [(0, 1, 2, 3), (3, 2, 5, 4)], roof, False)
    for i in range(windows):
        cx = x+w*(i+.75)/(windows+.5); mesh('w', [(cx-.35, y-.03, h*.38), (cx+.35, y-.03, h*.38), (cx+.35, y-.03, h*.8), (cx-.35, y-.03, h*.8)], [(0, 1, 2, 3)], glow, False)
    L = bpy.data.lights.new('l', 'POINT'); L.energy = 40+700*night; L.color = (1, .55, .22); L.shadow_soft_size = .4; lo = bpy.data.objects.new('l', L); lo.location = (x+w*.5, y-2.2, h*.9); lo.visible_glossy = False; lo.visible_camera = False; S.collection.objects.link(lo)
if dusk:
    bank = mat('bank', (.12, .10, .07), .95); bump(bank, 1.2, .6, .2)
    V, F = grid(np.arange(-62, -14, .4), np.arange(66, 92, .4), lambda X, Y: -.6+1.25*np.clip(1-((X+38)/23)**4-((Y-79)/11.5)**4, 0, 1)**.5+.08*noise(X, Y, .8, 9)); mesh('bank', V, F, bank)
    house(-46, 77, 8.5, 5, 3, 3); house(-36.6, 78, 4.6, 4, 2.3, 1); windmill(-26, 80, 1.15)
    hill = mat('hill', (.05, .055, .05), 1)
    for k, (y0, hh, sd, f) in enumerate([(300, 9, 21, .012), (430, 26, 22, .0075), (620, 52, 23, .0048)]):
        def hz(X, Y, hh=hh, sd=sd, f=f): return hh*np.clip(.42+.55*noise(X, 0*Y, f, sd, 5), .02, None)*np.clip((Y-y0)/60, 0, 1)
        V, F = grid(np.arange(-900, 900, 4.), np.linspace(y0, y0+60, 6), hz); mesh('hill', V, F, hill)
    mesh('sea', [(-1500, 255, 0), (1500, 255, 0), (1500, 760, 0), (-1500, 760, 0)], [(0, 1, 2, 3)], mat('sea', (.02, .03, .04), .12), False)
# ---- sky: elevation ramp + sunward glow + thin cloud streaks, all by state
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; n = W.node_tree.nodes; l = W.node_tree.links; bg = n['Background']
KEY = [  # state, horizon, low, mid, high, glow colour, glow strength, cloud colour, level
 (.00, (1.0, .50, .20), (.95, .50, .38), (.42, .44, .66), (.13, .22, .50), (1.0, .42, .10), 1.5, (1.0, .42, .34), 1.0),
 (.14, (.95, .36, .12), (.62, .30, .30), (.16, .22, .44), (.04, .09, .27), (1.0, .30, .06), .95, (.60, .22, .25), .62),
 (.28, (.42, .15, .08), (.16, .12, .18), (.035, .07, .17), (.012, .03, .10), (.8, .2, .05), .32, (.10, .07, .11), .42),
 (.50, (.030, .036, .055), (.014, .022, .042), (.007, .014, .034), (.004, .009, .024), (0, 0, 0), 0., (.016, .022, .04), 1.7),
 (.72, (.30, .20, .17), (.10, .13, .20), (.03, .08, .19), (.012, .035, .12), (.7, .3, .2), .28, (.10, .09, .15), .45),
 (.86, (.95, .50, .32), (.60, .40, .44), (.17, .30, .54), (.05, .13, .34), (1.0, .45, .25), .9, (.72, .34, .40), .66),
 (1.0, (1.0, .56, .26), (.96, .52, .42), (.42, .50, .72), (.13, .27, .58), (1.0, .55, .22), 1.5, (1.0, .46, .42), .95)]
def state(s):
    for a, b in zip(KEY, KEY[1:]):
        if s <= b[0]:
            p = (s-a[0])/(b[0]-a[0]); p = max(0, min(1, p)); return [tuple(np.array(x)*(1-p)+np.array(y)*p) if isinstance(x, tuple) else x*(1-p)+y*p for x, y in zip(a[1:], b[1:])]
day = shot in ('aerial', 'cones')
H, LO, MI, HI, GC, GS, CC, LV = state(st) if not day else ((.92, .80, .70), (.72, .76, .82), (.42, .58, .80), (.24, .42, .72), (1, .7, .4), .6, (1, .95, .9), .62)
tc = n.new('ShaderNodeTexCoord'); sx = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sx.inputs[0])
rp = n.new('ShaderNodeValToRGB'); cr = rp.color_ramp; cr.interpolation = 'B_SPLINE'; cr.elements[0].position = 0; cr.elements[0].color = (*H, 1); cr.elements[1].position = 1; cr.elements[1].color = (*HI, 1)
for p, c in ((.045, H), (.14, LO), (.34, MI), (.62, HI)): q = cr.elements.new(p); q.color = (*c, 1)
l.new(sx.outputs[2], rp.inputs[0])
def math_(op, a, b=None, clampit=False):
    m = n.new('ShaderNodeMath'); m.operation = op; m.use_clamp = clampit
    for i, v in enumerate((a, b)):
        if v is None: continue
        if hasattr(v, 'links'): l.new(v, m.inputs[i])
        else: m.inputs[i].default_value = v
    return m.outputs[0]
side = -.38 if st < .5 else .42
dot = n.new('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'; l.new(tc.outputs['Generated'], dot.inputs[0]); sd = np.array([side, .92, .0]); sd /= np.linalg.norm(sd); dot.inputs[1].default_value = tuple(sd)
g = math_('POWER', math_('MAXIMUM', dot.outputs['Value'], 0.), 9.); elev = math_('POWER', math_('SUBTRACT', 1., math_('ABSOLUTE', sx.outputs[2]), True), 9.); g = math_('MULTIPLY', math_('MULTIPLY', g, elev), GS)
def mixc(fac, a, b, mode='MIX'):
    m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = mode; m.clamp_factor = mode == 'MIX'
    for i, v in ((0, fac), (6, a), (7, b)):
        if hasattr(v, 'links'): l.new(v, m.inputs[i])
        else: m.inputs[i].default_value = v if i == 0 else (*v, 1)
    return m.outputs[2]
c = mixc(g, rp.outputs[0], GC, 'ADD')
mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, 15); l.new(tc.outputs['Generated'], mp.inputs[0]); tx = n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 2.3; tx.inputs['Detail'].default_value = 9; tx.inputs['Roughness'].default_value = .58; l.new(mp.outputs[0], tx.inputs['Vector'])
cl = n.new('ShaderNodeMapRange'); cl.inputs[1].default_value = .52; cl.inputs[2].default_value = .78; l.new(tx.outputs[0], cl.inputs[0]); cl.interpolation_type = 'SMOOTHSTEP'
band = math_('MULTIPLY', cl.outputs[0], math_('MULTIPLY', math_('MULTIPLY', sx.outputs[2], 9., True), math_('SUBTRACT', 1., math_('MULTIPLY', sx.outputs[2], 1.7), True)))
c = mixc(math_('MULTIPLY', band, .8 if not day else .5), c, CC); l.new(c, bg.inputs[0]); bg.inputs[1].default_value = LV
def sun(en, col, rot, ang): L = bpy.data.lights.new('s', 'SUN'); L.energy = en; L.color = col; L.angle = math.radians(ang); o = bpy.data.objects.new('s', L); o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o)
# ---- cameras
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
def look(p, t, lens):
    import mathutils; co.location = p; co.rotation_euler = (mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens; cam.clip_end = 3000
R = S.render; R.resolution_x, R.resolution_y = 1920, 1080
if shot in ('dusk', 'mask_sky', 'mask_water'): look((2, -9, 5.4), (-4, 60, 10.2), 27)
if shot == 'mill': look((-14, 40, 2.4), (-26.5, 80, 7.2), 58); R.resolution_x, R.resolution_y = 1000, 1100
if shot == 'aerial': look((8, -34, 44), (3, 12, 0), 34); sun(4.4, (1, .80, .60), (62, 0, 62), 1.2); R.resolution_x, R.resolution_y = 1800, 1100
if shot == 'cones': look((-3.6, -4.2, 1.7), (.6, 9, .75), 46); sun(5.5, (1, .66, .42), (66, 0, -62), 1.5); R.resolution_x = R.resolution_y = 1100; cam.dof.use_dof = True; cam.dof.focus_distance = 7.4; cam.dof.aperture_fstop = .35
if shot.startswith('mask'):
    C.samples = 16; C.use_denoising = False; S.view_settings.view_transform = 'Raw'; S.view_settings.look = 'None'; R.film_transparent = False
    def em(v): m = bpy.data.materials.new('e'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); a = t.nodes.new('ShaderNodeEmission'); a.inputs[0].default_value = (v, v, v, 1); b = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(a.outputs[0], b.inputs[0]); return m
    k, w = em(0), em(1); c0 = n.new('ShaderNodeRGB'); v = 1. if shot == 'mask_sky' else 0.; l.new(c0.outputs[0], bg.inputs[0]); c0.outputs[0].default_value = (v, v, v, 1); bg.inputs[1].default_value = 1
    for ob in S.objects:
        if ob.type == 'MESH': ob.data.materials.clear(); ob.data.materials.append(w if (shot == 'mask_water' and ob.name.split('.')[0] in ('water', 'sea')) else k)
    for ob in [o for o in S.objects if o.type == 'LIGHT']: bpy.data.objects.remove(ob)
R.resolution_percentage = pct; R.image_settings.file_format = 'PNG'; R.filepath = out; R.threads_mode = 'AUTO'
bpy.ops.render.render(write_still=True)
