"""Three small still pictures for the cards. python pics.py <bakery|studio|school> <out.png>"""
import bpy,sys,math,random
from mathutils import Vector
which,out=sys.argv[1],sys.argv[2]; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def mat(n,c,r=.7,e=0,m=0,tr=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(c,c,c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if e: b.inputs['Emission Color'].default_value=(1,1,1,1); b.inputs['Emission Strength'].default_value=e
    if tr: b.inputs['Transmission Weight'].default_value=tr
    return M
def box(x,y,z,sx,sy,sz,m,bv=.015,rz=0,rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,0,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False)
    if bv: b=o.modifiers.new('b','BEVEL'); b.width=min(bv,min(sx,sy,sz)*.4); b.segments=3
    o.data.materials.append(m); return o
def cyl(x,y,z,r,h,m,rx=0,ry=0,v=40,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=(rx,ry,0),vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=(x,y,z),rotation=(rx,ry,0),vertices=v)
    o=bpy.context.object; bpy.ops.object.shade_smooth_by_angle(); o.data.materials.append(m); return o
def ball(x,y,z,r,m,s=(1,1,1),rz=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=40,ring_count=20,rotation=(0,0,rz)); o=bpy.context.object; o.scale=s; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def cam(p,t,l,f=None,ap=2.8):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=l; S.camera=o
    if f: c.dof.use_dof=True; c.dof.focus_distance=(Vector(f)-Vector(p)).length; c.dof.aperture_fstop=ap
def area(p,t,s,e):
    l=bpy.data.lights.new('l','AREA'); l.size=s; l.energy=e; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def world(v):
    w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(v,v,v,1); S.world=w
def noise(m,sc,lo,hi):
    n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=8; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(lo,)*3+(1,); r.color_ramp.elements[1].color=(hi,)*3+(1,); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
    c=n.nodes.new('ShaderNodeTexCoord'); n.links.new(c.outputs['Object'],t.inputs['Vector']); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
if which=='bakery':
    wall=mat('w',.55,.9); noise(wall,3,.42,.62); dk=mat('d',.05,.45); wood=mat('o',.16,.5); lit=mat('lit',.9,.8,1.1); st=mat('s',.22,.9); noise(st,5,.14,.28); wh=mat('wh',.75,.8); cr=mat('cr',.34,.6); gl=mat('g',.02,.05,m=.2)
    box(0,1.2,2.6,11,.3,5.2,wall,0); box(0,-4,-.05,14,10,.1,st,0)
    for i in range(12):
        for j in range(5): box(-5.5+i+.5*(j%2),-.2-j*.62,.01,.96,.58,.05,st,.02)
    box(-.9,1.0,1.55,3.5,.25,2.7,dk); box(-.9,1.6,1.65,3.2,.1,2.3,lit,0)
    for z in(.75,1.35,1.95):
        box(-.9,1.05,z,3.15,.5,.05,wood)
        x=-2.3
        while x<.5:
            k=random.random()
            if k<.5: ball(x,.95,z+.13,.13,cr,(1.5,.9,.8),random.random()); x+=.42
            elif k<.8: ball(x,.95,z+.16,.17,cr,(1,1,.75)); x+=.4
            else: cyl(x,.95,z+.2,.12,.34,wh,r2=.15); x+=.36
    for x in(-2.6,-.9,.8): box(x,.88,1.6,.07,.1,2.5,dk)
    box(-.9,.85,.32,3.6,.3,.62,wood)
    box(2.15,1.0,1.4,1.3,.2,2.7,dk); box(2.15,1.12,1.75,.95,.12,1.7,lit,0); box(2.15,.86,1.2,1.0,.06,.05,wood); cyl(2.6,.8,1.25,.03,.3,wh)
    # awning stripes
    for i in range(15): box(-2.75+i*.4,.35,3.12,.2*2,1.25,.05,wh if i%2 else dk,.01,rx=.42)
    for i in range(15): cyl(-2.75+i*.4,-.22,2.83,.2,.04,wh if i%2 else dk,rx=math.pi/2)
    box(0,.98,4.1,4.6,.14,.62,dk)
    for i in range(9): box(-1.75+i*.44,.88,4.1,.26,.05,.3 if i%3 else .22,wh,.05)
    # street things
    for x in(-3.6,3.5):
        cyl(x,.1,.35,.33,.7,wood,r2=.42); 
        for k in range(26): ball(x+random.gauss(0,.2),.1+random.gauss(0,.2),.95+random.gauss(0,.24),.16,mat('lf',.09+.1*random.random(),.8))
    box(1.0,-.9,.5,.62,.05,1.0,dk,rx=.2); box(1.0,-.93,.52,.5,.05,.8,mat('ch',.03,.9),rx=.2)
    cyl(3.0,.75,2.75,.14,.24,lit); area((-5,-6,7),(0,1,1.5),3,900); world(.18); cam((-3.3,-7.6,1.7),(.1,1,1.95),42)
if which=='studio':
    wall=mat('w',.3,.9); noise(wall,2,.22,.34); desk=mat('o',.35,.4); dk=mat('d',.03,.35); wh=mat('wh',.8,.6); mid=mat('m',.2,.5); lit=mat('l',.9,.5,2.2); scr=mat('sc',.05,.3)
    box(0,2.2,2,12,.2,6,wall,0); box(0,0,.95,5.6,2.4,.1,desk,.03)
    box(-.5,.75,2.0,2.5,.09,1.45,dk,.04); box(-.5,.69,2.0,2.38,.02,1.32,mat('sb',.5,.4,.55),0); cyl(-.5,.85,1.25,.07,.6,mid); box(-.5,.8,1.02,.8,.5,.04,mid,.02)
    # drawing on screen: a round of shapes
    for k,(x,z,r) in enumerate([(-1.1,2.2,.3),(-.55,1.85,.36),(.15,2.2,.24)]): cyl(x,.675,z,r,.012,[wh,dk,mid][k],rx=math.pi/2)
    for i in range(5): box(-1.45+i*.44,.675,1.5,.34,.01,.1,wh if i%2 else mid,.01)
    box(-.5,-.35,1.03,1.5,.48,.05,wh,.03)
    for r in range(4):
        for i in range(12): box(-1.13+i*.115,-.52+r*.11,1.07,.09,.085,.03,mid,.012)
    ball(.62,-.35,1.05,.13,wh,(.8,1.3,.5))
    cyl(1.9,.6,1.05,.32,.08,dk); 
    def rod(a,b,r=.03):
        a,b=Vector(a),Vector(b); d=b-a; o=cyl(*((a+b)/2),r,d.length,mid); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    rod((1.9,.6,1.05),(2.25,.6,2.1)); rod((2.25,.6,2.1),(1.5,.35,2.85)); h=cyl(1.35,.3,2.75,.34,.42,dk,r2=.12); h.rotation_euler=(0,-.35,0); ball(1.33,.3,2.6,.12,lit); area((1.33,.3,2.5),(1.2,.1,1),.35,45)
    cyl(1.15,-.45,1.14,.13,.28,wh); cyl(1.15,-.45,1.281,.11,.01,dk)
    for i in range(5): box(-2.35,.55+i*.03,1.06+i*.075,.75-.05*i,.95,.07,[mid,wh,dk,mid,wh][i],.01,rz=.1*i-.2)
    cyl(-2.1,.4,1.6,.17,.36,wh,r2=.2)
    for i in range(9):
        a=i*.7; rod((-2.1,.4,1.75),(-2.1+math.cos(a)*.45,.4+math.sin(a)*.35,2.35+.12*(i%3)),.012); ball(-2.1+math.cos(a)*.47,.4+math.sin(a)*.36,2.42+.12*(i%3),.19,mat('lf',.13,.6),(1,.35,.6),a)
    for i,(x,w,hh) in enumerate([(-2.6,1.1,1.4),(1.0,.9,1.1),(2.3,1.2,.9)]): box(x,2.07,3.4,w,.05,hh,wh,.01); box(x,2.03,3.4,w*.78,.03,hh*.8,[mid,dk,mid][i],0)
    area((-5,-2,5),(0,0,1.3),2.5,330); world(.06); cam((1.9,-4.6,2.6),(-.12,.45,1.72),42,(-.4,.6,1.9),1.4)
if which=='school':
    wall=mat('w',.6,.9); fl=mat('f',.2,.35); wood=mat('o',.36,.45); dk=mat('d',.03,.5); bd=mat('b',.045,.85); noise(bd,2.5,.03,.085); wh=mat('wh',.85,.9); sky=mat('sky',1,1,3.2)
    box(0,5,1.8,10,.2,4.4,wall,0); box(0,0,-.05,10,12,.1,fl,0); box(-4,0,1.8,.2,12,4.4,wall,0)
    box(.3,4.85,2.0,5,.08,1.75,bd); box(.3,4.8,2.92,5.2,.12,.09,wood); box(.3,4.75,1.08,5.2,.2,.07,wood)
    for r in range(4):
        x=-1.7
        while x<(1.9-r*.5):
            w=random.uniform(.15,.5); box(x+w/2,4.8,2.6-r*.3,w,.01,.045,wh,.005); x+=w+.12
    cyl(2.2,4.8,2.1,.42,.01,wh,rx=math.pi/2); cyl(2.2,4.79,2.1,.39,.012,bd,rx=math.pi/2)
    for y in(-1.6,.6,2.8): box(-3.92,y,2.2,.1,1.6,2.1,sky,0); box(-3.85,y,2.2,.1,.06,2.1,wood); box(-3.85,y,2.2,.1,1.6,.06,wood); area((-3.7,y,2.4),(1,y-1,.6),1.4,170)
    for r in range(4):
        for c in range(4):
            x,y=-2.4+c*1.55,-1.7+r*1.45
            box(x,y,.74,.95,.62,.05,wood,.02); box(x,y,.62,.85,.5,.16,dk,.01)
            for a in(-.42,.42):
                for b in(-.25,.25): cyl(x+a,y+b,.36,.018,.72,dk)
            box(x,y-.62,.46,.44,.42,.04,wood); box(x,y-.84,.82,.44,.04,.3,wood)
            for a in(-.19,.19): cyl(x+a,y-.82,.45,.016,.9,dk); cyl(x+a,y-.44,.23,.016,.46,dk)
            if random.random()<.6: box(x+.1,y+.02,.785,.3,.4,.035,wh,.005,rz=random.uniform(-.3,.3))
            if random.random()<.5: box(x-.28,y,.8,.2,.28,.06,dk,.01,rz=.2)
    world(.12); cam((2.9,-4.3,1.75),(-.35,2.2,1.15),30,(-.6,1.6,.8),2.0)
S.render.engine='CYCLES'; S.cycles.samples=110; S.cycles.use_denoising=True; S.render.resolution_x,S.render.resolution_y=880,560; S.view_settings.view_transform='AgX'; S.view_settings.exposure=.3; S.render.filepath=out; bpy.ops.render.render(write_still=True)
