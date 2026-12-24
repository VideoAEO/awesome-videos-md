"""Open sea seen from a low flight, the place the gold leaves open onto. python ocean.py <outdir> [--every N] [--scale s] [--samples n]"""
import sys, math, os, argparse; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, studio as S
A=argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('--every',type=int,default=1); A.add_argument('--scale',type=float,default=1); A.add_argument('--samples',type=int,default=24); A.add_argument('--n',type=int,default=70); a=A.parse_args()
s=S.setup(a.samples,(int(1280*a.scale),int(720*a.scale)),24,False); C=S.cam(38)
bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=m.repeat_y=3; m.resolution=m.viewport_resolution=16; m.spatial_size=60; m.wave_scale=1.5; m.choppiness=1.25; m.wind_velocity=11; m.wave_scale_min=.02; m.wave_alignment=.35; m.random_seed=5; m.use_foam=True; m.foam_layer_name='foam'; m.foam_coverage=.12
m.time=0; m.keyframe_insert('time',frame=0); m.time=3.4; m.keyframe_insert('time',frame=a.n)
for lay in o.animation_data.action.layers:
    for st in lay.strips:
        for cb in st.channelbags:
            for fc in cb.fcurves:
                for k in fc.keyframe_points: k.interpolation='LINEAR'
o.location=(-90,-90,0)
mt=bpy.data.materials.new('sea'); mt.use_nodes=True; t=mt.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.07; b.inputs['IOR'].default_value=1.33; at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='foam'; ge=t.nodes.new('ShaderNodeNewGeometry'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(ge.outputs['Position'],sp.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1.4; mr.inputs[2].default_value=2.0; t.links.new(sp.outputs[2],mr.inputs[0])
x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(.0008,.020,.030,1); x.inputs[7].default_value=(.012,.17,.17,1); t.links.new(mr.outputs[0],x.inputs[0]); y=t.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; pw=t.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.6; t.links.new(at.outputs['Fac'],pw.inputs[0]); t.links.new(pw.outputs[0],y.inputs[0]); t.links.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.75,.82,.80,1); t.links.new(y.outputs[2],b.inputs['Base Color'])
nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=5; nz.inputs['Detail'].default_value=6; t.links.new(ge.outputs['Position'],nz.inputs['Vector']); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.05; t.links.new(nz.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal']); o.data.materials.append(mt)
w=s.world.node_tree; w.nodes.clear(); tc=w.nodes.new('ShaderNodeTexCoord'); sx=w.nodes.new('ShaderNodeSeparateXYZ'); w.links.new(tc.outputs['Generated'],sx.inputs[0]); cr=w.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.95,.70,.36,1); e[1].position=.75; e[1].color=(.05,.22,.27,1); q=e.new(.12); q.color=(.62,.56,.40,1); q=e.new(.30); q.color=(.16,.36,.38,1); w.links.new(sx.outputs[2],cr.inputs[0]); bg=w.nodes.new('ShaderNodeBackground'); bg.inputs[1].default_value=.9; w.links.new(cr.outputs[0],bg.inputs[0]); ow=w.nodes.new('ShaderNodeOutputWorld'); w.links.new(bg.outputs[0],ow.inputs[0])
l=bpy.data.lights.new('sun','SUN'); l.energy=5; l.angle=math.radians(1.2); l.color=(1,.80,.52); lo=bpy.data.objects.new('sun',l); s.collection.objects.link(lo); lo.rotation_euler=(math.radians(74),0,math.radians(-8))
os.makedirs(a.out,exist_ok=True)
for f in range(-1,a.n+1): q=f/a.n; S.aim(C,(0,-34+9*q,6.6-1.2*q),(0,0+9*q,1.2),0); C.keyframe_insert('location',frame=f); C.keyframe_insert('rotation_quaternion',frame=f)
for f in range(0,a.n,a.every):
    p=f'{a.out}/{f:04d}.png'
    if not os.path.exists(p): s.frame_set(f); S.render(p)
