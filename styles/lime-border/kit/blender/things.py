import sys; sys.path.insert(0,'kit/blender')
from lib import *
def lathe(prof,mat,n=64,loc=(0,0,0)):
    V=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; k=len(prof)
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.materials.append(mat); me.shade_smooth(); o=bpy.data.objects.new('l',me); o.location=loc; bpy.context.collection.objects.link(o); return o
def area(loc,look,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def world(c,s):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s
def wood(name,c=(.24,.12,.05)):
    m=M(name,c,.38); mp=m.n('Mapping'); mp.inputs['Scale'].default_value=(2,26,26); m.l(m.pos(),mp.inputs[0]); f=m.noise(mp.outputs[0],3,8,.65); m.col(m.ramp(f,[(.3,tuple(x*.4 for x in c)),(.55,c),(.75,tuple(x*1.6 for x in c))])); m.bump(f,.12,.002); return m.m
def bean(mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=1); o=bpy.context.object
    for v in o.data.vertices:
        x,y,z=v.co; z=z*.62 if z<0 else z*.34; 
        if z>0: z-=.34*math.exp(-((y-.10*math.sin(x*3))/.10)**2)*(1-abs(x)**6)
        v.co=(x*.0055,y*.0040,z*.0042)
    o.data.materials.append(mat); o.data.shade_smooth(); o.location=(9,9,9); return o
def lens_bg(blobs):
    for (x,y,z,r,c,e) in blobs:
        m=M('e',c,1); m.b.inputs['Emission Color'].default_value=(*c,1); m.b.inputs['Emission Strength'].default_value=e; bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z)); bpy.context.object.data.materials.append(m.m)
def beans(f):
    world((.10,.07,.05),.5); lens_bg([(-.10,.55,.20,.018,(1,.6,.25),7),(.03,.6,.25,.018,(1,.6,.25),7),(.13,.55,.17,.014,(1,.7,.4),5),(-.02,.62,.13,.012,(.7,.9,.2),4)]); area((.12,-.05,.22),(0,0,0),.10,2.2,(1,.86,.68)); area((-.2,.12,.12),(0,0,.0),.15,1.2,(.75,.85,1))
    m=M('bean',(.09,.035,.014),.46,Coat_Weight=.12,Coat_Roughness=.35); r=m.n('ObjectInfo').outputs['Random']; m.col(m.mul(m.ramp(r,[(0,(.022,.009,.004)),(1,(.075,.030,.012))]),m.ramp(m.noise(m.n('TexCoord').outputs['Object'],420,4),[(.3,g(.6)),(.7,g(1.2))]))); m.bump(m.noise(m.n('TexCoord').outputs['Object'],700,3),.2,.0004)
    b=bean(m.m); R=random.Random(3); H=lambda x,y:.034*math.exp(-(x*x+(y-.01)**2)/.0036)
    def put(x,y,z,rot): o=bpy.data.objects.new('b',b.data); o.location=(x,y,z); o.rotation_euler=rot; bpy.context.collection.objects.link(o); return o
    for i in range(5200): x,y=R.uniform(-.085,.085),R.uniform(-.09,.16); put(x,y,H(x,y)-R.uniform(0,.007),(R.gauss(0,.55)+(math.pi if R.random()<.45 else 0),R.gauss(0,.5),R.uniform(0,6.3)))
    for i in range(46):
        x0,y0=R.gauss(0,.010),R.gauss(.01,.008); t0=i/46*.9-.35; tt=f/30-t0; z=.24-.5*2.2*tt*tt-.12*tt if tt>0 else 9; 
        if z<H(x0,y0)+.004: z=H(x0,y0)+.003
        put(x0*(1+max(0,.12-z)*3),y0,z,(tt*9+i,tt*7+i*2,i))
    camera((.0,-.150,.105),(0,.008,.036),46,2.2,.165)
