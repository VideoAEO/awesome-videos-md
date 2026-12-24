"""Macro specimens for the kaleidoscope: modelled with numpy, lit and rendered in Blender (Cycles).
python spec.py <name|all> <size px> <samples> <outdir>     names: petals feathers pollen anemone shell ember leaf caps"""
import bpy, sys, numpy as np, math, time
rng = np.random.default_rng(7)

# ---------- scene ----------
def reset(bg=(.01, .01, .02), strength=.35):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*bg, 1); b.inputs[1].default_value = strength
    s.view_settings.view_transform = 'Standard'; return s
def area(loc, size, power, col=(1, 1, 1), at=(0, 0, 0)):
    from mathutils import Vector
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
def camera(focus=.1, fstop=.6, tilt=(0, 0), width=2.0, z=4.0):
    from mathutils import Vector
    c = bpy.data.cameras.new('c'); c.sensor_width = 36; c.lens = 36 * z / width; c.dof.use_dof = True; c.dof.focus_distance = z - focus; c.dof.aperture_fstop = fstop
    o = bpy.data.objects.new('c', c); o.location = (tilt[0], tilt[1], z); o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
def mat(name='m', sss=.25, rough=.35, coat=.4, emit=0., radius=(.08, .03, .02), scale=.6, bump=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = radius; b.inputs['Subsurface Scale'].default_value = scale
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .15
    if emit: nt.links.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 6
        p = nt.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .01
        nt.links.new(n.outputs[0], p.inputs['Height']); nt.links.new(p.outputs[0], b.inputs['Normal'])
    return m
def mesh(V, F, C, m):
    """V (n,3), F (k,4) or (k,3), C (n,3) linear colour"""
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); k = F.shape[1]; me = bpy.data.meshes.new('m')
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool))
    me.update(); at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[np.clip(C, 0, None), np.ones(len(V))].astype(np.float32).ravel())
    me.materials.append(m); o = bpy.data.objects.new('m', me); bpy.context.collection.objects.link(o); return o
def grid_faces(nv, nu):
    i = np.arange((nv - 1) * nu).reshape(nv - 1, nu)[:, :-1].ravel(); return np.stack([i, i + 1, i + nu + 1, i + nu], 1)
def field(h, C, m, ext=1.12):
    n = h.shape[0]; g = np.linspace(-ext, ext, n); X, Y = np.meshgrid(g, g); return mesh(np.stack([X, Y, h], -1).reshape(-1, 3), grid_faces(n, n), C.reshape(-1, 3), m)
def scatter(base, faces, col, T, m):
    """base (n,3) copied by each 3x4 matrix in T (k,3,4); col (k,n,3)"""
    k, n = len(T), len(base); V = np.einsum('kij,nj->kni', T[:, :, :3], base) + T[:, None, :, 3]
    F = (faces[None] + (np.arange(k) * n)[:, None, None]).reshape(-1, faces.shape[1]); return mesh(V.reshape(-1, 3), F, col.reshape(-1, 3), m)

# ---------- maths ----------
hexc = lambda h: np.array([(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)])
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, t: a + (b - a) * np.asarray(t)[..., None]
def noise(x, y, f, seed=0, oct=4):
    r = np.random.default_rng(seed); out = 0; amp = 1; tot = 0
    for _ in range(oct):
        t = r.random((64, 64)); u, v = x * f + 100.3, y * f + 57.7; i, j = np.floor(u).astype(int), np.floor(v).astype(int); a, b = u - i, v - j; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b)
        g = lambda p, q: t[(j + q) % 64, (i + p) % 64]
        out = out + amp * ((g(0, 0) * (1 - a) + g(1, 0) * a) * (1 - b) + (g(0, 1) * (1 - a) + g(1, 1) * a) * b); tot += amp; amp *= .5; f *= 2.03
    return out / tot
def coords(n, ext=1.12): g = np.linspace(-ext, ext, n); return np.meshgrid(g, g)
def hexpts(d, jit, ext=1.5, seed=1):
    r = np.random.default_rng(seed); P = [(i * d + (j % 2) * d / 2, j * d * .866) for j in range(-int(ext / d) - 2, int(ext / d) + 3) for i in range(-int(ext / d) - 2, int(ext / d) + 3)]
    return np.array(P) + r.normal(0, jit * d, (len(P), 2))
