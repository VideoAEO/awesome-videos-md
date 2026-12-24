"""River wheel: two bolted rims, bent buckets, straight spokes, a timber channel that pours water on top.
The wheel stands upright and turns about the Y axis; the camera looks along +Y.
python wheel.py MODE outdir f0 f1 step [scale samples]"""
from core import *
from noise import fbm
A=args(); MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); SC=float(A[5]) if len(A)>5 else 1; SA=int(A[6]) if len(A)>6 else 24; REAL=MODE=='real'
s=setup(MODE,SA,SC,trans=6)
# part numbers: 1 spokes, 2 rims, 3 accent, 4 buckets, 5 accent edge, 6 white face, 7 bolts, 8 water, 9 frame, 10 pool
steel=mat('steel',1,(.20,.23,.24),.34,1.); rimm=mat('rim',2,(.46,.27,.12),.30,1.,coat=.2); cop=mat('accent',3,(.86,.50,.20),.24,1.); buck=mat('bucket',4,(.62,.40,.20),.30,1.); edge=mat('edge',5,(.90,.62,.30),.25,1.); face=mat('face',6,(.70,.68,.62),.32,1.); bolt=mat('bolt',7,(.62,.58,.50),.26,1.); frame=mat('frame',9,(.05,.07,.07),.42,.6,coat=.3); wood=mat('wood',2,(.30,.15,.06),.55,0.)
def rough(m,scale,k,stretch=(1,1,1),tint=.0):
    t=m.node_tree; b=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; w=t.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=scale; w.inputs['Detail'].default_value=7; t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],w.inputs[0])
    r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; q=b.inputs['Roughness'].default_value; r.inputs[3].default_value=q*.75; r.inputs[4].default_value=min(q*1.4,1); t.links.new(w.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Roughness'])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=k; bp.inputs['Distance'].default_value=.02; t.links.new(w.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    if tint:
        c=b.inputs['Base Color'].default_value[:]; cr=t.nodes.new('ShaderNodeMix'); cr.data_type='RGBA'; cr.inputs[6].default_value=tuple(x*(1-tint) for x in c[:3])+(1,); cr.inputs[7].default_value=tuple(min(x*(1+tint),1) for x in c[:3])+(1,); t.links.new(r.outputs[0],cr.inputs[0]); q0,q1=r.inputs[3].default_value,r.inputs[4].default_value; g=t.nodes.new('ShaderNodeMapRange'); g.inputs[1].default_value=.35; g.inputs[2].default_value=.65; t.links.new(w.outputs[0],g.inputs[0]); t.links.new(g.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[2],b.inputs['Base Color'])
if REAL: rough(steel,22,.02,(1,1,.25),.05); rough(rimm,9,.02,tint=.07); rough(buck,9,.02,(.4,2.5,1),.07); rough(frame,20,.02,tint=.05); rough(wood,4,.35,(.5,7,7),.45); rough(face,24,.015,tint=.03)
I=Matrix.Identity(4); UP=Rx(pi/2)                              # UP turns a Z-axis shape onto the wheel's Y axis
def at(a,r,y): return Ry(a)@Tr(0,y,r)                          # a=0 is the top, grows clockwise as seen by the camera
R0,R1,YW=1.98,2.46,.62; NB=24; NSP=10
rotor=empty('rotor'); fixed=empty('fixed')
def rimset(sg):
    y=sg*YW; P=[(lathe([(R0,-.035),(R1,-.035),(R1,.035),(R0,.035)],192),Tr(0,y,0)@UP,rimm),(lathe([(R1-.035,-.055),(R1+.02,-.055),(R1+.02,.055),(R1-.035,.055)],192),Tr(0,y,0)@UP,edge),(lathe([(R0-.02,-.055),(R0+.045,-.055),(R0+.045,.055),(R0-.02,.055)],192),Tr(0,y,0)@UP,edge)]
    for i in range(NB*2):
        for r in (R0+.10,R1-.10): P.append((cyl(.022,.05,8),at(2*pi*(i+.5)/(NB*2),r,y+sg*.04)@UP,bolt))
    for i in range(12): P.append((rbox(.30,.03,.36,.012),at(2*pi*(i+.5)/12,(R0+R1)/2,y+sg*.045),face)); [P.append((cyl(.02,.05,6),at(2*pi*(i+.5)/12,(R0+R1)/2+v,y+sg*.065)@Tr(u,0,0)@UP,bolt)) for u in(-.10,.10) for v in(-.12,0,.12)]
    return obj(join(P,'rim'),'rim',parent=rotor)
rims=[(rimset(g),g) for g in(-1,1)]
def spokeset(sg):
    out=[]
    for i in range(NSP):
        P=[(rbox(.15,.035,1.66,.008),Tr(0,sg*(YW-.05),1.17),steel),(rbox(.04,.12,1.66,.008),Tr(0,sg*(YW-.10),1.17),steel),(rbox(.26,.05,.22,.012),Tr(0,sg*(YW-.02),.44),face),(rbox(.26,.05,.20,.012),Tr(0,sg*(YW-.02),1.90),face)]
        for z in(.40,.48,1.85,1.94): P+= [(cyl(.018,.05,6),Tr(u,sg*(YW+.015),z)@UP,bolt) for u in(-.08,.08)]
        out.append((obj(join(P,'spoke'),f'spoke{sg}{i}',parent=rotor),2*pi*i/NSP))
    return out
spokes=spokeset(-1)+spokeset(1)
ties=obj(join([(cyl(.022,2*YW,12),at(2*pi*(i+.5)/NSP,1.30,0)@UP,cop) for i in range(NSP)]+[(tube([at(2*pi*(i+.5)/NSP+q*.0,1.30,g*(YW-.12))@Vector((0,0,0)) for q in(0,1)],.0,4),I,cop) for i in range(0) for g in(1,)]+[(lathe([(1.27,-.02),(1.33,-.02),(1.33,.02),(1.27,.02)],128),Tr(0,g*(YW-.10),0)@UP,cop) for g in(-1,1)],'ties'),'ties',parent=rotor)
# bent bucket: a floor along the drum and a lip that leans forward
def bucket():
    pr=[(0,R0+.01),(-.02,R0+.12),(.05,R0+.25),(.20,R0+.36),(.40,R0+.455)]; n=9; q=[]
    for k in range(n):                                          # smooth the outline
        u=k/(n-1)*(len(pr)-1); i=min(int(u),len(pr)-2); f=u-i; p=[pr[max(i-1,0)],pr[i],pr[i+1],pr[min(i+2,len(pr)-1)]]; q.append(tuple(.5*(2*p[1][c]+(p[2][c]-p[0][c])*f+(2*p[0][c]-5*p[1][c]+4*p[2][c]-p[3][c])*f*f+(3*p[1][c]-p[0][c]-3*p[2][c]+p[3][c])*f**3) for c in(0,1)))
    v=[];F=[];q=np.array(q); T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]*.014
    for y in(-YW+.03,YW-.03):
        for g in(1,-1): v+=[(p[0],y,p[1]) for p in q+N*g]
    ix=lambda a,b,k:(a*2+b)*n+k
    for k in range(n-1):
        F.append((ix(0,0,k),ix(1,0,k),ix(1,0,k+1),ix(0,0,k+1))); F.append((ix(0,1,k),ix(0,1,k+1),ix(1,1,k+1),ix(1,1,k)))
        for a in(0,1): F.append((ix(a,0,k),ix(a,0,k+1),ix(a,1,k+1),ix(a,1,k)))
    for k in(0,n-1): F.append((ix(0,0,k),ix(0,1,k),ix(1,1,k),ix(1,0,k)))
    lip=cyl(.018,2*YW-.06,10); arc=2*pi/NB*R0*.94; return join([(mesh(v,F,'b'),I,buck),(lip,Tr(q[-1][0],0,q[-1][1])@UP,edge),(rbox(arc,2*YW-.06,.02,0),Tr(.15,0,R0),buck)],'bucket'),q[-1]
