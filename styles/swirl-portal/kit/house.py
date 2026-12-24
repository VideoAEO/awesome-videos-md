"""One locked scene, five looks. python house.py <look> <first> <last> <outdir> [samples] [scale%]
looks: real snow paper neon clay (ink is drawn from the real scene's depth and normals by ink.py)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3 import *
look,F0,F1,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; smp=int(sys.argv[5]) if len(sys.argv)>5 else 40; pct=int(sys.argv[6]) if len(sys.argv)>6 else 100
STEP=int(os.environ.get('STEP',1)); S=reset(samples=smp); S.render.resolution_percentage=pct; os.makedirs(out,exist_ok=True); random.seed(4)
R,SN,P,NE,C,INK=[look==k for k in('real','snow','paper','neon','clay','ink')]
H=hexc
# ---------- materials ----------
def snowy(m,amount=.55):
    """white on everything that faces up"""
    t=m.node_tree; b=t.nodes['Principled BSDF']; g=N(t,'ShaderNodeNewGeometry'); s=N(t,'ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Normal'],s.inputs[0])
    no=N(t,'ShaderNodeTexNoise',Scale=2.2,Detail=5); ad=N(t,'ShaderNodeMath'); ad.inputs[1].default_value=-.5; t.links.new(no.outputs[0],ad.inputs[0]); mu=N(t,'ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; t.links.new(ad.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=.9; t.links.new(s.outputs[2],mu.inputs[2])
    r=ramp(t,[(amount-.12,(0,0,0)),(amount+.08,(1,1,1))]); t.links.new(mu.outputs[0],r.inputs[0]); mx=N(t,'ShaderNodeMixRGB'); t.links.new(r.outputs[0],mx.inputs[0]); i=b.inputs['Base Color']
    if i.is_linked: t.links.new(i.links[0].from_socket,mx.inputs[1])
    else: mx.inputs[1].default_value=i.default_value
    mx.inputs[2].default_value=(.86,.92,1,1); t.links.new(mx.outputs[0],i); return m
def M(name,col,rough=.7,**k):
    if P: return mat(name,H(PAP.get(name,'#F3EEE4')),.95,bump=(38,.12,8,.02))
    if NE: return mat(name,(.004,.004,.009),.35)
    if C: return mat(name,H(CLA.get(name,'#E8DFD0')),.62,bump=(5.5,.55,3,.07),Subsurface_Weight=.12)
    m=mat(name,H(col),rough,**k); return snowy(m) if SN else m
PAP=dict(rock='#4E5B7A',white='#FBF7EE',red='#F2604B',roof='#3C4568',wall='#FFE7C2',dark='#2C3353',wood='#C98B5E',sail='#FFFFFF',grass='#7FA98A',gull='#FFFFFF',door='#F7B53C')
CLA=dict(rock='#8C7BD8',white='#FFF3E2',red='#FF5A4F',roof='#2FA7A0',wall='#FFD27A',dark='#4B3B8F',wood='#B5703F',sail='#FFF3E2',grass='#57C08A',gull='#FFFFFF',door='#FF8A3C')
rock=M('rock','#3B3A3E',.85,bump=(2.6,1,14,.45))
if R or SN or INK:
    t=rock.node_tree; n=N(t,'ShaderNodeTexNoise',Scale=.9,Detail=10,Roughness=.65); tc=N(t,'ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs[0]); r=ramp(t,[(.3,H('#1C1D22')),(.52,H('#4B4844')),(.72,H('#7A7064'))]); t.links.new(n.outputs[0],r.inputs[0])
    i=t.nodes['Principled BSDF'].inputs['Base Color']
    if SN: t.links.new(r.outputs[0],[l for l in t.links if l.to_socket==i][0].from_node.inputs[1])
    else: t.links.new(r.outputs[0],i)
white=M('white','#E9E4DA',.55,bump=(14,.12)); red=M('red','#A5251E',.45,bump=(14,.12)); roof=M('roof','#39424C',.6); wall=M('wall','#D9D2C4',.8,bump=(10,.2)); dark=M('dark','#14161B',.4); wood=M('wood','#5F432C',.8); sail=M('sail','#EDE6D8',.9); gullm=M('gull','#E8EAEE',.8); door=M('door','#2C5A6B',.6)
WARM=H('#FFB45C'); lit=mat('lit',WARM,emit=9 if not NE else 0) if not (P or C) else mat('lit',H('#FFC54A'),.9,emit=.7)
glass=mat('glass',H('#FFE2A8'),emit=22 if not (P or C) else 1.2)
if INK: S.render.film_transparent=False
# ---------- island (height field) ----------
def isl(x,y):
    r=math.hypot(x*.86,y*1.05)+.9*fbm(x*.32,y*.32,2,3)
    top=1.9+.35*fbm(x*.5,y*.5,7,4); e=max(0,min(1,(5.2-r)/1.7)); e=e*e*(3-2*e)
    h=-1.2+(top+1.2)*e; k=mn.voronoi(Vector((x*.75,y*.75,h*.5)))[0]; h+= (k[1]-k[0])*1.05*(1-e)*min(1,e*6+.25)+(.5*abs(fbm(x*1.3,y*1.3,3,6))+.62*(mn.ridged_multi_fractal(Vector((x*.9,y*.9,1.5)),.9,2.1,6,1.0,2.0)-1.0)*min(1,e*5))*(1-.9*e)
    f=max(0,1-math.hypot(x,y-.2)/2.1); f=min(1,f*3); return h*(1-f)+2.05*f
if C or P: 
    L=[]          # stacked slabs instead of rock
    for i in range(7):
        rr=5.6-i*.52; pts=[]; 
        for j in range(72):
            an=2*math.pi*j/72; q=rr*(1+.14*fbm(math.cos(an)*1.4+i*.35,math.sin(an)*1.4,i*.3,3)); pts.append((q*math.cos(an)/.9,q*math.sin(an)/1.05))
        z0=-.55+i*.38; v=[(x,y,z0) for x,y in pts]+[(x,y,z0+(.36 if C else .3)) for x,y in pts]; n=72; f=[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]+[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))]
        base=H('#3E4A6E') if P else H('#6E5CC4'); topc=H('#8FB79A') if P else H('#57C08A'); w=i/6; col=[base[k]*(1-w)+(H('#8D97B8') if P else H('#B4A6F0'))[k]*w for k in range(3)]
        if i==6: col=topc
        mm=mat(f'slab{i}',col,.95 if P else .6,bump=(38,.12,8,.02) if P else (4,.6,3,.09)); o=mesh(f'slab{i}',v,f,mm)
        bv=o.modifiers.new('b','BEVEL'); bv.width=.14 if C else .012; bv.segments=5; bv.limit_method='ANGLE'
        if C:
            for p in o.data.polygons:p.use_smooth=True
    top=2.05
else:
    n=420 if not NE else 46; g=np.linspace(-7.2,7.2,n); v=[(x,y,isl(x,y)) for y in g for x in g]; f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
    f=[q for q in f if max(v[k][2] for k in q)>-.9]; island=mesh('island',v,f,rock,not NE); top=2.05
# ---------- tower ----------
def prof(z): return .98-.40*(z/6.4)**.85
z0=top-.1; bands=[(0,1.3,white),(1.3,2.6,red),(2.6,3.9,white),(3.9,5.2,red),(5.2,6.4,white)]
for i,(q,w,m) in enumerate(bands): lathe(f'band{i}',[(prof(z),z0+z) for z in np.linspace(q,w,8)],m,72 if not NE else 16)
lathe('foot',[(0,z0+.28),(1.16,z0+.28),(1.24,z0+.2),(1.24,z0-.5)],dark,64 if not NE else 16)
T=z0+6.4; lathe('gallery',[(.5,T-.28),(.92,T-.02),(1.0,T),(1.0,T+.1),(0,T+.1)],dark,64 if not NE else 16)
for i in range(18):
    an=2*math.pi*i/18; tube('post',[(.94*math.cos(an),.94*math.sin(an),T+.1),(.94*math.cos(an),.94*math.sin(an),T+.55)],.016 if not(P or C) else .035,dark if not C else white)
for zz in(.33,.55): tube('rail',[(.94*math.cos(q),.94*math.sin(q),T+zz) for q in np.linspace(0,2*math.pi,49)[:-1]],.016 if not(P or C) else .03,dark if not C else white,True)
lathe('lantern',[(.42,T+.1),(.42,T+.95)],glass if not NE else dark,32 if not NE else 10)
for i in range(8):
    an=2*math.pi*(i+.5)/8; tube('mull',[(.45*math.cos(an),.45*math.sin(an),T+.1),(.45*math.cos(an),.45*math.sin(an),T+.95)],.025,dark)
lathe('dome',[(.62,T+.93),(.6,T+1.0),(.47,T+1.2),(.25,T+1.38),(.07,T+1.46),(.05,T+1.75),(0,T+1.78)],red,48 if not NE else 12)
ball('fin',.075,(0,0,T+1.8),dark)
wins=[(-.30,1.75),(.22,3.25),(-.15,4.7)]
for an,z in wins:
    r=prof(z); box('win',(.2,.12,.42),((r+.01)*math.sin(an),-(r+.01)*math.cos(an),z0+z),lit if not NE else dark,.03,rot=(0,0,an)); box('sill',(.3,.16,.05),((r+.03)*math.sin(an),-(r+.03)*math.cos(an),z0+z-.25),white,.01,rot=(0,0,an))
box('door',(.46,.2,.95),(.0,-(prof(.4)+.05),z0+.62),door,.05); box('lintel',(.66,.26,.09),(0,-(prof(.4)+.05),z0+1.14),white,.02)
# ---------- cottage ----------
cx,cy,cr=2.15,.35,.22
def hut(dx,dy,dz): c,s=math.cos(cr),math.sin(cr); return (cx+dx*c-dy*s,cy+dx*s+dy*c,top-.12+dz)
box('cot',(1.9,1.25,1.15),hut(0,0,.55),wall,.02,rot=(0,0,cr))
def tri(x):  return [hut(x,-.74,1.06),hut(x,.74,1.06),hut(x,0,1.86)]
for s in(-1,1):
    q=[hut(-1.06,s*.80,1.02),hut(1.06,s*.80,1.02),hut(1.06,0,1.9),hut(-1.06,0,1.9)]; o=mesh('roof',q,[(0,1,2,3)],roof); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.09
v=tri(-.94)+tri(.94); mesh('gable',v,[(0,1,2),(3,5,4)],wall)
box('chim',(.26,.26,.7),hut(.55,.1,1.95),red if (P or C) else rock,.02,rot=(0,0,cr))
for dx in(-.5,.5): box('cw',(.32,.06,.4),hut(dx,-.63,.62),lit if not NE else dark,.02,rot=(0,0,cr)); box('cs',(.42,.1,.05),hut(dx,-.65,.39),white,.01,rot=(0,0,cr))
box('cd',(.34,.08,.75),hut(0,-.63,.42),door,.02,rot=(0,0,cr))
for i in range(9):
    x=-2.9+i*.24; box('fence',(.07,.05,.42),(x,-1.0-.05*i,top+.12),white,.012)
for z in(.05,.22): box('fr',(2.1,.03,.05),(-1.94,-1.2,top+z),white,.01,rot=(0,0,-.205))
# steps down to a small jetty
for i in range(9): box('step',(.8,.3,.12),(-.2-.10*i,-2.05-.34*i,top-.18-.235*i),dark if P or C else wood,.02,rot=(0,0,-.2))
box('jetty',(.9,2.2,.1),(-1.3,-6.0,.14),wood,.02,rot=(0,0,-.2))
# ---------- boat ----------
def boat(x,y,s,rz):
    e=bpy.data.objects.new('boat',None); bpy.context.scene.collection.objects.link(e); v=[];f=[]; n=9
    for i in range(n):
        u=i/(n-1)*2-1; w=.34*(1-abs(u)**2.6)+.01; v+=[(u*1.05,-w,.32+.1*u*u),(u*.9,0,-.12),(u*1.05,w,.32+.1*u*u)]
    for i in range(n-1): k=i*3; f+=[(k,k+3,k+4,k+1),(k+1,k+4,k+5,k+2),(k+2,k+5,k+3,k)]
    os_=[mesh('hull',v,f,red,True),tube('mast',[(0,0,.2),(0,0,2.5)],.03,wood),mesh('sl',[(.05,0,.5),(1.0,.12,.55),(.05,.0,2.4),(.4,.2,1.2)],[(0,1,3),(1,2,3),(0,3,2)],sail),mesh('jib',[(-.08,0,.5),(-.95,.1,.5),(-.05,0,2.1)],[(0,1,2)],red if C else sail)]
    for o in os_: o.parent=e
    e.location=(x,y,0); e.scale=(s,)*3; e.rotation_euler=(0,0,rz); return e
bt=boat(-5.6,5.2,1.0,.35)
# ---------- gulls ----------
gu=[]
for i in range(9):
    e=mesh('gull',[(0,-.28,0),(0,.3,0),(-.95,.12,.0),(.95,.12,0),(-.45,-.02,.12),(.45,-.02,.12)],[(0,1,4),(4,1,2),(0,4,2),(0,5,1),(5,3,1),(0,3,5)],gullm); an=random.uniform(.2,2.9); r=random.uniform(3,5.2)
    e.location=(r*math.cos(an)*1.1-.3,random.uniform(-1,3),6.3+random.uniform(-1.6,2.0)); s=random.uniform(.22,.40); e.scale=(s,s,s); e.rotation_euler=(.5,random.uniform(-.3,.3),random.uniform(-.7,.7)); gu.append((e,random.random()*6))
# ---------- sea and sky ----------
seaW=None; beams=[]
if P:
    world_flat(H('#F6C9B2'),.9); blues=['#1F4E8C','#2C66AB','#3F82C6','#66A5DD','#98C8EC']
    for i in range(9):          # strips of cut paper, near to far
        y=-9.0+i*2.35; col=blues[min(4,i//2)]; v=[];n=260
        for k in range(n): x=-22+44*k/(n-1); ph=x*1.45+i*1.7; zz=.34*abs(math.sin(ph))**.7+.10-.02*i; v+=[(x,y,-1.6),(x,y,zz)]
        o=mesh('wave',v,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(n-1)],mat('wv%d'%i,H(col),.95,bump=(38,.12,8,.02))); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.09; o['i']=i
    box('sky',(90,.1,50),(0,26,10),mat('skyp',H('#FBD7BE'),1,bump=(20,.1,8,.03)))
    lathe('sund',[(0,.0),(4.2,.0),(4.2,.3),(0,.3)],mat('sunp',H('#FF8A5C'),.95),96,smooth=False).matrix_world=__import__('mathutils').Matrix.Translation((0,24,7.6))@__import__('mathutils').Matrix.Rotation(math.pi/2,4,'X')
    for x,y,z,s in((-9,20,10.5,1.5),(9.5,19,12.2,1.8),(-3.8,21,14.6,1.0),(6.2,18,5.2,1.2),(-11,17,4.6,1.4)):
        for dx,dz,r in((-1.1,0,.6),(0,.28,.95),(1.05,.02,.7),(.1,-.25,.8)):
            o=lathe('cl',[(0,0),(r*s,0),(r*s,.18),(0,.18)],mat('clp',H('#FFF8EE'),.95),48,smooth=False); o.rotation_euler=(math.pi/2,0,0); o.location=(x+dx*s,y+dx*.05,z+dz*s); o.visible_shadow=False
elif NE:
    world_flat((.0006,.0007,.003),1)
    n=70; g1=np.linspace(-34,34,n); g2=np.linspace(-9,60,n); v=[(x,y,.12*math.sin(x*1.1+y*.7)+.09*math.sin(x*.6-y*1.3)) for y in g2 for x in g1]; sea=mesh('sea',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('blk',(.003,.003,.012),.12))
elif C:
    world_flat(H('#8FD3FF'),.75); random.seed(2); cols=[mat('sb%d'%i,H(c),.5,bump=(3,.5,3,.08),Subsurface_Weight=.1) for i,c in enumerate(('#1E78E0','#2E93F0','#5AB4FF','#1660C4'))]
    box('floor',(80,60,.2),(0,20,-.75),cols[3]); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); pro=bpy.context.object; me=[]
    for p in pro.data.polygons:p.use_smooth=True
    for m in cols: d=pro.data.copy(); d.materials.append(m); me.append(d)
    pro.location=(0,0,-90)
    for i in range(1500):
        x,y=random.uniform(-20,20),random.uniform(-9.5,24)
        if math.hypot(x*.9,y*1.05)<4.7: continue
        o=bpy.data.objects.new('sb',random.choice(me)); s=random.uniform(.34,.7); o.location=(x,y,-.55+random.uniform(-.1,.12)); o.scale=(s*1.25,s,s*.8); S.collection.objects.link(o)
    box('sky',(90,.1,50),(0,27,10),mat('skc',H('#FFC9DD'),.8,bump=(.5,.35,2,.25)))
    for x,y,z,s in((-9,20,9.5,1.5),(9.5,19,11.8,1.7),(-3.4,22,13.6,1.0)):
        for dx,dz,r in((-1.2,0,.75),(0,.35,1.1),(1.15,.02,.85),(.1,-.25,.9)): ball('cl',r*s,(x+dx*s,y,z+dz*s),white,3,(1,.7,.85)).visible_shadow=False
    ball('sun',2.6,(3.6,25,9.2),mat('sc',H('#FFC02E'),.6,bump=(2,.5,3,.1)),4,(1,.5,1))
else:
    bpy.ops.mesh.primitive_plane_add(size=400,location=(0,150,0)); sea=bpy.context.object
    m=mat('sea',H('#0B2A3C'),.09 if not SN else .28,IOR=1.33); t=m.node_tree; b=t.nodes['Principled BSDF']; LK=t.links.new; g=N(t,'ShaderNodeNewGeometry'); mp=N(t,'ShaderNodeMapping'); LK(g.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(.75,1.5,1)
    if not SN:
        h=[]
        for sc,am in((.55,1.0),(1.9,.35),(6,.10)): no=N(t,'ShaderNodeTexNoise',Scale=sc,Detail=4,Distortion=.6); no.noise_dimensions='4D'; LK(mp.outputs[0],no.inputs['Vector']); mu=N(t,'ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=am; LK(no.outputs[0],mu.inputs[0]); h.append((no,mu))
        seaW=[x[0] for x in h]; a1=N(t,'ShaderNodeMath'); LK(h[0][1].outputs[0],a1.inputs[0]); LK(h[1][1].outputs[0],a1.inputs[1]); a2=N(t,'ShaderNodeMath'); LK(a1.outputs[0],a2.inputs[0]); LK(h[2][1].outputs[0],a2.inputs[1]); bp=N(t,'ShaderNodeBump',Strength=.9,Distance=.55); LK(a2.outputs[0],bp.inputs['Height']); LK(bp.outputs[0],b.inputs['Normal'])
        # foam near the rocks
        ln=N(t,'ShaderNodeVectorMath'); ln.operation='LENGTH'; m2=N(t,'ShaderNodeMapping'); m2.inputs['Scale'].default_value=(.86,1.05,0); LK(g.outputs['Position'],m2.inputs[0]); LK(m2.outputs[0],ln.inputs[0]); fn=N(t,'ShaderNodeTexNoise',Scale=1.5,Detail=9,Roughness=.7); fn.noise_dimensions='4D'; LK(g.outputs['Position'],fn.inputs['Vector']); seaW.append(fn)
        ma=N(t,'ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=4.2; LK(fn.outputs[0],ma.inputs[0]); LK(ln.outputs['Value'],ma.inputs[2]); fr=ramp(t,[(0,(1,1,1)),(.63,(1,1,1)),(.70,(.16,)*3),(.80,(0,0,0))]); dv=N(t,'ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=11.6; LK(ma.outputs[0],dv.inputs[0]); LK(dv.outputs[0],fr.inputs[0])
        mx=N(t,'ShaderNodeMixRGB'); LK(fr.outputs[0],mx.inputs[0]); mx.inputs[1].default_value=(*H('#0B2F42'),1); mx.inputs[2].default_value=(.8,.86,.9,1); LK(mx.outputs[0],b.inputs['Base Color']); rr=ramp(t,[(0,(.09,)*3),(1,(.75,)*3)]); LK(fr.outputs[0],rr.inputs[0]); LK(rr.outputs[0],b.inputs['Roughness'])
    else:
        vo=N(t,'ShaderNodeTexVoronoi',Scale=.42); vo.feature='DISTANCE_TO_EDGE'; no=N(t,'ShaderNodeTexNoise',Scale=1.2,Detail=6); LK(g.outputs['Position'],no.inputs[0]); ad=N(t,'ShaderNodeMixRGB'); ad.inputs[0].default_value=.32; LK(g.outputs['Position'],ad.inputs[1]); LK(no.outputs[1],ad.inputs[2]); LK(ad.outputs[0],vo.inputs['Vector'])
        r=ramp(t,[(0,H('#0E3C55')),(.05,H('#175A78')),(.075,(.80,.89,.97)),(.3,(.88,.94,1))]); LK(vo.outputs[0],r.inputs[0]); LK(r.outputs[0],b.inputs['Base Color']); bp=N(t,'ShaderNodeBump',Strength=.7,Distance=.12); r2=ramp(t,[(.03,(0,0,0)),(.09,(1,1,1))]); LK(vo.outputs[0],r2.inputs[0]); LK(r2.outputs[0],bp.inputs['Height']); LK(bp.outputs[0],b.inputs['Normal'])
    sea.data.materials.append(m)
    if SN: world_ramp([(0,H('#C9D6E6')),(.12,H('#9DB4D0')),(.4,H('#5B7CA8')),(.8,H('#2F4C7C'))],.95,(H('#E4ECF6'),.6,2.2))
    else: world_ramp([(0,H('#FFB27A')),(.05,H('#F48E78')),(.16,H('#A86C97')),(.34,H('#4A518F')),(.7,H('#1B2555'))],.85,(H('#FFB59A'),.65,2.0))
# ---------- light ----------
if R or INK: sun((math.radians(76),0,math.radians(128)),2.6,H('#FFA36B'),.03); sun((math.radians(74),0,math.radians(-64)),1.5,H('#FF9C74'),.05); area((-9,-12,9),(0,0,4),9,900,H('#8FA6FF')); point((0,-0.0,T+.5),260,WARM,.3)
if SN: sun((math.radians(58),0,math.radians(40)),1.7,H('#CFE0FF'),.2); point((0,0,T+.5),260,WARM,.3)
if P: sun((math.radians(42),0,math.radians(-38)),3.4,H('#FFF1DC'),.035)
if C: sun((math.radians(46),0,math.radians(-42)),3.2,H('#FFF1DC'),.25); area((8,-12,10),(0,0,3),8,700,H('#FFD9EC'))
if R or NE or SN:      # the beam: two long cones that fade out
    bm=bpy.data.materials.new('beam'); bm.use_nodes=True; t=bm.node_tree; t.nodes.clear(); L=t.links.new; tc=N(t,'ShaderNodeTexCoord'); sx=N(t,'ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); r=ramp(t,[(0,(1,1,1)),(.25,(.34,)*3),(1,(0,0,0))]); dv=N(t,'ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=15; ab=N(t,'ShaderNodeMath'); ab.operation='ABSOLUTE'; L(sx.outputs[0],ab.inputs[0]); L(ab.outputs[0],dv.inputs[0]); L(dv.outputs[0],r.inputs[0])
    lw=N(t,'ShaderNodeLayerWeight',Blend=.35); iv=N(t,'ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L(lw.outputs['Facing'],iv.inputs[1]); pw=N(t,'ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; L(iv.outputs[0],pw.inputs[0]); mu=N(t,'ShaderNodeMath'); mu.operation='MULTIPLY'; L(pw.outputs[0],mu.inputs[0]); L(r.outputs[0],mu.inputs[1]); m2=N(t,'ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.55 if not SN else .3; L(mu.outputs[0],m2.inputs[0])
    em=N(t,'ShaderNodeEmission'); em.inputs[0].default_value=(*H('#FFDFA0'),1); em.inputs[1].default_value=1.0; tr=N(t,'ShaderNodeBsdfTransparent'); ads=N(t,'ShaderNodeAddShader'); L(m2.outputs[0],em.inputs[1]); L(em.outputs[0],ads.inputs[0]); L(tr.outputs[0],ads.inputs[1]); o_=N(t,'ShaderNodeOutputMaterial'); L(ads.outputs[0],o_.inputs[0])
    for s_ in(-1,1):
        v=[];sg=40
        for i in range(sg): an=2*math.pi*i/sg; v+=[(s_*.4,.2*math.cos(an),.2*math.sin(an)),(s_*15,1.5*math.cos(an),1.5*math.sin(an))]
        o=mesh('beam',v,[(2*i,2*((i+1)%sg),2*((i+1)%sg)+1,2*i+1) for i in range(sg)],bm,True,(0,0,T+.52)); o.visible_shadow=False; o.visible_glossy=False; beams.append(o)
# ---------- neon edges ----------
if NE:
    colr=dict(island=('#6B5BFF',.016,5),sea=('#1487FF',.012,2.4),band=('#FF3D8B',.017,9),foot=('#FF3D8B',.017,8),gallery=('#FFC02E',.02,10),lantern=('#FFE9A8',.03,26),dome=('#FFC02E',.02,10),cot=('#17E3C4',.022,10),roof=('#17E3C4',.022,10),gable=('#17E3C4',.02,10),chim=('#17E3C4',.02,8),win=('#FFE9A8',.03,18),cw=('#FFE9A8',.03,18),cd=('#17E3C4',.02,8),door=('#FFC02E',.022,10),hull=('#FF7A3C',.025,9),sl=('#FF7A3C',.03,9),jib=('#FF7A3C',.03,9),gull=('#FFFFFF',.03,8),fence=('#17E3C4',.012,6),step=('#6B5BFF',.02,8),jetty=('#6B5BFF',.02,8),post=None,rail=None); cache={}
    for o in list(S.collection.all_objects):
        k=o.name.split('.')[0].rstrip('0123456789'); 
        if o.type=='CURVE': o.data.materials.clear(); o.data.materials.append(cache.setdefault('gal',mat('ngal',H('#FFC02E'),emit=9))); continue
        if o.type!='MESH' or not colr.get(k): continue
        c,w,e=colr[k]; q=o.copy(); q.data=o.data.copy(); q.data.materials.clear(); q.data.materials.append(cache.setdefault(k,mat('n'+k,H(c),emit=e))); S.collection.objects.link(q)
        for md in list(q.modifiers): q.modifiers.remove(md)
        wf=q.modifiers.new('w','WIREFRAME'); wf.thickness=w*2; wf.use_even_offset=False; wf.use_boundary=True
    S.view_settings.look='None'; S.view_settings.view_transform='Standard'
if P or C: S.view_settings.view_transform='Standard'; S.view_settings.look='None'
# ---------- camera: one slow push shared by every look ----------
cam=camera((0,-17,2.6),(0,0,4.6),30)
if INK:
    vl=S.view_layers[0]; vl.use_pass_z=vl.use_pass_normal=True; S.render.image_settings.media_type='MULTI_LAYER_IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; S.view_settings.view_transform='Standard'
waves=[o for o in S.collection.all_objects if o.name.startswith('wave')]; cl0=[(o,o.location.x) for o in S.collection.all_objects if o.name.startswith('cl')]
for f in range(F0,F1,STEP):
    t=f/30; u=t/8.5; aim(cam,(.35-.7*u,-18.4+3.4*u,2.3+.5*u),(.12-.2*u,0,4.75+.05*u))
    bt.location.x=-5.6+.22*t; bt.rotation_euler=(.05*math.sin(t*1.5),.03*math.sin(t*1.1),.35)
    for e,p in gu: e.rotation_euler.y=.25*math.sin(t*3+p); e.location.x+=.008 if f>F0 else 0
    for w in waves: k=w['i']; w.location.x=.55*math.sin(t*2.6+k*2.1); w.location.z=.05*math.sin(t*3.1+k*1.3)
    for o,x in cl0: o.location.x=x+.22*t
    for o in beams: o.rotation_euler=(0,math.radians(-4),math.radians(-24+16*t))
    if seaW:
        for n in seaW: n.inputs['W'].default_value=t*.28
    render(f'{out}/{f:04d}')
