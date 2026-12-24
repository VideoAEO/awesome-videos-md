"""The water hit, the see-through cells and the closing shot."""
import sys,time,os,math,random,bpy
from mathutils import Vector,Matrix,Euler,noise
import __main__ as M
from __main__ import *
def water():
    m=mat('water',(.97,.99,1),0,.0,0,1,1.33); t=m.node_tree; n=t.nodes; o=n['Material Output']; lp=n.new('ShaderNodeLightPath'); tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.42,.56,.76,1); mx=n.new('ShaderNodeMixShader')
    t.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); t.links.new(n['Principled BSDF'].outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); return m
def blob(i,sx,sy,sz,mt,amp=.35):
    """one drop or ribbon: a ball pushed about by noise, stretched along x"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); o=bpy.context.object
    for v in o.data.vertices:
        c=v.co.copy(); n=noise.fractal(Vector((c.x*1.6*max(1,sx/sz*.28)+i*7.1,c.y*1.5,c.z*1.5+i*3.3)),1,2,3); t=1-.45*(c.x*.5+.5)**2; c=c*(1+amp*n); v.co=Vector((c.x*sx,c.y*sy*t,c.z*sz*t+sz*amp*1.6*math.sin(c.x*4+i)*(sx>sz*3)))
    for p in o.data.polygons: p.use_smooth=True
    o.data.materials.append(mt); o.visible_diffuse=False; return o
def linear(o):
    a=o.animation_data.action
    for l in a.layers:
        for st in l.strips:
            for b in st.channelbags:
                for f in b.fcurves:
                    for k in f.keyframe_points: k.interpolation='LINEAR'
def key(o,f,**kw):
    for k,v in kw.items(): setattr(o,k,v); o.keyframe_insert(k,frame=f)
@shot('splash',2.2)
def splash():
    sc=M.sc; P=product(); b=world(top=(.20,.40,.74),mid=(.66,.80,.94),low=(.93,.96,1)); light((-10,-14,16),14,14,1500).visible_glossy=False; light((-18,-3,9),5,22,1100); light((16,-9,8),5,22,900,(.85,.93,1)); light((4,14,10),16,8,1700,(.92,.97,1))
    c=camera(40,None); dial_to(P,.42); w=water(); rnd=random.Random(4); n=round(2.2*FPS); y=-D/2-.05; ang=math.radians(-24); d=Vector((math.cos(ang),0,math.sin(ang)))
    sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.55
    def lane(o,q,s0,v,h): 
        p=Vector((d.z*-q,y-h,d.x*q)); o.rotation_euler=(0,-ang,0)
        for f in(0,n): k=p+d*(s0+v*f/FPS); key(o,f,location=k)
        linear(o); o.parent=P.root
    for i in range(300):                                 # drops running over the glass
        sz=rnd.uniform(.05,.21)*(1.7 if rnd.random()<.15 else 1); o=blob(i,sz*rnd.uniform(1.1,2.6),sz*.62,sz,w,.25); v=rnd.choice([rnd.uniform(.6,3),rnd.uniform(.6,3),rnd.uniform(4,12)]); lane(o,rnd.uniform(-6.6,6.6),rnd.uniform(-8,6)-v*rnd.uniform(0,2),v,.0)
    for i in range(46):                                  # ribbons of water torn along by the speed
        o=blob(300+i,rnd.uniform(1.0,3.2),rnd.uniform(.07,.15),rnd.uniform(.10,.34),w,.42); v=rnd.uniform(16,30); lane(o,rnd.uniform(-5.4,5.4),rnd.uniform(-6,4)-v*rnd.uniform(0,2.0),v,.02)
    for i in range(190):                                 # spray off the corner and past the lens
        s=rnd.uniform(.03,.15); o=blob(500+i,s*rnd.uniform(1,3.2),s,s,w,.4); t0=rnd.choice([.10,.10,.12,rnd.uniform(.1,1.9)]); src=Vector((rnd.uniform(-5,5.2),y-.1,rnd.uniform(-5.2,5.2))); ve=Vector((rnd.uniform(4,26),rnd.uniform(-11,-1),rnd.uniform(-10,9))); f0=t0*FPS; o.rotation_euler=ve.to_track_quat('X','Z').to_euler()
        key(o,0,scale=(0,0,0)); key(o,f0,scale=(0,0,0)); key(o,f0+1,scale=(1,1,1)); key(o,f0,location=src); key(o,f0+40,location=src+ve*40/FPS+Vector((0,0,-9*(40/FPS)**2))); linear(o); o.parent=P.root
    for f in range(-1,n+2):
        t=f/FPS; u=max(0,t/2.2); e=out(t/.55,3); g=smooth((t-1.86)/.30)**2
        key(P.root,f,rotation_euler=(math.radians(-52+6*u+.7*math.sin(t*31)),math.radians(20-7*u+.5*math.sin(t*23)),math.radians(26-10*u)),location=(7*(1-e)*-1.6+46*g,-1.5*(1-e)*4+16*g,1.8*(1-e)+13*g+.05*math.sin(t*37)))
        look(c,(1.0-.8*u,-17.5+1.2*u,2.2),(.9,0,.3),roll=math.radians(-9+3*u)); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
    return lambda t: sc.frame_set(round(t*FPS))
CELLS=[(-.15,-3.55,8.2),(-.15,-1.85,8.6),(-2.55,-.15,4.0),(-2.55,1.55,4.0),(-2.35,3.25,3.4)]
def cellcam(c,t):
    u=t/3.0; e=.35*u+.65*smooth(u); look(c,mix((-9.5,-21,-12.5),(4.5,-15.5,-13.0),e),mix((0,0,.2),(-.3,0,.1),e),roll=math.radians(mix((-9,),(13,),e)[0]))
@shot('shut',.8)
def shut():
    P=product(); day(); c=camera(41); dial_to(P,.42); return lambda t: cellcam(c,t)
@shot('cells',3.0)
def cells():
    sc=M.sc; P=product(cells=True); world(s=.95); light((-16,-15,18),18,18,1100).visible_glossy=False; light((-19,-8,2),4,24,900); light((18,-6,3),4,24,900,(.8,.9,1)); c=camera(41); dial_to(P,.42); fills=[]
    pcb=mat('board',(.86,.91,.97),.2,.35,.4); bd=loft('board',[(outline(W-1.0,W-1.0,R-.4),.52),(outline(W-1.0,W-1.0,R-.4),.60)],pcb); bd.parent=P.root
    cop=mat('part',(.72,.80,.90),1,.3); rnd=random.Random(2)
    for i in range(46):
        x,z=rnd.uniform(-4.2,4.3),rnd.uniform(-4.3,4.3)
        if x<2.0 and z<4.2 and not(x>.2 and z>.2): continue
        w0,h0=rnd.choice([(.3,.5),(.7,.25),(.45,.45),(.9,.6)]); o=loft('part',[(outline(w0,h0,.06,4),.30),(outline(w0,h0,.06,4),.54)],cop if i%3 else pcb); o.location=(x,0,z); o.parent=P.root
    coil=loft('coil',[(circle(DR+.3),.10),(circle(DR+.3),.5),(circle(DR-.3),.5),(circle(DR-.3),.10)],mat('coil',(.75,.55,.42),1,.35),False,False); coil.location=(DX,0,DZ); coil.parent=P.root
    for j,(x,z,l) in enumerate(CELLS):                   # each cell lights from one end to the other in small bright squares
        m=mat(f'cell{j}',(.34,.46,.62),.75,.30,1.); t=m.node_tree; n=t.nodes; b=n['Principled BSDF']; tc=n.new('ShaderNodeTexCoord'); sn=n.new('ShaderNodeVectorMath'); sn.operation='SNAP'; sn.inputs[1].default_value=(.085,.085,.085); wn=n.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='4D'; big=n.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value=1.4
        sp=n.new('ShaderNodeSeparateXYZ'); fill=n.new('ShaderNodeValue'); lt=n.new('ShaderNodeMapRange'); lt.inputs[1].default_value=-.25; lt.inputs[2].default_value=.05; sub=n.new('ShaderNodeMath'); sub.operation='SUBTRACT'; edge=n.new('ShaderNodeMapRange'); edge.inputs[1].default_value=.9; edge.inputs[2].default_value=0
        pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=5; mul=n.new('ShaderNodeMath'); mul.operation='MULTIPLY'; ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=2.2; f2=n.new('ShaderNodeMath'); f2.operation='MULTIPLY'; e2=n.new('ShaderNodeMath'); e2.operation='POWER'; e2.inputs[1].default_value=3; tot=n.new('ShaderNodeMath'); tot.operation='MULTIPLY_ADD'; tot.inputs[1].default_value=1.5
        cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.0,.10,.42,1); cr.color_ramp.elements[1].color=(.55,.88,1,1); k=cr.color_ramp.elements.new(.45); k.color=(.03,.38,.95,1)
        L=t.links.new; L(tc.outputs['Object'],sn.inputs[0]); L(sn.outputs[0],wn.inputs['Vector']); L(tc.outputs['Object'],big.inputs['Vector']); L(tc.outputs['Object'],sp.inputs[0]); L(fill.outputs[0],sub.inputs[0]); L(sp.outputs[0],sub.inputs[1]); L(sub.outputs[0],lt.inputs[0]); L(sub.outputs[0],edge.inputs[0])
        L(wn.outputs[0],pw.inputs[0]); L(pw.outputs[0],mul.inputs[0]); L(big.outputs[0],mul.inputs[1]); L(mul.outputs[0],ad.inputs[0]); ad.inputs[2].default_value=.30; L(ad.outputs[0],cr.inputs[0]); L(edge.outputs[0],e2.inputs[0]); L(e2.outputs[0],tot.inputs[0]); L(ad.outputs[0],tot.inputs[2]); L(tot.outputs[0],f2.inputs[0]); L(lt.outputs[0],f2.inputs[1]); L(cr.outputs[0],b.inputs['Emission Color']); L(f2.outputs[0],b.inputs['Emission Strength'])
        r=.74; rg=[]
        for q in range(9): a=math.radians(90*q/8); rg.append((r-.22*(1-math.sin(a)),-l/2+.22*(1-math.cos(a))))
        rg+=[(r,l*(k/12-.5)) for k in range(1,12)]+[(a,-b_) for a,b_ in rg[:9][::-1]]
        o=loft('cell',[(circle(a,64),b_) for a,b_ in rg],m); o.data.transform(Matrix.Rotation(-math.pi/2,4,'Z')); o.location=(x,-.12,z); o.parent=P.root
        for e in(-1,1):
            q=loft('ring',[(circle(r+.02,64),-.05),(circle(r+.035,64),-.03),(circle(r+.035,64),.03),(circle(r+.02,64),.05)],P.shiny); q.data.transform(Matrix.Rotation(math.pi/2,4,'Z')); q.location=(x+e*(l/2-.42),-.12,z); q.parent=P.root
        fills.append((fill.outputs[0],wn.inputs['W'],l,j))
    def at(t):
        cellcam(c,t)
        for f,w,l,j in fills: u=(t-.50-j*.24)/.62; f.default_value=-l/2-.9+(l+2.2)*(u if u<0 else smooth(u)) if u>0 else -l; w.default_value=math.floor(t*9)*.37
    return at
@shot('close',3.4)
def close():
    P=product(); day(); c=camera(85); look(c,(0,-80,0),(0,0,-3.0)); dial_to(P,.42)
    def at(t):
        u=out(t/2.6,3); P.root.rotation_euler=(math.radians(-10-9*(1-u)+1.2*math.sin(t*1.6)),math.radians(-9+22*(1-u)),math.radians(-26*u+70*(1-u)+2*t)); P.root.location=(0,0,.4+7*(1-u)+.22*math.sin(t*1.7))
    return at
def run(name,fn,fs,o):
    M.scene(); at=fn(); sc=M.sc; bpy.context.view_layer.update()
    for f in fs:
        p=f'{o}/{f:04d}.png'
        if os.path.exists(p) and not os.environ.get('FORCE'): continue
        t=time.time(); at(f/M.FPS); sc.render.filepath=p; bpy.ops.render.render(write_still=True); print(name,f,round(time.time()-t,1),flush=True)