bme,LIP=bucket(); buckets=[(obj(bme,f'bucket{i}',parent=rotor),2*pi*i/NB) for i in range(NB)]
# hub, axle, bearings
H=[(cyl(.17,2.5,48,.02),UP,face)]
for g in(-1,1):
    H.append((lathe([(.16,-.05),(.56,-.05),(.56,.02),(.50,.05),(.34,.05),(.30,.16),(.16,.16)],96),Tr(0,g*(YW-.03),0)@(UP if g<0 else Rx(-pi/2)),rimm)); H+= [(cyl(.026,.07,6),at(2*pi*(i+.5)/16,.45,g*(YW+.04))@UP,bolt) for i in range(16)]; H.append((lathe([(.33,-.0),(.36,-.0),(.36,.06),(.33,.06)],96),Tr(0,g*(YW),0)@(UP if g<0 else Rx(-pi/2)),cop))
hub=obj(join(H,'hub'),'hub',parent=rotor)
S=[]
for g in(-1,1):
    y=g*1.12; S.append((rbox(.62,.24,.50,.05,3),Tr(0,y,-.02),frame)); S.append((lathe([(.175,-.14),(.27,-.14),(.27,.14),(.175,.14)],64),Tr(0,y,0)@UP,cop)); S+=[(cyl(.03,.10,6),Tr(u,y+w,.24),bolt) for u in(-.23,.23) for w in(-.05,.05)]
    for sx in(-1,1):
        L=math.hypot(1.25,2.9); S.append((rbox(.17,.15,L,.015),Tr(sx*.80,y,-1.66)@Ry(-sx*math.atan2(1.25,2.9))@Tr(0,0,0),frame)); S+=[(cyl(.024,.19,6),Tr(sx*(.18+1.25*u),y,-.21-2.9*u)@UP,bolt) for u in(.06,.12,.88,.94)]
    S.append((rbox(1.75,.10,.13,.01),Tr(0,y,-1.75),frame)); S+=[(cyl(.024,.15,6),Tr(u,y,-1.75)@UP,bolt) for u in(-.76,-.68,.68,.76)]; S.append((rbox(3.3,.34,.16,.02),Tr(0,y,-3.12),frame))
