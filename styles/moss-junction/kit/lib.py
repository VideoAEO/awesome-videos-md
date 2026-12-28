# Moss Junction: a model railway built from code. Blender 5 (pip install bpy), Cycles, CPU.
import bpy, math, numpy as np
from mathutils import Vector, Matrix
R=np.random.default_rng
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; return s
# ---------- materials
_M={}
class NT:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']
    def n(s,k,**a):
        x=s.t.nodes.new('ShaderNode'+k)
        for q,v in a.items(): setattr(x,q,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def pos(s,obj=True):
        c=s.n('TexCoord'); return c.outputs['Object']
    def noise(s,scale,detail=3,src=None,rough=.55):
        x=s.n('TexNoise'); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; s.l(src or s.pos(),x.inputs['Vector']); return x.outputs[0]
    def ramp(s,f,stops):
        x=s.n('ValToRGB'); e=x.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1)
        s.l(f,x.inputs[0]); return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=mode)
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'links') or hasattr(v,'node'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=v if i==0 else (*v,1)
        return x.outputs[2]
    def bump(s,h,st=.3,d=.03):
        x=s.n('Bump'); x.inputs['Strength'].default_value=st; x.inputs['Distance'].default_value=d; s.l(h,x.inputs['Height']); s.l(x.outputs[0],s.b.inputs['Normal'])
def paint(name,c,rough=.38,metal=0,wear=.12,coat=0):
    """model paint: a flat colour, a little uneven, like acrylic from a brush"""
    if name in _M: return _M[name]
    m=NT(name); f=m.noise(3.1,4); d=tuple(x*(1-wear*2.2) for x in c); l=tuple(min(1,x*(1+wear)+.01*wear) for x in c)
    m.l(m.ramp(f,[(.32,d),(.62,l)]),m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value=rough; m.b.inputs['Metallic'].default_value=metal; m.b.inputs['Coat Weight'].default_value=coat
    m.bump(m.noise(26,2),.12,.02); _M[name]=m.m; return m.m
def plain(name,c,rough=.6,emit=0):
    if name in _M: return _M[name]
    m=NT(name); m.b.inputs['Base Color'].default_value=(*c,1); m.b.inputs['Roughness'].default_value=rough
    if emit: m.b.inputs['Emission Color'].default_value=(*c,1); m.b.inputs['Emission Strength'].default_value=emit
    _M[name]=m.m; return m.m
def brick(name,c1,c2,mort,scale=1.,w=.62,h=.26,rough=.85,bump=.6):
    if name in _M: return _M[name]
    m=NT(name); uv=m.n('UVMap'); b=m.n('TexBrick'); m.l(uv.outputs[0],b.inputs['Vector']); b.inputs['Scale'].default_value=scale
    b.inputs['Color1'].default_value=(*c1,1); b.inputs['Color2'].default_value=(*c2,1); b.inputs['Mortar'].default_value=(*mort,1); b.inputs['Mortar Size'].default_value=.028; b.inputs['Mortar Smooth'].default_value=.3
    b.inputs['Brick Width'].default_value=w; b.inputs['Row Height'].default_value=h; b.inputs['Bias'].default_value=-.1
    n=m.noise(1.3,5); m.l(m.mix(.55,b.outputs[0],m.ramp(n,[(.3,(.42,.42,.42)),(.68,(1.,1.,1.))]),'MULTIPLY'),m.b.inputs['Base Color'])
    inv=m.n('Math',operation='SUBTRACT'); inv.inputs[0].default_value=1; m.l(b.outputs[1],inv.inputs[1]); m.bump(inv.outputs[0],bump,.04); m.b.inputs['Roughness'].default_value=rough; _M[name]=m.m; return m.m
def leafmat(name,dark,light):
    if name in _M: return _M[name]
    m=NT(name); a=m.n('Attribute',attribute_name='tone'); o=m.n('ObjectInfo'); c=m.ramp(a.outputs[2],[(0,tuple(x*.35 for x in dark)),(.45,dark),(1,light)])
    m.l(m.mix(.35,c,m.ramp(o.outputs['Random'],[(0,(.62,.75,.45)),(.5,(1,1,1)),(1,(1.,.86,.55))]),'MULTIPLY'),m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value=.8; m.b.inputs['Specular IOR Level'].default_value=.25
    _M[name]=m.m; return m.m
def image_mat(name,path,rough=.55,emit=0):
    m=NT(name); i=m.n('TexImage'); i.image=bpy.data.images.load(path) if path else None; m.l(i.outputs[0],m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value=rough; m.img=i
    if emit: m.l(i.outputs[0],m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value=emit
    return m
# ---------- mesh builder: everything of one model goes into one mesh
class Geo:
    def __init__(s): s.v=[];s.f=[];s.mi=[];s.uv=[];s.sm=[];s.n=0;s.mats=[];s.tone=None
    def mat(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s,v,faces,m,M=None,uv=None,smooth=False):
        v=np.asarray(v,float).reshape(-1,3)
        if M is not None: A=np.array(M); v=v@A[:3,:3].T+A[:3,3]
        k=s.mat(m)
        for i,f in enumerate(faces):
            s.f.append([q+s.n for q in f]); s.mi.append(k); s.sm.append(smooth); s.uv.append(uv[i] if uv is not None else [(0,0)]*len(f))
        s.v.append(v); s.n+=len(v)
    def box(s,c,d,m,M=None,bev=0):
        x,y,z=np.array(d)/2; cx,cy,cz=c
        if bev:
            b=min(bev,x*.49,y*.49,z*.49); P=[]
            for sx in(-1,1):
                for sy in(-1,1):
                    for sz in(-1,1): P+= [(sx*x,sy*(y-b),sz*(z-b)),(sx*(x-b),sy*y,sz*(z-b)),(sx*(x-b),sy*(y-b),sz*z)]
            I=lambda sx,sy,sz,a:((sx>0)*4+(sy>0)*2+(sz>0))*3+a
            F=[[I(q,-1,-1,0),I(q,1,-1,0),I(q,1,1,0),I(q,-1,1,0)][::q] for q in(1,-1)]+[[I(-1,q,-1,1),I(1,q,-1,1),I(1,q,1,1),I(-1,q,1,1)][::-q] for q in(1,-1)]+[[I(-1,-1,q,2),I(1,-1,q,2),I(1,1,q,2),I(-1,1,q,2)][::q] for q in(1,-1)]
            for a in(-1,1):
                for b_ in(-1,1):
                    F+=[[I(a,b_,-1,0),I(a,b_,-1,1),I(a,b_,1,1),I(a,b_,1,0)],[I(a,-1,b_,0),I(a,-1,b_,2),I(a,1,b_,2),I(a,1,b_,0)],[I(-1,a,b_,1),I(-1,a,b_,2),I(1,a,b_,2),I(1,a,b_,1)]]
                    F+=[[I(a,b_,c_,0),I(a,b_,c_,1),I(a,b_,c_,2)] for c_ in(-1,1)]
            P=np.array(P)+c; s.add(P,F,m,M); return
        P=np.array([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)])+c
        F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]; UV=[]
        for f in F:
            q=P[list(f)]; e1=abs(q[1]-q[0]).sum(); e2=abs(q[2]-q[1]).sum(); o=(q[0][0]+q[0][1]*.7,q[0][2]); UV.append([(o[0],o[1]),(o[0]+e1,o[1]),(o[0]+e1,o[1]+e2),(o[0],o[1]+e2)])
        s.add(P,F,m,M,UV)
    def lathe(s,prof,m,M=None,seg=28,smooth=True,cap=True):
        """profile = [(radius,height)...] round the z axis"""
        a=np.arange(seg)/seg*2*math.pi; P=[];F=[];k=len(prof)
        for r,z in prof: P+=[(r*math.cos(q),r*math.sin(q),z) for q in a]
        for j in range(k-1):
            for i in range(seg): i2=(i+1)%seg; F.append((j*seg+i,j*seg+i2,(j+1)*seg+i2,(j+1)*seg+i))
        s.add(P,F,m,M,smooth=smooth)
        if cap:
            for j,rev in((0,1),(k-1,0)):
                if prof[j][0]>1e-4: r,z=prof[j]; q=[(r*math.cos(x),r*math.sin(x),z) for x in a]; s.add(q,[list(range(seg))[::-1] if rev else list(range(seg))],m,M)
    def cyl(s,a,b,r,m,seg=18,M=None,smooth=True,r2=None):
        a,b=Vector(a),Vector(b); d=b-a; T=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); s.lathe([(r,0),(r if r2 is None else r2,d.length)],m,(M@T) if M else T,seg,smooth)
    def ball(s,c,r,m,M=None,seg=16,sq=(1,1,1)):
        T=Matrix.Translation(c)@Matrix.Diagonal((*sq,1)); s.lathe([(max(1e-5,r*math.sin(q)),-r*math.cos(q)) for q in np.linspace(0,math.pi,seg//2+1)],m,(M@T) if M else T,seg,cap=False)
    def tris(s,V,m,tone=None):
        """many loose quads at once: V = (n,4,3)"""
        n=len(V); k=s.mat(m); s.f+= (np.arange(n*4).reshape(-1,4)+s.n).tolist(); s.mi+=[k]*n; s.sm+=[False]*n; s.uv+=[[(0,0)]*4]*n; s.v.append(V.reshape(-1,3)); s.n+=n*4
        s.tone=(s.tone or [])+[(s.n-n*4,s.n,tone)]
    def mesh(s,name):
        me=bpy.data.meshes.new(name); V=np.concatenate(s.v).astype(np.float32); L=np.array([len(f) for f in s.f],np.int32); I=np.fromiter((q for f in s.f for q in f),np.int32)
        me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(len(I)); me.loops.foreach_set('vertex_index',I); me.polygons.add(len(L)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(L)[:-1]].astype(np.int32))
        me.polygons.foreach_set('material_index',np.array(s.mi,np.int32)); me.polygons.foreach_set('use_smooth',np.array(s.sm,bool))
        u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.fromiter((q for f in s.uv for p in f for q in p),np.float32))
        if s.tone:
            t=np.zeros(len(V),np.float32)
            for a,b,x in s.tone: t[a:b]=np.repeat(x,4)
            at=me.attributes.new('tone','FLOAT','POINT'); at.data.foreach_set('value',t)
        for m in s.mats: me.materials.append(m)
        me.update(calc_edges=True); return me
    def obj(s,name,loc=(0,0,0),rot=(0,0,0)): return inst(s.mesh(name),loc,rot)
def inst(me,loc=(0,0,0),rot=(0,0,0),sc=1.):
    o=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3 if np.isscalar(sc) else sc; return o
# ---------- track
class Path:
    def __init__(s,pts,step=.1):
        P=np.array(pts,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=int(d[-1]/step)+1; t=np.linspace(0,d[-1],n); s.L=d[-1]; s.t=t; s.P=np.stack([np.interp(t,d,P[:,i]) for i in range(2)],1); s.z=0
    def at(s,u):
        x=[np.interp(u,s.t,s.P[:,i]) for i in range(2)]
        if u<0: x=s.P[0]+(s.P[1]-s.P[0])/s.t[1]*u
        if u>s.L: x=s.P[-1]+(s.P[-1]-s.P[-2])/s.t[1]*(u-s.L)
        return np.array(x)
def arc(cx,cy,r,a0,a1,n=60): return [(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.radians(np.linspace(a0,a1,n))]
RAILZ=.42
def track(path,z=0,bed=True,seed=1,holes=(),stone=((.30,.28,.26),(.50,.47,.44),(.20,.18,.17)),dens=34):
    g=Geo(); wood=paint('sleeper',(.070,.045,.030),.8,0,.25); steel=paint('rail',(.62,.47,.28),.28,1,.12); rust=paint('railside',(.20,.115,.06),.7,.3,.2); P=path.P; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0]],1)
    for u in np.arange(.3,path.L,.62):
        i=min(int(u/path.t[1]),len(P)-1); c=P[i]; M=Matrix.Translation((*c,z))@Matrix.Rotation(math.atan2(T[i,1],T[i,0]),4,'Z'); g.box((0,0,.17),(.26,2.5,.18),wood,M,bev=.03)
        for q in(-.72,.72): g.box((0,q,.28),(.2,.3,.05),rust,M)
    k=slice(None,None,3); PP,NN=P[k],N[k]
    for q in(-.72,.72):
        for w,z0,z1,m in((.05,.26,.36,rust),(.075,.36,RAILZ,steel)):
            a=PP+NN*(q-w); b=PP+NN*(q+w); n=len(PP); V=np.concatenate([np.c_[a,np.full(n,z+z0)],np.c_[b,np.full(n,z+z0)],np.c_[b,np.full(n,z+z1)],np.c_[a,np.full(n,z+z1)]]); F=[]
            for i in range(n-1):
                for j in range(4): j2=(j+1)%4; F.append((j*n+i,j*n+i+1,j2*n+i+1,j2*n+i))
            g.add(V,F,m)
    o=g.obj('track')
    if bed: 
        r=R(seed); n=int(path.L*3.6*dens); i=r.integers(0,len(P),n); w=r.normal(0,.95,n); w=np.where(abs(w)>2.1,r.uniform(-1.4,1.4,n),w); c=P[i]+N[i]*w[:,None]+T[i]*r.uniform(-.1,.1,n)[:,None]; zz=z+.02+np.clip((1.75-abs(w))*.10,0,.12)+r.uniform(-.02,.06,n); keep=np.ones(n,bool)
        stones(np.c_[c,zz][keep],r.uniform(.05,.125,keep.sum()),stone,seed)
        V=np.concatenate([np.c_[P[k]+N[k]*q,np.full(len(P[k]),z+h)] for q,h in((-2.1,-.03),(-1.3,.1),(1.3,.1),(2.1,-.03))]); n=len(P[k]); g=Geo(); g.add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(3) for i in range(n-1)],paint('bedsoil',(.13,.11,.095),.95,0,.3)); g.obj('bed')
    return o
