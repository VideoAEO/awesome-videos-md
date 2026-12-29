"""Countdown Duel set: a studio room and two life-size wooden artist's mannequins, built from code.
python duel.py <shot> <still|anim|mask> <out> [scale%] [samples] [frames a:b]"""
import bpy,sys,math,random
from mathutils import Vector as V, Matrix
from math import sin,cos,pi,radians as rad
SHOT,MODE,OUT=sys.argv[1:4]; PCT=int(sys.argv[4]) if len(sys.argv)>4 else 100; SPP=int(sys.argv[5]) if len(sys.argv)>5 else 64
FR=[int(x) for x in sys.argv[6].split(':')] if len(sys.argv)>6 else [0,1]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(4)
FIG=bpy.data.collections.new('fig'); SET=bpy.data.collections.new('set'); DYN=bpy.data.collections.new('dyn')
for c in(FIG,SET,DYN): sc.collection.children.link(c)
CUR=SET
# ---------- materials
def mat(n,col,rough=.5,metal=0,emit=None,es=1,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m
def hx(h): 
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def wood(n,a,b,scale=1,axis=2,rough=.42,gen=False,coat=.15,ring=9):
    m=mat(n,hx(a),rough,coat=coat); N=m.node_tree.nodes; L=m.node_tree.links; P=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); s=[7*scale]*3; s[axis]=.55*scale; mp.inputs['Scale'].default_value=s
    oi=N.new('ShaderNodeObjectInfo'); add=N.new('ShaderNodeVectorMath'); mul=N.new('ShaderNodeVectorMath'); mul.operation='SCALE'; mul.inputs['Scale'].default_value=9
    cb=N.new('ShaderNodeCombineXYZ'); [L.new(oi.outputs['Random'],cb.inputs[i]) for i in range(3)]; L.new(cb.outputs[0],mul.inputs[0])
    L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],add.inputs[0]); L.new(mul.outputs[0],add.inputs[1])
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.6; n1.inputs['Detail'].default_value=4; n1.inputs['Distortion'].default_value=.6; L.new(add.outputs[0],n1.inputs['Vector'])
    mth=N.new('ShaderNodeMath'); mth.operation='MULTIPLY'; mth.inputs[1].default_value=ring; L.new(n1.outputs[0],mth.inputs[0]); fr=N.new('ShaderNodeMath'); fr.operation='PINGPONG'; fr.inputs[1].default_value=.5; L.new(mth.outputs[0],fr.inputs[0])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=22; n2.inputs['Detail'].default_value=3; L.new(add.outputs[0],n2.inputs['Vector'])
    mix=N.new('ShaderNodeMath'); mix.operation='MULTIPLY_ADD'; mix.inputs[1].default_value=.55; L.new(n2.outputs[0],mix.inputs[0]); L.new(fr.outputs[0],mix.inputs[2])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.2; r.color_ramp.elements[1].position=.85; r.color_ramp.elements[0].color=(*hx(b),1); r.color_ramp.elements[1].color=(*hx(a),1); L.new(mix.outputs[0],r.inputs[0]); L.new(r.outputs[0],P.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.08; bp.inputs['Distance'].default_value=.002; L.new(n2.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],P.inputs['Normal'])
    return m
def plaster(n,a,b,sc_=2.2,bump=.25,rough=.85):
    m=mat(n,hx(a),rough); N=m.node_tree.nodes; L=m.node_tree.links; P=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord')
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=sc_; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.65; L.new(tc.outputs['Object'],n1.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*hx(b),1); r.color_ramp.elements[1].color=(*hx(a),1); L.new(n1.outputs[0],r.inputs[0]); L.new(r.outputs[0],P.inputs['Base Color'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=60; n2.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],n2.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004; L.new(n2.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],P.inputs['Normal']); return m
def image(n,path,rough=.6,emit=0):
    m=mat(n,(1,1,1),rough); N=m.node_tree.nodes; L=m.node_tree.links; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); P=N['Principled BSDF']; L.new(t.outputs[0],P.inputs['Base Color'])
    if emit: L.new(t.outputs[0],P.inputs['Emission Color']); P.inputs['Emission Strength'].default_value=emit
    return m