def cup(f):
    world((.35,.30,.26),.35); area((-.5,.35,.55),(0,0,.05),.45,9,(1,.93,.82)); area((.5,-.3,.35),(0,0,.04),.35,1.6,(.85,.92,1))
    box(-1.2,-.5,-.04,1.2,.42,0,wood('w')); box(-2,.9,-.5,2,.95,1.5,M('t',(.03,.055,.045),.3).m)
    lens_bg([(-.32,.75,.42,.035,(1,.62,.25),9),(.05,.8,.50,.035,(1,.62,.25),9),(.36,.75,.40,.035,(1,.62,.25),9)]); cyl((.27,.45,0),(.27,.45,.30),.06,M('st',(.7,.7,.72),.22,1).m); box(-.42,.40,0,-.16,.6,.33,M('st2',(.65,.66,.68),.25,1).m,.02)
    c=M('china',(.80,.78,.73),.12,Coat_Weight=.5).m; rim=M('rim',(.52,.60,.012),.25).m
    lathe([(0,.004),(.03,.004),(.034,.0),(.040,.0),(.052,.006),(.072,.012),(.076,.0145),(.0745,.0155),(.05,.0095),(.03,.0075),(0,.0075)],c)
    lathe([(0,.010),(.021,.008),(.024,.010),(.034,.022),(.041,.042),(.044,.064),(.0437,.0655),(.0420,.0655),(.0412,.064),(.0385,.044),(.030,.022),(0,.016)],c); lathe([(.0440,.0635),(.0442,.066),(.0418,.0662),(.0414,.0638)],rim)
    from math import pi
    bpy.ops.mesh.primitive_torus_add(major_radius=.0165,minor_radius=.0042,location=(.053,0,.042),rotation=(pi/2,0,0),major_segments=40); o=bpy.context.object; o.data.materials.append(c); o.data.shade_smooth()
    k=M('cof',(.1,.04,.015),.16); p=k.pos(); n=k.noise(p,38,6,.7); w=k.n('TexWave',i_Scale=14,i_Distortion=9,i_Detail=3); w.wave_type='RINGS'; k.l(p,w.inputs[0]); k.col(k.ramp(w.outputs['Fac'],[(.1,(.10,.038,.012)),(.5,(.26,.115,.035)),(.95,(.46,.25,.09))])); 
    d=.0575; lathe([(0,d),(.0403,d),(.0406,d+.0006)],k.m)
    # a poured thread of coffee lands in the cup
    r=M('pour',(.05,.018,.006),.08); cyl((-.008,.004,d),(-.0085,.004,.32),.0019+.0003*math.sin(f*1.3),r.m,.0026); lathe([(.004+.0012*((f*.35)%6),d+.0007),(.0052+.0012*((f*.35)%6),d+.0015),(.0066+.0012*((f*.35)%6),d+.0006)],k.m,48,(-.008,.004,0))
    camera((.03,-.235,.165),(.002,.0,.052),50,2.4,.262)
def carton(f):
    world((.8,.85,.9),.45); area((-.6,-.4,.8),(0,0,.1),.5,11,(1,.97,.92)); area((.6,-.2,.3),(0,0,.1),.3,2,(.8,.9,1))
    box(-3,-.6,-.03,3,1.2,0,M('ct',(.62,.64,.62),.12).m); t=brick('tile',(.52,.60,.58),(.46,.55,.53),(.7,.7,.68),.15,.075,.003,.1); box(-3,.75,0,3,.8,2,t)
    w=M('ct1',(.80,.77,.69),.45).m; dk=M('ink',(.015,.02,.02),.5).m; lm=M('lm',(.55,.63,.01),.45).m; wh=M('cap',(.75,.74,.7),.3).m
    def ct(x,y,r,face):
        P=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(P); n=len(bpy.data.objects); a=set(bpy.data.objects)
        s=.045; h=.17; box(-s,-s,0,s,s,h,w,.0025); box(-s-.0003,-s-.0003,.0,s+.0003,s+.0003,.05,lm,.0025)
        V=[(-s,-s,h),(s,-s,h),(s,s,h),(-s,s,h),(-s,0,h+.045),(s,0,h+.045)]; me=bpy.data.meshes.new('g'); me.from_pydata(V,[],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)]); me.materials.append(w); q=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(q)
        box(-s,-.002,h+.043,s,.002,h+.066,w,.001); cyl((0,-.026,h+.016),(0,-.038,h+.027),.012,wh).data.shade_flat()
        text('oat',(0,-s-.0006,.112),.052,dk,ext=.0002); text('one litre',(0,-s-.0006,.078),.0105,dk,ext=.0002,font='inter-600')
        for o in set(bpy.data.objects)-a: o.parent=P
        P.location=(x,y,0); P.rotation_euler=(0,0,r)
    e=1-(1-min(1,f/9))**3; ct(-.0,-.02+(1-e)*-.10,.30+(1-e)*.5,1); ct(-.12,.13,.1,1); ct(.13,.17,-.25,1); ct(.02,.34,.2,1); ct(-.25,.36,-.1,1); ct(.27,.4,.3,1)
    camera((.02,-.50,.17),(.005,.0,.115),46,2.2,.45)
if __name__=='__main__':
    n,q,spp,a,b=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
    import os; os.makedirs(f'out/{n}',exist_ok=True)
    for f in range(a,b):
        reset(int(720*q),int(1280*q),spp,.3); globals()[n](f); render(f'out/{n}/{f:04d}.jpg')