_ico=None
def stones(P,S,cols,seed=1,flat=.75):
    """thousands of little chips as one mesh"""
    r=R(seed); n=len(P); base=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1),(1.2,0,0),(0,1.2,0),(0,0,1.2),(-1.2,0,0),(0,-1.2,0),(0,0,-1.2)],float)[4:]; F=np.array([(0,1,2),(1,3,2),(3,4,2),(4,0,2),(1,0,5),(3,1,5),(4,3,5),(0,4,5)])
    V=base[None]*r.uniform(.6,1.25,(n,6,1)); a=r.uniform(0,6.28,n); c,s=np.cos(a)[:,None],np.sin(a)[:,None]; X=V[:,:,0]*c-V[:,:,1]*s; Y=V[:,:,0]*s+V[:,:,1]*c; t=r.uniform(-.8,.8,n)[:,None]; Z=V[:,:,2]*np.cos(t)+X*np.sin(t); X=X*np.cos(t)-V[:,:,2]*np.sin(t); V=np.stack([X,Y,Z*flat],2)*S[:,None,None]+P[:,None]
    me=bpy.data.meshes.new('stones'); I=(F[None]+np.arange(n)[:,None,None]*6).reshape(-1); me.vertices.add(n*6); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(I)); me.loops.foreach_set('vertex_index',I.astype(np.int32)); me.polygons.add(n*8); me.polygons.foreach_set('loop_start',np.arange(0,n*24,3,dtype=np.int32)); me.polygons.foreach_set('material_index',np.repeat(r.integers(0,len(cols),n),8).astype(np.int32))
    for j,c in enumerate(cols): me.materials.append(plain('st%d_%.3f'%(j,sum(c)),c,.9))
    me.update(calc_edges=True); return inst(me)