OAK=wood('oak','#D6A469','#B57F47'); BEECH=wood('beech','#E3BE8C','#C99A63'); WALNUT=wood('walnut','#8A5A3A','#54331F'); BEAM=wood('beam','#D3A672','#B07F4C',.7,1); PANEL=wood('panel','#C79768','#A87848',.6,2,.55)
NAVY=mat('navy',hx('#22385F'),.45,coat=.2); CORAL=mat('coral',hx('#F0592A'),.42,coat=.2); WHITE=mat('white',hx('#F1EFEB'),.35,coat=.2); BLACK=mat('black',hx('#151517'),.4); BRASS=mat('brass',hx('#C9A25B'),.25,1)
ALU=mat('alu',hx('#C9CBCF'),.32,.9); GRAPH=mat('graph',hx('#4B4D52'),.35,.8); KEY=mat('key',hx('#1B1C1F'),.5)
# ---------- geometry
def link(o,m=None,smooth=True,col=None):
    (col or CUR).objects.link(o)
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth and hasattr(o.data,'polygons'): o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return o
def mesh(vs,fs,m,smooth=True,M=None):
    d=bpy.data.meshes.new('m'); d.from_pydata(vs,[],fs); d.update(); o=bpy.data.objects.new('o',d); link(o,m,smooth)
    if M is not None: o.matrix_world=M
    return o
def frame(z,x=None):
    z=z.normalized(); x=(x or (V((0,-1,0)) if abs(z.y)<.9 else V((1,0,0)))); y=z.cross(x).normalized(); x=y.cross(z).normalized(); return Matrix((x,y,z)).transposed()
def lathe(p,q,prof,m,ex=1,ey=1,x=None,seg=36):
    """solid of revolution from p to q; prof=[(t,r)..]; ex,ey squash the section"""
    L=(q-p).length; vs=[];n=len(prof)
    for t,r in prof:
        for k in range(seg): a=2*pi*k/seg; vs.append((r*ex*cos(a),r*ey*sin(a),t*L))
    fs=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n-1) for k in range(seg)]; fs+=[tuple(range(seg))[::-1],tuple((n-1)*seg+k for k in range(seg))]
    return mesh(vs,fs,m,True,Matrix.Translation(p)@frame(q-p,x).to_4x4())
def spl(pts,n=22):
    out=[]
    for i in range(n):
        t=i/(n-1)
        for (a,ra),(b,rb) in zip(pts,pts[1:]):
            if a<=t<=b: u=(t-a)/(b-a); u=u*u*(3-2*u); out.append((t,ra+(rb-ra)*u)); break
    return out
def capd(pts,n=26,e=.05):
    """round both ends"""
    o=[]
    for t,r in spl(pts,n):
        k=min(1,min(t,1-t)/e); o.append((t,max(.0005,r*math.sqrt(max(0,1-(1-k)**2)))))
    return o
def ball(p,r,m,s=(1,1,1),seg=32):
    vs=[];fs=[];R=seg//2
    for i in range(R+1):
        for k in range(seg): a=pi*i/R;b=2*pi*k/seg; vs.append((r*s[0]*sin(a)*cos(b),r*s[1]*sin(a)*sin(b),r*s[2]*cos(a)))
    for i in range(R):
        for k in range(seg): fs.append((i*seg+k,(i+1)*seg+k,(i+1)*seg+(k+1)%seg,i*seg+(k+1)%seg))
    return mesh(vs,fs,m,True,Matrix.Translation(p))
def box(c,s,m,bev=.004,rot=None,segs=3):
    x,y,z=[v/2 for v in s]; vs=[(a*x,b*y,g*z) for a in(-1,1) for b in(-1,1) for g in(-1,1)]; fs=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    M=Matrix.Translation(c)@(rot.to_4x4() if rot is not None else Matrix()); o=mesh(vs,fs,m,False,M)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=segs; b.harden_normals=False
    return o
