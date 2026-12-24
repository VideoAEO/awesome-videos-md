# Odrell: a made-up pocket recorder, modelled from scratch. Units are cm.
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix
W,H,D,CR=7.6,10.4,1.15,1.7   # slab width, height, depth, corner radius
TOP=D/2; DIAL=(.62,1.95); DISC=(-1.45,-2.95); WIN=(1.95,-3.6)
GOLD=(.82,.605,.425); INK=(.075,.125,.225)
def link(o): bpy.context.scene.collection.objects.link(o); return o
class Mat:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,k,**kw):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,b in kw.items(): setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def set(s,**kw):
        for k,v in kw.items(): s.b.inputs[k.replace('_',' ')].default_value=v
        return s
FIN=[]                                # every material that changes with the finish
def metal(name,rough,mul=1.,grain=0.,aniso=0.,gscale=900):
    m=Mat(name).set(Metallic=1.,Roughness=rough); m.mul=mul; FIN.append(m)
    if grain:
        c=m.n('TexCoord'); t=m.n('TexNoise'); t.inputs['Scale'].default_value=gscale/10; t.inputs['Detail'].default_value=2
        b=m.n('Bump'); b.inputs['Strength'].default_value=grain; b.inputs['Distance'].default_value=.004
        m.l(c.outputs['Object'],t.inputs['Vector']); m.l(t.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.b.inputs['Normal'])
    if aniso:
        g=m.n('Tangent',direction_type='RADIAL',axis='Z'); m.l(g.outputs[0],m.b.inputs['Tangent']); m.b.inputs['Anisotropic'].default_value=aniso
    return m
def brushed(name,rough):
    # turned metal: fine concentric grooves, so light folds into bright fans
    m=metal(name,rough,1.,0,.86); c=m.n('TexCoord'); s=m.n('SeparateXYZ'); m.l(c.outputs['Object'],s.inputs[0])
    v=m.n('CombineXYZ'); l=m.n('VectorMath',operation='LENGTH'); xy=m.n('CombineXYZ'); m.l(s.outputs[0],xy.inputs[0]); m.l(s.outputs[1],xy.inputs[1]); m.l(xy.outputs[0],l.inputs[0]); m.l(l.outputs['Value'],v.inputs[0])
    t=m.n('TexNoise'); t.inputs['Scale'].default_value=70; t.inputs['Detail'].default_value=3; m.l(v.outputs[0],t.inputs['Vector'])
    r=m.n('MapRange'); r.inputs[3].default_value=rough*.8; r.inputs[4].default_value=rough*1.25; m.l(t.outputs[0],r.inputs[0]); m.l(r.outputs[0],m.b.inputs['Roughness']); return m
def finish(col):
    for m in FIN: m.b.inputs['Base Color'].default_value=(*[c*m.mul for c in col],1)
def lathe(name,prof,mat,at,n=256,wave=None):
    bm=bmesh.new(); rows=[]
    for k,(r,z) in enumerate(prof):
        if r<1e-6: rows.append([bm.verts.new((0,0,z))]*n); continue
        rows.append([bm.verts.new(((r+(wave(k,i) if wave else 0))*math.cos(i/n*2*math.pi),(r+(wave(k,i) if wave else 0))*math.sin(i/n*2*math.pi),z)) for i in range(n)])
    for a,b in zip(rows,rows[1:]):
        for i in range(n):
            q=[a[i],a[(i+1)%n],b[(i+1)%n],b[i]]; u=[]
            for v in q:
                if v not in u: u.append(v)
            if len(u)>2: f=bm.faces.new(u); f.smooth=True
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); o=link(bpy.data.objects.new(name,me)); o.location=(*at,TOP); o.data.materials.append(mat.m)
    sharp(o); return o
def sharp(o,deg=28):
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(deg)); o.select_set(False)
def rrect(w,h,r,n=40):
    p=[]; e=2.35
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); c,s=math.cos(a),math.sin(a); p.append((cx+r*math.copysign(abs(c)**(2/e),c),cy+r*math.copysign(abs(s)**(2/e),s)))
    return p