# ---------- plants
def leaves(c,size,r,up=.3):
    n=len(c); d=r.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; e=np.cross(d,r.normal(0,1,(n,3))); e/=np.linalg.norm(e,axis=1)[:,None]; f=np.cross(d,e); s=size*r.uniform(.6,1.4,n)[:,None]
    return np.stack([c-e*s-f*s*.7,c+e*s*.9-f*s,c+e*s+f*s*.8,c-e*s*.8+f*s],1)
def tree(seed,h=6.,kind='round',dark=(.055,.115,.018),light=(.30,.42,.075),leaf=.085,n=15000):
    r=R(seed); g=Geo(); bark=paint('bark',(.12,.075,.045),.9,0,.3); lm=leafmat('leaf%s%d'%(kind,seed%3 if kind=='round' else 0),dark,light)
    if kind=='round':
        th=h*.33; pts=[(0,0,0),(r.normal(0,.08),r.normal(0,.08),th*.6),(r.normal(0,.14),r.normal(0,.14),th*1.2)]
        for a,b,w,w2 in((0,1,.20,.15),(1,2,.15,.12)): g.cyl(pts[a],pts[b],w*h/6,bark,9,r2=w2*h/6)
        B=[]
        for i in range(24):
            a=i*2.4+r.uniform(-.3,.3); q=(i+.5)/24; z=h*(.42+.50*q); rad=h*.30*math.sin(math.pi*min(1,.22+.80*q))*r.uniform(.75,1.12); B.append((rad*math.cos(a),rad*math.sin(a),z,h*r.uniform(.095,.15)))
            if i%2==0: g.cyl(pts[2],B[-1][:3],.06*h/6,bark,6,r2=.02)
        B=np.array(B); k=r.integers(0,len(B),n); d=r.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; rr=r.uniform(.55,1.08,n); c=B[k,:3]+d*(B[k,3]*rr)[:,None]*(1,1,.82)
        ctr=np.array([0,0,h*.62]); out=np.linalg.norm((c-ctr)/(h*.36),axis=1); tone=np.clip(.10+.40*np.clip(out,0,1.3)**1.5+.26*d[:,2]*rr+r.normal(0,.09,n),0,1); g.tris(leaves(c,leaf*h/6,r),lm,tone)
    elif kind=='pine':
        g.cyl((0,0,0),(0,0,h*.9),.13*h/6,bark,8,r2=.02); C=[];Tn=[]; L=15
        for j in range(L):
            q=j/(L-1); z=h*(.13+.85*q); rad=h*.24*(1-q)**.85+.05; m=int(n/L*(1.5-q)); a=r.uniform(0,6.28,m); arms=np.round(a/6.28*(11-j//3))*6.28/(11-j//3)+j; a=arms+r.normal(0,.16,m); u=r.uniform(.1,1,m)**.7; C.append(np.c_[np.cos(a)*u*rad,np.sin(a)*u*rad,z-u*rad*.32+r.normal(0,.05*h/6,m)]); Tn.append(np.clip(.12+.55*u+r.normal(0,.1,m),0,1))
        c=np.concatenate(C); g.tris(leaves(c,leaf*.9*h/6,r),lm,np.concatenate(Tn))
    elif kind=='bush':
        B=np.c_[r.normal(0,.42,(9,2)),r.uniform(.15,.5,9)]*h; k=r.integers(0,9,n); d=r.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c=B[k]+d*h*.42*r.uniform(.6,1.05,n)[:,None]; c[:,2]=abs(c[:,2]); g.tris(leaves(c,leaf*h/3.2,r),lm,np.clip(.25+.35*d[:,2]+c[:,2]/h*.3+r.normal(0,.09,n),0,1))
    return g.mesh('tree')
def forest_kit():
    A=dict(dark=(.075,.13,.018),light=(.40,.50,.085)); B=dict(dark=(.030,.095,.022),light=(.17,.36,.075))
    return dict(round=[tree(11,6,'round',**A),tree(12,6.6,'round',**B),tree(13,5.4,'round',dark=(.10,.13,.02),light=(.46,.46,.10))],pine=[tree(21,7.5,'pine',(.012,.060,.022),(.075,.25,.085)),tree(22,6.4,'pine',(.012,.060,.022),(.075,.25,.085))],bush=[tree(31,1.3,'bush',**A,n=2600),tree(32,1.1,'bush',**B,n=2600)])
def tufts(P,seed=3,cols=((.22,.33,.05),(.36,.36,.10),(.13,.24,.05)),h=.34):
    r=R(seed); g=Geo(); n=len(P); K=9; c=np.repeat(P,K,0)+np.c_[r.normal(0,.09,(n*K,2)),np.zeros(n*K)]; a=r.uniform(0,6.28,n*K); hh=h*r.uniform(.5,1.2,n*K); t=np.c_[r.normal(0,.10,(n*K,2)),hh]; w=np.c_[np.cos(a),np.sin(a),0*a]*.018; V=np.stack([c-w,c+w,c+t+w*.3,c+t-w*.3],1); tn=np.tile(np.linspace(0.3,1,K),n)
    j=np.repeat(r.integers(0,len(cols),n),K)
    for q,cc in enumerate(cols): k=j==q; g.tris(V[k],leafmat('tuft%d'%q,tuple(x*.55 for x in cc),cc),tn[k])
    return g.obj('tufts')
# ---------- buildings
def windows(g,x0,x1,z0,z1,y,nx,nz,w,h,M,glass,frame,sill,depth=.1):
    for i in range(nx):
        for j in range(nz):
            x=x0+(x1-x0)*(i+.5)/nx; z=z0+(z1-z0)*(j+.5)/nz; gm=glass[(i*3+j*5+nx)%len(glass)]
            g.box((x,y-.03,z),(w,.05,h),gm,M); 
            for d in(-1,1): g.box((x+d*w/2,y-.07,z),(.09,.12,h+.12),frame,M)
            for d in(-1,0,1): g.box((x,y-.07,z+d*h/2),(w+.1,.12,.09 if d else .06),frame,M)
            g.box((x,y-.07,z),(.05,.11,h),frame,M); g.box((x,y-.13,z-h/2-.12),(w+.34,.28,.13),sill,M)
def house(kind,seed=0,lit=False):
    r=R(seed+50); g=Geo(); gs=glassset(lit); white=paint('wframe',(.78,.77,.72),.5); sill=paint('sill',(.55,.53,.49),.8); slate=brick('slate',(.17,.18,.21),(.27,.28,.31),(.05,.05,.06),1.,.42,.34,.7,.8); stone=brick('stone',(.33,.32,.31),(.50,.48,.45),(.20,.19,.18),1.,.72,.34,.9,.9); red=brick('redb',(.42,.13,.085),(.55,.20,.13),(.42,.33,.28),1.,.50,.19,.85,.5); pink=paint('render',(.66,.43,.13),.85,0,.10); cream=paint('crend',(.36,.45,.36),.85,0,.1); cop=paint('copperoof',(.10,.36,.31),.55,.2,.12); pot=paint('pot',(.58,.20,.10),.7)
    if kind=='mill': W,D,H=5.0,5.0,12.6; wall=red  # the parcel office: a brick clock tower
    elif kind=='shop': W,D,H=5.6,4.6,6.2; wall=red
    elif kind=='cot': W,D,H=5.0,4.0,3.7; wall=stone
    else: W,D,H=4.8,4.4,5.4; wall=pink if kind=='pink' else cream
    g.box((0,0,H/2),(W,D,H),wall)
    fr={'mill':(3,4,.72,1.25),'shop':(3,1,.85,1.2),'cot':(2,1,.8,.95)}.get(kind,(3,2,.75,1.05)); nx,nz,ww,wh=fr
    z0=.5 if kind=='mill' else (H*.52 if kind=='shop' else .5); 
    for a,w_,d_ in((0,W,D),(math.pi/2,D,W),(math.pi,W,D),(-math.pi/2,D,W)):
        M=Matrix.Rotation(a,4,'Z'); n2=max(1,round(nx*w_/W)); windows(g,-w_/2+.35,w_/2-.35,z0,H-(3.3 if kind=='mill' else .35),-d_/2,n2,nz,ww,wh,M,gs,white,sill)
        if kind=='mill':
            for q in(-1,1): g.box((q*(w_/2-.08),-d_/2-.06,H/2),(.34,.18,H),sill,M)
            for q in(H-.1,H-2.95,.35): g.box((0,-d_/2-.08,q),(w_+.36,.28,.3),sill,M)
            C=M@Matrix.Translation((0,-d_/2-.02,H-1.55))@Matrix.Rotation(math.pi/2,4,'X'); g.lathe([(1.12,0),(1.12,.16),(.98,.2),(.98,.1)],sill,C,40,cap=False); g.lathe([(.98,.12),(.001,.121)],plain('gl_lit0' if lit else 'clockf',(1.,.62,.26) if lit else (.80,.77,.68),.5),C,40)
            for k in range(12): t_=k*math.pi/6; g.box((0,.82,.15),(.07 if k%3 else .11,.18,.05),plain('hand',(.02,.03,.04),.5),C@Matrix.Rotation(t_,4,'Z'))
            for t_,l_ in(() if lit and a==0 else ((-math.pi*7/6,.46),(0,.70))): g.box((0,l_/2,.17),(.09,l_,.05),plain('hand',(.02,.03,.04),.5),C@Matrix.Rotation(t_,4,'Z'))
    if kind=='shop':
        g.box((0,-D/2-.1,1.45),(W-.4,.22,2.5),paint('shopf',(.05,.13,.14),.4)); g.box((-.6,-D/2-.2,1.4),(2.6,.1,1.7),gs[0]); g.box((1.7,-D/2-.2,1.2),(.95,.1,2.1),paint('door',(.60,.32,.05),.4)); g.box((0,-D/2-.42,2.95),(W-.2,.7,.12),paint('awn',(.70,.42,.10),.6),bev=.03)
    elif kind!='mill': g.box((-.0 if kind=='cot' else W*.0,-D/2-.06,.95),(.9,.14,1.85),paint('door%s'%kind,{'cot':(.42,.05,.035),'pink':(.05,.22,.20)}.get(kind,(.07,.12,.25)),.4))
    # roof
    if kind=='mill':
        e=W/2+.35; V=[(-e,-e,H),(e,-e,H),(e,e,H),(-e,e,H),(0,0,H+4.4)]; [g.add([V[i],V[(i+1)%4],V[4]],[(0,1,2)],cop) for i in range(4)]; g.box((0,0,H+.05),(2*e,2*e,.18),sill); [g.box((0,0,2.65),(.12,.12,5.3),cop,Matrix.Translation((sx*e,sy*e,H+.05))@Vector((-sx*e,-sy*e,4.4)).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(5.55/5.3,4,(0,0,1))) for sx in(-1,1) for sy in(-1,1)]; g.lathe([(.07,0),(.07,1.),(.2,1.1),(.2,1.3),(.001,1.45)],paint('brass',(.75,.5,.18),.3,.9),Matrix.Translation((0,0,H+4.3)),14); g.box((0,-D/2-.12,1.25),(1.5,.2,2.3),paint('doorm',(.05,.22,.20),.4))
        return g.mesh('house_mill')
    p=D*.36; o=.28; y=D/2+o; x=W/2+o*.6; V=[(-x,-y,H-.08),(x,-y,H-.08),(x,0,H+p),(-x,0,H+p),(-x,y,H-.08),(x,y,H-.08)]; sl=math.hypot(y,p); uv=[[(0,0),(2*x,0),(2*x,sl),(0,sl)]]*2; g.add(V,[(0,1,2,3),(5,4,3,2)],slate,uv=uv); V2=np.array(V)-(0,0,.16); g.add(V2,[(3,2,1,0),(2,3,4,5)],sill); 
    for q in(-1,1): g.add([(q*W/2,-D/2,H),(q*W/2,D/2,H),(q*W/2,0,H+p*.97)],[(0,1,2) if q>0 else (1,0,2)],wall,uv=[[(0,0),(D,0),(D/2,p)]]); g.box((q*x,0,H+p+.02),(.01,.01,.01),sill)
    g.box((0,0,H+p),(2*x,.26,.16),sill)
    if kind=='mill': g.box((-W*.32,D*.2,H+2.2),(1.15,1.15,4.6),stone); g.box((-W*.32,D*.2,H+4.4),(1.4,1.4,.25),sill); g.lathe([(.36,0),(.3,.5)],pot,Matrix.Translation((-W*.32,D*.2,H+4.5)),14)
    else:
        for q in((-1,1) if kind!='cot' else (1,)):
            g.box((q*(W/2-.45),0,H+p+.35),(.72,.95,1.5),wall); g.box((q*(W/2-.45),0,H+p+1.1),(.86,1.1,.16),sill)
            for d in(-.25,.25): g.lathe([(.15,0),(.12,.42)],pot,Matrix.Translation((q*(W/2-.45),d,H+p+1.15)),12)
    return g.mesh('house_'+kind)
def glassset(lit):
    d=plain('gl_dark',(.035,.05,.06),.12); d2=plain('gl_blue',(.10,.15,.17),.15)
    return [plain('gl_lit%d'%i,(1.,.62+.03*i,.26),.4,emit=0.001) for i in range(4)]+[d] if lit else [d,d2,d]
# ---------- rolling stock. x = forward, z=0 at rail top
def wheel(g,x,y,r,rim,spoke,tyre):
    M=Matrix.Translation((x,y,r))@Matrix.Rotation(math.pi/2,4,'X'); 
    g.lathe([(r*.80,-.07),(r,-.07),(r,.07),(r*.80,.07),(r*.80,-.07)],tyre,M,26,cap=False); g.lathe([(r*.22,-.09),(r*.22,.09)],rim,M,12)
    for k in range(9): a=k*2*math.pi/9; g.box((r*.5*math.cos(a),0,0),(r*.7,.055,.07),spoke,M@Matrix.Rotation(a,4,'Z')@Matrix.Translation((-r*.5*math.cos(a)+r*.5,0,0)))
def wheelobj(r,col):
    k='wheel%.2f%s'%(r,col); 
    if k in bpy.data.meshes: return bpy.data.meshes[k]
    g=Geo(); c=paint(col,{'wred':(.50,.035,.03),'wblk':(.03,.03,.032)}[col],.45); wheel(g,0,0,r,c,c,paint('tyre',(.36,.34,.32),.35,.9)); me=g.mesh(k); 
    me.transform(Matrix.Translation((0,0,-r))); return me
class Car:
    """body + wheels that really turn, placed on a Path"""
    def __init__(s,me,axles,r,half,wb,col='wblk',parent_extra=()):
        s.body=inst(me); s.r=r; s.half=half; s.wb=wb; s.w=[]; s.ex=list(parent_extra)
        for x in axles:
            for y in(-.72,.72): o=inst(wheelobj(r,col)); o.parent=s.body; o.location=(x,y,r); s.w.append(o)
        for o in s.ex: o.parent=s.body
    def put(s,path,u,z=0,back=False):
        a=path.at(u+s.wb/2); b=path.at(u-s.wb/2); c=(a+b)/2; d=a-b; s.body.location=(*c,z+RAILZ); s.body.rotation_euler=(0,0,math.atan2(d[1],d[0]))
        for o in s.w: o.rotation_euler=(0,u/s.r,0)
        if hasattr(s,'rod'):
            q=-u/s.r
            for o,ph in s.rod: o.location=(s.rx+s.rr*math.cos(q+ph),o.location[1],s.r+s.rr*math.sin(q+ph))
def loco(body=(.80,.36,.035),trim=(.045,.075,.11),name='loco'):
    g=Geo(); B=paint(name+'b',body,.3,0,.10,.35); K=paint('black',(.026,.026,.028),.42); N=paint(name+'n',trim,.35,0,.1,.2); C=paint('copper',(.78,.33,.15),.25,1,.1); BR=paint('brass',(.80,.55,.20),.25,1,.1); RD=paint('red',(.52,.035,.03),.4); ST=paint('steel',(.45,.44,.42),.3,1); CR=paint('cream',(.80,.70,.48),.45)
    g.box((0,0,.98),(6.0,1.9,.16),K,bev=.03); g.box((0,0,.72),(5.4,1.15,.42),K); 
    for x in(3.0,-3.0): g.box((x,0,.86),(.16,2.05,.52),RD,bev=.03); [ (g.cyl((x,y,.86),(x+.34*np.sign(x),y,.86),.10,K,12),g.cyl((x+.30*np.sign(x),y,.86),(x+.40*np.sign(x),y,.86),.22,ST,18)) for y in(-.62,.62)]
    ax=lambda a,b,r,m,seg=36:g.cyl((a,0,2.02),(b,0,2.02),r,m,seg)
    ax(-1.1,2.0,.80,B); ax(1.75,2.62,.84,K); ax(2.62,2.70,.70,K); ax(2.68,2.78,.12,BR,14); g.box((2.74,0,2.02),(.05,.9,.07),ST)
    for x in(-.9,.05,1.0,1.72): ax(x,x+.09,.825,BR)
    for y in(-1,1):
        g.box((.25,y*.80,1.72),(2.5,.42,1.02),B,bev=.05)
        for z,h in((1.27,.03),(2.17,.03)): g.box((.25,y*1.015,z),(2.24,.02,h),CR)
        for x in(-.87,1.37): g.box((x,y*1.015,1.72),(.03,.02,.93),CR)
        g.box((.25,y*1.02,1.72),(1.15,.02,.26),BR); g.box((.25,y*1.03,1.72),(1.07,.02,.19),N)
        for x in np.linspace(-.8,1.3,8): [g.ball((x,y*1.01,z),.026,CR,seg=8) for z in(1.33,2.11)]
        g.cyl((-1.0,y*.93,2.42),(2.4,y*.93,2.42),.028,BR,8); g.cyl((1.7,y*.86,1.0),(2.35,y*.86,.92),.25,K,16)
    g.box((2.2,0,1.3),(.8,1.1,.7),K)
    g.lathe([(.30,0),(.23,.16),(.21,.95),(.30,1.0),(.33,1.08),(.30,1.2),(.22,1.2),(.2,.9)],K,Matrix.Translation((2.18,0,2.75)),24,cap=False); g.lathe([(.31,0),(.34,.07),(.31,.2),(.24,.2)],C,Matrix.Translation((2.18,0,3.76)),24,cap=False)
    g.lathe([(.40,0),(.34,.12),(.33,.5),(.27,.68),(.13,.78),(0.001,.8)],C,Matrix.Translation((.85,0,2.74)),26,cap=False); g.lathe([(.3,0),(.25,.1),(.24,.34),(.12,.46),(.10,.62),(.16,.7),(.001,.72)],BR,Matrix.Translation((-.35,0,2.76)),22,cap=False)
    # cab
    g.box((-2.0,0,1.42),(1.75,1.96,.86),N,bev=.03)
    for y in(-1,1):
        for x in(-2.84,-1.17): g.box((x,y*.93,2.5),(.13,.12,1.5),N)
        g.box((-2.0,y*.95,1.45),(1.5,.09,.66),B,bev=.03); g.box((-2.0,y*1.0,1.78),(1.5,.03,.03),CR); g.box((-2.0,y*1.0,1.12),(1.5,.03,.03),CR)
        g.cyl((-1.16,y*1.05,1.1),(-1.16,y*1.05,2.6),.03,BR,8); g.box((-2.0,y*1.0,.62),(.6,.18,.06),K); g.box((-2.0,y*.98,.8),(.08,.06,.4),K)
    g.box((-1.17,0,2.72),(.12,1.86,1.0),N); [g.cyl((-1.09,y,2.84),(-1.08,y,2.84),.23,BR,20) for y in(-.5,.5)]; [g.cyl((-1.08,y,2.84),(-1.065,y,2.84),.18,plain('gl_dark',(.035,.05,.06),.12),20) for y in(-.5,.5)]
    g.box((-2.84,0,1.9),(.12,1.86,.5),N); g.box((-1.55,0,1.9),(.6,1.0,.9),K)
    a=np.linspace(-1.12,1.12,13); V=[];F=[]
    for x in(-3.05,-.95):
        for q in a: V.append((x,q,3.23+.30*(1-(q/1.12)**2)))
        for q in a: V.append((x,q,3.33+.30*(1-(q/1.12)**2)))
    n=len(a); F=[(i+n,i+n+1,3*n+i+1,3*n+i)[::-1] for i in range(n-1)]+[(i,i+1,2*n+i+1,2*n+i) for i in range(n-1)]+[(i,i+1,n+i+1,n+i)[::-1] for i in range(n-1)]+[(2*n+i,2*n+i+1,3*n+i+1,3*n+i) for i in range(n-1)]+[(0,n,3*n,2*n),(n-1,2*n-1,4*n-1,3*n-1)[::-1]]; g.add(V,F,K,smooth=False)
    for x in(-3.3,3.3): g.box((x,0,.55),(.5,.14,.10),K)
    c=Car(g.mesh(name),(-1.35,0,1.35),.52,3.35,2.7,'wred'); r=Geo(); r.box((0,0,0),(3.0,.07,.13),ST,bev=.02); [r.cyl((x,-.07,0),(x,.07,0),.12,ST,12) for x in(-1.35,0,1.35)]; me=r.mesh('rod'); c.rod=[]; c.rx=0; c.rr=.24
    for y,ph in((-.90,0),(.90,math.pi/2)): o=inst(me); o.parent=c.body; o.location=(0,y,.5); c.rod.append((o,ph))
    return c
def parcel(g,c,d,M=None,tape=0,seed=0):
    r=R(seed); K=[paint('kraft%d'%i,q,.75,0,.09) for i,q in enumerate([(.50,.305,.155),(.42,.245,.115),(.60,.40,.22)])][seed%3]; T=[paint('tapeT',(.03,.33,.32),.35),paint('tapeR',(.72,.16,.08),.35),paint('tapeC',(.78,.68,.46),.35)][tape%3]; x,y,z=c; w,h,t=d; W=paint('label',(.84,.83,.78),.5,0,.03); I=plain('ink',(.05,.05,.06),.6)
    g.box(c,d,K,M,bev=.03); e=.012; g.box((x,y,z),(w*.17,h+e,t+e),T,M)
    if seed%2: g.box((x,y,z),(w+e,h*.17,t+e*.6),T,M)
    lw=min(.34*w,.42); g.box((x+w*.30,y-h/2-.008,z+t*.08),(lw,.012,t*.38),W,M); [g.box((x+w*.30-lw*.08*(q%2),y-h/2-.016,z+t*(.18-.09*q)),(lw*(.7-.16*(q%2)),.004,t*.028),I,M) for q in range(3)]; g.box((x-w*.28,y,z+t/2+.006),(w*.26,h*.42,.01),W,M)
def wagon(kind='open',col=(.10,.30,.30),seed=0,name=None):
    g=Geo(); K=paint('black',(.026,.026,.028),.42); P=paint('wg%.2f%.2f'%(col[0],col[1]),col,.5,0,.16); D=paint('plankd',tuple(x*.45 for x in col),.7) if kind!='x' else K; ST=paint('steel',(.45,.44,.42),.3,1); L=4.0; r=R(seed+7); CR=paint('cream',(.80,.70,.48),.45); wd=paint('deck',(.33,.21,.115),.8,0,.2)
    g.box((0,0,.80),(L,1.75,.16),K,bev=.02); g.box((0,0,.62),(L-.2,.9,.22),K)
    for x in(-1.1,1.1):
        for y in(-1,1): g.box((x,y*.86,.50),(.34,.12,.42),K,bev=.03); g.box((x,y*.90,.70),(.9,.08,.07),K)
    for q in(-1,1): [g.cyl((q*L/2,y,.80),(q*(L/2+.26),y,.80),.17,K,14) for y in(-.55,.55)]; g.box((q*(L/2+.22),0,.55),(.5,.14,.1),K)
    if kind=='open':
        g.box((0,0,.92),(L-.05,1.85,.08),wd)
        for z in range(3):
            for y in(-1,1): g.box((0,y*.93,1.10+z*.29),(L,.09,.265),P,bev=.015)
            for x in(-1,1): g.box((x*(L/2-.04),0,1.10+z*.29),(.09,1.8,.265),P,bev=.015)
        for y in(-1,1):
            for x in(-1.95,-.62,.62,1.95): g.box((x,y*.99,1.38),(.11,.05,.9),K); [g.ball((x,y*1.02,z),.032,ST,seg=8) for z in(1.08,1.38,1.68)]
        y=0; xs=[-1.38,-.42,.55,1.42]
        for i,x in enumerate(xs):
            t=r.uniform(.75,1.0); w=r.uniform(.72,.9); parcel(g,(x,-.36,1.0+t/2+.12),(w,.78,t),None,seed+i,seed*3+i); parcel(g,(x+.05,.44,1.0+.42),(w,.7,.85),None,seed+i+1,seed+i+4)
        for i,x in enumerate((-.9,.35,1.15)): parcel(g,(x,-.05+.1*(i%2),2.10+.02*i),(r.uniform(.7,.9),.7,.5),Matrix.Translation((x,0,0))@Matrix.Rotation(r.uniform(-.25,.25),4,'Z')@Matrix.Translation((-x,0,0)),i+seed+2,i+seed+9)
    elif kind=='van':
        g.box((0,0,1.85),(L-.1,1.85,1.95),P,bev=.03)
        for y in(-1,1):
            for x in np.arange(-1.85,1.9,.24): g.box((x,y*.935,1.85),(.02,.02,1.85),D)
            g.box((0,y*.97,1.82),(1.35,.08,1.75),CR,bev=.02); g.box((0,y*1.01,1.82),(.03,.03,1.75),D); [g.box((q,y*1.02,1.8),(.05,.05,.3),K) for q in(-.12,.12)]
            for x in(-1.93,-.75,.75,1.93): g.box((x,y*.98,1.85),(.09,.06,1.95),K)
        a=np.linspace(-1.05,1.05,11); V=[(x,q,2.80+z+.24*(1-(q/1.05)**2)) for x in(-2.1,2.1) for z in(0,.08) for q in a]; n=11; g.add(V,[(i+n,i+n+1,3*n+i+1,3*n+i)[::-1] for i in range(10)]+[(i,i+1,n+i+1,n+i)[::-1] for i in range(10)]+[(2*n+i,2*n+i+1,3*n+i+1,3*n+i) for i in range(10)]+[(0,n,3*n,2*n),(n-1,2*n-1,4*n-1,3*n-1)[::-1]],paint('vroof',(.42,.42,.41),.7))
    elif kind=='flat': g.box((0,0,.94),(L,1.9,.12),wd,bev=.02); [g.box((x,0,1.005),(.02,1.9,.01),K) for x in np.arange(-1.8,1.9,.3)]
    return Car(g.mesh(name or 'wagon%d%s'%(seed,kind)),(-1.1,1.1),.34,2.35,2.2)
class Train:
    def __init__(s,cars): s.c=cars
    def put(s,path,u,z=0):
        """u = distance of the engine's centre along the path"""
        for i,c in enumerate(s.c):
            if i: u-=s.c[i-1].half+c.half
            c.put(path,u,z)
# ---------- people
def figure(coat,legs,hat=None,seed=0,s=1.):
    g=Geo(); r=R(seed); sk=paint('skin%d'%(seed%3),[(.62,.36,.24),(.36,.19,.11),(.72,.47,.33)][seed%3],.5); A=paint('coat%d'%seed,coat,.45); L=paint('legs%d'%seed,legs,.5); H=paint('hat%d'%seed,hat or (.05,.03,.02),.5)
    for q in(-1,1): g.cyl((q*.11,0,0),(q*.10,0,.78),.085,L,8); g.box((q*.11,-.05,.04),(.13,.26,.09),paint('shoe',(.03,.025,.02),.5),bev=.03)
    g.lathe([(.16,.66),(.22,.85),(.20,1.1),(.235,1.32),(.17,1.45),(.07,1.5)],A,None,14); a=r.uniform(-.5,.9)
    g.cyl((-.23,0,1.36),(-.33,-.08,.82),.07,A,8); g.cyl((.23,0,1.36),(.36,-.16-.2*max(a,0),1.0+a*.45),.07,A,8); g.ball((-.33,-.09,.78),.07,sk,seg=8); g.ball((.37,-.2-.2*max(a,0),1.0+a*.5),.07,sk,seg=8)
    g.ball((0,0,1.66),.155,sk,seg=14,sq=(1,1,1.12)); g.ball((0,.03,1.72),.165,H,seg=14,sq=(1,1,.85))
    if hat: g.lathe([(.25,1.74),(.25,1.77),(.16,1.78),(.15,1.93),(.001,1.95)],H,None,14)
    return g.mesh('fig%d'%seed)
def peg(name,body=None,cap=None,h=2.6,band=None):
    """turned wooden peg person"""
    g=Geo(); m=_M.get('pegwood')
    if not m:
        n=NT('pegwood'); t=n.pos(); mp=n.n('Mapping'); mp.inputs['Scale'].default_value=(5,5,.7); n.l(t,mp.inputs[0]); n.l(n.ramp(n.noise(3,5,mp.outputs[0]),[(.3,(.60,.40,.215)),(.7,(.80,.60,.38))]),n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=.55; m=_M['pegwood']=n.m
    s=h/2.6; pr=[(.50,0),(.54,.04),(.55,.5),(.50,1.1),(.40,1.52),(.27,1.68)]; g.lathe([(r*s,z*s) for r,z in pr],paint('peg_'+name,body,.45,0,.06) if body else m,None,40); g.ball((0,0,2.10*s),.50*s,m,seg=36)
    if band: g.lathe([(.555*s,.62*s),(.56*s,.66*s),(.535*s,.9*s),(.525*s,.94*s)],paint('pegband_'+name,band,.45,0,.05),None,40,cap=False)
    if cap: C=paint('pegcap_'+name,cap,.45,0,.06); g.lathe([(.515*s,2.28*s),(.53*s,2.32*s),(.50*s,2.52*s),(.34*s,2.68*s),(.001,2.71*s)],C,None,36,cap=False); g.lathe([(.30*s,0),(.30*s,.05*s)],C,Matrix.Translation((0,-.44*s,2.29*s))@Matrix.Rotation(.12,4,'X')@Matrix.Diagonal((1.3,1,1,1)),24)
    return g.mesh('peg_'+name)
# ---------- stage
def world(c=(0,0,0),s=0.):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s; return b
def area(loc,tgt,size,power,col=(1,1,1),spread=180):
    l=bpy.data.lights.new('a','AREA'); l.shape='DISK'; l.size=size; l.energy=power; l.color=col; l.spread=math.radians(spread); o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def backdrop(y=70,cx=0,cz=12,r=34,teal=(.0,.20,.27),dark=(.0015,.004,.007),w=400,h=160,strength=1.,sx=1.35):
    """black studio cloth with one soft teal light on it"""
    m=bpy.data.materials.new('drop'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=lambda k,**a:[setattr(x,q,v) for x in[t.nodes.new('ShaderNode'+k)] for q,v in a.items()] and x_last(t) or x_last(t)
    o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.vector_type='POINT'; mp.inputs['Location'].default_value=(-cx/(r*sx),0,-cz/r); mp.inputs['Scale'].default_value=(1/(r*sx),0,1/r); gr=t.nodes.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; cr=t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='EASE'; el=cr.color_ramp.elements; el[0].color=(*dark,1); el[1].color=(*teal,1); el[1].position=.85
    L=t.links.new; L(g.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],gr.inputs[0]); L(gr.outputs[0],cr.inputs[0]); L(cr.outputs[0],e.inputs[0]); e.inputs[1].default_value=strength; L(e.outputs[0],o.inputs[0])
    G=Geo(); G.add([(-w/2+cx,y,-40),(w/2+cx,y,-40),(w/2+cx,y,h),(-w/2+cx,y,h)],[(0,1,2,3)],m); ob=G.obj('drop'); ob.visible_diffuse=False; ob.visible_glossy=False; ob.visible_shadow=False; return ob,e,cr,mp
def x_last(t): return t.nodes[-1]
def camera(loc,tgt,lens=60,focus=None,ap=.2):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s=bpy.context.scene; s.collection.objects.link(o); s.camera=o; c.lens=lens; c.clip_end=1000; c.dof.use_dof=ap>0; aim(o,loc,tgt,focus,ap); return o
def aim(o,loc,tgt,focus=None,ap=None):
    o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c=o.data
    d=(Vector(tgt)-Vector(loc)).normalized(); c.dof.focus_distance=max(.1,(Vector(focus if focus is not None else tgt)-Vector(loc)).dot(d))
    if ap: c.dof.aperture_fstop=(c.lens/1000)/(2*ap)
def setup(w=1600,h=900,spp=40,transparent=False,look='AgX - Medium High Contrast',exp=0.,vt='AgX'):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.film_transparent=transparent; r.use_persistent_data=True; r.threads_mode='AUTO'
    c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.07; c.adaptive_min_samples=8; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_light_tree=True
    s.view_settings.view_transform=vt; s.view_settings.look=look if vt=='AgX' else 'None'; s.view_settings.exposure=exp; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if transparent else 'RGB'; r.image_settings.compression=15; r.fps=25
def shoot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
