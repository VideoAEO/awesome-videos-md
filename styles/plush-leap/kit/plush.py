"""Plush Leap kit: a fuzzy plush hare (Pim) built and posed in Blender from Python.
Every part is a tube or a felt patch whose points are recomputed each frame."""
import bpy, numpy as np, math
V=lambda *a: np.array(a,float)
# ---------- small maths ----------
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def rot(yaw=0,pitch=0,roll=0):
    """yaw: turn (+ = to screen right when facing camera), pitch: + = nod down, roll: + = tilt to screen right. degrees"""
    y,p,r=[math.radians(a) for a in (yaw,pitch,roll)]
    Z=np.array([[math.cos(y),-math.sin(y),0],[math.sin(y),math.cos(y),0],[0,0,1]])
    X=np.array([[1,0,0],[0,math.cos(p),-math.sin(p)],[0,math.sin(p),math.cos(p)]])
    Y=np.array([[math.cos(r),0,math.sin(r)],[0,1,0],[-math.sin(r),0,math.cos(r)]])
    return Z@Y@X
def hexc(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
# ---------- materials ----------
def plush(name,col,col2=None,stripes=0,bump=.35,scale=70,sheen=.55,rough=.95):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; L=nt.links.new
    b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough
    b.inputs['Specular IOR Level'].default_value=.12
    b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.45
    at=n.new('ShaderNodeAttribute'); at.attribute_name='rest'
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=3
    nz2=n.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value=7; nz2.inputs['Detail'].default_value=2
    L(at.outputs['Vector'],nz.inputs['Vector']); L(at.outputs['Vector'],nz2.inputs['Vector'])
    c=hexc(col); mix=n.new('ShaderNodeMix'); mix.data_type='RGBA'
    mix.inputs[6].default_value=tuple(x*.80 for x in c[:3])+(1,); mix.inputs[7].default_value=tuple(min(1,x*1.14) for x in c[:3])+(1,)
    ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.5
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.55
    L(nz2.outputs['Fac'],mu.inputs[0]); L(nz.outputs['Fac'],ad.inputs[0]); L(mu.outputs[0],ad.inputs[2]); L(ad.outputs[0],mix.inputs[0])
    out=mix.outputs[2]
    if stripes:
        sp=n.new('ShaderNodeSeparateXYZ'); L(at.outputs['Vector'],sp.inputs[0])
        w=n.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=stripes*2*math.pi
        s=n.new('ShaderNodeMath'); s.operation='SINE'; g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.15
        L(sp.outputs[2],w.inputs[0]); L(w.outputs[0],s.inputs[0]); L(s.outputs[0],g.inputs[0])
        m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; L(g.outputs[0],m2.inputs[0]); L(out,m2.inputs[6]); m2.inputs[7].default_value=hexc(col2); out=m2.outputs[2]
    L(out,b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02
    L(nz.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    m['col']=c; return m
def flat(name,col,rough=.5,emit=0,metal=0,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    c=hexc(col) if isinstance(col,str) else col
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    return m
# ---------- mesh parts ----------
class Part:
    """grid mesh nu x nv (nu around / across, nv along). wrap closes the u direction."""
    def __init__(s,name,mat,nu,nv,wrap,rest,fuzz=0,flen=.02,col=None):
        s.nu,s.nv,s.wrap=nu,nv,wrap
        F=[]; U=nu if wrap else nu-1
        for j in range(nv-1):
            for i in range(U):
                a=j*nu+i; b=j*nu+(i+1)%nu; F.append((a,b,b+nu,a+nu))
        s.F=np.array(F)
        me=bpy.data.meshes.new(name); me.from_pydata([(0,0,0)]*(nu*nv),[],F); 
        me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(mat)
        a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(rest,'f').ravel())
        s.me=me; s.ob=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(s.ob)
        s.fz=None
        if fuzz:
            r=np.random.default_rng(len(name)*7+nu); s.nf=fuzz; s.sc=1; s.ra=None; s.pick=None; s.r=r; s.flen=flen
            hc=bpy.data.hair_curves.new(name+'_fz'); hc.add_curves([3]*fuzz); hc.materials.append(mat)
            ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT')
            s.ra=ra; ra.data.foreach_set('value',np.tile([.0017,.0014,.0004],fuzz).astype('f'))
            rr=hc.attributes.new('rest','FLOAT_VECTOR','POINT'); s.rr=rr; s.rest=np.asarray(rest,float)
            s.fz=hc; s.fo=bpy.data.objects.new(name+'_fz',hc); (col or bpy.context.scene.collection).objects.link(s.fo)
    def size(s,k):
        if s.fz and abs(k-s.sc)>.01: s.sc=k; s.ra.data.foreach_set('value',(np.tile([.0017,.0014,.0004],s.nf)*max(k,.45)).astype('f'))
    def set(s,P,hide=False):
        s.ob.hide_render=hide
        if s.fz: s.fo.hide_render=hide
        if hide: return
        P=np.asarray(P,float).reshape(-1,3)
        s.me.vertices.foreach_set('co',P.astype('f').ravel()); s.me.update()
        if s.fz:
            q=P[s.F]
            if s.pick is None:
                A=np.linalg.norm(np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]),axis=1); A=np.nan_to_num(A); A=A/A.sum() if A.sum()>1e-5 else np.full(len(A),1/len(A))
                s.pick=s.r.choice(len(s.F),s.nf,p=A); s.ab=s.r.random((s.nf,2)); s.j=s.r.normal(0,.75,(s.nf,3)); s.l=s.r.uniform(.5,1.15,(s.nf,1))*s.flen
                f=s.F[s.pick]; a,b=s.ab[:,:1],s.ab[:,1:]
                R=s.rest[f]; rp=(R[:,0]*(1-a)+R[:,1]*a)*(1-b)+(R[:,3]*(1-a)+R[:,2]*a)*b
                s.rr.data.foreach_set('vector',np.repeat(rp,3,0).astype('f').ravel())
            f=q[s.pick]; a,b=s.ab[:,:1],s.ab[:,1:]
            p=(f[:,0]*(1-a)+f[:,1]*a)*(1-b)+(f[:,3]*(1-a)+f[:,2]*a)*b
            t1=f[:,1]-f[:,0]+f[:,2]-f[:,3]; t2=f[:,3]-f[:,0]+f[:,2]-f[:,1]
            n=np.cross(t1,t2); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
            t1=t1/(np.linalg.norm(t1,axis=1,keepdims=True)+1e-9); t2=np.cross(n,t1)
            d=n+t1*s.j[:,:1]+t2*s.j[:,1:2]; d/=np.linalg.norm(d,axis=1,keepdims=True)
            d2=d*.8-n*.25+t1*s.j[:,1:2]*.3
            l=s.l*s.sc; C=np.stack([p-n*.004*s.sc,p+d*l*.55,p+d*l*.55+d2*l*.45],1)
            s.fz.attributes['position'].data.foreach_set('vector',C.astype('f').ravel()); s.fz.update_tag()
def curve(P0,P1,P2,P3,n):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**3*P0+3*(1-t)**2*t*P1+3*(1-t)*t*t*P2+t**3*P3
def tube(C,R,nu,side,flat=1.,a0=0,a1=2*math.pi,off=0,wrap=True):
    """C centreline n x 3, R radii n, side = reference vector for angle 0. flat squeezes across side."""
    C=np.asarray(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
    A=np.empty_like(C); a=np.asarray(side,float)
    for i in range(len(C)):
        a=a-T[i]*(a@T[i]); a/=np.linalg.norm(a)+1e-9; A[i]=a
    B=np.cross(T,A); th=np.linspace(a0,a1,nu,endpoint=not wrap)
    R=np.broadcast_to(np.asarray(R,float),(len(C),))
    fl=np.broadcast_to(np.asarray(flat,float),(len(C),))
    return C[:,None]+(np.cos(th)[None,:,None]*A[:,None]*(R+off)[:,None,None]+np.sin(th)[None,:,None]*B[:,None]*(R*fl+off)[:,None,None])
def cap(prof):  # round both ends of a radius profile
    return prof
def restgrid(nu,nv,r,l,ph=0):
    th=np.linspace(0,2*np.pi,nu,endpoint=False); z=np.linspace(0,l,nv)
    return np.stack([np.tile(np.cos(th)*r,(nv,1)),np.tile(np.sin(th)*r,(nv,1)),np.repeat(z[:,None],nu,1)+ph],-1).reshape(-1,3)
# ---------- the hare ----------
RX,RY,RZ=.60,.50,.55
def headxyz(x,z,off=0):
    """front point of the head at face coordinates x,z"""
    Z=z/RZ; w=1+.13*(-Z); X=x/(RX*w); d=np.sqrt(np.clip(1-X*X-Z*Z,.0004,1))
    k=1+off/.52; return np.stack([x*k,-RY*d*k,z*k],-1)
COL=dict(fur='#E2693A',cream='#FFFAF0',ear='#FFC9A8',dung='#FFB31A',boot='#2FA866',jump='#FFF6EA',stripe='#2C4A8C',white='#FFFDF8',ink='#23192F',mouth='#8E1F3C',tongue='#FF7A7A',btn='#FFF6EA')
DEF=dict(x=0,y=0,z=0,yaw=0,pitch=0,roll=0,scale=1,sq=1,   # whole body; pitch/roll/yaw turn about the hips
  hip=.50,lean=0,side=0,twist=0,                           # hip height, torso lean forward / sideways
  hyaw=0,hpitch=0,hroll=0,hz=0,                            # head
  lhx=-.52,lhy=-.12,lhz=.60,rhx=.52,rhy=-.12,rhz=.60,lel=0,rel=0,   # hands (screen left/right), elbow lift
  lfx=-.17,lfy=0,lfz=0,lfr=0,rfx=.17,rfy=0,rfz=0,rfr=0,    # feet and toe pitch
  lx=0,ly=0,lid=0,low=0,tilt=0,happy=0,wink=0,big=1,       # eyes
  reach=.80,ear=0,mouth='smile',ms=1,lth=0,rth=0)
MOUTH=dict( # w half width, smile curve, open, teeth, tongue
  smile=(.13,.055,0,0,0),sad=(.10,-.055,0,0,0),flat=(.09,.0,0,0,0),smirk=(.12,.05,0,0,0),
  A=(.150,.035,.165,1,1),O=(.070,.0,.105,0,0),E=(.150,.045,.095,1,1),M=(.075,.012,0,0,0),grin=(.165,.06,.100,2,0),oh=(.085,-.01,.15,0,1),wow=(.165,.05,.225,1,1),sob=(.115,-.04,.07,0,0))
class Hare:
    def __init__(s,name='Pim',fuzz=1.,col=None):
        c=COL; s.m={k:plush(name+k,c[k]) for k in('fur','cream','ear','dung','boot')}
        s.m['jump']=plush(name+'jump',c['jump'],c['stripe'],stripes=8.5,scale=110)
        felt=lambda k:plush(name+k,c[k],scale=150,bump=.22,sheen=.2)
        for k in('white','ink','mouth','tongue','btn'): s.m[k]=felt(k)
        s.col=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(s.col); s.P={}
        f=lambda n:int(n*fuzz)
        def T(n,mat,nu,nv,r,l,fz=0,fl=.022,wrap=True):
            s.P[n]=Part(name+n,s.m[mat],nu,nv,wrap,restgrid(nu,nv,r,l,len(n)*.7),f(fz),fl,s.col)
        T('head','fur',72,48,.58,1.1,60000,.017); T('torso','jump',40,26,.3,.6,9000,.008); T('pants','dung',44,22,.3,.4,14000,.008)
        T('bib','dung',18,14,.3,.3,4000,.007,False)
        for q in 'lr':
            T(q+'strap','dung',8,14,.3,.3,1200,.006,False); T(q+'arm','jump',24,26,.1,.7,6000,.007); T(q+'hand','fur',28,20,.13,.3,10000,.015); T(q+'thumb','fur',14,10,.05,.1,1500,.014)
            T(q+'leg','dung',26,20,.13,.5,6000,.008); T(q+'cuff','dung',26,8,.13,.1,2500,.008); T(q+'boot','boot',32,22,.16,.4,7000,.007)
            T(q+'ear','fur',28,30,.17,.9,16000,.016); T(q+'earin','ear',14,24,.17,.9,5000,.009,False)
            T(q+'btn','btn',16,8,.04,.04)
            for k,mt in(('eye','white'),('pup','ink'),('hi','white'),('lid','fur'),('low','fur'),('arc','ink'),('brow','ink')): T(q+k,mt,28,14,.2,.2,wrap=False)
        T('mask','cream',56,26,.4,.4,14000,.011,False); T('nose','ink',24,16,.06,.1,1200,.005); T('tail','cream',24,16,.14,.2,3500,.03)
        for k,mt in(('mline','ink'),('mopen','mouth'),('mteeth','white'),('mton','tongue'),('mgap','ink')): T(k,mt,40,12,.2,.2,wrap=False)
        s.ears=None
    # felt patch: x in [x0,x1], between curves bot(x), top(x) on the face
    def patch(s,k,x0,x1,bot,top,off,th,M,O,hide=False):
        p=s.P[k]
        if hide or x1-x0<.004: p.set(None,True); return
        u=-np.cos(np.linspace(0,np.pi,p.nu))*.5+.5; x=x0+(x1-x0)*u; v=(-np.cos(np.linspace(0,np.pi,p.nv))*.5+.5)[:,None]
        b,t=np.broadcast_to(bot(x),x.shape),np.broadcast_to(top(x),x.shape); t=np.maximum(t,b+1e-4)
        z=b+(t-b)*v; X=np.broadcast_to(x,z.shape)
        eu=np.minimum(u,1-u)*(x1-x0); ev=np.minimum(v,1-v)*(t-b); e=np.minimum(eu,ev)
        h=off+th*np.sqrt(np.clip(e/.014,0,1)); h=np.where(e<=1e-6,off-.02,h)
        p.set(headxyz(X,z,h)@M.T+O)
    def skeleton(s,q):
        sc=q['scale']; B=rot(q['yaw'],q['pitch'],q['roll']); O=V(q['x'],q['y'],q['z']); H=V(0,0,q['hip'])
        body=lambda p:(( (np.asarray(p,float)-H)*V(1/math.sqrt(q['sq']),1/math.sqrt(q['sq']),q['sq']) )@B.T+H)*sc+O
        L=rot(q['twist'],q['lean'],q['side']); neck=H+L@V(0,0,.56)
        Hd=L@rot(q['hyaw']-q['twist']*.5,q['hpitch']-q['lean']*.7,q['hroll']-q['side']*.5); hc=neck+L@V(0,0,.0)+Hd@V(0,-.03,.45+q['hz'])
        return body,B,sc,H,L,neck,Hd,hc
    def eartarget(s,q):
        body,B,sc,H,L,neck,Hd,hc=s.skeleton(q); out=[]
        for sg in(-1,1):
            t=np.linspace(0,1,9)[:,None]; e=q['ear']
            dr=curve(V(.27,.02,.40),V(.46,.02,.78),V(.86,.02,.52),V(.80,-.02,-.16),9)
            up=curve(V(.20,.02,.44),V(.24,.02,.80),V(.34,.04,1.05),V(.42,.02,1.30),9)
            pt=dr*(1-e)+up*e; pt=pt*V(sg,1,1); out.append(body(pt@Hd.T+hc))
        return np.array(out)
    def simears(s,poses,fps=30,k0=560,k1=290,damp=15,g=0):
        """springy ears: returns ear chains for a list of poses"""
        cur=s.eartarget(poses[0]); vel=np.zeros_like(cur); out=[]; w=np.linspace(0,1,9)[None,:,None]; k=k0*(1-w)+k1*w; sub=6; dt=1/fps/sub
        prev=cur.copy()
        for q in poses:
            tg=s.eartarget(q); sc=q['scale']; seg=np.linalg.norm(np.diff(tg,axis=1),axis=2)
            if np.linalg.norm(tg[:,0]-prev[:,0])>2.2*sc: cur=tg.copy(); vel[:]=0
            for i in range(sub):
                T=prev+(tg-prev)*(i+1)/sub; vel+=((T-cur)*k-vel*damp)*dt; old=cur.copy(); cur=cur+vel*dt; cur[:,0]=T[:,0]
                for j in range(1,9):
                    d=cur[:,j]-cur[:,j-1]; cur[:,j]=cur[:,j-1]+d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9)*seg[:,j-1:j]
                vel=(cur-old)/dt*.999
            prev=tg.copy(); out.append(cur.copy())
        return out
    def pose(s,q,ears=None):
        q={**DEF,**q}; P=s.P
        for p in P.values(): p.size(q['scale'])
        body,B,sc,H,L,neck,Hd,hc=s.skeleton(q)
        W=lambda p:body(p)
        # torso and dungarees
        n=26; c=curve(H-V(0,0,.10),H+V(0,0,.12),neck-L@V(0,0,.22),neck+L@V(0,0,.08),n); t=np.linspace(0,1,n)
        R=np.interp(t,[0,.05,.3,.6,.85,1],[.12,.25,.292,.265,.20,.12]); side=V(1,0,0)@rot(q['twist']).T
        R2=R.copy(); R2[:7]*=.80
        P['torso'].set(W(tube(c,R2,40,side,.86)))
        i=np.linspace(0,.58,22); cc=np.stack([np.interp(i,t,c[:,k]) for k in range(3)],1); r=np.interp(i,t,R)+.014; r[0]=.02; r[1]*=.75; r[-1]-=.018
        P['pants'].set(W(tube(cc,r,44,side,.86)))
        def part(k,t0,t1,a0,a1,off,nu,nv):
            i=np.linspace(t0,t1,nv); cc=np.stack([np.interp(i,t,c[:,k2]) for k2 in range(3)],1); r=np.interp(i,t,R)
            g=tube(cc,r,nu,side,.86,a0,a1,off,False); C=cc[:,None]
            for e in(0,-1): g[e]=C[e]+(g[e]-C[e])*.93; g[:,e]=C[:,0]+(g[:,e]-C[:,0])*.93
            P[k].set(W(g))
        f=-math.pi/2; part('bib',.50,.80,f-.62,f+.62,.018,18,14)
        part('lstrap',.74,.985,f-.66,f-.38,.024,8,14); part('rstrap',.74,.985,f+.38,f+.66,.024,8,14)
        for k,a in(('lbtn',f-.50),('rbtn',f+.50)):
            C=np.array([np.interp(.765,t,c[:,z]) for z in range(3)]); r0=np.interp(.765,t,R); tw=rot(q['twist'],q['lean'],q['side'])
            d=tw@V(math.cos(a),math.sin(a)*.86,0); p=C+d*(r0+.03); s_=np.linspace(-1,1,8)[:,None]
            P[k].set(W(tube(p+d*.016*s_,.042*np.sqrt(np.clip(1.02-s_[:,0]**4,0,1)),16,V(0,0,1))))
        # legs, boots
        for z,sg in(('l',-1),('r',1)):
            hp=H+rot(q['twist']*.5)@V(sg*.135,0,-.02); ft=V(q[z+'fx'],q[z+'fy'],q[z+'fz']); fr=rot(0,q[z+'fr'],0); an=ft+fr@V(0,.02,.15)
            d=np.linalg.norm(an-hp); bend=max(0,.40-d)*1.5; kn=(hp+an)/2+V(sg*.05,-bend-.02,0)
            cl=curve(hp+V(0,0,.06),(hp+kn*2)/3,(an+kn*2)/3,an,20); P[z+'leg'].set(W(tube(cl,np.interp(np.linspace(0,1,20),[0,.4,1],[.150,.135,.118]),26,V(1,0,0))))
            cu=cl[-1]+(cl[-1]-cl[-3])/np.linalg.norm(cl[-1]-cl[-3])*np.linspace(-.075,.02,8)[:,None]; P[z+'cuff'].set(W(tube(cu,V(.10,.140,.150,.152,.152,.150,.140,.10),26,V(1,0,0))))
            u=np.linspace(0,1,22); a=u*np.pi; bz=np.stack([0*u,.12-.36*(1-np.cos(a))/2,.088+.02*np.sin(a*.8)],1); br=np.sin(np.clip(a,.02,np.pi-.02))**.55*np.interp(u,[0,.4,.75,1],[.10,.118,.135,.12])
            br[0]=br[-1]=.0005; g=tube(bz,br,32,V(1,0,0),.80); g[...,2]=np.maximum(g[...,2],0.0); up=np.exp(-((g[...,1]-.03)/.09)**2)*(g[...,2]>.1); g[...,2]+=up*.06
            P[z+'boot'].set(W((g@rot(sg*10).T)@fr.T+ft))
        # arms
        for z,sg in(('l',-1),('r',1)):
            sh=neck+L@V(sg*.17,0,-.09); ha=V(q[z+'hx'],q[z+'hy'],q[z+'hz']); d=ha-sh; D=np.linalg.norm(d); mx=q['reach']
            if D>mx: ha=sh+d/D*mx; d=ha-sh; D=mx
            sag=math.sqrt(max(0,(.70)**2-min(D,.69)**2))*.42; pole=V(sg*.9,.25,-.55+1.3*q[z+'el']); pole-=d*(pole@d)/(D*D+1e-9); pole/=np.linalg.norm(pole)+1e-9
            el=(sh+ha)/2+pole*sag; ca=curve(sh,sh+(el-sh)*.9,ha+(el-ha)*.9,ha,26)
            P[z+'arm'].set(W(tube(ca,np.interp(np.linspace(0,1,26),[0,.5,.9,.95,1],[.105,.090,.092,.098,.06]),24,V(0,1,0))))
            hd=ca[-1]-ca[-4]; hd/=np.linalg.norm(hd); u=np.linspace(0,1,20); hcg=ha+hd*(-.05+.27*u)[:,None]; hr=np.sin(np.clip(u*np.pi,.03,np.pi-.03))**.6*np.interp(u,[0,.55,1],[.085,.125,.115])
            hr[0]=hr[-1]=.0005; fr=V(0,-1,0); fr=fr-hd*(fr@hd); fr/=np.linalg.norm(fr)+1e-9; ac=np.cross(hd,fr)
            P[z+'hand'].set(W(tube(hcg,hr,28,ac,.78)))
            ts=np.sign((ac)@V(-sg,0,.6)) or 1; td=ac*ts*.8+hd*.45; td/=np.linalg.norm(td); p0=ha+hd*.05+ac*ts*.06; u=np.linspace(0,1,10)
            P[z+'thumb'].set(W(tube(p0+td*(.13*u)[:,None],.050*np.sin(np.clip(.35+u*2.75,.03,np.pi-.03))**.6,14,fr)))
        # head
        nu,nv=72,48; ph=np.r_[.002,np.linspace(.03,np.pi-.03,nv-2),np.pi-.002][:,None]; th=np.linspace(0,2*np.pi,nu,endpoint=False)[None]
        Z=-np.cos(ph)*np.ones_like(th); w=1+.13*(-Z); X=np.sin(ph)*np.cos(th)*RX*w; Y=np.sin(ph)*np.sin(th)*RY
        F=lambda p:W(np.asarray(p)@Hd.T+hc); P['head'].set(F(np.stack([X,Y,Z*RZ],-1)))
        # face patches go through the same transform
        class I: pass
        idM,idO=np.eye(3),0
        def patch(k,x0,x1,bot,top,off,thk,hide=False):
            p=P[k]; 
            if hide or x1-x0<.004: p.set(None,True); return
            keep=p.set; 
            p.set=lambda a,h=False:keep(F(a)); s.patch(k,x0,x1,bot,top,off,thk,idM,idO); del p.set
        E=lambda cx,cz,a,b,sgn:(lambda x:cz+sgn*b*np.sqrt(np.clip(1-((x-cx)/a)**2,0,1)))
        # cream mask: two soft lobes meeting under the eyes
        mx=.40; patch('mask',-mx,mx,lambda x:-.185-.215*np.sqrt(np.clip(1-(x/mx)**2,0,1)),lambda x:-.185+.150*np.sqrt(np.clip(1-(x/mx)**2,0,1))*(1-.30*np.exp(-(x/.07)**2)),.004,.014)
        ex,ez=.165,.115; ea,eb=.118*q['big'],.168*q['big']
        for z,sg in(('l',-1),('r',1)):
            cx=sg*ex; cz_=q['lid']>.88 and not q['happy']; hp=q['happy'] or cz_ or (q['wink'] and z=='r'); T0,B0=E(cx,ez,ea,eb,1),E(cx,ez,ea,eb,-1)
            patch(z+'eye',cx-ea,cx+ea,B0,T0,.006,.012,hp)
            pa,pb=.068,.092; px=cx-sg*.022+q['lx']*.045; pz=ez-.004+q['ly']*.065; lo,hi=max(cx-ea*.985,px-pa),min(cx+ea*.985,px+pa)
            patch(z+'pup',lo,hi,lambda x:np.maximum(E(px,pz,pa,pb,-1)(x),B0(x)),lambda x:np.minimum(E(px,pz,pa,pb,1)(x),T0(x)),.020,.007,hp)
            gx,gz=px+.022,pz+.036; patch(z+'hi',gx-.023,gx+.023,E(gx,gz,.023,.027,-1),E(gx,gz,.023,.027,1),.029,.004,hp or q['lid']>.55)
            la,lb=ea+.014,eb+.014; T1=E(cx,ez,la,lb,1); B1=E(cx,ez,la,lb,-1); lid=q['lid']; edge=lambda x:ez+eb*(1.05-2.1*lid)-sg*(x-cx)*q['tilt']*1.0-.02*(1-((x-cx)/la)**2)
            patch(z+'lid',cx-la,cx+la,lambda x:np.minimum(np.maximum(edge(x),B1(x)),T1(x)),T1,.022,.018,hp or lid<=.02)
            lw=q['low']; le=lambda x:ez-eb*(1.05-1.1*lw)+.035*(1-((x-cx)/la)**2)
            patch(z+'low',cx-la,cx+la,B1,lambda x:np.maximum(np.minimum(le(x),T1(x)),B1(x)),.021,.016,hp or lw<=.02)
            if cz_: ac_=lambda x:ez-.055-.055*(1-((x-cx)/.10)**2)
            elif hp: ac_=lambda x:ez-.03+.085*(1-((x-cx)/.10)**2)
            else: ac_=lambda x:np.maximum(edge(x),B1(x))-.006
            patch(z+'arc',cx-(.10 if hp else ea*.94),cx+(.10 if hp else ea*.94),lambda x:ac_(x)-.013,lambda x:ac_(x)+.013,.036 if not hp else .008,.010,not hp)
            bz=ez+eb+.075+q.get('brow',0)*.05; bt=q.get('bt',0)
            patch(z+'brow',cx-.075,cx+.075,lambda x:bz-.014+.018*(1-((x-cx)/.075)**2)+sg*(x-cx)*bt,lambda x:bz+.014+.018*(1-((x-cx)/.075)**2)+sg*(x-cx)*bt,.006,.010)
        # nose + mouth
        u=np.linspace(0,1,16); nb=headxyz(np.array(0.),np.array(-.072),.012)
        g=tube(nb+np.stack([0*u,0*u,.034-.075*u],1),np.sin(np.clip(u*np.pi,.03,3.11))**.6*np.interp(u,[0,.35,1],[.052,.062,.030]),24,V(1,0,0),.62); P['nose'].set(F(g))
        w,sm,op,te,to=MOUTH[q['mouth']]; w*=q['ms']; zc=-.205; cv=lambda x:zc+sm*((x/w)**2-.5)+(.02*x/w if q['mouth']=='smirk' else 0)
        patch('mline',-w,w,lambda x:cv(x)-.013,lambda x:cv(x)+.013,.020,.008,op>0)
        bt=lambda x:cv(x)-op*np.clip(1-(x/w)**2,0,1)**.45
        patch('mopen',-w,w,bt,cv,.019,.006,op==0)
        tw_=.052 if te==1 else w*.88; patch('mteeth',-tw_,tw_,(lambda x:np.maximum(cv(x)-.052,bt(x))) if te==1 else (lambda x:bt(x)+.015),lambda x:cv(x)-(.002 if te==1 else .014),.026,.006,not te)
        patch('mgap',-.004 if te==1 else -w*.86,.004 if te==1 else w*.86,(lambda x:np.maximum(cv(x)-.05,bt(x))) if te==1 else (lambda x:(cv(x)+bt(x))/2-.004),(lambda x:cv(x)-.004) if te==1 else (lambda x:(cv(x)+bt(x))/2+.004),.033,.002,not te)
        patch('mton',-w*.6,w*.6,lambda x:bt(x)+.006,lambda x:np.minimum(cv(x)-op*.62+.02*(1-(x/(w*.6))**2)-.0,cv(x)-.02),.024,.006,not to)
        # ears
        ch=s.eartarget(q) if ears is None else ears; iv=np.linalg.inv(B)
        for i,(z,sg) in enumerate((('l',-1),('r',1))):
            k=np.linspace(0,8,30); C=np.stack([np.interp(k,range(9),ch[i][:,a]) for a in range(3)],1)
            for _ in range(22): C[1:-1]=(C[:-2]+C[1:-1]*2+C[2:])/4
            dl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; ul=np.linspace(0,dl[-1],30); C=np.stack([np.interp(ul,dl,C[:,a]) for a in range(3)],1)
            for _ in range(3): C[1:-1]=(C[:-2]+C[1:-1]*2+C[2:])/4
            u=np.linspace(0,1,30); r=np.interp(u,[0,.15,.62,.85,.96,1],[.095,.115,.185,.165,.085,.015])*sc
            pw=np.vander(ul/dl[-1],4,increasing=True)[:,1:]; wt=np.linspace(1.6,1,30)[:,None]; c3=np.linalg.lstsq(pw*wt,(C-C[0])*wt,rcond=None)[0]; c2=np.linalg.lstsq(pw[:,:2]*wt,(C-C[0])*wt,rcond=None)[0]; mk=float(ss((q['ear']-.1)/.35)); C=C[0]+pw@c3*(1-mk)+pw[:,:2]@c2*mk
            tn=np.gradient(C,axis=0); tn/=np.linalg.norm(tn,axis=1,keepdims=True); kv=np.linalg.norm(np.gradient(tn,axis=0),axis=1)/(dl[-1]/29); kv=np.convolve(np.pad(kv,2,'edge'),np.ones(5)/5,'valid'); r=np.minimum(r,.82/np.maximum(kv,1e-3)); 
            for _ in range(6): r=np.r_[r[0],(r[:-2]+r[1:-1]*2+r[2:])/4,r[-1]]
            r[-1]=.012*sc; fw=B@L@Hd@V(0,-1,0); sd=np.cross(C[3]-C[0],fw)
            P[z+'ear'].set(tube(C,r,28,sd,.42)); jj=np.linspace(2.0,28.2,24); C2=np.stack([np.interp(jj,range(30),C[:,a]) for a in range(3)],1); r2=np.interp(jj,range(30),r)*.80
            g=tube(C2,r2,14,sd,.42*1.25,-.12*np.pi+0,-.88*np.pi,.004*sc,False); 
            nm=np.cross(C2[8]-C2[0],sd); 
            if nm@fw<0: pass
            gg=tube(C2,r2,14,sd,.55,.12*np.pi,.88*np.pi,.004*sc,False)
            P[z+'earin'].set(gg if ((gg[10,7]-C2[10])@fw)>0 else g)
        tp=H+V(0,.27,-.02); u=np.linspace(0,1,16); P['tail'].set(W(tube(tp+V(0,.20,.05)*u[:,None],.12*np.sin(np.clip(u*np.pi,.03,3.11))**.6,24,V(1,0,0))))
    def hide(s,h): s.col.hide_render=h
# ---------- timeline ----------
def ease(x,k='s'):
    x=min(max(x,0),1)
    if k=='s': return x*x*(3-2*x)
    if k=='o': return 1-(1-x)**3
    if k=='i': return x**2.2
    if k=='l': return x
    if k=='b': c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
    if k=='h': return 0 if x<1 else 1
class Track:
    """keys: [(t, dict, ease)] ; each parameter moves only between the keys that name it"""
    def __init__(s,keys,base=None):
        s.b={**DEF,**(base or {})}; s.k={}
        for t,d,*e in keys:
            for p,v in d.items(): s.k.setdefault(p,[(-1e9,s.b.get(p,0),'s')] if t>0 else []).append((t,v,e[0] if e else 's'))
    def at(s,t):
        q=dict(s.b)
        for p,K in s.k.items():
            if t<=K[0][0]: q[p]=K[0][1]; continue
            for a,b in zip(K,K[1:]+[None]):
                if b is None or t<b[0]:
                    if b is None or isinstance(a[1],str) or a[0]<-1e8: q[p]=a[1]
                    else: q[p]=a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]),b[2])
                    break
        return q