def tube(pts,r,m,cyc=False,res=6):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for a,p in zip(s.points,pts): a.co=(*p,1)
    s.use_endpoint_u=not cyc; s.use_cyclic_u=cyc; s.order_u=3; o=bpy.data.objects.new('t',c); CUR.objects.link(o); c.materials.append(m); return o
def ik(S,H,a,b,pole):
    d=H-S; L=min(d.length,(a+b)*.999); d=d.normalized(); H=S+d*L; k=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(0,a*a-k*k)); p=(pole-d*pole.dot(d)).normalized(); return S+d*k+p*h,H
# ---------- the mannequin
def hand(w,d,n,W,curl=(.3,.3,.3,.3),th=.5,sc_=1,side=1):
    """w wrist, d finger direction, n back-of-hand direction; side=1 thumb towards d x n"""
    d=d.normalized(); n=(n-d*n.dot(d)).normalized(); s=d.cross(n)*side; k=sc_
    lathe(w-d*.004,w+d*.092*k,capd([(0,.024),(.35,.039),(.8,.043),(1,.036)],20,.16),W,1,.42,s)
    for i,c in enumerate(curl):
        o=w+d*(.088-.006*abs(i-1.3))*k+s*(.030-.0205*i)*k; L=[.040,.045,.042,.033][i]*k; a=0; p=o; r=.0098*k; ball(p,r*1.05,W,seg=16)
        for j in range(3):
            a+=c*[.75,1.0,.8][j]; v=d*cos(a)-n*sin(a); q=p+v*L*[1,.72,.6][j]; lathe(p,q,capd([(0,r*.98),(.5,r*1.06),(1,r*.9)],10,.2),W,seg=16); ball(q,r*.9,W,seg=16); p=q; r*=.94
    p=w+d*.028*k+s*.034*k; r=.0118*k; a=th
    for j in range(2):
        v=(d*cos(.75-a*.25*j)+s*sin(.75-a*.6*j)-n*.35*a*(1+j)).normalized(); q=p+v*[.040,.033][j]*k; ball(p,r,W,seg=16); lathe(p,q,capd([(0,r),(.5,r*1.08),(1,r*.9)],10,.2),W,seg=16); ball(q,r*.86,W,seg=16); p=q; r*=.92
def limb(p,q,r0,r1,r2,W): return lathe(p,q,capd([(0,r0*.72),(.22,r1),(.6,(r1+r2)/2),(1,r2*.8)],24,.07),W)
def arm(S,H,W,pole,hd,hn,side,curl=(.3,)*4,th=.5):
    E,H=ik(S,H,.29,.265,pole); limb(S,E,.045,.052,.036,W); ball(E,.037,W); limb(E,H,.034,.041,.025,W); ball(H,.026,W); hand(H,hd if hd is not None else (H-E),hn,W,curl,th,1.08,side)
def leg(S,F,W,pole,shoe):
    K,F=ik(S,F,.42,.41,pole); limb(S,K,.075,.082,.05,W); ball(K,.052,W); limb(K,F,.048,.060,.034,W); ball(F,.036,W)
    return F
def torso(P,lean,tw,W,T):
    """P pelvis centre. returns shoulders, neck, up"""
    R=Matrix.Rotation(tw,3,'Z')@Matrix.Rotation(lean,3,'X'); u=R@V((0,0,1)); x=R@V((1,0,0))
    lathe(P-u*.085,P+u*.085,capd([(0,.105),(.45,.152),(1,.126)],22,.2),W,1,.66,x)
    C=P+u*.15; lathe(P+u*.045,C+u*.33,capd([(0,.150),(.12,.146),(.36,.142),(.62,.165),(.80,.186),(1,.135)],40,.10),T,1,.64,x)
    for s in(-1,1): ball(C+u*.262+x*s*.195,.052,W)
    n=C+u*.33; lathe(n-u*.02,n+u*.085,capd([(0,.05),(.5,.043),(1,.046)],12,.05),W)
    return C+u*.262-x*.2,C+u*.262+x*.2,n+u*.075,x,u
