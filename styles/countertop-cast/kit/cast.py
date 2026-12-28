"""Countertop Cast: characters built from everyday objects (Blender, bpy).
Body = sculpted distance field, googly eyes with clay lids, clay lips, pipe-cleaner limbs."""
import bpy, numpy as np, math
from mathutils import Matrix, Vector, Euler
from skimage import measure
R=math.radians

# ---------- materials ----------
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def pmat(name,col,rough=.5,**k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(col) if isinstance(col,str) else col
    b.inputs['Roughness'].default_value=rough
    for kk,v in k.items():
        if kk in('bump','bscale','bdist','vary'): continue
        b.inputs[kk.replace('_',' ')].default_value=v
    nt=m.node_tree
    if k.get('bump'):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=k.get('bscale',8); n.inputs['Detail'].default_value=4
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=k['bump']; bp.inputs['Distance'].default_value=k.get('bdist',.05)
        nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if k.get('vary'):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.; n.inputs['Detail'].default_value=5
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=b.inputs['Base Color'].default_value
        mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7
        mr.inputs[3].default_value=1-k['vary']; mr.inputs[4].default_value=1+k['vary']
        nt.links.new(n.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],h.inputs['Value']); nt.links.new(h.outputs[0],b.inputs['Base Color'])
    return m
