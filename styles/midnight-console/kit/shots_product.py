"""Product shots: python shots_product.py <shot> <frames a:b:step> <outdir> [samples] [scale%]"""
from lib import *
import lib
PL=(26,19)     # half size is /2: glowing plinth under the device
def plinth(strength=1.0):
    p=slab('pl',44,32,-3.2,0,.5,.25,M('white'),None,6,4)
    e=emit('glow',(.93,.95,1),strength)
    t=slab('plt',43.2,31.2,-.02,.004,.4,.002,None,None,6,1); 
    m=mat('pltop',(.9,.9,.92),0,.22,.5,emit=(.95,.96,1),es=strength); t.data.materials.append(m); return p,t,m
def backrings():
    for k,r in enumerate((26,34,43)):
        o=ring(f'br{k}',[(r,-1),(r,1),(r+.5,1),(r+.5,-1)],mat(f'brm{k}',(.05,.055,.07),1,.35),160); o.location=(0,46+k*8,8); o.rotation_euler=(math.radians(90),0,0)
def shot_reveal(n=57):
    lib.device(); plinth(.75); cam=camera(50); 
    k=area((-26,10,20),(-4,0,5),(10,16),5200,(.86,.92,1)); area((30,22,14),(4,0,5),(4,22),2600,(.75,.85,1))
    def f(t):
        u=outc(t/1.8,2.6); a=math.radians(lerp(80,27,u)); d=lerp(58,72,u); az=math.radians(lerp(-7,-24,u))
        aim(cam,(d*math.cos(a)*math.sin(az),-d*math.cos(a)*math.cos(az),d*math.sin(a)),(0,0,lerp(2,1,u)),roll=lerp(-3,0,u))
        k.location=(lerp(-30,-10,t/1.9),10,20)
    bake(n,f,[(cam,('location','rotation_quaternion')),(k,('location',))])
def shot_vent(n=48):
    """Raking close-up along the vent slots: one strip of light runs down the row, the far end stays dark."""
    lib.device(); cam=camera(62,1.0); cam.data.dof.aperture_fstop=1.4
    h=M('hole').node_tree.nodes['Principled BSDF'].inputs; h['Base Color'].default_value=(.10,.12,.17,1); h['Metallic'].default_value=1; h['Roughness'].default_value=.35
    k=area((-6,-13,7),(4,-7.5,2),(1.0,7),520,(.80,.88,1)); area((22,-8.6,3),(6,-7.5,2),(1.2,5),520,(.72,.82,1)); area((17,-15,1.2),(4,-7.4,2),(.8,3),420,(.80,.88,1))
    def f(t):
        u=t/1.6; aim(cam,lerp((11.0,-10.4,3.3),(10.2,-10.8,2.9),u),lerp((5.2,-7.5,2.2),(4.7,-7.5,2.15),u),roll=lerp(-9,-5,u),focus=lerp((6.9,-7.5,2.1),(5.6,-7.5,2.1),u))
        k.location=(lerp(-7,7,u),-13,7)
    bake(n,f,[(cam,('location','rotation_quaternion')),(cam.data.dof,('focus_distance',)),(k,('location',))])
def shot_edge(n=66):
    """Macro along the lens corner: one light slides over the metal."""
    d=lib.device(); cam=camera(80,1.2)
    k=area((-30,-16,14),(-8,-7,4),(3,16),4200,(.80,.88,1)); r=area((10,-22,26),(-6,-6,4),(26,3),1700,(.72,.82,1)); q=area((-14,-40,3),(-6,-7,3),(3,12),900,(.9,.95,1))
    def f(t):
        u=t/2.2; aim(cam,lerp((-19,-23,10.8),(-16.2,-24.6,9.6),u),lerp((-6.2,-7.2,3.3),(-6.0,-7.4,3.2),u),roll=lerp(-12,-9,u),focus=(-6.6,-7.5,3.4))
        k.location=(lerp(-36,-16,u),-18,lerp(8,18,u)); q.location=(lerp(-20,0,u),-40,lerp(-2,10,u))
    bake(n,f,[(cam,('location','rotation_quaternion')),(cam.data.dof,('focus_distance',)),(k,('location',)),(q,('location',))])