def near(X, Y, P, k=3):
    """k nearest points: distances (k,...) sorted, index of nearest"""
    from scipy.spatial import cKDTree
    d, i = cKDTree(P).query(np.stack([X, Y], -1).reshape(-1, 2), k=k, workers=-1); return d.T.reshape(k, *X.shape), i[:, 0].reshape(X.shape)
def frames(pos, dirn, up, s):
    """instance matrices: local y -> dirn, local z -> up"""
    y = dirn / np.linalg.norm(dirn, axis=1, keepdims=True); x = np.cross(y, up); x /= np.linalg.norm(x, axis=1, keepdims=True) + 1e-9; z = np.cross(x, y)
    s = np.broadcast_to(np.asarray(s, float), (len(pos), 3)) if np.ndim(s) else np.full((len(pos), 3), s); return np.stack([x * s[:, :1], y * s[:, 1:2], z * s[:, 2:3], pos], -1)

# ---------- specimens ----------
import os
N = int(os.environ.get('GRID', 1300))
def petals():
    reset(strength=.3); X, Y = coords(N); X2 = X + .05 * (noise(X, Y, 3, 1) - .5); Y2 = Y + .05 * (noise(X, Y, 3, 2) - .5)
    P = hexpts(.62, .10); d, i = near(X2, Y2, P); e = d[1] - d[0]; r = d[0]; a = np.arctan2(Y2 - P[i, 1], X2 - P[i, 0]) + i * 1.7
    w = noise(X, Y, 7, 3) * 1.6; lo = np.cos(a * 34 + w); hi = np.cos(a * 68 + w * 1.6 + 1); rid = lo * (1 - sm(.12, .24, r)) + hi * sm(.12, .24, r); rid *= sm(.02, .08, r)
    dome = .20 * np.sqrt(sm(0, .30, e)) - .10 * np.exp(-(r / .035) ** 2); lip = np.exp(-((e - .035) / .016) ** 2)
    h = dome + .010 * rid + .035 * lip + .01 * noise(X, Y, 20, 4)
    c = mix(hexc('#fff0f2'), hexc('#c8359a'), sm(.10, .34, r + .05 * noise(X, Y, 4, 5))); c = mix(hexc('#a01468') * np.ones_like(c), c, sm(-.75, .35, rid))
    c = mix(c, hexc('#b3122e'), np.clip(lip * 1.2, 0, 1)); c = mix(c, hexc('#ffe3c2'), np.exp(-((e - .058) / .008) ** 2) * .8); c = mix(c, hexc('#2a0310'), 1 - sm(.0, .022, e)); c = mix(c, hexc('#0d5a55'), np.exp(-(r / .022) ** 4))
    field(h, c, mat(sss=.2, rough=.42, coat=.25, bump=.25)); area((-2.2, 1.6, 1.7), .8, 95, (1, .93, .86)); area((2.2, -1.4, 1.2), 1.2, 30, (.75, .55, 1)); area((0, 0, 3.5), 3, 18); camera(.16, .55)
