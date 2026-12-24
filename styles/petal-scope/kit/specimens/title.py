"""Title scene in Blender: spiky pollen grains drift in and lock into a ring; the camera pushes in. python title.py first last step outdir spp [w h]"""
import sys, numpy as np, bpy, math
from spec import *
FPS = 30; first, last, step, out, spp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]); W = int(sys.argv[6]) if len(sys.argv) > 6 else 1280
s = reset((.004, .007, .02), .5)
def fib(n): k = np.arange(n) + .5; p = np.arccos(1 - 2 * k / n); t = np.pi * (1 + 5 ** .5) * k; return np.stack([np.cos(t) * np.sin(p), np.sin(t) * np.sin(p), np.cos(p)], 1)
from scipy.spatial import cKDTree
def grain(n, name, m):
    nu, nv = 520, 260; b, f = sphere_mesh(nu, nv); d, _ = cKDTree(fib(n)).query(b, k=3); q = d[:, 0] * np.sqrt(n / 4); e = (d[:, 1] - d[:, 0]) * np.sqrt(n / 4)
    spike = np.exp(-(q / .17) ** 1.15); wall = np.exp(-(e / .10) ** 2); h = 1 + .27 * spike + .035 * wall; c = mix(hexc('#04506a') * np.ones((len(b), 3)), hexc('#17c9bd'), sm(.15, .75, q)); c = mix(c, hexc('#5a35d8'), sm(.32, .02, e) * .0 + sm(.55, .25, q) * .45); c = mix(c, hexc('#9ff5e6'), wall * .8); c = mix(c, hexc('#ffb21f'), sm(.24, .62, spike))
    o = mesh(b * h[:, None], f, c, m); return o.data
m = mat(sss=.35, rough=.28, coat=.7, radius=(.05, .16, .16), scale=.5, emit=.05); G1, G2 = grain(64, 'a', m), grain(44, 'b', m)
for o in list(bpy.context.collection.objects): bpy.data.objects.remove(o)
r = np.random.default_rng(4); R = []
for i in range(12):
    big = i % 2 == 0; o = bpy.data.objects.new('g', G1 if big else G2); bpy.context.collection.objects.link(o); th = i * np.pi / 6 + .26
    R.append((o, th, 1.28 if big else 1.33, 4.4 + 1.6 * r.random(), th + r.normal(0, .55), .335 if big else .185, r.random() * .35, r.random(3) * 6, r.normal(0, .5, 3), r.normal(0, .10), 1.10))
B = []
for i in range(26):
    o = bpy.data.objects.new('b', G2); bpy.context.collection.objects.link(o); x, y = r.uniform(-7, 7), r.uniform(-4.2, 4.2); x += (abs(x) < 3 and abs(y) < 1.9) * (4 if x > 0 else -4); B.append((o, x, y, r.uniform(-8, -3.2), r.uniform(.25, .6), r.random(3) * 6, r.normal(0, .12, 2)))
F = []
for x, y, z, q in ((-3.3, 1.75, 2.6, .34), (3.2, -1.6, 2.9, .30), (2.9, 1.9, 2.2, .20)):
    o = bpy.data.objects.new('f', G2); bpy.context.collection.objects.link(o); F.append((o, x, y, z, q))
area((-4, 4, 5), 2, 750, (1, .95, .88)); area((5, -3, 2), 2, 480, (.30, .55, 1)); area((0, 0, -3), 5, 130, (.35, .25, 1), at=(0, 0, 0))
c = bpy.data.cameras.new('c'); c.sensor_width = 36; c.lens = 42; c.dof.use_dof = True; c.dof.aperture_fstop = .22; co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); s.camera = co
s.render.resolution_x = W; s.render.resolution_y = int(sys.argv[7]) if len(sys.argv) > 7 else W * 9 // 16; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.adaptive_threshold = .04; s.render.use_persistent_data = True; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 96
eo = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3; eio = lambda x: (lambda x: x * x * (3 - 2 * x))(min(max(x, 0), 1))
for f in range(first, last + 1, step):
    t = f / FPS
    for (o, th, r1, r0, th0, sz, d, e, w, z, _) in R:
        p = eo((t - d + .28) / 1.45); q = r0 + (r1 - r0) * p; a = th0 + (th - th0) * p + .055 * t; o.location = (math.cos(a) * q * 1.40, math.sin(a) * q * .80, z + 1.2 * (1 - p)); o.scale = (sz,) * 3; o.rotation_euler = e + w * (t * .8 + 1.8 * p)
    for (o, x, y, z, q, e, v) in B: o.location = (x + v[0] * t, y + v[1] * t, z); o.scale = (q,) * 3; o.rotation_euler = e + t * .15
    for (o, x, y, z, q) in F: o.location = (x * (1 + .05 * t), y * (1 + .05 * t), z); o.scale = (q,) * 3; o.rotation_euler = (t * .2, x, y)
    zc = 6.3 - .75 * eio(t / 3.4); co.location = (.10 * math.sin(t * .6), .05 * math.cos(t * .5), zc); c.dof.focus_distance = zc - .25
    s.render.filepath = f'{out}/{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE title')