def loft(name,w,h,r,prof,mats,caps=(True,True)):
    # prof: (inset, z, material index of the band that starts here)
    bm=bmesh.new(); rows=[]
    for ins,z,_ in prof: rows.append([bm.verts.new((x,y,z)) for x,y in rrect(w-2*ins,h-2*ins,max(.02,r-ins))])
    n=len(rows[0])
    for k,(a,b) in enumerate(zip(rows,rows[1:])):
        for i in range(n): f=bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])); f.material_index=prof[k][2]; f.smooth=True
    if caps[0]: bm.faces.new(rows[0][::-1]).material_index=prof[0][2]
    if caps[1]: bm.faces.new(rows[-1]).material_index=prof[-1][2]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); o=link(bpy.data.objects.new(name,me))
    for m in mats: o.data.materials.append(m.m)
    sharp(o); return o
def arc(r0,z0,r1,z1,n,kind):       # quarter-ellipse steps, for soft edges
    out=[]
    for i in range(1,n+1):
        a=i/n*math.pi/2
        out.append((r0+(r1-r0)*(math.sin(a) if kind=='o' else 1-math.cos(a)), z0+(z1-z0)*((1-math.cos(a)) if kind=='o' else math.sin(a))))
    return out
def build():
    blast=metal('blast',.33,1.,.10); pol=metal('polish',.13,1.03); side=metal('side',.17,.97,.02); turn=brushed('turned',.21); turn2=brushed('turned2',.24); knob=metal('knurl',.16,.95)
    dark=Mat('gap').set(Base_Color=(.006,.005,.005,1),Roughness=.6); glass=Mat('glass').set(Base_Color=(.004,.004,.005,1),Roughness=.035); glass.b.inputs['Coat Weight'].default_value=1.
    ink=Mat('print').set(Base_Color=(.75,.66,.55,1),Roughness=.5); red=Mat('red').set(Base_Color=(.62,.035,.012,1),Roughness=.4); lamp=Mat('lamp').set(Base_Color=(.6,.03,.01,1)); lamp.b.inputs['Emission Color'].default_value=(1,.07,.015,1); lamp.b.inputs['Emission Strength'].default_value=1.1
    P=[]
    b=.16; prof=[(b+.02,-TOP,0)]+[(b-b*math.sin(a),-TOP+b-b*math.cos(a),1) for a in np.linspace(0,math.pi/2,9)]+[(b-b*math.cos(a),TOP-b+b*math.sin(a),1) for a in np.linspace(0,math.pi/2,9)]+[(b+.02,TOP,0)]
    P.append(loft('slab',W,H,CR,prof,[blast,side]))
    # dial: the body swells up to it, then a gap, two polished steps, a knurled band and black glass
    sk=[(2.98-(2.98-2.18)*t,.0008+.34*(t*t*(3-2*t))**1.25) for t in np.linspace(0,1,40)]+[(2.15,.338),(2.13,.30),(2.12,.05)]
    P.append(lathe('swell',sk,blast,DIAL)); P.append(lathe('gap',[(2.13,.12),(1.9,.12)],dark,DIAL))
    P.append(lathe('step1',[(2.06,.10),(2.06,.40),(2.045,.425),(2.02,.44),(1.955,.50),(1.93,.51),(1.90,.51)],pol,DIAL))
    N=1440
    P.append(lathe('knurl',[(1.90,.49),(1.90,.53),(1.90,.55),(1.90,.76),(1.90,.78),(1.90,.80)],knob,DIAL,N,lambda k,i:(-.0 if k in(0,1,4,5) else (.026*(1-abs((i%12)/6-1)**1.5))) ))
    P.append(lathe('step2',[(1.90,.78),(1.925,.80),(1.925,.86),(1.91,.88),(1.76,.985),(1.745,.99),(1.72,.985)],pol,DIAL))
    P.append(lathe('glass',[(1.73,.94),(1.73,1.0),(1.715,1.025),(1.68,1.045)]+[(1.68*(1-t),1.045+.045*(1-(1-t)**2)) for t in np.linspace(.03,.56,12)]+[(.72,1.075),(.72,1.03)],glass,DIAL))
    P.append(lathe('cap',[(.715,1.04),(.715,1.085),(.70,1.10),(.68,1.105),(0,1.105)],turn2,DIAL))
    for i in range(60):                 # printed scale on the glass
        a=i/60*2*math.pi; big=i%5==0; r=1.36; z=1.0905+TOP-.012
        bpy.ops.mesh.primitive_cube_add(size=1,location=(DIAL[0]+r*math.cos(a),DIAL[1]+r*math.sin(a),TOP+1.0805-(r-1.2)*.0+.0)); o=bpy.context.object; o.scale=(.15 if big else .07,.012 if big else .008,.004); o.rotation_euler=(0,0,a); o.data.materials.append(ink.m); P.append(o)
    # turned disc with a drilled speaker in the middle
    P.append(lathe('discgap',[(1.80,.0012),(1.77,.0012)],dark,DISC)); P.append(lathe('disc',[(1.77,.0014),(1.755,.012),(.80,.012),(.79,.002)],turn,DISC))
    P.append(lathe('spk',[(.79,.002),(0,.002)],side,DISC))
    bm=bmesh.new()
    for ring in range(0,8):
        c=max(1,ring*6)
        for i in range(c):
            a=i/c*2*math.pi+ring*.2; bmesh.ops.create_circle(bm,cap_ends=True,segments=14,radius=.028,matrix=Matrix.Translation((ring*.096*math.cos(a),ring*.096*math.sin(a),.0045)))
    me=bpy.data.meshes.new('holes'); bm.to_mesh(me); o=link(bpy.data.objects.new('holes',me)); o.location=(*DISC,TOP); o.data.materials.append(dark.m); P.append(o)
    # level window and record light
    def pill(name,w,h,z0,z1,mat,loc,rot=(0,0,0),bev=.03):
        o=loft(name,w,h,min(w,h)/2,[(0,z0,0),(0,z1-bev,0),(bev*.3,z1-bev*.3,0),(bev,z1,0)],[mat]); o.location=loc; o.rotation_euler=rot; P.append(o); return o
    pill('win',1.9,.42,-.02,.012,glass,(WIN[0],WIN[1],TOP))
    for i in range(9): pill('lv%d'%i,.035,.06+.16*abs(math.sin(i*1.35+.5)),.012,.0135,ink,(WIN[0]-.30+i*.095,WIN[1],TOP),bev=.0005)
    pill('rec',.10,.10,.012,.015,lamp,(WIN[0]-.62,WIN[1],TOP),bev=.0005)
    # left side: slide switch in a slot, two keys, a pale inlay line
    s=-W/2; R=(math.pi/2,0,-math.pi/2)
    def onside(n,y,l,h,o0,o1,m,bev=.03): return pill(n,l,h,o0,o1,m,(s,y,0),R,bev)
    onside('slot',1.55,2.0,.46,-.02,.004,dark,.002); onside('slotred',1.95,.9,.34,.0,.006,red,.002); onside('slide',1.15,1.05,.38,.0,.13,pol,.05)
    for j in range(5): onside('grip%d'%j,.93+j*.11,.03,.24,.12,.133,dark,.001)
    onside('k1g',-.55,1.16,.40,-.02,.003,dark,.002); onside('k1',-.55,1.10,.34,0,.10,side,.05)
    onside('k2g',-2.05,1.16,.40,-.02,.003,dark,.002); onside('k2',-2.05,1.10,.34,0,.10,side,.05)
    inlay=Mat('inlay').set(Base_Color=(.62,.47,.36,1),Roughness=.45)
    prof=[(-.0015,-TOP+.02,0),(-.0015,TOP-.05,0)]
    for y in(-3.35,3.45):
        for sx in(-1,1):
            bpy.ops.mesh.primitive_cube_add(size=1,location=(sx*W/2,y,0)); o=bpy.context.object; o.scale=(.006,.085,D-.35); o.name='inlay'; o.data.materials.append(inlay.m); P.append(o)
    root=link(bpy.data.objects.new('odrell',None))
    for o in P: o.parent=root
    finish(GOLD); return root