def feathers():
    reset(strength=.3); X, Y = coords(400, 1.6); field(-.30 + .06 * noise(X, Y, 3, 1), np.ones(X.shape + (3,)) * hexc('#1530a0') * (.5 + 1. * noise(X, Y, 5, 2))[..., None], mat(sss=0, rough=.55, coat=.3, bump=.4), 1.6)
    nu, nv = 41, 260; U, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); w = .25 * np.where(V > .55, np.clip(1 - np.abs((V - .55) / .452) ** 2.6, 0, 1) ** .55, .25 + .75 * sm(0, .55, V)); ph = (V - np.abs(U) * w * 1.1) * 210; bar = np.cos(ph)
    fray = .018 * np.abs(U) ** 6 * np.sin(V * 71) ; y = V + np.abs(U) * w * .55 + fray; z = .075 * (1 - U ** 2) * np.sin(V * 2.8) + .030 * np.exp(-(U / .05) ** 2) * (1 - V) + .0075 * bar * np.abs(U) ** .3
    base = np.stack([U * w, y, z], -1).reshape(-1, 3); vv, uu, bb = V.ravel(), np.abs(U).ravel(), (.5 + .5 * bar).ravel(); r = np.random.default_rng(5); pos, dr, up, sc, cc = [], [], [], [], []
    for k, t in enumerate(np.arange(1.5, -1.75, -.135)):          # rows sweep along a curve, tips point right
        for q in np.arange(-9, 10):
            yy = (q + (k % 2) / 2) * .155; edge = .60 + .20 * np.sin(t * 2.3 + (yy > 0) * 1.5)
            if abs(yy) > edge: continue
            loose = sm(edge - .22, edge, abs(yy)); an = yy * .75 + r.normal(0, .05 + .16 * loose); pos.append((t + r.normal(0, .015), yy + .18 * np.sin(t * 1.7), .10 * (1 - (yy / .85) ** 2) - t * .012)); dr.append((np.cos(an), np.sin(an) + .3 * np.cos(t * 1.7), .06)); up.append((0, yy * .5, 1)); sc.append(.46 * r.uniform(.92, 1.08) * (1 + .25 * loose))
            c = mix(hexc('#b3123a'), hexc('#ff6f61'), np.clip(sm(.35, .95, vv) * .65 + .45 * bb, 0, 1)); c = mix(c, hexc('#ffd9c8'), sm(.86, 1.0, vv + .10 * uu) * (.45 + .5 * bb)); c = mix(c, hexc('#7a0730'), np.exp(-((vv + .10 * uu - .80) / .05) ** 2) * .55); cc.append(mix(c, hexc('#ffd7c4'), np.exp(-(uu / .05) ** 2) * .7) * r.uniform(.82, 1.08))
    scatter(base, grid_faces(nv, nu), np.array(cc), frames(np.array(pos), np.array(dr), np.array(up), np.array(sc)[:, None] * np.ones(3)), mat(sss=.2, rough=.42, coat=.25, radius=(.08, .03, .02)))
    area((-1.6, 2.2, 1.6), .7, 105, (1, .95, .9)); area((2.0, -1.8, 1.0), 1.0, 40, (1, .5, .5)); area((0, 0, 3.6), 3, 18); camera(.10, .5)
def sphere_mesh(nu=20, nv=12):
    th = np.linspace(0, 2 * np.pi, nu); ph = np.linspace(0, np.pi, nv); T, P_ = np.meshgrid(th, ph); return np.stack([np.sin(P_) * np.cos(T), np.sin(P_) * np.sin(T), np.cos(P_)], -1).reshape(-1, 3), grid_faces(nv, nu)
def pollen():
    reset(strength=.35); X, Y = coords(900); P = hexpts(.55, .14, seed=4); hh = lambda x, y: (lambda d: .16 * np.sqrt(sm(0, .3, d[1] - d[0])))(near(x, y, P)[0]) + .05 * noise(x, y, 5, 1) - .1
    h = hh(X, Y); e = near(X, Y, P)[0]; e = e[1] - e[0]; field(h + .01 * noise(X, Y, 30, 2), mix(hexc('#6e2c02') * np.ones(X.shape + (3,)), hexc('#f2a010'), sm(0, .22, e)) * (.6 + .7 * noise(X, Y, 9, 3))[..., None], mat(sss=.3, rough=.35, coat=.5, bump=.3))
    b, f = sphere_mesh(); r = np.random.default_rng(5); pos, sc, cc = [], [], []; Q = P[np.all(np.abs(P) < 1.35, 1)]
    for c in Q:   # beads sit in rows along spokes, big near the middle, like stamens
        n = r.integers(13, 18); o = r.random() * 6
        for k in range(n):
            for j in range(7):
                a = o + (k + .5 * (j % 2)) * 2 * np.pi / n; q = .055 + j * .038; s = .0165 * (1 - .45 * abs(j - 2.2) / 5) * r.uniform(.75, 1.2); pos.append((c[0] + np.cos(a) * q, c[1] + np.sin(a) * q, 0)); sc.append((s, s * r.uniform(1.0, 1.7), s)); cc.append((a, j))
    pos = np.array(pos); sc = np.array(sc); pos[:, 2] = hh(pos[:, 0], pos[:, 1]) + sc[:, 0] * .55; aa = np.array(cc)
    col = np.array([mix(hexc('#ffa51a'), hexc('#fff0b8'), sm(-.6, .5, b[:, 2])) * 1.15 * r.uniform(.85, 1.05) for _ in pos]); T = frames(pos, np.stack([np.cos(aa[:, 0]), np.sin(aa[:, 0]), 0 * aa[:, 0]], 1), np.tile([0, 0, 1.], (len(pos), 1)), sc)
    scatter(b, f, col, T, mat(sss=.12, rough=.3, coat=.6, radius=(.05, .03, .01), emit=.10)); area((-2, 1.8, 1.8), .7, 85, (1, .95, .85)); area((2, -1.6, 1.1), 1, 30, (1, .6, .3)); area((0, 0, 3.6), 3, 22); camera(.02, .5)