def head(N,nod,turn,tilt,W,who):
    R=Matrix.Rotation(turn,3,'Z')@Matrix.Rotation(nod,3,'X')@Matrix.Rotation(tilt,3,'Y'); u=R@V((0,0,1)); x=R@V((1,0,0)); f=R@V((0,-1,0)); c=N+u*.115
    lathe(N-u*.012,N+u*.245,capd([(0,.040),(.3,.082),(.62,.101),(1,.082)],34,.30),W,.94,1.08,x)
    if who=='A':
        for s in(-1,1):
            g=c+f*.103+x*s*.043+u*.018; M=frame(f,x); tube([g+M@V((.034*cos(a),.031*sin(a),0)) for a in [2*pi*i/20 for i in range(20)]],.0042,BLACK,True); tube([g+x*s*.034+u*.006,c+x*s*.094+f*.075+u*.012,c+x*s*.098+u*.012-f*.01],.0034,BLACK)
        tube([c+f*.108-x*.011+u*.022,c+f*.112+u*.027,c+f*.108+x*.011+u*.022],.0036,BLACK)
    else:
        for s in(-1,1):
            q=c+x*s*.096+u*.012; lathe(q-x*s*.006,q+x*s*.036,capd([(0,.041),(.5,.044),(1,.036)],14,.25),CORAL); lathe(q-x*s*.018,q-x*s*.004,capd([(0,.036),(1,.038)],8,.3),BLACK)
        tube([c+x*.122*cos(a)+u*(.012+.128*sin(a))+u*.02*sin(a) for a in [pi*i/16 for i in range(17)]],.0085,CORAL)
    return u,x,f
def badge(C,x,u,T,who):
    f=x.cross(u)*1; f=f if f.y<0 else -f
    for s in(-1,1): tube([C+x*s*.055+u*.075-f*.03,C+x*s*.075+u*.02+f*.085,C+x*s*.045-u*.08+f*.120,C-u*.155+f*.122],.0045,WHITE if who=='A' else BLACK)
    box(C-u*.20+f*.122,(.068,.006,.092),WHITE,.003,Matrix((x,-f,u)).transposed()); box(C-u*.188+f*.1262,(.05,.002,.022),NAVY if who=='A' else CORAL,0,Matrix((x,-f,u)).transposed())
def phone(c,x,u,on=False):
    f=x.cross(u); box(c,(.074,.009,.152),BLACK,.004,Matrix((x,-f,u)).transposed(),4)