def shot_lid(n=66):
    lib.device(); cam=camera(70,2.0); k=area((2,20,16),(3,4,5),(18,4),900,(.72,.82,1)); q=area((-12,26,9),(4,0,5),(3,10),700,(.85,.92,1))
    def f(t):
        u=outc(t/2.2,1.6); aim(cam,lerp((-3,-15,17),(1.6,-15.5,18.5),u),lerp((3.4,-.6,5),(4.0,-.2,5),u),roll=lerp(14,3,u),focus=(4.2,0,5.05))
        q.location=(lerp(-20,2,u),26,lerp(6,12,u))
    bake(n,f,[(cam,('location','rotation_quaternion')),(cam.data.dof,('focus_distance',)),(q,('location',))])
def shot_front(n=165):
    """Front of the device on the plinth. From 3.6 s the lens lights up."""
    d=lib.device(); p,t_,pm=plinth(.62); backrings(); cam=camera(50)
    L=bpy.data.objects[d['lens']]; gl=bpy.data.objects['gl']; g=gl.data.materials[0].node_tree.nodes['Principled BSDF'].inputs
    g['Emission Color'].default_value=(.82,.90,1,1)
    k=area((-34,-16,22),(-4,-6,3),(8,18),5200,(.82,.90,1)); area((0,44,26),(0,46,8),(50,4),2400,(.7,.8,1)); area((36,4,16),(8,0,4),(4,20),3200,(.75,.85,1))
    pe=pm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    sp=bpy.data.lights.new('sp','SPOT'); sp.spot_size=math.radians(56); sp.spot_blend=.6; so=link(bpy.data.objects.new('sp',sp)); so.location=(-5.6,-7.9,2.75); so.rotation_euler=(math.radians(82),0,0); sp.color=(.85,.92,1)
    def f(t):
        u=t/5.5; w=outc(t/1.0,3); aim(cam,(lerp(3,-7,u),lerp(-28,-44,w)-2*u,lerp(6,8.2,w)),(lerp(-3.5,0,w),0,lerp(3.0,4.6,w)))
        on=0
        if t>3.55: on=1 if t>3.86 else (0.7 if int((t-3.55)*30)%4<2 else .08)
        g['Emission Strength'].default_value=on*3; sp.energy=on*9000; pe.default_value=.62*(1-.93*ease((t-3.3)/.4)); k.data.energy=5200*(1-.75*ease((t-3.3)/.4))
    f(0)
    for fr in range(-1,n+1):
        f(fr/FPS); cam.keyframe_insert('location',frame=fr); cam.keyframe_insert('rotation_quaternion',frame=fr); g['Emission Strength'].keyframe_insert('default_value',frame=fr); sp.keyframe_insert('energy',frame=fr); pe.keyframe_insert('default_value',frame=fr); k.data.keyframe_insert('energy',frame=fr)
def leaf(R,w,span,slope,m):
    """One iris leaf: a flat arc that climbs a little along its length, so neighbours never touch."""
    n=60; v=[]
    for z in (0,-.03):
        for j in range(n+1):
            q=j/n; a=math.radians(span*q); e=min(1,min(q,1-q)*9)**.5; h=w/2*(.35+.65*e)
            for r in (R-h,R+h): v.append((r*math.cos(a)-R,r*math.sin(a),slope*q*span/150+z+(-.16 if r>R else .10)*h/1.27))
    N=2*(n+1); f=[]
    for j in range(n):
        k=2*j; f+=[(k,k+1,k+3,k+2),(k+N,k+2+N,k+3+N,k+1+N),(k,k+2,k+2+N,k+N),(k+1,k+1+N,k+3+N,k+3)]
    f+=[(0,N,N+1,1),(N-2,N-1,2*N-1,2*N-2)]
    return mesh('leaf',v,f,m,25)