def tentacles(centres, count, rings, L, rad, colA, colB, m, seed=6, lift=.9, seg=14, sides=8, curl=.5):
    """tapered curling tubes growing out of each centre"""
    r = np.random.default_rng(seed); S = np.linspace(0, 1, seg); A = np.linspace(0, 2 * np.pi, sides + 1); VV, FF, CC = [], [], []; f = grid_faces(seg, sides + 1); n = 0
    for c in centres:
        for q in range(rings):
            k = int(count * (.45 + .55 * q / max(rings - 1, 1))); o = r.random() * 6
            for i in range(k):
                a = o + i * 2 * np.pi / k + r.normal(0, .05); ln = L * r.uniform(.85, 1.12) * (.62 + .38 * q / max(rings - 1, 1)); el = lift * (1 - .80 * q / max(rings - 1, 1)) + r.normal(0, .05); bend = r.normal(0, curl)
                aa = a + bend * S ** 2; ee = el * (1 - 1.1 * S); st = ln / (seg - 1); dx = np.cos(aa) * np.cos(ee) * st; dy = np.sin(aa) * np.cos(ee) * st; dz = np.sin(ee) * st
                p = np.stack([c[0] + np.cos(a) * L * .10 * q + np.cumsum(dx), c[1] + np.sin(a) * L * .10 * q + np.cumsum(dy), np.cumsum(dz)], 1); R = rad * (1 - .62 * S) * (1 + .75 * np.exp(-((S - .97) / .06) ** 2)); R[-1] *= .15
                nx = np.stack([-np.sin(aa), np.cos(aa), 0 * aa], 1); nz = np.cross(nx, np.stack([dx, dy, dz], 1) / st); ring = p[:, None] + R[:, None, None] * (np.cos(A)[None, :, None] * nx[:, None] + np.sin(A)[None, :, None] * nz[:, None])
                cc = mix(colA, colB, sm(.30, .98, S)); VV.append(ring.reshape(-1, 3)); CC.append(np.repeat(cc[:, None], sides + 1, 1).reshape(-1, 3)); FF.append(f + n); n += seg * (sides + 1)
    return mesh(np.concatenate(VV), np.concatenate(FF), np.concatenate(CC), m)
def anemone():
    reset(strength=.25); X, Y = coords(500, 1.4); field(-.10 + .06 * noise(X, Y, 6, 1), np.ones(X.shape + (3,)) * hexc('#0a0b2c') * (.5 + 1.2 * noise(X, Y, 9, 2))[..., None], mat(sss=0, rough=.4, coat=.6, bump=.4), 1.4)
    P = hexpts(.66, .09, 1.2, 9); tentacles(P, 64, 5, .30, .0105, hexc('#5a2be0'), hexc('#f4efff'), mat(sss=.5, rough=.25, coat=.6, emit=.12, radius=(.03, .02, .06)), lift=1.0)
    b, f = sphere_mesh(28, 16); T = frames(np.c_[P, np.full(len(P), .02)], np.tile([0, 1., 0], (len(P), 1)), np.tile([0, 0, 1.], (len(P), 1)), np.tile([.07, .07, .05], (len(P), 1))); scatter(b, f, np.tile(mix(hexc('#2a1470'), hexc('#c9b8ff'), sm(.2, 1, b[:, 2])), (len(P), 1, 1)), T, mat('d', sss=.3, rough=.3, coat=.8, bump=.5))
    area((-2, 2, 1.6), .7, 80, (.9, .92, 1)); area((2.1, -1.6, 1.0), 1, 55, (.75, .3, 1)); area((0, 0, 3.6), 3, 14); camera(.10, .5)