def clear_mat():
    m=bpy.data.materials.get('clear')
    if m: return m
    m=bpy.data.materials.new('clear'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); t=nt.nodes.new('ShaderNodeBsdfTransparent')
    g=nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.04
    f=nt.nodes.new('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.5
    nt.links.new(f.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(g.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    return m

# ---------- meshes ----------
def link(o,coll=None): (coll or bpy.context.scene.collection).objects.link(o); return o
def mesh(name,v,f,mat=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if mat: me.materials.append(mat)
    return link(bpy.data.objects.new(name,me))
def inst(name,o): 
    n=bpy.data.objects.new(name,o.data); return link(n)
def ellipsoid(name,mat,nu=40,nv=24,half=False):
    v=[];f=[]
    pmax=math.pi/2 if half else math.pi         # pole on +Y
    for i in range(nv+1):
        p=pmax*i/nv
        for j in range(nu):
            a=2*math.pi*j/nu; v.append((math.sin(p)*math.cos(a),math.cos(p),math.sin(p)*math.sin(a)))
    for i in range(nv):
        for j in range(nu): f.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
    return mesh(name,v,f,mat)
def smax(a,b,k): h=np.clip(.5-.5*(b-a)/k,0,1); return b*(1-h)+a*h+k*h*(1-h)
def smin(a,b,k): return -smax(-a,-b,k)
def field(name,fn,lo,hi,step,mat):
    lo=np.array(lo);hi=np.array(hi); n=((hi-lo)/step).astype(int)+1
    ax=[np.linspace(lo[i],lo[i]+step*(n[i]-1),n[i]) for i in range(3)]
    X,Y,Z=np.meshgrid(*ax,indexing='ij'); d=fn(X,Y,Z)
    v,f,_,_=measure.marching_cubes(d,0,spacing=(step,)*3); o=mesh(name,v+lo,f[:,::-1],mat); return o
def rrect2(X,Z,a,b,r):
    qx=np.abs(X)-a+r; qz=np.abs(Z)-b+r
    return np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r
def slab(X,Y,Z,a,b,r,hd,e):
    d2=rrect2(X,Z,a,b,r)+e; dy=np.abs(Y)-hd+e
    return np.hypot(np.maximum(d2,0),np.maximum(dy,0))+np.minimum(np.maximum(d2,dy),0)-e
def soap_field(a,b,r,D,yf,seed,chip,faceb=.0):
    rs=np.random.RandomState(seed); w=[(rs.uniform(2,6,3),rs.uniform(0,6.3),rs.uniform(.004,.009)) for _ in range(5)]
    def fn(X,Y,Z):
        hd=D*(1-.22*(X/a)**2*.6-.22*(Z/b)**2*.6)
        d=slab(X,Y,Z,a,b,r,hd,.13)
        for q,p,am in w: d=d+am*np.sin(q[0]*X+q[1]*Y+q[2]*Z+p)
        cx,cz,cr=chip
        d=smax(d,-(np.sqrt((X-cx)**2+(Y*.6)**2+(Z-cz)**2)-cr),.09)
        ov=rrect2(X,Z-faceb,a*.80,b*.78,min(a*.80,b*.78)*.72)
        d=smax(d,-np.maximum(ov,Y+yf),.035)
        return d
    return fn

# ---------- pipe cleaner ----------
class Fuzz:
    """many short fibres round a set of centrelines; topology fixed, only positions move"""
    def __init__(s,name,segs,mat,core,R0=.056,dens=6500,seed=0,ridge=.22):
        # segs: list of nominal lengths
        s.rs=np.random.RandomState(seed); s.R0=R0; s.roots=[]
        tot=0
        for L in segs:
            n=int(dens*L)+500
            u=s.rs.uniform(0,1,n); ntip=500; tip=np.zeros(n,bool); tip[:ntip]=True; u[:ntip]=1.
            a=s.rs.uniform(0,2*np.pi,n); ph=u*L/.06*2*np.pi
            ln=s.R0*(s.rs.uniform(.80,1.06,n))*(1-ridge*.5*(1+np.cos(a*2+ph)))
            el=np.where(tip,np.arccos(s.rs.uniform(0,1,n)),np.pi/2-s.rs.uniform(-.35,.55,n))
            s.roots.append((u,a,ln,el,s.rs.normal(0,.16,(n,3)))); tot+=n
        s.tot=tot; cu=bpy.data.hair_curves.new(name); cu.add_curves([3]*tot)
        at=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT')
        at.data.foreach_set('value',np.tile([.0040,.0036,.0018],tot).astype(np.float32))
        cu.materials.append(mat); s.cu=cu; s.ob=link(bpy.data.objects.new(name,cu))
        s.nseg=len(segs); s.core=[]
        K=26;M=10; s.K=K;s.M=M
        for i in range(s.nseg):
            f=[(k*M+j,k*M+(j+1)%M,(k+1)*M+(j+1)%M,(k+1)*M+j) for k in range(K-1) for j in range(M)]
            s.core.append(mesh(name+'core%d'%i,np.zeros((K*M,3)),f,core))
    @staticmethod
    def frames(P):
        T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        N=np.zeros_like(P); r=np.array([.3,.2,.93]) if abs(T[0]@np.array([.3,.2,.93]))<.95 else np.array([1,0,0.])
        n=r-T[0]*(r@T[0]); n/=np.linalg.norm(n); N[0]=n
        for i in range(1,len(P)):
            n=n-T[i]*(n@T[i]); n/=np.linalg.norm(n)+1e-9; N[i]=n
        return T,N,np.cross(T,N)
    def set(s,lines):
        out=[]
        for i,P in enumerate(lines):
            P=resample(np.asarray(P,float),60); T,N,B=s.frames(P); u,a,ln,el,jt=s.roots[i]
            x=u*59; k=np.minimum(x.astype(int),58); fr=(x-k)[:,None]
            p=P[k]*(1-fr)+P[k+1]*fr; t=T[k]; nn=N[k]; b=B[k]
            rad=nn*np.cos(a)[:,None]+b*np.sin(a)[:,None]
            d=rad*np.sin(el)[:,None]+t*np.cos(el)[:,None]+jt; d/=np.linalg.norm(d,axis=1)[:,None]
            q=np.stack([p+d*s.R0*.25,p+d*(ln*.65)[:,None],p+d*ln[:,None]+t*.006+jt*.03],1); out.append(q.reshape(-1,3))
            Pc=resample(P,s.K); Tc,Nc,Bc=s.frames(Pc); an=np.arange(s.M)*2*np.pi/s.M
            rr=np.full(s.K,s.R0*.55); rr[-1]*=.2; rr[0]*=.3
            v=Pc[:,None]+(Nc[:,None]*np.cos(an)[None,:,None]+Bc[:,None]*np.sin(an)[None,:,None])*rr[:,None,None]
            me=s.core[i].data; me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.update()
        q=np.concatenate(out).astype(np.float32).ravel()
        s.cu.position_data.foreach_set('vector',q); s.cu.update_tag(); s.ob.update_tag()
    def hide(s,h):
        for o in [s.ob]+s.core: o.hide_render=h
def resample(P,n):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; x=np.linspace(0,d[-1],n)
    return np.stack([np.interp(x,d,P[:,i]) for i in range(3)],1)
def bez(a,b,c,d,n=24):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def limb(A,B,bend,L):
    """curve from A to B with fixed length L, bowing towards bend"""
    A=np.asarray(A,float);B=np.asarray(B,float);bend=np.asarray(bend,float); d=B-A; D=np.linalg.norm(d)
    if D>L: B=A+d/D*L; return bez(A,A+d/D*L*.33,A+d/D*L*.66,B),B
    u=d/(D+1e-9); n=bend-u*(bend@u); n/=np.linalg.norm(n)+1e-9
    lo,hi=0,2*L
    for _ in range(18):
        k=(lo+hi)/2; c=bez(A,A+d*.25+n*k,A+d*.75+n*k,B)
        l=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
        if l<L: lo=k
        else: hi=k
    return c,B
FING={'open':[(-46,.17),(-6,.215),(36,.18),(98,.14)],'fist':[(-60,.07),(0,.08),(60,.07),(110,.08)],
      'point':[(-60,.07),(0,.235),(60,.065),(110,.08)],'thumb':[(-60,.07),(0,.08),(60,.07),(92,.19)],'rest':[(-22,.17),(-2,.2),(20,.175),(48,.12)]}

# ---------- character ----------
class Char:
    def __init__(s,name,kind='soap',col='#a9c98b',limbcol='#ffa024',seed=1,size=(.44,.55),mouthz=-.2,eye=.155,eyez=.13,eyex=.17,lipcol='#d9604a',dens=6500,brows=True,armL=.94,legL=.62,lidcol=None,fuzzR=.056,rnd=0):
        s.name=name; s.kind=kind; s.a,s.b=size; s.eye=eye; s.eyez=eyez; s.eyex=eyex; s.mz=mouthz; s.armL=armL; s.legL=legL; s.objs=[]
        a,b=size
        if kind=='soap':
            m=soapmat(col)
            s.yf=.135; s.D=.19
            s.body=field(name+'body',soap_field(a,b,min(a,b)*.62,s.D,s.yf,seed,((-1)**seed*a*1.12,b*1.02,.17)),(-a-.08,-.28,-b-.08),(a+.08,.28,b+.08),.014,m)
            s.lidm=pmat('lid'+(lidcol or col),lidcol or col,.45,Subsurface_Weight=.2,Subsurface_Scale=.3,bump=.15,bscale=14)
        elif kind=='blob':
            m=pmat('grease','#e0921a',.12,Coat_Weight=1.,Coat_Roughness=.03,Subsurface_Weight=.6,Subsurface_Radius=(.6,.22,.04),Subsurface_Scale=.8,bump=.12,bscale=2.2); s.yf=.75; s.D=.6
            def fn(X,Y,Z):
                q=lambda x,y,z,rx,ry,rz:(np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2+((Z-z)/rz)**2)-1)*min(rx,ry,rz)
                if rnd: d=q(0,0,0,a*1.02,.78,b*1.30); d=smin(d,q(.55*a,.1,.5*b,.5,.55,.5),.25); d=smin(d,q(-.62*a,.1,-.35*b,.5,.55,.52),.25); d=smin(d,q(.35*a,.1,-.75*b,.5,.55,.45),.25); return d+.02*np.sin(5*X+1)*np.sin(4*Y+3*Z)
                d=q(0,0,0,a,.78,b); d=smin(d,q(-.62*a,-.1,-.62*b,a*.62,.6,b*.42),.2); d=smin(d,q(.6*a,.05,-.6*b,a*.7,.62,b*.45),.2); d=smin(d,q(.18*a,.1,.72*b,a*.42,.42,b*.5),.22)
                d=smax(d,-(Z+b),.1); return d+.02*np.sin(5*X+1)*np.sin(4*Y+3*Z)
            s.body=field(name+'body',fn,(-a*1.5,-.95,-b-.5),(a*1.5,.95,b*1.6),.028,m); s.lidm=pmat('lidgrease','#eaa534',.2,Coat_Weight=1.,Coat_Roughness=.05)
            s.co0=np.zeros(len(s.body.data.vertices)*3,np.float32); s.body.data.vertices.foreach_get('co',s.co0); s.co0=s.co0.reshape(-1,3)
        elif kind=='brush':
            m=wood('brushwood','#a8622c','#6e3714',scale=2.4,rough=.32); s.yf=.15; s.D=.18
            def fn(X,Y,Z):
                d=slab(X,Y,Z+.06,a,b,a*.45,s.D*(1-.12*(X/a)**2),.07)
                ov=rrect2(X,Z+.04,a*.8,b*.8,a*.42); return smax(d,-np.maximum(ov,Y+s.yf),.02)
            s.body=field(name+'body',fn,(-a-.08,-.28,-b-.16),(a+.08,.28,b+.08),.013,m)
            s.lidm=pmat('lidbrush','#c07a3e',.5,bump=.1)
            rs=np.random.RandomState(4); n=9000; s.hx=rs.randint(0,9,n)/8-.5; s.hy=(rs.randint(0,4,n)/3-.5); s.hj=rs.normal(0,1,(n,2)); s.hl=rs.uniform(.92,1.04,n)
            cu=bpy.data.hair_curves.new(name+'hair'); cu.add_curves([4]*n)
            at=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT'); at.data.foreach_set('value',np.tile([.0036]*3+[.003],n).astype(np.float32))
            cu.materials.append(pmat('bristle','#efe2c4',.4)); s.hair=link(bpy.data.objects.new(name+'hair',cu)); s.objs.append(s.hair)
            wire=pmat('brass','#d9a441',.22,Metallic=1.)
            s.specs=[torus(name+'sp%d'%i,eye*1.2,.014,wire) for i in(0,1)]+[tube(name+'spb',bez(*[np.array(p) for p in((-eyex+eye*1.15,0,0),(-.03,-.03,.04),(.03,-.03,.04),(eyex-eye*1.15,0,0))]),.013,wire)]
            s.objs+=s.specs
        s.objs.append(s.body)
        W=pmat('eyewhite','#f3f1ea',.35); K=pmat('pupil','#0b0a0c',.25)
        s.eyes=[]
        for i in(0,1):
            w=ellipsoid(name+'w%d'%i,W); p=ellipsoid(name+'p%d'%i,K); d=ellipsoid(name+'d%d'%i,clear_mat()); d.visible_shadow=False
            ul=ellipsoid(name+'ul%d'%i,s.lidm,half=True); ll=ellipsoid(name+'ll%d'%i,s.lidm,half=True)
            for l in(ul,ll):
                sm=l.modifiers.new('s','SOLIDIFY'); sm.thickness=.09; sm.offset=1
            s.eyes.append((w,p,d,ul,ll)); s.objs+=[w,p,d,ul,ll]
        lip=pmat('lip'+lipcol,lipcol,.36,Subsurface_Weight=.15,Subsurface_Scale=.1,bump=.12,bscale=20,Coat_Weight=.2)
        N=40;M=10; s.N=N;s.M=M
        f=[(i*M+j,((i+1)%N)*M+j,((i+1)%N)*M+(j+1)%M,i*M+(j+1)%M) for i in range(N) for j in range(M)]
        s.lip=mesh(name+'lip',np.zeros((N*M,3)),f,lip)
        fan=lambda n:[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))]
        s.inn=mesh(name+'inn',np.zeros((2*N,3)),fan(N),pmat('mouthin','#3a0f12',.6))
        s.tee=mesh(name+'tee',np.zeros((2*N,3)),fan(N),pmat('teeth','#f7f3e6',.25,Coat_Weight=.4))
        s.ton=mesh(name+'ton',np.zeros((2*N,3)),fan(N),pmat('tongue','#e88078',.4))
        s.objs+=[s.lip,s.inn,s.tee,s.ton]
        lm=fuzzmat('fz'+limbcol,limbcol); cm=pmat('core'+limbcol,limbcol,.9)
        s.fz=Fuzz(name+'arms',[armL,armL,legL+.22,legL+.22]+[.2]*8,lm,cm,seed=seed,dens=dens,R0=fuzzR)
        s.brows=None
        if brows:
            bc='#7a4a22' if kind=='soap' else '#efe2c4'
            s.brows=Fuzz(name+'brow',[.24,.24],fuzzmat('fz'+bc,bc),pmat('core'+bc,bc,.9),R0=.030,dens=7000,seed=seed+9)
        s.sock=[]
        for i in range(4):
            e=ellipsoid(name+'sk%d'%i,s.body.data.materials[0],24,12); s.sock.append(e); s.objs.append(e)
    def hide(s,h):
        for o in s.objs: o.hide_render=h
        s.fz.hide(h)
        if s.brows: s.brows.hide(h)
    def pose(s,p):
        """p: pos,yaw,pitch,roll,sq, look(x,y), lid,lidlo,tilt, brow,browt, mouth dict, hands"""
        g=p.get; a,b=s.a,s.b
        M=Matrix.Translation(g('pos',(0,0,0)))@Euler((R(g('pitch',0)),R(g('roll',0)),R(g('yaw',0))),'YXZ').to_matrix().to_4x4()
        q=g('sq',1.); S=Matrix.Diagonal((1/math.sqrt(q),1/math.sqrt(q),q,1)); B=M@Matrix.Translation((0,0,-b))@S@Matrix.Translation((0,0,b)); s.B=B
        s.body.matrix_world=B
        if s.kind=='blob':
            c=s.co0.copy(); w=g('wob',0); am=g('wobamp',.02); c[:,0]+=am*np.sin(3*c[:,2]+w)*(c[:,2]+b); c[:,2]+=am*.6*np.sin(2.5*c[:,0]+w*1.3); s.body.data.vertices.foreach_set('co',c.ravel()); s.body.data.update()
        yf=-s.yf; re=s.eye
        lx,lz=g('look',(0,0)); m=math.hypot(lx,lz)
        if m>1: lx/=m;lz/=m
        for i,(w,pu,d,ul,ll) in enumerate(s.eyes):
            sg=-1 if i==0 else 1
            c=Matrix.Translation((sg*s.eyex,yf,s.eyez+g('eyeoff',(0,0))[i]))
            er=re*(g('escale',(1,1))[i])
            w.matrix_world=B@c@Matrix.Diagonal((er,er*.30,er,1))
            pr=er*g('pupil',.50)
            pu.matrix_world=B@c@Matrix.Translation((lx*(er-pr)*.86,-er*.24,lz*(er-pr)*.86))@Matrix.Diagonal((pr,er*.10,pr,1))
            d.matrix_world=B@c@Matrix.Diagonal((er*1.02,er*.56,er*1.02,1))
            u=g('lid',.05); u=u[i] if isinstance(u,(tuple,list)) else u; lo=g('lidlo',.02)
            bl=g('blink',0); u=u+(.62-u)*bl if u<.62 else u; lo=lo+(.44-lo)*bl
            tl=g('tilt',0)*sg
            base=B@c@Matrix.Diagonal((er*1.06,er*.62,er*1.06,1))@Euler((0,R(tl),0)).to_matrix().to_4x4()
            ul.matrix_world=base@Euler((R(180*u),0,0)).to_matrix().to_4x4()
            ll.matrix_world=base@Euler((-R(180*lo),0,0)).to_matrix().to_4x4()
        mo=dict(w=.13,h=.012,smile=.0,x=0,skew=0,teeth=0,tongue=0,round=0); mo.update(g('mouth',{})); s._mouth(B,yf,mo)
        BI=np.array(B)
        if s.kind=='blob':
            if not getattr(s,'_h',0): s.fz.hide(1); s._h=1; [setattr(o,'hide_render',True) for o in s.sock]
            return
        W=lambda v:BI[:3,:3]@np.asarray(v,float)+BI[:3,3]; Dv=lambda v:np.array(M)[:3,:3]@np.asarray(v,float)
        lines=[];fing=[]
        for i,sg in((0,-1),(1,1)):
            k='LR'[i]; A=W((sg*(a-.01),0,-.10*b/.55))
            hw=g('hw'+k); h=np.asarray(hw,float) if hw is not None else W(g('h'+k,(sg*(a+.28),-.05,-.62)))
            bend=Dv(g('bend'+k,(sg*1.,.1,-.25)))
            c,h=limb(A,h,bend,s.armL); c=np.vstack([A-Dv((sg*.05,0,0)),c]); lines.append(c)
            dr=c[-1]-c[-4]; dr/=np.linalg.norm(dr)
            hd=g('hd'+k); 
            if hd is not None: hd=Dv(hd); dr=hd/np.linalg.norm(hd)
            up=Dv(g('hup'+k,(0,-1,0))); up=up-dr*(up@dr); up/=np.linalg.norm(up)+1e-9; side=np.cross(up,dr)*sg
            f0=g('f'+k,'rest'); fg=FING[f0] if isinstance(f0,str) else f0
            for an,l in fg:
                an=R(an); dd=dr*math.cos(an)-side*math.sin(an); st=c[-1]-dr*.03
                e=st+dd*l; mid=st+dd*l*.55+up*(-.02); fing.append(np.array([st,mid,e]))
            sk=s.sock[i]; sk.matrix_world=B@Matrix.Translation((sg*(a-.015),0,-.10*b/.55))@Matrix.Diagonal((.075,.085,.085,1))
        for i,sg in((0,-1),(1,1)):
            k='LR'[i]; A=W((sg*a*.42,0,-b+.03)); F=np.asarray(g('ft'+k,(sg*a*.55,0,0)),float)
            if g('ftlocal'): F=W(F)
            if g('ft'+k) is None: F=np.array([W((sg*a*.5,0,0))[0],W((sg*a*.5,0,0))[1],g('floor',0)])
            F=F+np.array([0,0,.055])
            toe=g('toe'+k); toe=np.asarray(toe,float) if toe is not None else Dv((sg*.45,-1,0))
            toe=toe/np.linalg.norm(toe)
            c,F=limb(A,F,Dv(g('kb'+k,(sg*.5,-.8,0))),s.legL)
            c=np.vstack([c[:-1],F+toe*.02,F+toe*.10,F+toe*.2]); lines.append(c)
            sk=s.sock[2+i]; sk.matrix_world=B@Matrix.Translation((sg*a*.42,0,-b+.02))@Matrix.Diagonal((.085,.085,.07,1))
        s.fz.set(lines+fing); s.hand=[lines[0][-1],lines[1][-1]]
        if s.brows:
            L=[]
            for i,sg in((0,-1),(1,1)):
                bz=g('brow',0); bz=bz[i] if isinstance(bz,(tuple,list)) else bz; bt=g('browt',0); bt=bt[i] if isinstance(bt,(tuple,list)) else bt
                cx=sg*s.eyex; cz=s.eyez+re*1.28+bz; t=np.linspace(-1,1,9); ca=R(bt)
                P=np.stack([cx+t*.11,np.full(9,yf-.045),cz-sg*t*.11*math.tan(ca)*-1+.018*(1-t*t)],1)
                L.append(np.array([W(v) for v in P]))
            s.brows.set(L)
        if s.kind=='brush':
            n=len(s.hl); x=s.hx*a*1.55; y=s.hy*.24; P=np.zeros((n,4,3))
            fl=g('hairlean',0.)
            for k in range(4):
                h=k/3; P[:,k,0]=x+s.hj[:,0]*(.012+.02*h)+x*.10*h+fl*h*h*.2; P[:,k,1]=y+s.hj[:,1]*(.012+.02*h)+y*.2*h; P[:,k,2]=b-.09+h*.40*s.hl
            P=P.reshape(-1,3)@BI[:3,:3].T+BI[:3,3]
            s.hair.data.position_data.foreach_set('vector',P.astype(np.float32).ravel()); s.hair.data.update_tag(); s.hair.update_tag()
            for i,o in enumerate(s.specs[:2]): o.matrix_world=B@Matrix.Translation(((-1,1)[i]*s.eyex,yf-.075,s.eyez))
            s.specs[2].matrix_world=B@Matrix.Translation((0,yf-.075,s.eyez))
    def _mouth(s,B,yf,m):
        N=s.N; t=np.arange(N)*2*np.pi/N; w,h=m['w'],max(m['h'],.010); pw=.72-.0*m['round']
        cx=np.sign(np.cos(t))*np.abs(np.cos(t))**pw*w; cz=np.sin(t)*h
        def curve(x,z): return np.stack([x+m['x'],z+m['smile']*((x/w)**2-.45)*.09+m['skew']*x*.5+s.mz],-1)
        P=curve(cx,cz); r=.0195
        T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; O=np.stack([T[:,1],-T[:,0]],1)
        P0=P; P=P+O*r*.8; an=np.arange(s.M)*2*np.pi/s.M; v=np.zeros((N,s.M,3))
        rr=r*(1+.15*np.sin(t)**2)
        v[:,:,0]=P[:,0:1]+O[:,0:1]*np.cos(an)*rr[:,None]; v[:,:,2]=P[:,1:2]+O[:,1:2]*np.cos(an)*rr[:,None]; v[:,:,1]=yf-.012-np.sin(an)*rr[:,None]*1.15
        def put(o,v): 
            o.data.vertices.foreach_set('co',np.asarray(v,np.float32).ravel()); o.data.update(); o.matrix_world=B
        put(s.lip,v); P=P0
        def slabv(Q,y0,y1): return np.concatenate([np.c_[Q[:,0],np.full(N,y0),Q[:,1]],np.c_[Q[:,0],np.full(N,y1),Q[:,1]]])
        put(s.inn,slabv(P,yf+.02,yf-.004))
        lim=h*(1-2*m['teeth']); zt=np.maximum(cz,lim if m['teeth']>0 else h*2)
        if m['teeth']>0: put(s.tee,slabv(curve(cx*np.where(cz<lim,np.sqrt(np.clip(1-(lim/h)**2,0,1))/np.maximum(np.abs(np.cos(t)),1e-3)*np.abs(np.cos(t)),1),zt),yf,yf-.016))
        else: put(s.tee,np.zeros((2*N,3))+[0,.0,0])
        if m['tongue']>0:
            zz=np.minimum(cz,-h*(1-1.6*m['tongue'])); put(s.ton,slabv(curve(cx*.8,zz),yf,yf-.012))
        else: put(s.ton,np.zeros((2*N,3)))

def soapmat(col):
    name='soap'+col; m=bpy.data.materials.get(name)
    if m: return m
    m=pmat(name,col,.42,Subsurface_Weight=.3,Subsurface_Radius=(.12,.12,.08),Subsurface_Scale=.5,Coat_Weight=.18,Coat_Roughness=.3)
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new
    tc=N('ShaderNodeTexCoord'); oi=N('ShaderNodeObjectInfo'); ad=N('ShaderNodeVectorMath'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=30
    L(oi.outputs['Random'],mu.inputs[0]); L(tc.outputs['Object'],ad.inputs[0]); L(mu.outputs[0],ad.inputs[1])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=2.6; L(ad.outputs[0],n.inputs[0])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; c=hexc(col); e[0].position=.40; e[0].color=tuple(x*.80 for x in c[:3])+(1,); e[1].position=.60; e[1].color=c
    k=r.color_ramp.elements.new(.505); k.color=tuple(x*.55+.42 for x in c[:3])+(1,)
    k=r.color_ramp.elements.new(.47); k.color=c
    k=r.color_ramp.elements.new(.54); k.color=c
    L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=11; f.inputs['Detail'].default_value=7; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.35); L(ad.outputs[0],mp.inputs[0]); L(mp.outputs[0],f.inputs[0])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.05; L(f.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=.32; mr.inputs[4].default_value=.62; L(f.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    return m
def fuzzmat(name,col):
    m=bpy.data.materials.get(name)
    if m: return m
    m=pmat(name,col,.55); nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value=.3
    i=nt.nodes.new('ShaderNodeHairInfo') if hasattr(bpy.types,'ShaderNodeHairInfo') else None
    if i:
        h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=hexc(col); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.35
        nt.links.new(i.outputs['Random'],mr.inputs[0]); nt.links.new(mr.outputs[0],h.inputs['Value']); nt.links.new(h.outputs[0],b.inputs['Base Color'])
    return m
def torus(name,R1,r,mat,n=48,m=10):
    v=[((R1+r*math.cos(b))*math.cos(a),r*math.sin(b),(R1+r*math.cos(b))*math.sin(a)) for a in np.arange(n)*2*np.pi/n for b in np.arange(m)*2*np.pi/m]
    return mesh(name,v,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)],mat)
def tube(name,P,r,mat,m=12):
    P=np.asarray(P,float); T,N,B=Fuzz.frames(P); n=len(P); rr=np.broadcast_to(np.asarray(r,float),(n,)); an=np.arange(m)*2*np.pi/m
    v=(P[:,None]+(N[:,None]*np.cos(an)[None,:,None]+B[:,None]*np.sin(an)[None,:,None])*rr[:,None,None]).reshape(-1,3)
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    return mesh(name,v,f,mat)
def wood(name,c1,c2,scale=1.,rough=.4,axis=2,bump=.15,coat=.2):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); s=[scale*7]*3; s[axis]=scale*.55; mp.inputs['Scale'].default_value=s
    oi=nt.nodes.new('ShaderNodeObjectInfo'); L(tc.outputs['Object'],mp.inputs[0]); 
    add=nt.nodes.new('ShaderNodeVectorMath'); L(mp.outputs[0],add.inputs[0]); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=40; L(oi.outputs['Random'],mu.inputs[0]); L(mu.outputs[0],add.inputs[1])
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=8; n.inputs['Roughness'].default_value=.62; n.inputs['Distortion'].default_value=1.2; L(add.outputs[0],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=hexc(c2); r.color_ramp.elements[1].color=hexc(c1)
    L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.3
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03; L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return m

# ---------- scene ----------
def reset(w=1280,h=720,spp=32):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_light_tree=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=7; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=7; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    sc.render.use_persistent_data=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=False
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=15
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; return sc
def world(col,st): 
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=hexc(col); b.inputs[1].default_value=st
def light(kind,loc,to,power,col='#ffffff',size=1.,**k):
    l=bpy.data.lights.new('l','SUN' if kind=='SUN' else kind); l.energy=power; l.color=hexc(col)[:3]
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=R(size)
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=R(k.get('cone',40)); l.spot_blend=k.get('blend',.3)
    o=link(bpy.data.objects.new('l',l)); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(): 
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); bpy.context.scene.camera=o; c.dof.use_dof=True; c.clip_end=400; c.clip_start=.02; return o
def aim(o,loc,to,lens=50,focus=None,f=2.8,roll=0):
    o.location=loc; q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q@Euler((0,0,R(roll))).to_quaternion()).to_euler()
    o.data.lens=lens; o.data.dof.focus_distance=(Vector(focus if focus is not None else to)-Vector(loc)).length; o.data.dof.aperture_fstop=f
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
