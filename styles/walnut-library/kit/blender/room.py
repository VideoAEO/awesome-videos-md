"""Walnut library, built and lit in Blender (no people).
    python room.py <shot> <outdir> [spp] [scale%] [light,light,...]
shots: wide wall near clock desk chair glass      lights: base desk lamp shelf top, or all (one picture with everything on), or mask (what stands in front of the words)
Each light set is rendered alone to a linear EXR, so light.py can fade every lamp by itself."""
import bpy, sys, os, math, random
from mathutils import Vector
a=sys.argv; shot,out=a[1],a[2]; spp=int(a[3]) if len(a)>3 else 64; pct=int(a[4]) if len(a)>4 else 50
want=a[5].split(',') if len(a)>5 else ['base','desk','lamp','shelf','top']
os.makedirs(out,exist_ok=True); random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; D=bpy.data
def link(o): S.collection.objects.link(o); return o
LG={}   # light set -> list of (setter, power)
# ---------- materials
def mat(name,col,rough=.5,metal=0,sheen=0,coat=0,emit=None,spec=.5):
    m=D.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if sheen: b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.35; b.inputs['Sheen Tint'].default_value=(1,.35,.35,1)
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.18
    if emit:
        g,c,p=emit; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=0
        LG.setdefault(g,[]).append((lambda v,b=b:setattr(b.inputs['Emission Strength'],'default_value',v),p))
    return m