def shell():
    reset(strength=.3); X, Y = coords(N); P = hexpts(.80, .12, seed=12); d, i = near(X, Y, P); e = d[1] - d[0]; a = np.arctan2(Y - P[i, 1], X - P[i, 0]) + i; r = d[0] + .035 * (noise(X, Y, 4, 1) - .5) + .012 * np.cos(a * 9)
    ph = r * 2 * np.pi / .036; rid = np.cos(ph); h = .20 * np.sqrt(sm(0, .36, e)) + .011 * rid + .012 * np.cos(a * 9) * sm(.05, .3, r); c = mix(hexc('#06309c') * np.ones(X.shape + (3,)), hexc('#19b4ea'), sm(-.7, .4, rid)); c = mix(c, hexc('#f0ec8c'), sm(.80, .97, rid)); c = mix(c, hexc('#0a1470'), 1 - sm(0, .06, e)); c = mix(c, hexc('#10106a'), np.exp(-(r / .05) ** 4))
    field(h, c, mat(sss=.08, rough=.22, coat=.9, bump=.12)); area((-2.2, 1.6, 1.5), .7, 85, (1, .97, .9)); area((2.2, -1.4, 1.2), 1.2, 35, (.3, .8, 1)); area((0, 0, 3.5), 3, 20); camera(.14, .5)
def ember():
    reset(strength=.3); X, Y = coords(400, 1.4); field(-.16 + .05 * noise(X, Y, 6, 1), np.ones(X.shape + (3,)) * hexc('#2a0308') * (.5 + 1. * noise(X, Y, 9, 2))[..., None], mat(sss=0, rough=.6, coat=.2), 1.4)
    nu, nv = 17, 34; U, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); w = .15 * np.sin(np.clip(V, 0, 1) ** .75 * np.pi) ** .8 + .012 * (1 - V); fold = .055 * np.abs(U) ** 1.3 * np.sin(V * np.pi) + .010 * np.cos(U * 9)
    base = np.stack([U * w, V, fold + .16 * np.sin(V * 2.4) - .10 * V ** 3], -1).reshape(-1, 3); vein = (.5 + .5 * np.cos(U * 9)).ravel(); vv, uu = V.ravel(), np.abs(U).ravel(); r = np.random.default_rng(8); pos, dr, up, sc, cc = [], [], [], [], []
    for c in hexpts(.60, .08, 1.3, 14):
        o = r.random() * 6
        for q, (n, L, el) in enumerate([(15, .42, .08), (13, .35, .35), (10, .26, .70), (6, .15, 1.1)]):
            for k in range(n):
                a = o + q * .37 + k * 2 * np.pi / n + r.normal(0, .06); pos.append((c[0] + .02 * np.cos(a), c[1] + .02 * np.sin(a), .015 * q)); dr.append((np.cos(a) * np.cos(el), np.sin(a) * np.cos(el), np.sin(el))); up.append((-.1 * np.cos(a), -.1 * np.sin(a), 1)); sc.append(L * r.uniform(.9, 1.1))
                x = mix(hexc('#a80620'), hexc('#ff8a12'), np.clip(sm(.35, 1., vv) * .45 + .75 * vein ** 2 * sm(.12, .5, vv) - .1, 0, 1)); cc.append(mix(x, hexc('#ffd257'), sm(.80, 1, vv) * .6) * r.uniform(.82, 1.08))
    scatter(base, grid_faces(nv, nu), np.array(cc), frames(np.array(pos), np.array(dr), np.array(up), np.array(sc)[:, None] * np.ones(3)), mat(sss=.3, rough=.4, coat=.25, radius=(.08, .03, .01), bump=.1))
    area((-2.1, 1.8, 1.7), .7, 95, (1, .93, .8)); area((2.1, -1.5, 1.0), 1.1, 40, (1, .35, .25)); area((0, 0, 3.6), 3, 18); camera(.10, .5)
