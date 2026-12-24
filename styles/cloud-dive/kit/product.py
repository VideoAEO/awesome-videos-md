"""The made-up product, a flat square speaker with clouds printed on its glass, modelled and lit in Blender (Cycles, no downloads).
python3 product.py <shot> <outdir> [frames as 0,10,20 or a-b]     env: SPP samples, PCT size percent
Frames come out as RGBA over nothing; film.py adds the sky behind."""
import bpy,bmesh,sys,os,math,random
from mathutils import Vector,Matrix,Euler
HERE=os.path.dirname(os.path.abspath(__file__)); PRINT=os.environ.get('PRINT',HERE+'/print.png'); FONT=os.environ.get('FONT',HERE+'/Sora-SemiBold.ttf')
W=10.6; D=1.9; R=2.9; C=.20                 # width and height, depth, corner radius, chamfer (cm)
DX,DZ,DR=2.55,2.55,1.72                      # dial centre and radius
FPS=30; sc=None
def smooth(x): x=min(max(x,0),1); return x*x*(3-2*x)
def out(x,p=3): x=min(max(x,0),1); return 1-(1-x)**p
def mix(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
def outline(w,h,r,n=40,e=2.4):
    p=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); c,s=math.cos(a),math.sin(a); p.append((cx+r*math.copysign(abs(c)**(2/e),c),cy+r*math.copysign(abs(s)**(2/e),s)))
    return p
def circle(r,n=128): return [(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)]
def obj(me,mat):
    o=bpy.data.objects.new(me.name,me); sc.collection.objects.link(o); me.materials.append(mat); return o