def person(who,at,pose,t=0,col=None):
    global CUR; old=CUR; CUR=col or FIG; W,T=(OAK,NAVY) if who=='A' else (BEECH,CORAL); X=at.x; s_=1 if who=='A' else -1
    F=lambda x,y,z:V((X+x,at.y+y,z))
    if pose.startswith('stand'):
        P=F(0,0,.93); L,R,N,x,u=torso(P,-.02,.10*s_,W,T); head(N,.02,.12*s_,.03*s_,W,who); badge(N-u*.08,x,u,T,who)
        for s in(-1,1):
            f=leg(P+x*s*.09-u*.05,F(s*.125,.02,.085),W,V((s*.1,-1,0)),0); lathe(f+V((0,.06,-.052)),f+V((s*.03,-.17,-.052)),capd([(0,.036),(.4,.046),(1,.040)],18,.22),W,1.0,.72,V((1,0,0)))
        if who=='A':
            arm(L,F(-.175,-.06,1.02),W,V((-1,.35,-.1)),V((.55,-.75,-.45)),V((-.75,-.5,.35)),-1,(.5,)*4,.3); arm(R,F(.175,-.06,1.02),W,V((1,.35,-.1)),V((-.55,-.75,-.45)),V((.75,-.5,.35)),1,(.5,)*4,.3)
        else:
            h=F(-.30,-.20,1.60); arm(L,h,W,V((-.7,-.1,-1)),V((-.02,-.05,1)),V((-.45,.9,.1)),1,(.25,.3,.35,.4),.6); phone(h+V((.012,-.050,.105)),V((.97,-.2,0)).normalized(),V((0,0,1)))
            arm(R,F(.31,.02,.70),W,V((.4,1,0)),V((-.05,-.12,-1)),V((1,0,0)),-1,(.35,)*4,.3)
    if pose.startswith('sit'):
        P=F(0,.02,.56); k=pose.split(':')[1]; ln={'type':-.0,'snap':.14,'end':-.1}[k]; ln=.13 if k=='type' else ln
        L,R,N,x,u=torso(P,ln,.0,W,T); bob=.02*sin(t*2*pi)
        if k=='type': head(N,.34+bob,.05*s_,0,W,who)
        if k=='snap': head(N,.42+bob*.6,-.12,0,W,who)
        if k=='end': head(N,.30 if who=='A' else -.12,0,.0,W,who)
        badge(N-u*.08,x,u,T,who)
        for s in(-1,1):
            f=leg(P+x*s*.09,F(s*.15,-.40,.085),W,V((s*.15,-.5,1)),0); lathe(f+V((0,.06,-.052)),f+V((s*.02,-.17,-.052)),capd([(0,.036),(.4,.046),(1,.040)],18,.22),W,1.0,.72,V((1,0,0)))
        z=.80
        if k=='type':
            for s,S in((-1,L),(1,R)):
                j=sin(2*pi*(2*t+.25*s)); c=[.42+.30*max(0,sin(2*pi*(3*t+.23*i+.4*s))) for i in range(4)]
                arm(S,F(s*.098+.012*sin(2*pi*(t+.3*s)),-.395,z+.058+.006*j),W,V((s*.9,.5,-.3)),V((-s*.22,-1,-.10)),V((0,-.1,1)),s,c,.5)
        if k=='snap':
            dz=.02*sin(2*pi*t); h=F(-.02,-.30,.985+dz); arm(R,h+V((.055,.0,-.02)),W,V((.8,.3,-.8)),V((-.55,-.5,.35)),V((.6,.6,.8)),1,(.5,)*4,.6)
            arm(L,h+V((-.085,.0,-.02)),W,V((-.8,.3,-.8)),V((.55,-.5,.35)),V((-.6,.6,.8)),-1,(.5,)*4,.6)
            q=h+V((-.012,-.085,.03)); g=V((0,.72,.7)).normalized(); o=phone(q,V((0,0,0)) if 0 else V((0,-.7,.72)).normalized(),V((1,0,0)))
        if k=='end' and who=='A':
            for s,S in((-1,L),(1,R)): arm(S,N+V((s*.165,-.05,.155)),W,V((s,-.35,.05)),V((-s*.55,.10,.75)),V((s,-.2,.35)),-s,(.45,)*4,.3)
        if k=='end' and who=='B':
            for s,S in((-1,L),(1,R)): arm(S,F(s*.36,-.06,1.55+.012*sin(2*pi*t)),W,V((s,-.2,-.5)),V((s*.12,-.1,1)),V((0,.9,.1)),-s,(1.45,)*4,1.1)
    CUR=old