def leaf():
    reset(strength=.35); X, Y = coords(N); X2, Y2 = X + .04 * (noise(X, Y, 4, 1) - .5), Y + .04 * (noise(X, Y, 4, 2) - .5); d1, i1 = near(X2, Y2, hexpts(.52, .16, seed=21)); d2, i2 = near(X2, Y2, hexpts(.125, .20, seed=22)); d3, _ = near(X2, Y2, hexpts(.034, .22, seed=23)); e1, e2, e3 = d1[1] - d1[0], d2[1] - d2[0], d3[1] - d3[0]
    v1, v2, v3 = np.exp(-(e1 / .030) ** 2), np.exp(-(e2 / .014) ** 2), np.exp(-(e3 / .007) ** 2); h = .10 * np.sqrt(sm(0, .25, e1)) + .045 * np.sqrt(sm(0, .08, e2)) + .010 * np.sqrt(sm(0, .02, e3)) + .05 * v1 + .014 * v2; t = noise(X, Y, 3, 5)
    c = mix(hexc('#3f8a0c') * np.ones(X.shape + (3,)), hexc('#b4e02a'), np.clip(sm(.02, .10, e2) * .6 + .5 * t, 0, 1)); c = mix(c, hexc('#e6ffa0'), np.clip(.9 * v1 + .55 * v2 + .2 * v3, 0, 1)); sp = np.random.default_rng(3).random(4000)[i2] > .72; b = sm(.045, .030, d2[0]) * sp; h += .03 * np.sqrt(b); c = mix(c, hexc('#ffffff'), b * .95); c = mix(c, hexc('#0e3d22'), (np.random.default_rng(4).random(4000)[i2] > .90) * sm(.01, .05, e2) * .85)
    field(h, c, mat(sss=.35, rough=.28, coat=.8, radius=(.03, .07, .01), bump=.15)); area((-2.2, 1.5, 1.4), .7, 80, (1, 1, .9)); area((2.1, -1.7, 1.1), 1.1, 35, (.6, 1, .6)); area((0, 0, 3.6), 3, 20); camera(.13, .5)
def caps():
    reset(strength=.3); X, Y = coords(N); rd = np.abs(noise(X, Y, 5, 1, 5) - .5) * 2; rf = np.abs(noise(X + .2 * rd, Y, 11, 2, 4) - .5) * 2; h = -.02 + .16 * (1 - rd) ** 2 + .05 * (1 - rf) ** 2; c = mix(hexc('#7a3602') * np.ones(X.shape + (3,)), hexc('#ffb81c'), sm(.35, .95, 1 - rd * .7 - rf * .35)); c = mix(c, hexc('#fff0b0'), sm(.90, 1, (1 - rd) * (1 - rf * .6)) * .7)
    field(h, c, mat(sss=.3, rough=.4, coat=.4, bump=.3)); nt, ns = 721, 90; T, S = np.meshgrid(np.linspace(0, 2 * np.pi, nt), np.linspace(0, 1, ns)); r = np.random.default_rng(11)
    for k, p in enumerate(hexpts(.74, .12, 1.2, 17)):
        R = r.uniform(.22, .31); n = int(r.integers(26, 34)); w = np.cos(T * n + k); pl = w * sm(.10, .6, S); rr = R * S * (1 + .035 * np.cos(T * n) * S ** 4 + .05 * np.sin(T * 3 + k) * S); x = p[0] + rr * np.cos(T); y = p[1] + rr * np.sin(T); z = .27 - .17 * S ** 2.2 + .013 * pl - .05 * np.exp(-(S / .09) ** 2) + .02 * np.sin(T * 3 + k) * S
        cc = mix(hexc('#04524f') * np.ones(T.shape + (3,)), hexc('#22b3a6'), sm(-.8, .7, w) * .85 + .1); cc = mix(cc, hexc('#eafff0'), np.exp(-(S / .13) ** 4) * .9); cc = mix(cc, hexc('#b8f5e4'), sm(.90, 1, S) * .75); mesh(np.stack([x, y, z], -1).reshape(-1, 3), grid_faces(ns, nt), cc.reshape(-1, 3), mat(sss=.35, rough=.3, coat=.6, radius=(.02, .06, .06), bump=.12))
    area((-2.2, 1.6, 1.6), .7, 90, (1, .95, .88)); area((2.2, -1.5, 1.1), 1.1, 35, (.4, 1, .95)); area((0, 0, 3.6), 3, 18); camera(.20, .5)

ALL = dict(petals=petals, feathers=feathers, pollen=pollen, anemone=anemone, shell=shell, ember=ember, leaf=leaf, caps=caps)
def shoot(path, px, spp):
    s = bpy.context.scene; s.render.resolution_x = s.render.resolution_y = px; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.adaptive_threshold = .02; s.render.filepath = path; s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    who, px, spp, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    for n in (ALL if who == 'all' else who.split(',')):
        t = time.time(); ALL[n](); shoot(f'{out}/{n}.png', px, spp); print('DONE', n, round(time.time() - t, 1), flush=True)