def loft(name,rings,mat,cap0=True,cap1=True,smooth_all=True):
    bm=bmesh.new(); vs=[[bm.verts.new((x,y,z)) for x,z in o] for o,y in rings]; n=len(vs[0])
    for a,b in zip(vs,vs[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if cap0: bm.faces.new(vs[0])
    if cap1: bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return obj(me,mat)
def mat(name,col,metal=0,rough=.4,coat=0,trans=0,ior=1.45,emit=None,es=0,aniso=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value=(*col,1); b['Metallic'].default_value=metal; b['Roughness'].default_value=rough; b['Coat Weight'].default_value=coat; b['Coat Roughness'].default_value=.04; b['Transmission Weight'].default_value=trans; b['IOR'].default_value=ior; b['Anisotropic'].default_value=aniso
    if emit: b['Emission Color'].default_value=(*emit,1); b['Emission Strength'].default_value=es
    return m
def light(loc,sx,sy,power,col=(1,1,1),look=(0,0,0),parent=None):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=power; l.color=col
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.parent=parent; return o
def text(body,size,x,z,y,mt,align='LEFT',ext=.012):
    c=bpy.data.curves.new('t','FONT'); c.body=body; c.size=size; c.font=bpy.data.fonts.load(FONT); c.extrude=ext; c.align_x=align; c.resolution_u=12; c.space_character=1.04
    o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); c.materials.append(mt); o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); return o
def world(top=(.24,.44,.76),mid=(.62,.77,.92),low=(.88,.92,.97),s=1.0):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; n=t.nodes; g=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); mr=n.new('ShaderNodeMapRange'); cr=n.new('ShaderNodeValToRGB')
    mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; t.links.new(g.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],mr.inputs[0]); t.links.new(mr.outputs[0],cr.inputs[0])
    e=cr.color_ramp.elements; e[0].position=.30; e[0].color=(*low,1); e[1].position=.95; e[1].color=(*top,1); k=e.new(.55); k.color=(*mid,1)
    t.links.new(cr.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=s; return n['Background'].inputs[1]
def scene(spp=48):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=int(os.environ.get('SPP',spp)); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    c.max_bounces=8; c.transmission_bounces=8; c.transparent_max_bounces=12; c.caustics_reflective=False; c.caustics_refractive=False; c.film_transparent_glass=True; c.sample_clamp_indirect=4
    r.resolution_x=1280; r.resolution_y=720; r.resolution_percentage=int(os.environ.get('PCT',100)); r.film_transparent=True; r.use_persistent_data=True; r.fps=FPS; sc.view_settings.view_transform='Standard'
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.compression=10
class Product: pass
def product(clear=0.,cells=False):
    P=Product(); root=bpy.data.objects.new('root',None); sc.collection.objects.link(root); P.root=root; parts=[]
    alu=mat('alu',(.70,.77,.87),1,.27); n=alu.node_tree; no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=60; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.035; n.links.new(no.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
    shiny=mat('shiny',(.80,.87,.96),1,.09); dark=mat('dark',(.012,.016,.024),0,.45); chrome=mat('ink',(.20,.27,.38),1,.22)
    clr=mat('step',(.50,.70,.90),0,.22,1.); P.alu,P.shiny=alu,shiny
    if cells: alu=mat('clearframe',(.93,.97,1),0,.06,0,1,1.18)
    rg=[]
    for i in range(7):
        a=math.radians(90*i/6); k=C*(1-math.sin(a)); rg.append((outline(W-2*k,W-2*k,R-k),-D/2+C*(1-math.cos(a))))
    rg+=[(outline(W-.0,W-.0,R),-.5*D*.35),(outline(W-.0,W-.0,R),.5*D*.35)]+[(o,-y) for o,y in rg[::-1]]
    if cells:                                           # a hollow see-through frame
        inn=[(outline(W-.5,W-.5,R-.25),y) for y in(D/2-.02,-D/2+.02)]; f=loft('frame',rg+inn,alu,False,False); bm=bmesh.new(); bm.from_mesh(f.data); bm.verts.ensure_lookup_table(); m=len(rg[0][0]); a=[bm.verts[i] for i in range(m)]; b=[bm.verts[len(bm.verts)-m+i] for i in range(m)]
        for i in range(m): bm.faces.new((b[i],b[(i+1)%m],a[(i+1)%m],a[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(f.data); [setattr(p,'use_smooth',True) for p in f.data.polygons]
    else: f=loft('frame',rg,alu)
    parts.append(f)
    # front glass with the printed sky: a thin plate with a soft lip
    g=mat('sky',(1,1,1),0,.30,1.); t=g.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(PRINT); im.extension='EXTEND'; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(-math.pi/2,0,0); mp.inputs['Scale'].default_value=(1/W,)*3; mp.inputs['Location'].default_value=(.5,.5,0)
    t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],im.inputs[0]); t.links.new(im.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); P.sky=g; P.map=mp
    gi=C-.035; y0=-D/2
    if not cells:
        pl=loft('glass',[(outline(W-2*gi-.16,W-2*gi-.16,R-gi-.08),y0-.055),(outline(W-2*gi-.05,W-2*gi-.05,R-gi-.025),y0-.043),(outline(W-2*gi,W-2*gi,R-gi),y0-.015),(outline(W-2*gi,W-2*gi,R-gi),y0+.05)],g); parts.append(pl)
        parts.append(text('Cirravel',.92,-W/2+1.15,-W/2+1.18,y0-.060,chrome,ext=.006))
    else:
        pl=loft('glass',[(outline(W-2*gi-.1,W-2*gi-.1,R-gi-.05),y0-.05),(outline(W-2*gi,W-2*gi,R-gi),y0-.02),(outline(W-2*gi,W-2*gi,R-gi),y0+.03)],mat('clearglass',(.96,.985,1),0,.01,0,1,1.12)); parts.append(pl)
    # clear step, then the dial
    dg=bpy.data.objects.new('dialgrp',None); sc.collection.objects.link(dg); dg.location=(DX,y0-.05,DZ); parts.append(dg); P.dialgrp=dg
    st=loft('step',[(circle(DR+.52),-.20),(circle(DR+.60),-.17),(circle(DR+.62),-.13),(circle(DR+.62),.02)],clr); st.parent=dg
    if not cells: ud=loft('under',[(circle(DR+.57),-.0),(circle(DR+.57),.01)],g); ud.parent=None; ud.location=(0,0,0); bpy.data.objects.remove(ud)
    base=loft('base',[(circle(DR+.09),-.26),(circle(DR+.13),-.23),(circle(DR+.13),-.02)],shiny); base.parent=dg
    dial=bpy.data.objects.new('dial',None); sc.collection.objects.link(dial); dial.parent=dg; P.dial=dial
    N=360; kn=lambda r,d:[((r+d*(1 if i%4<2 else 0))*math.cos(2*math.pi*i/N),(r+d*(1 if i%4<2 else 0))*math.sin(2*math.pi*i/N)) for i in range(N)]
    top=mat('brushed',(.76,.82,.90),1,.25,0,aniso=.75); tn=top.node_tree; tg=tn.nodes.new('ShaderNodeTangent'); tg.direction_type='RADIAL'; tg.axis='Y'; tn.links.new(tg.outputs[0],tn.nodes['Principled BSDF'].inputs['Tangent'])
    sd=loft('knurl',[(kn(DR-.035,.0),-.80),(kn(DR-.02,.03),-.76),(kn(DR-.02,.03),-.30),(kn(DR-.05,0),-.26)],shiny,False,True); 
    for p in sd.data.polygons: p.use_smooth=False
    sd.parent=dial
    lip=loft('lip',[(circle(DR-.16,N),-.845),(circle(DR-.10,N),-.85),(circle(DR-.035,N),-.80)],shiny,False,False); lip.parent=dial
    cp=loft('cap',[(circle(.02,N),-.79)]+[(circle(DR*q,N),-.79-.0*q) for q in(.25,.5,.75)]+[(circle(DR-.18,N),-.80),(circle(DR-.16,N),-.845)],top,True,False); cp.parent=dial
    P.mark=mat('mark',(.2,.6,1),0,.3,emit=(.02,.17,1),es=1.7); mk=loft('mark',[(outline(.11,.52,.054,8),-.812),(outline(.11,.52,.054,8),-.78)],P.mark); mk.location=(0,0,DR-.55); mk.parent=dial
    P.ticks=[]
    for i in range(25):                                 # a ring of tiny lights round the dial that follow the turn
        a=math.radians(225-270*i/24); m=mat(f'tk{i}',(.80,.89,.97),0,.4,emit=(.02,.17,1),es=0); o=loft('tick',[(circle(.052,16),-.215),(circle(.052,16),-.19)],m); o.location=((DR+.36)*math.cos(a),0,(DR+.36)*math.sin(a)); o.parent=dg; P.ticks.append(m.node_tree.nodes['Principled BSDF'].inputs)
    if not cells:
        # back: a field of fine sound holes
        bk=loft('back',[(outline(W-2*gi,W-2*gi,R-gi),-y0-.03),(outline(W-2*gi,W-2*gi,R-gi),-y0+.02),(outline(W-2*gi-.12,W-2*gi-.12,R-gi-.06),-y0+.045)],mat('backm',(.70,.82,.95),.0,.42,.25)); parts.append(bk)
        bm=bmesh.new(); s=.33
        for i in range(-14,15):
            for j in range(-14,15):
                x,z=i*s+(j%2)*s/2,j*s*.88; q=math.hypot(x,z)
                if q<4.05:
                    r=.108*(1-.55*(q/4.05)**2); v=[bm.verts.new((x+r*math.cos(a*math.pi/6),-y0+.0465,z+r*math.sin(a*math.pi/6))) for a in range(12)]; bm.faces.new(v)
        me=bpy.data.meshes.new('holes'); bm.to_mesh(me); parts.append(obj(me,dark))
        # side: two keys, a port and mic holes
        for z,l in((1.6,1.5),(-.35,1.5)):
            o=loft('key',[(outline(.42,l,.20,14),-.07),(outline(.46,l+.04,.22,14),-.045),(outline(.46,l+.04,.22,14),.1)],shiny); o.rotation_euler=(0,0,math.pi/2); o.location=(W/2,0,z); parts.append(o)
            o=loft('gap',[(outline(.56,l+.14,.27,14),-.004),(outline(.56,l+.14,.27,14),.05)],dark); o.rotation_euler=(0,0,math.pi/2); o.location=(W/2,0,z); parts.append(o)
        for x in(-.30,.30):
            o=loft('mic',[(circle(.075,24),-.004),(circle(.075,24),.05)],dark); o.rotation_euler=(-math.pi/2,0,0); o.location=(x-1.4,0,W/2); parts.append(o)
    for o in parts: o.parent=root
    if cells: f.visible_shadow=pl.visible_shadow=False
    return P
def dial_to(P,v):
    """v 0..1: turn the dial and light the ring up to it"""
    P.dial.rotation_euler=(0,math.radians(-135+270*v),0)
    for i,b in enumerate(P.ticks): b['Emission Strength'].default_value=1.7*min(1,max(0,v*24-i+.6))
def camera(lens=70,fstop=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=900; c.clip_start=.05; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop
    return o
def look(o,p,t,roll=0,focus=None):
    o.location=p; d=Vector(t)-Vector(p); o.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
    if focus is not None: o.data.dof.focus_distance=(Vector(focus)-Vector(p)).length
def day(s=.80):
    """soft daylight: sky dome, one big sun panel, two cool strips that draw the edges"""
    b=world(s=s); light((-16,-15,18),18,18,2300,(1,.985,.965)).visible_glossy=False; light((-22,-10,16),9,16,700); light((18,-6,3),4,24,1300,(.80,.90,1)); light((-19,4,-2),4,24,1000,(.74,.87,1)); light((0,-8,-18),20,8,500,(.9,.95,1)); return b
SHOTS={}
def shot(name,secs):
    def w(f): SHOTS[name]=(f,secs); return f
    return w
@shot('land',2.5)
def land():
    P=product(); day(); win=light((-7,-24,15),3,14,330,look=(DX,-1.8,DZ)); c=camera(34); dial_to(P,.42)
    def at(t):
        win.data.energy=330*smooth((t-.45)/.6)          # the window light waits until the fade from cloud is over
        u=out(t/2.5,2.6); th=math.radians(8*(1-u)+22*u)
        d=1.5+(22-1.5)*(u**1.25); tx,tz=mix((-1.6,.5),(0,0),smooth(u*1.3)); a=math.radians(-74+74*u)
        look(c,(tx+d*math.sin(th)*.55,-D/2-d*math.cos(th),tz-d*math.sin(th)*.72),(tx,-D/2,tz),roll=math.radians(-52)*(1-u)+math.radians(14)*u)
    return at
@shot('turn',2.8)
def turn():
    P=product(); day(); win=light((-7,-24,15),3,14,330,look=(DX,-1.8,DZ)); c=camera(34); dial_to(P,.42)
    def at(t):                                           # starts in exactly the pose the landing ends in, so the two shots join without a cut
        u=smooth(t/2.8); u=.5*u+.5*smooth((t-.45)/1.7); P.root.rotation_euler=Euler((math.radians(6*u),math.radians(-10*u),math.radians(-192*u)),'XYZ'); P.root.location=(0,0,.35*math.sin(t*1.3)*smooth(t/.8))
        win.data.energy=330*(1-smooth(u*2.5)); th=math.radians(22*(1-u)); d=22+2.5*u; look(c,(d*math.sin(th)*.55,-D/2-d*math.cos(th),-d*math.sin(th)*.72),(0,-D/2*(1-u),0),roll=math.radians(14*(1-u)))
    return at
@shot('edge',2.4)
def edge():
    P=product(); b=world(); s=light((-6,-9,16),3.2,14,620,(1,1,1)); light((16,-10,6),6,20,560,(.8,.9,1)); light((-18,2,2),5,20,700,(.75,.88,1)); c=camera(80,4.0); dial_to(P,.42)
    def at(t):
        u=t/2.4; e=.35*u+.65*out(u,2.4); look(c,mix((-15.5,-6.5,8.5),(-11.5,-10.5,11.5),e),mix((-3.6,-.4,4.0),(-2.4,-.3,4.2),e),roll=math.radians(mix((-13,),(-5,),e)[0]),focus=(-3.9,-.9,4.1))
        s.location=mix((-14,-7,12),(6,-9,15),u); s.rotation_euler=(Vector((-3,-.5,4))-s.location).to_track_quat('-Z','Y').to_euler()
    return at
@shot('dial',2.8)
def dial():
    P=product(); day(); light((-.9,-16.5,13),2.2,9,120,look=(DX,-1.8,DZ)); c=camera(75,5.6)
    def at(t):
        u=t/2.8; e=.4*u+.6*out(u,2.2); k=0                       # the dial moves in clicks: a quick step, then a rest
        n=6; q=(t-.45)/.28; i=math.floor(min(max(q,0),n-1e-6)); k=(i+out(min(1,(min(max(q,0),n)-i)/.55),3))/n if q>0 else 0
        dial_to(P,.16+.66*k); look(c,mix((9.5,-10.5,-4.5),(5.2,-13.2,-5.4),e),mix((2.9,-1.2,2.5),(2.2,-1.1,2.45),e),roll=math.radians(18-9*e),focus=(DX-.2,-1.7,DZ-1.4))
    return at
if __name__=='__main__':
    import film_shots  # noqa: the water, cells and closing shots
    name,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); fn,secs=SHOTS[name]; n=round(secs*FPS); fs=range(n)
    if len(sys.argv)>3: a=sys.argv[3]; fs=[int(v) for v in a.split(',')] if '-' not in a else range(int(a.split('-')[0]),min(n,int(a.split('-')[1])+1))
    film_shots.run(name,fn,fs,o)