# ---------- the room
def leaf(p,d,L,m):
    d=d.normalized(); s=d.cross(V((0,0,1))).normalized(); n=s.cross(d); vs=[];fs=[];k=9
    for i in range(k+1):
        t=i/k; w=L*.36*sin(pi*min(1,t*.93+.05))**.7*(.75+.45*t); c=p+d*L*t-V((0,0,1))*L*.35*t*t
        for j in(-1,-.5,0,.5,1): vs.append(c+s*w*j+n*(abs(j)*w*.28+.012*sin(t*14)*abs(j)))
    for i in range(k):
        for j in range(4): a=i*5+j; fs.append((a,a+1,a+6,a+5))
    o=mesh(vs,fs,m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.002; b=o.modifiers.new('u','SUBSURF'); b.levels=b.render_levels=1
def plant(c,h,n,seed):
    random.seed(seed); g=mat('leaf%d'%seed,hx('#2E6B38'),.35,coat=.3); lathe(c,c+V((0,0,.38)),capd([(0,.13),(.5,.17),(1,.18)],16,.05),mat('pot',hx('#D9D4CB'),.7)); st=mat('stem',hx('#6B4F35'),.8)
    for k in range(3):
        top=c+V((random.uniform(-.2,.2),random.uniform(-.12,.12),h*random.uniform(.75,1))); tube([c+V((0,0,.3)),(c+top)/2+V((.03*k,0,.1)),top],.012,st)
        for i in range(n):
            t=random.uniform(.35,1); p=(c+V((0,0,.35))).lerp(top,t); a=random.uniform(0,2*pi); leaf(p,V((cos(a),sin(a)*.8,random.uniform(.1,.9))),random.uniform(.2,.34),g)
def laptop(c,rot,m,open_=1.92,scr=None):
    R=Matrix.Rotation(rot,3,'Z'); x=R@V((1,0,0)); y=R@V((0,1,0)); z=V((0,0,1)); Rm=Matrix((x,y,z)).transposed()   # y points to the user
    box(c+z*.008,(.33,.23,.016),m,.006,Rm); box(c+z*.0165+y*-.015,(.285,.115,.001),BLACK,0,Rm)
    for r in range(5):
        for k in range(13): w=.0185; box(c+z*.0178+x*(k-6)*.0216+y*(-.058+.0215*r),(w,.0175,.003),KEY,.0012,Rm,2)
    box(c+z*.0165+y*.078,(.11,.062,.0008),m,0,Rm)
    a=open_; v=(-y*cos(a)*-1 if 0 else y*cos(a)*-0+y*(cos(a))+z*sin(a)); h=c+z*.014-y*.113; q=h+v*.108; nrm=x.cross(v); Rl=Matrix((x,nrm,v)).transposed(); box(q,(.33,.007,.216),m,.005,Rl)
    s=1 if nrm.dot(y)>0 else -1; d=nrm*s
    if scr:
        o=mesh([q-x*.158-v*.100+d*.0042,q+x*.158-v*.100+d*.0042,q+x*.158+v*.100+d*.0042,q-x*.158+v*.100+d*.0042],[(0,1,2,3)],scr,False); uv=o.data.uv_layers.new(); 
        for i,w in enumerate([(1,0),(0,0),(0,1),(1,1)]): uv.data[i].uv=w
def receipt(c,rot,L,mt,k=0):
    R=Matrix.Rotation(rot,3,'Z'); vs=[];fs=[];n=14
    for i in range(n+1):
        t=i/n-.5; z=.0012+k*.0015+.035*max(0,abs(t)*2-.55)**2*(1 if i>n/2 else .5)
        for s in(-.5,.5): vs.append(c+R@V((s*.078,t*L,0))+V((0,0,z)))
    for i in range(n): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    o=mesh(vs,fs,mt); uv=o.data.uv_layers.new()
    for p in o.data.polygons:
        for l in p.loop_indices: v=o.data.loops[l].vertex_index; uv.data[l].uv=(v%2,(v//2)/n)
def stool(c):
    lathe(c+V((0,0,.44)),c+V((0,0,.48)),capd([(0,.18),(1,.19)],8,.3),BEAM)
    for a in(.8,2.4,3.9,5.5): tube([c+V((.1*cos(a),.1*sin(a),.44)),c+V((.19*cos(a),.19*sin(a),0))],.013,BEAM)
def room():
    WALL=plaster('wall','#B9B2A9','#9E978F'); CEIL=mat('ceil',hx('#A9AEB3'),.9); FLOOR=plaster('floor','#CFC5B4','#BDB2A0',.8,.04,.38)
    mesh([(-5,2.2,0),(5,2.2,0),(5,2.2,4),(-5,2.2,4)],[(0,1,2,3)],WALL,False); mesh([(-5,-5,0),(5,-5,0),(5,2.2,0),(-5,2.2,0)],[(0,1,2,3)],FLOOR,False)
    for x in range(-6,7): box(V((x*.8,-1.4,.0002)),(.006,7.2,.0012),mat('g',hx('#A89E8E'),.8),0)
    for y in range(-6,3): box(V((0,y*.8,.0002)),(10,.006,.0012),mat('g',hx('#A89E8E'),.8),0)
    H=lambda y:3.05+.10*(2.2-y)
    mesh([(-5,2.2,H(2.2)),(5,2.2,H(2.2)),(5,-5,H(-5)),(-5,-5,H(-5))],[(0,1,2,3)],CEIL,False)
    for i in range(9): box(V((0,2.2-.8*i,H(2.2-.8*i)-.001)),(10,.006,.004),mat('j',hx('#7F858A'),.9),0)
    for x0,x1 in((-.62,-1.75),(.62,1.75)):   # beams run towards the camera and spread
        a=V((x0,2.2,H(2.2)-.10)); b=V((x1,-3.4,H(-3.4)-.10)); d=(b-a); o=box((a+b)/2,(.13,d.length,.20),BEAM,.006,Matrix((d.normalized().cross(V((0,0,1))),d.normalized(),d.normalized().cross(V((0,0,1))).cross(d.normalized()))).transposed())
    GL=mat('glow',(1,1,1),.5,emit=hx('#FFE3B8'),es=9)
    for x,y in((-.78,1.0),(.62,.4),(1.35,1.5),(-1.6,1.7)):
        z=H(y)-.42; tube([(x,y,H(y)),(x,y,z+.2)],.004,BLACK); lathe(V((x,y,z)),V((x,y,z+.24)),capd([(0,.045),(1,.045)],10,.04),WHITE); lathe(V((x,y,z-.004)),V((x,y,z+.001)),[(0,.036),(1,.036)],GL)
    for i in range(16): box(V((1.42+i*.085,2.17,1.5)),(.05,.05,3.0),PANEL,.006)   # ribbed wood on the right
    box(V((2.1,2.195,1.5)),(1.5,.01,3.0),BLACK,0); box(V((0,2.18,.05)),(10,.02,.10),WHITE,.003)
    box(V((-1.45,2.05,1.62)),(.85,.26,.035),BEAM,.004)
    random.seed(8); x=-1.82
    for i in range(12):
        w=random.uniform(.025,.055); h=random.uniform(.19,.29); box(V((x+w/2,2.05,1.64+h/2)),(w*.94,.18,h),[NAVY,WHITE,CORAL,BEAM,GRAPH][random.randrange(5)],.003); x+=w
    lathe(V((-1.17,2.05,1.64)),V((-1.17,2.05,1.80)),capd([(0,.05),(.5,.065),(1,.04)],16,.08),mat('vase',hx('#D98A5C'),.6))
    plant(V((1.18,1.55,0)),1.75,13,3); plant(V((-1.75,1.5,0)),1.15,9,6)
def table(items=True):
    box(V((0,-.18,.745)),(2.1,.74,.04),WHITE,.006)
    for x in(-.92,.92):
        for y in(-.46,.10): box(V((x,y,.365)),(.06,.06,.73),BEAM,.005)
    box(V((0,.10,.62)),(1.84,.03,.08),BEAM,.004); stool(V((XA,.42,0))); stool(V((XB,.42,0)))
    if items:
        laptop(V((XA,-.17,.766)),0,ALU,scr=None); rm=[image('r%d'%i,f'tex/r{i}.png') for i in range(4)]; random.seed(5)
        for i in range(9): receipt(V((XA-.30+random.uniform(-.05,.05),-.2+random.uniform(-.13,.13),.766)),random.uniform(-.5,.5),random.uniform(.17,.26),rm[i%4],i)
        for i in range(7): receipt(V((XB+random.uniform(-.09,.12),-.27+random.uniform(-.07,.07),.766)),random.uniform(-.6,.6),random.uniform(.17,.26),rm[i%4],i)
        c=V((XB+.33,-.14,.766)); 
        for dx,dy,sx,sy in((0,.095,.30,.004),(0,-.095,.30,.004),(-.15,0,.004,.19),(.15,0,.004,.19)): box(c+V((dx,dy,.055)),(sx,sy,.11),CORAL,.001)
        for i in range(14): receipt(c+V((random.uniform(-.045,.045),random.uniform(-.012,.012),.052+i*.0035)),random.choice([-1,1])*random.uniform(1.25,1.9),.17,rm[i%4],i)
XA,XB=-.46,.47
def area(p,to,s,e,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=c
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); o.visible_camera=False
area((-3.6,-2.2,2.5),(0,.6,1.1),2.2,175,(1,.965,.92),1.6); area((3.2,-3,2.2),(0,.5,1.2),2.4,55,(.86,.92,1)); area((0,1.2,2.95),(0,1.5,0),2.6,34,(1,.93,.84)); area((-1.2,1.9,2.9),(-.3,2.2,1.2),.9,14,(1,.86,.68))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.88,1); w.node_tree.nodes['Background'].inputs[1].default_value=.28
def camera(p,to,fov,f=None,foc=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle=rad(fov); sc.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(V(foc)-V(p)).length
# ---------- shots: cast(t) builds the people, BORD is the moving part (x0,x1,y0,y1 from bottom)
BORD=(0,1,0,1)
if SHOT in('empty','standA','standAB'):
    room(); camera((0,-4.3,1.30),(0,0,1.44),39.5,4,(0,0,1.3)); CUR=SET; box(V((0,1.35,.72)),(2.2,.5,.04),WHITE,.006); [box(V((x,1.35,.35)),(.06,.4,.70),BEAM,.005) for x in(-.95,.95)]; 
    def cast(t):
        if SHOT!='empty': person('A',V((-.40,0,0)),'stand')
        if SHOT=='standAB': person('B',V((.42,0,0)),'stand')
elif SHOT in('race','end'):
    room(); table(); camera((0,-3.45,1.42),(0,.2,1.26),46,4,(0,.3,1.2)); BORD=(0,1,.33,.56 if SHOT=="race" else .70)
    def cast(t): 
        k=('type','snap') if SHOT=='race' else ('end','end'); person('A',V((XA,.42,0)),'sit:'+k[0],t); person('B',V((XB,.42,0)),'sit:'+k[1],t)
elif SHOT=='closeA':
    room(); table(); camera((-1.02,-1.55,1.30),(-.52,.38,1.17),52,2.8,(XA,.3,1.2)); BORD=(0,1,.22,.65)
    def cast(t): person('A',V((XA,.42,0)),'sit:type',t); person('B',V((XB,.42,0)),'sit:snap',t)
elif SHOT=='closeB':
    room(); table(); camera((1.0,-1.55,1.36),(.52,.38,1.17),52,2.8,(XB,.3,1.2)); BORD=(0,1,.22,.65)
    def cast(t): person('B',V((XB,.42,0)),'sit:snap',t); person('A',V((XA,.42,0)),'sit:type',t)
elif SHOT=='macro':
    room(); table(); 
    for o in list(SET.objects): pass
    camera((XA-.34,-.42,1.06),(XA+.0,-.10,.835),40,2.4,(XA-.04,-.12,.80)); BORD=(0,1,.1,1)
    def cast(t): person('A',V((XA,.42,0)),'sit:type',t)
r=sc.render; r.engine='CYCLES'; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=PCT; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.sample_clamp_indirect=4; r.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35; r.threads_mode='AUTO'
def clear():
    for o in list(FIG.objects): d=o.data; bpy.data.objects.remove(o); (bpy.data.meshes if isinstance(d,bpy.types.Mesh) else bpy.data.curves).remove(d)
def shot(path,ext='PNG'): r.image_settings.file_format=ext; r.filepath=path; bpy.ops.render.render(write_still=True)
N=12
if MODE=='still': cast(0); shot(OUT)
if MODE=='mask':   # white people on nothing: used to put numbers and screens behind them
    r.film_transparent=True; cy.samples=24; cy.use_denoising=False
    for o in SET.objects: o.is_holdout=False; o.visible_camera=False
    r.image_settings.color_mode='RGBA'
    for i in range(*FR): clear(); cast(i/N); shot(f'{OUT}/{i:02d}.png')
if MODE=='anim':
    r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=BORD
    for i in range(*FR): clear(); cast(i/N); shot(f'{OUT}/{i:02d}.png')