# ---------- scene ----------
def setup(w=1280,h=720,samples=32,transparent=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'
    sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
    sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.glossy_bounces=2; sc.cycles.transmission_bounces=2; sc.cycles.caustics_reflective=sc.cycles.caustics_refractive=False
    sc.render.resolution_x,sc.render.resolution_y=w,h; sc.render.film_transparent=transparent; sc.view_settings.view_transform='Standard'
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.compression=15; sc.render.use_persistent_data=False
    sc.cycles_curves.shape='RIBBONS' if hasattr(sc,'cycles_curves') else None
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.80,.90,1,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.62
    return sc
def area(loc,tgt,size,power,col=(1,1,1)):
    from mathutils import Vector
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def camera(lens=50):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; return o
def aim(cam,loc,tgt,roll=0):
    from mathutils import Vector,Matrix
    loc,tgt=Vector(loc),Vector(tgt); m=(tgt-loc).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(math.radians(roll),4,'Z'); m.translation=loc; cam.matrix_world=m
def rbox(name,size,mat,loc=(0,0,0),bevel=.03,seg=4,rotz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=size; bpy.ops.object.transform_apply(location=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; o.data.materials.append(mat); o.rotation_euler[2]=math.radians(rotz)
    for p in o.data.polygons: p.use_smooth=True
    return o
