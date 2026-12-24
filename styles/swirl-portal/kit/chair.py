"""One armchair, five materials, one camera move. python chair.py <material> <first> <last> <outdir> [samples] [scale%] [total frames of the move]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3 import *
look,F0,F1,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; smp=int(sys.argv[5]) if len(sys.argv)>5 else 24; pct=int(sys.argv[6]) if len(sys.argv)>6 else 100; TOT=135
S=reset(samples=smp); S.render.resolution_percentage=pct; os.makedirs(out,exist_ok=True); H=hexc; rng=np.random.default_rng(3)
def sgn(c,e): return np.sign(c)*np.abs(c)**e
def even(e,a,b,t0,t1,n):
    g=np.logspace(-14,-2,1500); t=np.unique(np.clip(np.r_[np.linspace(t0,t1,20001),*[k*np.pi/2+z*g for k in range(-2,3) for z in(-1,1)]],t0,t1));      # extra points where the corners bend fastest
    x,y=sgn(np.cos(t),e)*a/2,sgn(np.sin(t),e)*b/2; c=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; return np.interp(np.linspace(0,c[-1],n),c,t)
def pillow(size,loc,e1=.35,e2=.35,nu=120,nv=70,rot=(0,0,0)):
    """rounded block (superellipsoid): returns verts, faces, normals, surface coords in metres"""
    u=even(e2,size[0],size[1],-np.pi,np.pi,nu+1)[:-1]; v=even(e1,(size[0]+size[1])/2,size[2],-np.pi/2,np.pi/2,nv); U,V=np.meshgrid(u,v)
    x=sgn(np.cos(V),e1)*sgn(np.cos(U),e2)*size[0]/2; y=sgn(np.cos(V),e1)*sgn(np.sin(U),e2)*size[1]/2; z=sgn(np.sin(V),e1)*size[2]/2
    P=np.stack([x,y,z],-1); 
    from mathutils import Euler
    R=np.array(Euler(rot).to_matrix()); P=P@R.T+np.array(loc)
    du=np.roll(P,-1,1)-np.roll(P,1,1); dv=np.gradient(P,axis=0); n=np.cross(du,dv); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]
    return P,f,n
fat=dict(balloon=1.1).get(look,1.0); e=dict(balloon=.72,cardboard=.26).get(look,.34)
PARTS=[((1.42,1.30,.46),(0,.02,.46),(0,0,0)),((1.26,1.22,.36),(0,-.10,.80),(0,0,0)),((1.62,.46,1.42),(0,.66,1.02),(-.16,0,0)),((.42,1.46,.92),(-.90,-.02,.62),(0,0,0)),((.42,1.46,.92),(.90,-.02,.62),(0,0,0)),((.50,1.50,.42),(-.92,-.04,1.06),(0,0,0)),((.50,1.50,.42),(.92,-.04,1.06),(0,0,0)),((.62,.30,.52),(.16,.28,1.18),(-.30,.1,.14))]
hi=look in('cardboard','china','disco'); body=[]
for i,(s,l,r) in enumerate(PARTS):
    s=tuple(q*fat for q in s); body.append(pillow(s,l,e,e,(860 if look in('cardboard','china') else 360) if hi else 170,(480 if look in('cardboard','china') else 210) if hi else 100,r))
def tone(i): return 1 if i==7 else 0
if look=='velvet':
    ms=[mat('velvet',H('#0E6B52'),.75,bump=(9,.25,5,.03),Sheen_Weight=1.0,Sheen_Roughness=.35),mat('velvet2',H('#F2B23E'),.8,bump=(9,.25,5,.03),Sheen_Weight=.8)]
    for m in ms: m.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(.55,1,.85,1)
    for i,(P,f,n) in enumerate(body):
        Q=P.copy()
        if i in(1,2):   # soft folds
            for a in range(0): pass
        mesh('p',Q.reshape(-1,3),f,ms[tone(i)],True)
    R=np.array(__import__('mathutils').Euler((-.16,0,0)).to_matrix())
    for r_ in range(3):
        for c in range(5-(r_%2)):
            q=np.array([(c-(4-(r_%2))/2)*.30,-.235,-.18+r_*.27])@R.T+np.array([0,.66,1.02]); ball('btn',.035,tuple(q),ms[1],2)
elif look=='cardboard':      # stacked sheets, wavy cores showing at the cut edges
    m=mat('card',(1,1,1),.92,bump=(60,.12,4,.01)); at=m.node_tree.nodes.new('ShaderNodeAttribute'); at.attribute_name='tone'; m.node_tree.links.new(at.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    kraft,edge,deep,sun_=[np.array(H(q)) for q in('#C99A63','#DDB27C','#4A3018','#F2B544')]; TH=.078
    for i,(P,f,n) in enumerate(body):
        nv,nu=P.shape[:2]; cum=np.cumsum(np.linalg.norm(np.roll(P,-1,1)-P,axis=2),1); per=cum[nv//2,-1]; fl_=max(8,round(per/.088)); z=P[...,2]/TH; k=np.floor(z).astype(int); fr=z-k
        side=1-np.clip((np.abs(n[...,2])-.55)/.25,0,1); wave=.5+.33*np.sin(cum/cum[:,-1:]*fl_*2*np.pi+k*1.7); solid=np.clip(1.6-np.minimum(np.minimum(np.abs(fr-wave)/.085,fr/.09),(1-fr)/.09)*1.0,0,1); solid=1-(1-solid)*side
        jit=rng.uniform(-.011,.011,64)[k%64]; Q=P+n*(jit*side-.030*(1-solid))[...,None]; tone_=(sun_ if tone(i) else kraft)*rng.uniform(.9,1.06,64)[k%64][...,None]; col=deep+(tone_-deep)*solid[...,None]
        o=mesh('p',Q.reshape(-1,3),f,m,True); ca=o.data.color_attributes.new('tone','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[col.reshape(-1,3),np.ones(nv*nu)].astype(np.float32).ravel())
elif look=='balloon':
    cols=['#FF4F8B','#FF4F8B','#FF4F8B','#FF4F8B','#FF4F8B','#FF4F8B','#FF4F8B','#F4F4F8']
    for i,(P,f,n) in enumerate(body):
        nv,nu=P.shape[:2]; U=np.linspace(-np.pi,np.pi,nu,endpoint=False)[None]; V=np.linspace(-np.pi/2,np.pi/2,nv)[:,None]; wr_=1
        seam=np.exp(-(V/.10)**2); wr=np.sin(U*23+3*np.sin(U*5+i))*.5+.5*np.sin(U*41+i); Q=P+n*((-.022*seam+.017*wr*np.exp(-(V/.22)**2))[...,None])
        mesh('p',Q.reshape(-1,3),f,mat('foil%d'%i,H(cols[i]),.13,1.0,bump=(3,.10,3,.05)),True)
elif look=='china':      # glazed porcelain with hand-painted cobalt flowers
    m=mat('china',(1,1,1),.12,Coat_Weight=1.0,Coat_Roughness=.03,Subsurface_Weight=.08,Subsurface_Scale=.05); at=m.node_tree.nodes.new('ShaderNodeAttribute'); at.attribute_name='tone'; m.node_tree.links.new(at.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    white,cob,mid=[np.array(H(q)) for q in('#F6F5F0','#14318F','#5C86D6')]; st=lambda a,b,x:np.clip((x-a)/(b-a),0,1); C=.25
    for i,(P,f,n) in enumerate(body):
        nv,nu=P.shape[:2]; cum=np.cumsum(np.linalg.norm(np.roll(P,-1,1)-P,axis=2),1); per=cum[nv//2,-1]; b=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,nu//8],axis=0),axis=1))]; nc=max(4,2*round(per/C/2)); row=max(2,round(b[-1]/(C*.8))); y=(b/b[-1]*row)[:,None]; r_=np.floor(y); x=cum/cum[:,-1:]*nc+.5*(r_%2); wd_=cum[:,-1:]/nc
        fx=(x%1-.5)*wd_; fy=(y-r_-.5)*b[-1]/row*np.ones_like(x); th=np.arctan2(fy,fx)+.4*r_; q=np.hypot(fx,fy); R=.070*(.62+.38*np.abs(np.cos(2.5*th))); d=q-R; ink=np.exp(-(d/.0055)**2); fill=st(.004,-.004,d); vein=np.abs(np.cos(2.5*th+np.pi/2)); core=st(.019,.013,q); dots=st(.009,.005,np.abs(q-.027))*(np.cos(9*th)>0)
        gx=(((x+.5)%1)-.5)*wd_; g=np.hypot(gx,fy); lth=np.arctan2(fy,gx); leaf=st(.004,-.004,g-.036*np.abs(np.cos(2*lth))**.7); vine=np.exp(-((fy-.045*np.sin(x*2*np.pi*1.0))/.0045)**2)*(d>.004)
        col=np.broadcast_to(white,P.shape).copy(); mix=lambda c,k:col.__iadd__((c-col)*np.clip(k,0,1)[...,None])
        mix(cob,vine*.85); mix(cob,leaf); mix(mid,fill*(.35+.55*(q/.07))); mix(cob,ink); mix(cob,fill*st(.12,.03,vein)*.8); mix(white,st(.034,.030,q)); mix(cob,dots); mix(cob,core)
        if tone(i): k=st(.25,.85,col.mean(-1))[...,None]; col=white+(cob-white)*k      # the cushion is the other way round
        o=mesh('p',P.reshape(-1,3),f,m,True); ca=o.data.color_attributes.new('tone','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[col.reshape(-1,3),np.ones(nv*nu)].astype(np.float32).ravel())
elif look=='disco':
    ms=[mat('mir',(.92,.93,.96),.045,1.0),mat('mirg',H('#FFC96B'),.06,1.0)]; gr=mat('grout',(.02,.02,.025),.6)
    for i,(P,f,n) in enumerate(body):
        nv,nu=P.shape[:2]; mesh('core',(P-n*.004).reshape(-1,3),f,gr,True); b=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,nu//8],axis=0),axis=1))]; per=np.linalg.norm(np.roll(P,-1,1)-P,axis=2).sum(1); v=[];ff=[]; ts=.062; rows=int(b[-1]/ts)
        for r_ in range(rows):
            j=int(np.argmin(abs(b-(r_+.5)*ts))); nc=max(3,int(per[j]/ts)); cum=np.r_[0,np.cumsum(np.linalg.norm(np.roll(P[j],-1,0)-P[j],axis=1))]
            for c in range(nc):
                k=int(np.searchsorted(cum,(c+.5)/nc*per[j]))%nu; p0=P[j,k]; nn=n[j,k]+rng.normal(0,.035,3); nn/=np.linalg.norm(nn); tu=P[j,(k+2)%nu]-P[j,(k-2)%nu]; tu-=nn*(tu@nn); tu/=np.linalg.norm(tu)+1e-9; tv=np.cross(nn,tu); s=ts*.455; a=len(v)
                v+=[p0+nn*.012+tu*s*x+tv*s*y for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; ff.append((a,a+1,a+2,a+3))
        mesh('tiles',v,ff,ms[tone(i)])
wd=mat('leg',H('#5B3A22') if look!='disco' else H('#FFC96B'),.35 if look!='disco' else .1,0 if look!='disco' else 1)
for x in(-.78,.78):
    for y in(-.52,.62): lathe('leg',[(0,.0),(.035,.0),(.062,.28),(0,.28)],wd,24,(x*1.05,y,0))
# ---------- the room never changes ----------
wallm=mat('wall',H('#E9724C'),.9,bump=(3,.25,8,.04)); fl=mat('floor',H('#F1D9C0'),.22,bump=(2,.03))
t=fl.node_tree; vo=N(t,'ShaderNodeTexVoronoi',Scale=9); tc=N(t,'ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],vo.inputs['Vector']); r=ramp(t,[(0,H('#C9573A')),(.16,H('#F1D9C0')),(1,H('#F4E2CC'))],'CONSTANT'); t.links.new(vo.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
mesh('floor',[(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[(0,1,2,3)],fl)
# curved wall with three arches cut in it, sky behind
def archwall(R0,z1,m):
    v=[];f=[]; N_=240; cols=[]
    def hole(a):
        for c,w,h in((-.55,.17,3.1),(0,.21,3.7),(.55,.17,3.1)):
            d=abs(a-c)
            if d<w: return h-1.15*(w/.2)+1.15*(w/.2)*math.sqrt(max(0,1-(d/w)**2))
        return 0
    for i in range(N_+1):
        a=-1.7+3.4*i/N_; z0=hole(a)
        for rr in(R0,R0+.55): v+=[(rr*math.sin(a),rr*math.cos(a)-.6,z0),(rr*math.sin(a),rr*math.cos(a)-.6,z1)]
    for i in range(N_): k=i*4; f+=[(k,k+4,k+5,k+1),(k+2,k+3,k+7,k+6),(k,k+2,k+6,k+4)]
    return mesh('wall',v,f,m)
archwall(5.4,7,wallm)
world_ramp([(0,H('#FFE3C2')),(.12,H('#9ED0F2')),(.5,H('#3F86D8')),(1,H('#1C4FA8'))],1.0,((1,1,1),.8,2.4))
sun((math.radians(56),0,math.radians(148)),4.4,H('#FFE7C4'),.02); area((-4.5,-5.5,4.2),(0,0,.9),3.2,330,H('#FFF2E2')); area((4.5,-4,2.5),(0,0,.9),2,120,H('#FFC7B0'))
cam=camera((0,-6,1.7),(0,0,.95),40,4.0,5.4)
if look=='disco':      # light specks thrown around the room
    sp=mat('speck',(1,.95,.85),emit=5)
    for _ in range(190):
        a=rng.uniform(-1.45,1.45); z=rng.uniform(.3,4.6); p=Vector((5.36*math.sin(a),5.36*math.cos(a)-.6,z)); hol=any(abs(a-c)<w+.03 and z<h for c,w,h in((-.55,.17,3.1),(0,.21,3.7),(.55,.17,3.1)))
        if hol: continue
        o=mesh('sp',[(-1,-.6,0),(1,-.6,0),(1,.6,0),(-1,.6,0)],[(0,1,2,3)],sp,False,tuple(p)); o.rotation_euler=(Vector((0,-.6,z))-p).to_track_quat('Z','Y').to_euler(); s=rng.uniform(.025,.055); o.scale=(s,s,s)
for f in range(F0,F1,int(os.environ.get('STEP',1))):
    u=f/TOT; e_=u*u*(3-2*u); an=math.radians(-38+70*u); d=6.3-2.0*e_; aim(cam,(d*math.sin(an),-d*math.cos(an),1.95-.55*u),(0,0,.93)); cam.data.dof.focus_distance=d-.55
    render(f'{out}/{f:04d}')