legs=obj(join(S,'legs'),'legs',parent=fixed)
# timber channel with a small gate
Cc=[]; zc=2.72; x0,x1=-5.6,-.22
for g in(-1,1):
    for k in range(3): Cc.append((rbox(x1-x0,.05,.135,.008),Tr((x0+x1)/2,g*.52,zc+.0+k*.14),wood))
    for i in range(7): Cc.append((rbox(.09,.07,.60,.008),Tr(x1-.30-i*.84,g*.57,zc+.08),wood)); Cc+=[(cyl(.017,.03,6),Tr(x1-.30-i*.84,g*.61,zc+q)@UP,bolt) for q in(.0,.14,.28)]
for k in range(8): Cc.append((rbox(x1-x0,.13,.05,.006),Tr((x0+x1)/2,-.46+k*.131,zc-.10),wood))
for i in range(7): Cc.append((rbox(.09,1.30,.08,.008),Tr(x1-.30-i*.84,0,zc-.18),wood)); Cc.append((rbox(.07,1.30,.06,.008),Tr(x1-.30-i*.84,0,zc+.40),wood)) if i%2 else None
for k,x in enumerate((-2.9,-5.0)):
    for g in(-1,1): Cc.append((rbox(.15,.15,5.6,.015),Tr(x,g*.55,zc-3.05),wood))
    Cc.append((rbox(.10,1.4,.14,.01),Tr(x,0,zc-1.2),wood)); 