def wood(name,c1,c2,axis='Z',rough=.38,scale=1.0,coat=.25):
    m=mat(name,c1,rough,coat=coat); n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); oi=n.new('ShaderNodeObjectInfo'); mp=n.new('ShaderNodeMapping'); 
    s={'Z':(9,9,.55),'X':(.55,9,9),'Y':(9,.55,9)}[axis]; mp.inputs['Scale'].default_value=[x*scale for x in s]
    ad=n.new('ShaderNodeVectorMath'); sc=n.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=37
    cv=n.new('ShaderNodeCombineXYZ')
    for k in 'XYZ': l.new(oi.outputs['Random'],cv.inputs[k])
    l.new(cv.outputs[0],sc.inputs[0]); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],ad.inputs[0]); l.new(sc.outputs[0],ad.inputs[1])
    n1=n.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.6; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.62; n1.inputs['Distortion'].default_value=1.1
    n2=n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=4
    l.new(ad.outputs[0],n1.inputs['Vector']); l.new(ad.outputs[0],n2.inputs['Vector'])
    mx=n.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.3; l.new(n2.outputs[0],mx.inputs[0]); l.new(n1.outputs[0],mx.inputs[2])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.46; r.color_ramp.elements[1].position=.86
    r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1); l.new(mx.outputs[0],r.inputs[0])
    hv=n.new('ShaderNodeHueSaturation'); mr=n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.72; mr.inputs['To Max'].default_value=1.25
    l.new(oi.outputs['Random'],mr.inputs[0]); l.new(mr.outputs[0],hv.inputs['Value']); l.new(r.outputs[0],hv.inputs['Color']); l.new(hv.outputs[0],b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.004; l.new(mx.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    return m
WAL=wood('walnut',(.155,.055,.026),(.036,.0115,.006)); WALX=wood('walnutX',(.155,.055,.026),(.036,.0115,.006),'X'); WALY=wood('walnutY',(.15,.055,.027),(.036,.0115,.006),'Y')
TOP=wood('desktop',(.20,.075,.036),(.05,.017,.009),'X',.26,coat=.5); FLO=wood('floor',(.085,.048,.03),(.028,.015,.010),'Y',.42,.8,.15)
BRASS=mat('brass',(.62,.40,.17),.26,1); DBR=mat('darkbrass',(.22,.13,.06),.35,1); VEL=mat('velvet',(.072,.006,.012),.75,sheen=.45); BLK=mat('black',(.008,.007,.006),.5)
LEA=mat('leather',(.10,.026,.012),.42,coat=.1); PAP=mat('paper',(.72,.66,.55),.8); PAP2=mat('paper2',(.62,.56,.46),.85); CER=mat('cer',(.62,.54,.42),.45); CERD=mat('cerd',(.045,.03,.024),.35); CLAY=mat('clay',(.26,.09,.04),.6); GRN=mat('leaf',(.03,.07,.022),.5)
GLS=mat('glass',(1,1,1),.02); GLS.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1; GLS.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.45
# ---------- shapes
def box(x,y,z,w,d,h,m,bev=.006,rot=0,seg=2):
    me=D.meshes.new('b'); v=[(sx*w/2,sy*d/2,sz*h/2) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=link(D.objects.new('b',me)); o.location=(x,y,z); o.rotation_euler[2]=rot; me.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=min(bev,w/3,d/3,h/3); b.segments=seg
    return o
def smooth(o): o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def lathe(x,y,z,prof,m,n=64,wob=0):
    v,f=[],[]
    for i,(r,h) in enumerate(prof):
        for k in range(n):
            t=2*math.pi*k/n; rr=r*(1+wob*math.cos(t*24)) ; v.append((rr*math.cos(t),rr*math.sin(t),h))
    for i in range(len(prof)-1):
        for k in range(n): f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    me=D.meshes.new('l'); me.from_pydata(v,[],f); me.materials.append(m); o=link(D.objects.new('l',me)); o.location=(x,y,z); return smooth(o)
def rod(p,q,r,m):
    p,q=Vector(p),Vector(q); d=q-p; o=lathe(0,0,0,[(0,0),(r,0),(r,d.length),(0,d.length)],m,20); o.location=p; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def area(g,x,y,z,w,h,p,col,rot):
    L=D.lights.new('a','AREA'); L.shape='RECTANGLE'; L.size=w; L.size_y=h; L.color=col; L.energy=0; o=link(D.objects.new('a',L)); o.location=(x,y,z); o.rotation_euler=rot; o.visible_camera=False
    LG.setdefault(g,[]).append((lambda v,L=L:setattr(L,'energy',v),p)); return o
def point(g,x,y,z,p,col,r=.04):
    L=D.lights.new('p','POINT'); L.shadow_soft_size=r; L.color=col; L.energy=0; o=link(D.objects.new('p',L)); o.location=(x,y,z); o.visible_camera=False
    LG.setdefault(g,[]).append((lambda v,L=L:setattr(L,'energy',v),p)); return o
W1,W2,W3=(1,.62,.32),(1,.70,.42),(1,.55,.26)
# ---------- shell: x -3.9..3.9, back wall y=3, camera at y<-3, ceiling 3.15
H=3.15; XW=3.9; YB=3.0
nb=26
for i in range(nb):       # floor boards run towards the back
    w=2*XW/nb; 
    for j in range(4): box(-XW+w*(i+.5),-4.5+2.1*j+(i%3)*.6,-.02,w-.004,2.094,.04,FLO,.002)
for s in(-1,1):           # side walls: framed panels
    box(s*(XW+.05),-1,H/2,.1,9,H,WALY,0)
    for k in range(9):
        y=-4.6+k*.95; box(s*(XW-.025),y,H/2,.05,.09,H,WAL,.008)
    for z in(.10,1.0,2.45,3.05): box(s*(XW-.03),-1,z,.06,9,.13 if z<.5 else .09,WALY,.008)
box(0,YB+.36,H/2,8,.1,H,WAL,0)
# back wall: middle bay is panelled (the screen hangs there), bays either side are shelves
mid=1.52
for k in range(8):
    w=2*mid/8; box(-mid+w*(k+.5),YB-.03,H/2,w-.006,.06,H,WAL,.004)
for z,h in((.10,.2),(.98,.07),(2.62,.07),(3.06,.18)): box(0,YB-.075,z,2*mid,.05,h,WALX,.01)
for x in(-mid,mid,-XW+.06,XW-.06): box(x,YB-.06,H/2,.13,.42,H,WAL,.012)
def books(x0,x1,z,y,hmax):
    x=x0
    cols=[(.16,.014,.018),(.10,.012,.014),(.21,.075,.03),(.30,.17,.08),(.50,.41,.28),(.62,.54,.40),(.03,.045,.032),(.035,.022,.018),(.09,.04,.022),(.02,.03,.05)]
    while x<x1-.03:
        r=random.random()
        if r<.055 and x1-x>.3: x+=random.uniform(.08,.2); continue
        n=random.randint(3,9); c=random.choice(cols); c=tuple(v*random.uniform(.7,1.15) for v in c); hh=random.uniform(.62,.93)*hmax; ww=random.uniform(.022,.05); m=mat('bk',c,.62)
        for _ in range(n):
            if x+ww>x1: return
            h=hh*random.uniform(.985,1.0); d=.2*random.uniform(.92,1.0); o=box(x+ww/2,y-.02,z+h/2,ww-.002,d,h,m,.004)
            if hh>.7*hmax and ww>.028:
                for q in(.14,.80): box(x+ww/2,y-.02,z+h*q,ww-.0005,d+.002,.006,BRASS,0)
            x+=ww
LV=[.92,1.36,1.80,2.24,2.68]
for s in(-1,1):
    xa,xb=(mid+.07,XW-.13) if s>0 else (-XW+.13,-mid-.07); xm=(xa+xb)/2
    box(xm,YB-.02,.44,xb-xa,.40,.88,WAL,.01)                                             # cupboard
    for k in range(4): 
        w=(xb-xa)/4; box(xa+w*(k+.5),YB-.225,.46,w-.02,.03,.76,WAL,.012); rod((xa+w*(k+.5)+(.2*w if k%2==0 else -.2*w)*1.6,YB-.27,.72),(xa+w*(k+.5)+(.2*w if k%2==0 else -.2*w)*1.6,YB-.27,.84),.007,BRASS)
    for i,z in enumerate(LV+[3.06]): box(xm,YB+.09,z,xb-xa,.34,.035 if i<5 else .18,WALX,.005)
    box(xm,YB+.0,LV[0],xb-xa,.42,.04,WALX,.008)
    for vx in((xa+xb)/2,): box(vx,YB+.09,1.83,.035,.34,1.75,WAL,.005)
    for i,z in enumerate(LV[:4]):
        for q,(u,v) in enumerate(((xa,xm-.03),(xm+.03,xb))):
            deco=(s,i,q) in((1,0,1),(1,2,0),(-1,1,0),(-1,3,1),(1,3,1),(-1,0,1))
            if deco: books(u+.02,u+.42*(v-u),z+.018,YB+.06,.36)
            else: books(u+.02,v-.02,z+.018,YB+.06,.36)
        area('shelf',xm,YB-.055,z+.415,xb-xa-.1,.012,15,W3,(math.radians(30),0,0))
def vase(x,y,z,k,m,s=1):
    P={0:[(0,0),(.05,0),(.085,.05),(.09,.10),(.06,.16),(.025,.2),(.022,.25),(.03,.27),(.024,.27),(.018,.24),(0,.2)],1:[(0,0),(.04,0),(.045,.02),(.1,.07),(.13,.12),(.125,.12),(.09,.075),(0,.03)],2:[(0,0),(.055,0),(.06,.03),(.06,.17),(.052,.2),(.045,.2),(.05,.17),(0,.03)]}[k]
    lathe(x,y,z,[(r*s,h*s) for r,h in P],m)
for x,z,k,m,s in((3.35,LV[0],0,CER,1.05),(3.05,LV[0],1,CLAY,.8),(2.36,LV[2],2,CERD,1.2),(3.4,LV[3],1,CER,.95),(-3.2,LV[1],0,CLAY,1.0),(-2.1,LV[3],2,CER,1.1),(-1.85,LV[3],1,CERD,.6),(-2.05,LV[0],1,CER,1.0)): vase(x,YB+.02,z+.018,k,m,s)
# ceiling: dark beams, one glowing panel row
box(0,-1,H+.09,8,9,.1,WAL,0)
for k in range(7): box(-3.6+1.2*k,-1,H-.02,.12,9,.16,WALY,.01)
for k in range(6): box(0,-3.8+1.3*k,H-.03,7.8,.12,.14,WALX,.01)
GL=mat('glow',(.8,.7,.55),.9,emit=('top',(1,.66,.36),1.5))
for i in(2,3):
    for j in range(5): box(-3.0+1.2*i,-3.15+1.3*j,H+.03,1.06,1.16,.01,GL,0)
# sideboard on the middle wall
if shot!='clock' or 1:
    box(0,YB-.27,.42,2.5,.40,.66,WALX,.014); box(0,YB-.27,.77,2.6,.44,.035,TOP,.008)
    for k in range(4): box(-.93+.62*k,YB-.475,.43,.58,.02,.56,WALX,.01); rod((-.93+.62*k-.07,YB-.50,.62),(-.93+.62*k+.07,YB-.50,.62),.008,BRASS)
    for x in(-1.15,1.15): box(x,YB-.27,.05,.06,.36,.1,BLK,.004)
# rug
R=mat('rug',(.16,.03,.02),.95,sheen=.25); n=R.node_tree.nodes; l=R.node_tree.links; b=n['Principled BSDF']
tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sp.inputs[0])
def mth(op,x,y=None,z=None):
    q=n.new('ShaderNodeMath'); q.operation=op
    for i,v in enumerate((x,y,z)):
        if v is None: continue
        if isinstance(v,(int,float)): q.inputs[i].default_value=v
        else: l.new(v,q.inputs[i])
    return q.outputs[0]
RX,RY=2.35,1.85
ex=mth('SUBTRACT',RX,mth('ABSOLUTE',sp.outputs[0])); ey=mth('SUBTRACT',RY,mth('ABSOLUTE',sp.outputs[1])); ed=mth('MINIMUM',ex,ey)
band=mth('ADD',mth('COMPARE',ed,.22,.055),mth('COMPARE',ed,.42,.016)); 
dia=mth('ADD',mth('ABSOLUTE',mth('SUBTRACT',mth('FRACT',mth('MULTIPLY',sp.outputs[0],2.4)),.5)),mth('ABSOLUTE',mth('SUBTRACT',mth('FRACT',mth('MULTIPLY',sp.outputs[1],2.4)),.5)))
dia=mth('MULTIPLY',mth('ADD',mth('COMPARE',dia,.46,.05),mth('LESS_THAN',dia,.14)),mth('GREATER_THAN',ed,.46))
ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=7; ns.inputs['Detail'].default_value=8; ns.inputs['Roughness'].default_value=.75; l.new(tc.outputs['Object'],ns.inputs['Vector'])
f=mth('MULTIPLY',mth('MINIMUM',mth('ADD',band,dia),1),mth('MULTIPLY_ADD',ns.outputs[0],2.6,-.9)); f=mth('MINIMUM',mth('MAXIMUM',f,0),1)
mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.082,.017,.012,1); mx.inputs[7].default_value=(.20,.092,.052,1); l.new(f,mx.inputs[0]); 
hv=n.new('ShaderNodeHueSaturation'); l.new(mth('MULTIPLY_ADD',ns.outputs[0],1.1,.45),hv.inputs['Value']); l.new(mx.outputs[2],hv.inputs['Color']); l.new(hv.outputs[0],b.inputs['Base Color'])
fn=n.new('ShaderNodeTexNoise'); fn.inputs['Scale'].default_value=260; l.new(tc.outputs['Object'],fn.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.01; l.new(fn.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
box(.2,.15,.012,2*RX,2*RY,.024,R,.006)
FRONT=[]     # things the big words pass behind
# ---------- reading chair (velvet, wing back), turned a little to the left
def chair(cx,cy,rot):
    e=link(D.objects.new('chair',None)); e.location=(cx,cy,0); e.rotation_euler[2]=rot
    def soft(x,y,z,w,d,h,r,tilt=0,m=VEL):
        o=box(x,y,z,w,d,h,m,r,seg=6); o.modifiers['b'].width=min(r,w*.49,d*.49,h*.49); o.rotation_euler[0]=tilt; o.parent=e; smooth(o); FRONT.append(o); return o
    soft(0,.03,.30,.62,.66,.20,.05); soft(0,-.04,.45,.60,.64,.17,.075)
    soft(0,.36,.80,.66,.17,.86,.08,-.13)
    soft(0,.27,.74,.52,.12,.56,.055,-.13)
    for s in(-1,1):
        soft(s*.385,.0,.42,.15,.74,.44,.065); soft(s*.385,-.02,.63,.17,.72,.13,.064)
        w=soft(s*.345,.27,.93,.11,.24,.52,.05,-.13); w.rotation_euler[2]=s*.25
        for y in(-.28,.30):
            q=lathe(s*.34,y,0,[(0,0),(.016,0),(.026,.2),(0,.2)],BRASS,20); q.parent=e; FRONT.append(q)
    return e
if shot not in('wall','near'): chair(1.02,.55,math.radians(24))
# side table with a glass
def table(x,y):
    P=[lathe(x,y,0,[(0,0),(.17,0),(.17,.02),(.03,.045),(.022,.10),(.022,.50),(.05,.535),(0,.535)],DBR),lathe(x,y,.535,[(0,0),(.235,0),(.245,.012),(.245,.026),(.235,.034),(0,.034)],TOP)]
    P.append(lathe(x-.05,y-.04,.572,[(0,.0),(.032,0),(.036,.12),(.0335,.12),(.030,.008),(0,.008)],GLS)); g=P[-1]; g.data.polygons.foreach_set('use_smooth',[False]*len(g.data.polygons)); return P
table(.28,.15)
# floor lamp
def lamp(x,y):
    r=[lathe(x,y,0,[(0,0),(.17,0),(.17,.022),(.02,.04),(.0125,.06),(.0125,1.50),(0,1.5)],BRASS,48)]
    SH=mat('shade',(.80,.68,.5),.9,emit=('lamp',(1,.63,.33),2.6)); n=SH.node_tree.nodes; l=SH.node_tree.links; tc=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],s.inputs[0])
    m=n.new('ShaderNodeMapRange'); m.inputs[1].default_value=0; m.inputs[2].default_value=.34; m.inputs[3].default_value=1; m.inputs[4].default_value=.42; l.new(s.outputs[2],m.inputs[0]); mc=n.new('ShaderNodeVectorMath'); mc.operation='SCALE'; mc.inputs[0].default_value=(1,.66,.36); l.new(m.outputs[0],mc.inputs['Scale']); l.new(mc.outputs[0],n['Principled BSDF'].inputs['Emission Color'])
    q=lathe(x,y,1.40,[(.27,0),(.18,.34)],SH,72); q.visible_shadow=False; r.append(q); point('lamp',x,y,1.50,34,W1,.07); point('lamp',x,y,1.78,20,W1,.05); return r
FRONT+=lamp(1.98,1.35)
# desk on the left with a banker's lamp, papers, a stack of folders
DX,DY=-1.95,.55
box(DX,DY,.745,1.65,.80,.045,TOP,.01); box(DX,DY,.735,1.55,.70,.05,WALX,.004)
for s in(-1,1): box(DX+s*.55,DY,.37,.42,.68,.70,WALX,.012); [ (box(DX+s*.55,DY-.345,.16+.215*k,.37,.02,.19,WALX,.008), rod((DX+s*.55-.05,DY-.37,.17+.215*k),(DX+s*.55+.05,DY-.37,.17+.215*k),.007,BRASS)) for k in range(3)]
box(DX,DY-.02,.770,.80,.48,.006,LEA,.003)
def stack(x,y,z,n,w=.21,d=.297,jit=.05,ms=(PAP,PAP2,PAP),t=.0035):
    for i in range(n): box(x+random.gauss(0,.006),y+random.gauss(0,.006),z+t*(i+.5),w,d,t*.9,random.choice(ms),0,random.gauss(0,jit))
    return z+t*n
z0=.768
zt=stack(DX+.55,DY+.02,z0,34,jit=.035); stack(DX-.02,DY-.05,z0+.004,3,jit=.08); stack(DX+.17,DY+.0,z0+.004,2,jit=.3)
for i,c in enumerate(((.11,.012,.016),(.20,.08,.035),(.05,.035,.025),(.42,.33,.22))): box(DX-.52,DY+.12,z0+.02+.036*i,.25-.01*i,.33,.034,mat('fold',c,.6),.006,random.uniform(-.12,.12))
box(DX+.02,DY-.12,z0+.021,.011,.14,.009,BRASS,.004,.7)
bx,by=DX-.05,DY+.24
FD=[lathe(bx,by,z0,[(0,0),(.085,0),(.088,.012),(.05,.026),(.011,.04),(.010,.33),(0,.33)],mat('stem',(.10,.055,.022),.6,.6),40)]
HO=mat('hood',(.13,.013,.016),.25,coat=.6,emit=('desk',(1,.20,.10),.32))     # a painted shade that glows a little
v,f=[],[]; N,M=28,2
for i in range(N+1):
    t=math.pi*i/N; 
    for x in(-.155,.155): v.append((x,.075*math.cos(t),.075*math.sin(t)*.85))
for i in range(N): f.append((2*i,2*i+1,2*i+3,2*i+2))
f.append(tuple(2*i for i in range(N+1))); f.append(tuple(2*i+1 for i in range(N+1)))
me=D.meshes.new('h'); me.from_pydata(v,[],f); me.materials.append(HO); hd=link(D.objects.new('h',me)); hd.location=(bx,by-.03,z0+.315); sm=hd.modifiers.new('s','SOLIDIFY'); sm.thickness=.004; FD.append(hd)
TB=mat('tube',(1,.9,.7),.5,emit=('desk',(1,.70,.40),26)); o=rod((bx-.12,by-.03,z0+.335),(bx+.12,by-.03,z0+.335),.011,TB); area('desk',bx,by-.03,z0+.31,.26,.05,17,W1,(0,0,0)); point('desk',bx,by-.10,z0+.27,5,W1,.05)
FRONT+=FD
# desk chair, seen from the front behind the desk
if shot!='desk':
  LED=mat('deskchair',(.022,.006,.005),.6)
  for o in(box(DX+.02,DY+.72,1.0,.48,.07,.50,LED,.05,seg=5),box(DX+.02,DY+.6,.52,.5,.48,.10,LED,.04,seg=5)): smooth(o)
lathe(DX+.02,DY+.62,0,[(0,0),(.25,0),(.25,.02),(.03,.06),(.03,.47),(0,.47)],DBR,40)
# rolling ladder on the right shelves
lx=2.95
for dx in(-.2,.2): rod((lx+dx,YB-.95,.03),(lx+dx,YB-.30,2.62),.021,WALY).data.materials[0]=TOP
for k in range(8): u=.1+.108*k; rod((lx-.2,YB-.95+.65*u,.03+2.59*u),(lx+.2,YB-.95+.65*u,.03+2.59*u),.014,TOP)
rod((mid+.05,YB-.30,2.60),(XW-.1,YB-.30,2.60),.013,BRASS)
# plant on the floor by the desk
import mathutils
def plant(x,y,z,n=16,s=1):
    lathe(x,y,z,[(0,0),(.12*s,0),(.15*s,.26*s),(.135*s,.26*s),(.12*s,.22*s),(0,.22*s)],CERD,40)
    for i in range(n):
        th=random.uniform(0,6.283); L=random.uniform(.38,.75)*s; ar=random.uniform(.25,.8); v,f=[],[]
        for k in range(9):
            u=k/8; r=L*ar*u**1.3; h=.22*s+L*(u-.42*ar*u*u); w=.055*s*math.sin(math.pi*min(1,u*.93+.05))**.8
            for q in(-1,1): v.append((x+r*math.cos(th)-q*w*math.sin(th),y+r*math.sin(th)+q*w*math.cos(th),z+h-abs(q)*.01))
        for k in range(8): f.append((2*k,2*k+1,2*k+3,2*k+2))
        me=D.meshes.new('p'); me.from_pydata(v,[],f); me.materials.append(GRN); smooth(link(D.objects.new('p',me)))
plant(-3.35,1.75,0,20,1.25)
# clock (own shot) hangs on the left wall in the clock shot, screen frame hangs on the middle wall in the wall shot
FW,FH,FZ=1.92,1.08,1.62
if shot in('wall','near'):
    t=.055
    for z in(FZ-FH/2-t/2,FZ+FH/2+t/2): box(0,YB-.105,z,FW+2*t,.07,t,TOP,.008)
    for x in(-FW/2-t/2,FW/2+t/2): box(x,YB-.105,FZ,t,.07,FH,TOP,.008)
    for z in(FZ-FH/2+.004,FZ+FH/2-.004): box(0,YB-.112,z,FW,.05,.008,BRASS,.001)
    for x in(-FW/2+.004,FW/2-.004): box(x,YB-.112,FZ,.008,.05,FH,BRASS,.001)
    box(0,YB-.07,FZ,FW,.02,FH,BLK,0)
    # things on the sideboard, with their own lamp
    y=YB-.27; zz=.788
    box(.78,y,zz+.02,.27,.2,.04,mat('b1',(.12,.012,.016),.6),.005,.1); box(.79,y,zz+.058,.25,.18,.034,mat('b2',(.45,.36,.24),.6),.005,-.12); vase(.77,y,zz+.076,1,CER,.75)
    vase(1.12,y+.04,zz,2,CERD,.7)
if shot=='clock':
    cx,cz=.0,1.95; lathe_=lathe(0,0,0,[(0,0),(.30,0),(.33,.012),(.335,.05),(.315,.06),(.30,.045),(0,.045)],WAL,96); lathe_.location=(cx,YB-.06,cz); lathe_.rotation_euler=(math.pi/2,0,0)
    F=lathe(0,0,0,[(0,0),(.302,0)],PAP,96); F.location=(cx,YB-.108,cz); F.rotation_euler=(math.pi/2,0,0)
    for k in range(60):
        t=math.pi*2*k/60; L=.045 if k%5==0 else .014; w=.011 if k%5==0 else .004; r=.275-L/2; o=box(cx+r*math.sin(t),YB-.111,cz+r*math.cos(t),w,.004,L,BLK,0); o.rotation_euler=(0,t,0)
    for hrs,L,w in((10.78/12,.15,.014),(47/60,.225,.009)): t=hrs*2*math.pi; o=box(cx+(L/2-.02)*math.sin(t),YB-.118,cz+(L/2-.02)*math.cos(t),w,.004,L,BLK,.001); o.rotation_euler=(0,t,0)
    o=lathe(cx,YB-.115,cz,[(0,0),(.014,0),(.014,.01),(0,.01)],BLK,24); o.rotation_euler=(math.pi/2,0,0)
# ---------- cameras
CAM={'wide':((.12,-3.95,1.42),(.02,3,1.30),26,None),'wall':((.16,-.72,1.52),(.16,3,1.50),38,None),'near':((.10,.52,1.60),(.10,3,1.58),38,None),'clock':((.55,1.0,1.75),(.1,3,1.90),50,None),
     'desk':((-1.18,-.55,1.22),(-1.72,.78,.86),50,1.35),'chair':((-.35,-1.35,1.0),(1.1,.9,.72),45,None),'glass':((.05,-.75,.88),(.42,.6,.70),60,.92)}
loc,tgt,lens,foc=CAM[shot]; c=D.cameras.new('c'); c.lens=lens; c.sensor_width=36; co=link(D.objects.new('c',c)); co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.camera=co
if foc: c.dof.use_dof=True; c.dof.focus_distance=foc; c.dof.aperture_fstop=2.4
if shot in('wall','near'): c.dof.use_dof=False
area('top',0,-.2,H-.12,2.3,5.5,42,W2,(0,0,0)); area('base',0,-3.6,2.4,5,2,14,(.80,.72,.66),(math.radians(62),0,0))
if shot in('wall','near'): lamp(1.40,2.42); 
W=D.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[1].default_value=0
R_=S.render; R_.engine='CYCLES'; R_.resolution_x,R_.resolution_y=1920,1080; R_.resolution_percentage=pct; C=S.cycles; C.device='CPU'; C.samples=spp; C.use_adaptive_sampling=True; C.adaptive_threshold=.02; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'
C.max_bounces=12; C.transmission_bounces=12; C.transparent_max_bounces=12; C.diffuse_bounces=5; C.sample_clamp_indirect=4; C.caustics_reflective=False; C.caustics_refractive=False; R_.use_persistent_data=True
R_.image_settings.file_format='OPEN_EXR'; R_.image_settings.color_depth='16'; S.view_settings.view_transform='Standard'
import time
for g in want:
    if g=='mask': continue
    for k,L in LG.items():
        for f_,p in L: f_(p if k==g or g=='all' else 0)
    t=time.time(); R_.filepath=f'{out}/{shot}-{g}.exr'; bpy.ops.render.render(write_still=True); print('DONE',shot,g,round(time.time()-t),flush=True)
if 'mask' in want:
    w=D.materials.new('mw'); w.use_nodes=True; w.node_tree.nodes.clear(); e=w.node_tree.nodes.new('ShaderNodeEmission'); o=w.node_tree.nodes.new('ShaderNodeOutputMaterial'); w.node_tree.links.new(e.outputs[0],o.inputs[0])
    k=w.copy(); k.node_tree.nodes['Emission'].inputs[0].default_value=(0,0,0,1)
    F=set(FRONT)
    for ob in list(S.objects):
        if ob.type=='LIGHT': ob.hide_render=True
        if ob.type=='MESH': ob.data.materials.clear(); ob.data.materials.append(w if ob in F else k)
    C.samples=64; C.use_denoising=False; C.use_adaptive_sampling=False; C.max_bounces=0; R_.filepath=f'{out}/{shot}-mask.exr'; bpy.ops.render.render(write_still=True)