def shot_iris(n=150):
    """Lens iris seen dead on: dark steel leaves with rim light, opening at 3.15 s onto the lit glass."""
    cam=camera(60,2.2); bm=mat('leafm',(.34,.36,.41),1,.3); NB=13; R=5.75; blades=[]; root=empty('iris')
    for k in range(NB):
        piv=empty(f'p{k}',root); a=2*math.pi*k/NB; piv.location=(R*math.cos(a),R*math.sin(a),0)
        o=leaf(R,2.55,158,.85,bm); o.parent=piv; blades.append((piv,a))
    ring('r1',[(4.45,-.6),(4.45,1.0),(4.6,1.15),(5.7,1.15),(5.85,1.0),(5.85,-.6)],M('bodydark'),200)
    ring('r0',[(5.6,.2),(5.6,1.0),(7.3,1.0),(7.3,.2)],M('bodydark'),200)
    ring('r2',[(6.2,-.6),(6.2,1.25),(6.35,1.4),(6.6,1.4),(6.7,1.3),(6.7,-.6)],M('body'),200)
    for k in range(3): ring(f'rr{k}',[(7.2+k*.7,-.6),(7.2+k*.7,1.7+k*.35),(7.35+k*.7,1.8+k*.35),(7.5+k*.7,1.7+k*.35),(7.5+k*.7,-.6)],M('bodydark'),200)
    # glass behind
    gm=mat('gm',(.004,.006,.012),0,.03,.9,coat=1); cg=cyl('g',4.9,-3.2,-2.6,gm,.3,128)
    tt=gm.node_tree; co=tt.nodes.new('ShaderNodeTexCoord'); ln=tt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; ml=tt.nodes.new('ShaderNodeVectorMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=(1,1,0); cr=tt.nodes.new('ShaderNodeValToRGB'); mr=tt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=4.9
    tt.links.new(co.outputs['Object'],ml.inputs[0]); tt.links.new(ml.outputs[0],ln.inputs[0]); tt.links.new(ln.outputs['Value'],mr.inputs['Value']); tt.links.new(mr.outputs[0],cr.inputs[0])
    e=cr.color_ramp.elements; e[0].color=(1,1,1,1); e[1].position=1; e[1].color=(.004,.007,.016,1)
    for ps,c in ((.10,(1,1,1)),(.2,(.42,.50,.66)),(.5,(.075,.10,.17))): n_=cr.color_ramp.elements.new(ps); n_.color=(*c,1)
    gi=gm.node_tree.nodes['Principled BSDF'].inputs; tt.links.new(cr.outputs[0],gi['Emission Color'])
    for k in range(4): ring(f'gb{k}',[(4.7-k*.8,-2.5),(4.7-k*.8,-2.3),(4.55-k*.8,-2.3),(4.55-k*.8,-2.5)],M('steel'),160)
    a1=area((-13,-12,5),(-1,-1,0),(1.6,14),5200,(.86,.92,1)); a2=area((5,15,5),(1,1,0),(9,1.2),2400,(.75,.85,1)); k1=area((-9,-7,27),(0,0,0),(5,9),850,(.86,.92,1)); k2=area((9,9,26),(0,0,0),(1.6,9),320,(.75,.85,1)); a3=area((15,3,2.5),(0,0,0),(1.5,10),1100,(.9,.95,1))
    def f(t):
        o=outc((t-3.15)/.85,3.2); s=math.radians(2.2*math.sin(t*1.3))*(1-o)
        for piv,a in blades: piv.rotation_euler=(0,0,a+math.radians(lerp(40.5,0,o))+s)
        root.rotation_euler=(0,0,math.radians(-9*t-14*o))
        z=lerp(25,33,outc(t/3.4,2))-3*o; aim(cam,(lerp(-1.5,.4,t/5),lerp(-.8,.2,t/5),z),(0,0,0),focus=z-.2)
        b=ease(t/1.1); a1.data.energy=5200*b; k1.data.energy=850*ease((t-.35)/1.6); k2.data.energy=320*ease((t-.8)/1.6); a2.data.energy=2400*ease((t-.5)/1.2); a3.data.energy=1100*ease((t-1)/1.5)
        a1.location=(-13+5*t/5,-12+3*math.sin(t),5); e=ease((t-3.3)/.7); gi['Emission Strength'].default_value=e*(1.4+.5*ease((t-4.2)/.6)*2)
    for fr in range(-1,n+1):
        f(fr/FPS)
        for o,ps in [(p,('rotation_euler',)) for p,_ in blades]+[(root,('rotation_euler',)),(cam,('location','rotation_quaternion')),(a1,('location',))]:
            for q in ps: o.keyframe_insert(q,frame=fr)
        for l in (a1,a2,a3,k1,k2): l.data.keyframe_insert('energy',frame=fr)
        cam.data.dof.keyframe_insert('focus_distance',frame=fr); gi['Emission Strength'].keyframe_insert('default_value',frame=fr)
SHOTS={k[5:]:v for k,v in globals().items() if k.startswith('shot_')}
if __name__=='__main__':
    shot,fr,out=sys.argv[1:4]; sm=int(sys.argv[4]) if len(sys.argv)>4 else 32; pc=int(sys.argv[5]) if len(sys.argv)>5 else 100
    s=reset(sm); s.render.resolution_percentage=pc; SHOTS[shot]()
    if ':' in fr: a=[int(x) for x in fr.split(':')]; frames=range(*a)
    else: frames=[int(x) for x in fr.split(',')]
    render(shot,frames,out)