Cc.append((rbox(.06,1.02,.05,.008),Tr(x1,0,zc-.07),edge))
flume=obj(join([c for c in Cc if c],'flume'),'flume',parent=fixed)
# ---- water
W0=.80; g_=6.2; rng=np.random.default_rng(7)
def turn(t): u=max(t-1.9,0.); return W0*(u-.5*(1-math.exp(-2*u)))
def spd(t): u=max(t-1.9,0.); return W0*(1-math.exp(-2*u))
wat=mat('water',8,(.90,.97,1.) if REAL else (1,1,1),.03,0.,ior=1.33,trans=.96); foam=mat('foam',8,(.93,.97,1.),.25,0.,ior=1.33,trans=.45)
def blank(name,m): me=bpy.data.meshes.new(name); me.materials.append(m); return link(bpy.data.objects.new(name,me))
def put(o,V,F):
    me=o.data; me.clear_geometry(); o.hide_render=len(V)==0
    if len(V)==0: return
    F=np.asarray(F,np.int32); n=F.shape[1]; me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,n,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(len(F),n,np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
def tubes(P,rad,sides=6):
    """P (n,k,3) paths, rad (n,k): one mesh of many round strands."""
    n,k,_=P.shape; T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; B=np.cross(T,np.array([0,1.,0])); B/=np.linalg.norm(B,axis=2,keepdims=True)+1e-9; N=np.cross(T,B); a=np.arange(sides)*2*pi/sides
    V=(P[:,:,None]+rad[:,:,None,None]*(B[:,:,None]*np.cos(a)[None,None,:,None]+N[:,:,None]*np.sin(a)[None,None,:,None])).reshape(-1,3); i=np.arange(n)[:,None,None]*k*sides; j=np.arange(k-1)[None,:,None]*sides; q=np.arange(sides)[None,None]; b=i+j; q2=(q+1)%sides
    return V,np.stack([b+q,b+q2,b+sides+q2,b+sides+q],-1).reshape(-1,4)
ico=bpy.data.meshes.new('ico'); _b=bmesh.new(); bmesh.ops.create_icosphere(_b,subdivisions=2,radius=1); _b.to_mesh(ico); IV=np.array([v.co for v in ico.vertices]); IF=np.array([p.vertices for p in ico.polygons])
def drops(P,V,r):
    """Little drops stretched along their speed."""
    if len(P)==0: return np.zeros((0,3)),IF
    sp=np.linalg.norm(V,axis=1); D=V/(sp[:,None]+1e-6); st=r*(1+np.minimum(sp*.16,1.6)); al=IV@D.T; X=P[:,None]+IV[None]*r[:,None,None]+(al.T*(st-r)[:,None])[...,None]*D[:,None]; F=(np.arange(len(P))[:,None,None]*len(IV)+IF[None]).reshape(-1,3); return X.reshape(-1,3),F
sheet=blank('sheet',wat); stro=blank('strands',wat if REAL else foam); dro=blank('drops',foam)
FALLZ=-2.95 if REAL else -13.
def lip(a): c,s_=np.cos(a),np.sin(a); return LIP[0]*c+LIP[1]*s_,-LIP[0]*s_+LIP[1]*c
NST=64 if REAL else 7; sty=rng.uniform(-YW+.08,YW-.08,(NB,NST)); stq=rng.random((NB,NST)); stw=rng.random((NB,NST,3))
ND=26000 if REAL else 0; dq=rng.random((ND,8))
def water(t):
    on=t>2.0; G=float(np.clip((t-2.0)/.5,0,1))
    if not on: [put(o,[],IF) for o in(sheet,stro,dro)]; return
    # the sheet that leaves the channel
    nx,ny=70,26; e=np.linspace(-1,1,ny); L=(.9+5.0) ; u=np.linspace(0,1,nx); run_=np.minimum(u*6.2,5.3)-5.45; tau=np.maximum(u*6.2-5.3,0)/1.9*G; x=run_+1.9*tau+(1-G)*0; zt=zc+.10-.5*g_*tau**2; X,Y=np.meshgrid(x,e*.47,indexing='ij'); Z=np.repeat(zt[:,None],ny,1); nz=fbm_grid(X*2.2-t*4.2,Y*3.6,t*1.3)-.5; w=np.clip(tau*5,0,1)[:,None]; Z=Z+nz*(.055+.10*w); X=X+nz*.10*w; Y=Y*(1-.10*w)
    th=(.075-.045*w)*np.ones_like(X)*(1-e**8)[None]+.004; top=np.stack([X,Y,Z],-1); bot=np.stack([X-.55*th*w,Y,Z-th],-1); V=np.concatenate([top.reshape(-1,3),bot.reshape(-1,3)]); m=nx*ny; ix=np.arange(m).reshape(nx,ny); q=np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4); F=[q[:,::-1],q+m]
    for a,b in((ix[:,0],1),(ix[:,-1],-1),(ix[0],-1),(ix[-1],1)): r_=np.stack([a[:-1],a[1:],a[1:]+m,a[:-1]+m],-1); F.append(r_[:,::b])
    put(sheet,V,np.concatenate(F))
    # strands that spill from the buckets on the way down
    P=[];Rr=[]; K=26; tm=.95 if REAL else 2.1
    for i in range(NB):
        a0=(2*pi*i/NB+turn(t))%(2*pi)
        if not 1.15<a0<3.35: continue
        for j in range(NST):
            ta=np.linspace(0,tm,K)*(.55+.45*stq[i,j] if REAL else 1.); ab=a0-(turn(t)-np.array([turn(t-q) for q in ta])); ok=np.clip((ab-1.12-.30*stw[i,j,0])/.22,0,1)*np.clip((3.0+.2*stw[i,j,1]-ab)/.35,0,1)*np.array([float(t-q>2.15) for q in ta]); lx,lz=lip(ab); W_=np.array([spd(t-q) for q in ta]); vx=W_*lz*.9+.10; vz=-W_*lx*.9
            y=sty[i,j]+.05*np.sin(ta*9+stw[i,j,2]*9+t*2)*ta+.06*(stw[i,j,1]-.5)*ta*3; p=np.stack([lx+vx*ta+.03*np.sin(ta*13+stw[i,j,0]*30),y,lz+vz*ta-.5*g_*ta**2],-1); r=(.004+.020*stq[i,j]**3)*(1-.45*ta/tm)*(1+.5*np.sin(ta*22+stw[i,j,0]*40-t*5)) if REAL else np.full(K,.011); r=r*ok*np.clip((p[:,2]-FALLZ)*8,0,1); 
            if r.max()>1e-4: P.append(p); Rr.append(r)
    put(stro,*(tubes(np.array(P),np.array(Rr)) if P else ([],IF)))
    if not REAL: put(dro,[],IF); return
    # loose drops: splash on top, spray off the buckets, bounce at the pool
    life=.55+.75*dq[:,0]; ph=(t/life+dq[:,1]); n=np.floor(ph); ag=(ph-n)*life; bt=t-ag; h=lambda c:np.modf(np.abs(np.sin(n*12.9898*c+dq[:,2]*78.233*c))*43758.5453)[0]; k=dq[:,3]; A_,B_,C_=h(1.),h(1.7),h(2.3)
    P=np.zeros((ND,3)); V=np.zeros((ND,3)); s1=k<.34; s2=(k>=.34)&(k<.66); s3=k>=.66; y=(B_-.5)*1.05
    P[s1]=np.c_[.50+.35*A_[s1],y[s1],2.40-.12*A_[s1]]; V[s1]=np.c_[.4+2.2*C_[s1],(dq[s1,4]-.5)*1.6,.5+2.1*dq[s1,5]**1.5]
    ab=1.15+1.75*A_; lx,lz=lip(ab); W_=np.array([spd(q) for q in bt]); P[s2]=np.c_[lx,y,lz][s2]; V[s2]=np.c_[W_*lz+.25*C_+.1,(dq[:,4]-.5)*.5,-W_*lx-.2*dq[:,5]][s2]
    P[s3]=np.c_[.3+2.3*A_[s3]**.8,y[s3]*1.1,np.full(s3.sum(),-2.95)]; V[s3]=np.c_[(C_[s3]-.4)*1.3,(dq[s3,4]-.5)*1.4,.6+2.3*dq[s3,5]**1.8]
    X=P+V*ag[:,None]; X[:,2]-=.5*g_*ag**2; Vn=V.copy(); Vn[:,2]-=g_*ag; r=.0022+.0085*dq[:,6]**6; r=r*np.clip(ag*14,0,1)*np.clip((life-ag)*8,0,1); ok=(bt>2.25)&(X[:,2]>-2.96)&(r>.001); put(dro,*drops(X[ok],Vn[ok],r[ok]))
def fbm_grid(X,Y,t):
    return .5+.25*(np.sin(X*1.7+Y*1.1+t)+.7*np.sin(X*3.1-Y*2.3-t*1.4)+.5*np.sin(X*5.3+Y*4.7+t*2.1)+.35*np.sin(X*9.1-Y*7.9+t*2.7))/1.6
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wheel_path.py')).read())
if REAL:
    pool=mat('pool',10,(.010,.035,.032),.04,0.,ior=1.33); t=pool.node_tree; b=t.nodes['Principled BSDF']; ns=[]
    tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); t.links.new(tc.outputs['Object'],mp.inputs[0]); n1=t.nodes.new('ShaderNodeTexNoise'); n1.noise_dimensions='4D'; n1.inputs['Scale'].default_value=2.6; n1.inputs['Detail'].default_value=5; t.links.new(mp.outputs[0],n1.inputs[0]); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.12; t.links.new(n1.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    pl=obj(mesh([(-60,-60,-2.97),(60,-60,-2.97),(60,60,-2.97),(-60,60,-2.97)],[(0,1,2,3)]),'pool',pool,smooth=None)
    # out-of-focus river bank: deep greens with warm gaps of sun
    w=s.world.node_tree; bg=w.nodes['Background']; tc=w.nodes.new('ShaderNodeTexCoord'); a1=w.nodes.new('ShaderNodeTexNoise'); a1.inputs['Scale'].default_value=1.7; a1.inputs['Detail'].default_value=1.2; a1.inputs['Roughness'].default_value=.35; w.links.new(tc.outputs['Generated'],a1.inputs[0]); a2=w.nodes.new('ShaderNodeTexVoronoi'); a2.feature='SMOOTH_F1'; a2.inputs['Scale'].default_value=11; a2.inputs['Smoothness'].default_value=.35; w.links.new(tc.outputs['Generated'],a2.inputs[0]); mr=w.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHERSTEP'; mr.inputs[1].default_value=.34; mr.inputs[2].default_value=.16; w.links.new(a2.outputs[0],mr.inputs[0]); mu=w.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=.09; w.links.new(mr.outputs[0],mu.inputs[0]); w.links.new(a1.outputs[0],mu.inputs[2]); cr=w.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='EASE'; E=cr.color_ramp.elements; E[0].position=.30; E[0].color=(.004,.016,.017,1); E[1].position=.90; E[1].color=(1.3,.92,.45,1); q=E.new(.54); q.color=(.020,.060,.046,1); q=E.new(.70); q.color=(.14,.17,.075,1); w.links.new(mu.outputs[0],cr.inputs[0]); w.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.95
    area((6.5,7.5,6.0),(0,0,.5),(2.6,2.6),1500,(1,.80,.55)); area((-6,-6,6.5),(0,0,0),(5,3),420,(.75,.90,1.)); area((7,-5,1.5),(1,0,0),(1.2,5),330,(1,.88,.70)); area((0,4.5,-.5),(0,0,0),(5,2.5),150,(.70,1.,.85))
    camera(cam_at,F0,F1,1.6)
else: camera(cam_at,F0,F1)
def per(t):
    rotor.rotation_euler[1]=turn(t)
    for (o,g) in rims: q=ease(.05,.95,t) if g>0 else ease(.55,1.45,t); o.location.y=g*3.2*(1-q); o.hide_render=q<=0
    for i,(o,a) in enumerate(spokes):
        k=i%NSP; b0=.30+.03*k+(.35 if i<NSP else 0); q=ease(b0,b0+.7,t); o.matrix_local=Ry(a+.5*(1-q))@Matrix.Diagonal((1,1,max(q,.02),1)); o.hide_render=q<=0
    for i,(o,a) in enumerate(buckets): b0=.75+i*.035; q=ease(b0,b0+.6,t); o.matrix_local=Ry(a)@Tr(0,0,1.7*(1-q)); o.hide_render=q<=0
    q=ease(.25,1.0,t); hub.scale=(q,1,q); hub.hide_render=q<=0; ties.hide_render=t<.95; q=ease(1.15,1.95,t); legs.location.z=-3.5*(1-q); legs.hide_render=q<=0; q=ease(1.2,2.05,t); flume.location.x=-5.5*(1-q); flume.hide_render=q<=0
    water(t)
    if REAL: mp.inputs['Location'].default_value=(-t*.5,0,0); n1.inputs['W'].default_value=t*.7
run(MODE,OUT,F0,F1,ST,per)
