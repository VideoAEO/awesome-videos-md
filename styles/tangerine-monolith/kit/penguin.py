"""A chubby gentoo penguin, 1 m tall, facing +X. Mesh and feathers are rebuilt from a pose every frame.
pose keys: lean, bend (body curve), pitch, yaw, roll (head), flapL, flapR (flipper lift, degrees), liftL, liftR (feet), strideL, strideR."""
from base import *
from scipy.interpolate import PchipInterpolator as PI
#        z     front  back  side
PROF=[(.045,.050,.070,.080),(.060,.120,.140,.150),(.10,.175,.180,.200),(.17,.225,.205,.232),(.25,.255,.215,.250),(.33,.262,.215,.255),(.42,.248,.205,.246),(.50,.222,.190,.228),
      (.58,.186,.170,.204),(.65,.146,.146,.172),(.71,.118,.124,.140),(.755,.108,.112,.120),(.80,.112,.108,.112),(.845,.122,.108,.112),(.885,.119,.104,.108),(.925,.101,.090,.094),(.960,.071,.066,.069),(.985,.036,.036,.036),(.993,.004,.004,.004)]
_z=np.array([p[0] for p in PROF]); _sp=[PI(_z,[p[i] for p in PROF]) for i in (1,2,3)]
NS,NA=130,112
S=np.concatenate([np.linspace(.045,.80,84,endpoint=False),np.linspace(.80,.993,NS-84)]); A=np.linspace(0,2*np.pi,NA,endpoint=False)   # angle 0 = front
def ring(s,a):
    f,b,w=(g(s) for g in _sp); c=np.cos(a); r=np.where(c>0,f,b); return r*c,w*np.sin(a)
sm=lambda e0,e1,x:np.clip((x-e0)/(e1-e0),0,1)**2*(3-2*np.clip((x-e0)/(e1-e0),0,1))
RNG=np.random.default_rng(5)
WHITE=np.array([.86,.85,.81]); BLACK=np.array([.0085,.0095,.0125]); SLATE=np.array([.034,.039,.050])
def paint(s,a,wob=0):
    """Feather colour at height s and angle a."""
    a=np.abs((a+np.pi)%(2*np.pi)-np.pi); ad=np.degrees(a)+wob
    front=np.interp(s,[0,.08,.2,.45,.60,.665,.70],[150,120,92,88,84,70,-12]); w=1-sm(front-3,front+3,ad)
    c=np.where(s[...,None]>.66,BLACK,mix(SLATE,BLACK,sm(.45,.66,s)[...,None]))
    c=c*(1-w[...,None])+WHITE*(1-.10*sm(.35,.02,s)[...,None])*w[...,None]
    # white bonnet: a patch above each eye joined over the crown by a thin line
    e=((ad-66)/22)**2+((s-.905)/.021)**2; crown=np.exp(-((s-(.905+.075*sm(60,125,ad)*0+.0))/.012)**2)*sm(70,84,ad)*(1-sm(140,170,ad)*.55)
    k=np.clip(np.maximum(1-sm(.7,1.25,e),crown*.95),0,1)[...,None]; return c*(1-k)+np.array([.88,.88,.86])*k

class Penguin:
    def __init__(self,hairs=130000,hair_len=.0165):
        self.root=bpy.data.objects.new('penguin',None); bpy.context.collection.objects.link(self.root)
        feather=mat('feather',rough=.55,attr='Col',sheen=.15,spec=.35); self.skin=mat('skin',rough=.7,attr='Col',spec=.2)
        ss,aa=np.meshgrid(S,A,indexing='ij'); self.ss,self.aa=ss,aa
        f=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(NS-1) for j in range(NA)]
        self.body=obj('body',np.zeros((NS*NA,3))+np.arange(NS*NA)[:,None]*1e-6,f,self.skin,True,self.root,col=paint(ss.ravel(),aa.ravel()))
        self.head=bpy.data.objects.new('head',None); bpy.context.collection.objects.link(self.head); self.head.parent=self.root; self.head.rotation_mode='QUATERNION'
        self._head(); self._feet(); self._flippers(feather); self._tail()
        # feathers: area-weighted roots on the body
        n=hairs; r=RNG; g=[_sp[2](s)+.02 for s in S]; den=np.array(g)*np.gradient(S); den/=den.sum()
        s=np.interp(r.random(n),np.cumsum(den),S); s=np.clip(s,.055,.985); a=r.random(n)*2*np.pi; keep=~self._bare(s,a); self.hs,self.ha=s[keep],a[keep]; n=len(self.hs)
        L=hair_len*np.interp(self.hs,[.05,.12,.6,.72,.82,.99],[1.7,1.35,1.15,.8,.42,.34]); self.hl=L*(.7+.6*r.random(n)); self.hr=r.normal(0,1,(n,3)); self.PTS=4
        cu=bpy.data.hair_curves.new('feathers'); cu.add_curves([self.PTS]*n); cu.materials.append(feather); self.hair=bpy.data.objects.new('feathers',cu); bpy.context.collection.objects.link(self.hair); self.hair.parent=self.root
        ra=np.tile(np.array([.0011,.0012,.0009,.00025],np.float32),n)*np.repeat(np.interp(self.hs,[.6,.85],[1.25,.75]).astype(np.float32),self.PTS)*(90000/hairs)**.5
        cu.attributes.new('radius','FLOAT','POINT').data.foreach_set('value',ra.astype(np.float32))
        col=paint(self.hs,self.ha,r.normal(0,2.2,n))*(1+.16*r.normal(0,1,n))[:,None]; bk=col.mean(1)<.1; tip=bk&(self.hs<.62)&(r.random(n)<.16); col[tip]=np.array([.09,.10,.12])
        cc=np.ones((n,4),np.float32); cc[:,:3]=np.clip(col,.002,.95); cu.attributes.new('Col','FLOAT_COLOR','CURVE').data.foreach_set('color',cc.ravel())
        self.pose()
    @staticmethod
    def _bare(s,a):
        a=np.abs((a+np.pi)%(2*np.pi)-np.pi); eye=((np.degrees(a)-60)/10)**2+((s-.872)/.0125)**2<1; bill=(((np.degrees(a))/30)**2+((s-.838)/.028)**2<1); return eye|bill
    def _surf(self,s,a,p):
        """Bent body surface: position, normal, down-the-body tangent."""
        P=self._frames(p); f,b,w=(g(s) for g in _sp); c,sn=np.cos(a),np.sin(a); x=np.where(c>0,f,b)*c; y=w*sn
        o,R=self._at(P,s); pos=o+R[...,:,0]*x[...,None]+R[...,:,1]*y[...,None]; return pos,R
    def _frames(self,p):
        """Integrate the spine from the hips up. Head turn eases in through the neck."""
        z=np.linspace(0,1,201); neck=sm(.62,.82,z); lean=np.radians(p['lean'])+np.radians(p['bend'])*sm(.1,.6,z); pt=lean+np.radians(p['pitch'])*neck; yw=np.radians(p['yaw'])*sm(.60,.80,z); ro=np.radians(p['roll'])*neck
        cp,sp,cy,sy,cr,sr=np.cos(pt),np.sin(pt),np.cos(yw),np.sin(yw),np.cos(ro),np.sin(ro); O=np.zeros_like(z)
        Ry=np.stack([np.stack([cp,O,sp],-1),np.stack([O,O+1,O],-1),np.stack([-sp,O,cp],-1)],-2); Rz=np.stack([np.stack([cy,-sy,O],-1),np.stack([sy,cy,O],-1),np.stack([O,O,O+1],-1)],-2)
        Rx=np.stack([np.stack([O+1,O,O],-1),np.stack([O,cr,-sr],-1),np.stack([O,sr,cr],-1)],-2); R=Rz@Ry@Rx
        # the neck path bends only half as much as the head turns, so looking up does not break it
        half=np.radians(p['pitch'])*.45*neck+lean; d=np.stack([np.cos(yw)*np.sin(half),np.sin(yw)*np.sin(half),np.cos(half)],-1); squash=p.get('stretch',1.)
        c=np.concatenate([[[0,0,0]],np.cumsum((d[1:]+d[:-1])/2*(z[1:]-z[:-1])[:,None],0)])*squash; return z,c,R
    @staticmethod
    def _at(P,s):
        z,c,R=P; u=np.clip(s,0,1)*200; i=np.minimum(u.astype(int),199); k=(u-i)[...,None]; return c[i]*(1-k)+c[i+1]*k,R[i]*(1-k[...,None])+R[i+1]*k[...,None]
    def _head(self):
        H=.838   # bill height on the head; local origin sits on the spine there
        def beak(x0,x1,h0,h1,w0,top,name,drop):
            n=24; m=26; v=[];c=[]
            for i in range(n+1):
                t=i/n; x=mix(x0,x1,t); r=(1-t**2.6)**.62; hh=mix(h0,h1,t**.8)*max(r,.02); ww=mix(w0,.009,t**.75)*max(r,.02); dz=drop*t**2.4
                for j in range(m):
                    a=2*math.pi*j/m; y=ww*math.copysign(abs(math.cos(a))**.8,math.cos(a)); z=math.sin(a); z=hh*(z if (z>0)==top else z*.12); v.append((x,y,z+dz))
                    cu=sm(.55,.80,z/hh+0*t) if top else 0; k=max(cu,sm(.72,.86,t)*(1 if top else .55)); c.append(mix(np.array([.80,.135,.018]),np.array([.012,.011,.012]),k))
            f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)]
            o=obj(name,v,f,BK,True,self.head,col=np.array(c)); return o
        BK=mat('bill',rough=.33,attr='Col',spec=.5); bump(BK,60,.12,.002,vec=(.3,1,1))
        up=beak(.085,.262,.034,.016,.034,True,'bill_top',-.017); lo=beak(.085,.243,.023,.010,.029,False,'bill_low',-.008); lo.location=(0,0,-.0015); self.jaw=lo
        ball=mat('eye',(.012,.006,.004),rough=.03,coat=1); ringm=mat('ring',(.62,.36,.25),rough=.5)
        for sd in (1,-1):
            a=math.radians(60)*sd; s=.872; x,y=(float(q) for q in ring(np.array(s),np.array(a))); n=Vector((x,y*1.15,.012)).normalized(); c=Vector((x,y,s-H))-n*.0055
            v,f=[],[]; 
            for i in range(17):
                for j in range(32): p=math.pi*i/16; q=2*math.pi*j/32; v.append((.0155*math.sin(p)*math.cos(q),.0155*math.sin(p)*math.sin(q),.0155*math.cos(p)))
            f=[(i*32+j,i*32+(j+1)%32,(i+1)*32+(j+1)%32,(i+1)*32+j) for i in range(16) for j in range(32)]
            e=obj('eye',v,f,ball,True,self.head); e.location=c
            bpy.ops.mesh.primitive_torus_add(major_radius=.0150,minor_radius=.0021,major_segments=48,minor_segments=12); t=bpy.context.object; t.data.materials.append(ringm); t.data.polygons.foreach_set('use_smooth',[True]*len(t.data.polygons)); t.parent=self.head
            t.location=c+n*.0068; t.rotation_mode='QUATERNION'; t.rotation_quaternion=n.to_track_quat('Z','Y')
        self.H=H
    def _feet(self):
        FM=mat('foot',(.74,.155,.025),rough=.42,spec=.5); bump(FM,130,.45,.003); CL=mat('claw',(.02,.017,.016),rough=.3); self.feet=[]
        for sd in (1,-1):
            r=bpy.data.objects.new('foot',None); bpy.context.collection.objects.link(r); r.parent=self.root
            toes=[(-24,.150),(0,.172),(24,.148)]; web=[(-.030,-.022,.012),(-.030,.022,.012)]
            pts=[(-.035,.018),(-.02,.03)]; 
            for k,(d,l) in enumerate(toes[::-1]):
                a=math.radians(d); tip=(l*math.cos(a),l*math.sin(a)); pts.append(tip)
                if k<2: b=math.radians(d-12); pts.append((l*.80*math.cos(b),l*.80*math.sin(b)))
            pts+=[(-.02,-.03),(-.035,-.018)]; n=len(pts); wv=[(x,y,.004) for x,y in pts]+[(x*.98,y*.98,.013) for x,y in pts]
            w=obj('web',wv,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],FM,False,r); 
            for d,l in toes:
                a=math.radians(d); P=[(-.03+(l+.03)*t*math.cos(a)*1.0,(l)*t*math.sin(a),.012+.010*(1-t)+.004*math.sin(t*9)) for t in np.linspace(0,1,16)]; R=[.0135*(1-.35*t)*(1 if t<.96 else .75) for t in np.linspace(0,1,16)]
                obj('toe',*tube(P,R,14),FM,True,r); e=P[-1]; obj('claw',*tube([(e[0]-.006,e[1],e[2]+.002),(e[0]+.012*math.cos(a),e[1]+.012*math.sin(a),e[2]+.002),(e[0]+.026*math.cos(a),e[1]+.026*math.sin(a),e[2]-.008)],[.0062,.0052,.001],10),CL,True,r)
            obj('ankle',*tube([(-.012,0,.012),(-.022,0,.05),(-.03,0,.11)],[.022,.027,.04],18),FM,True,r); self.feet.append((sd,r))
    def _flippers(self,fm):
        self.fl=[]; nl,na=40,28; L=.40
        for sd in (1,-1):
            r=bpy.data.objects.new('flip',None); bpy.context.collection.objects.link(r); r.parent=self.root; r.rotation_mode='QUATERNION'; v=[];c=[]
            for i in range(nl+1):
                t=i/nl; ch=np.interp(t,[0,.12,.35,.6,.85,.96,1],[.040,.056,.060,.054,.040,.022,.004]); th=np.interp(t,[0,.2,1],[.026,.017,.004]); xo=.028*math.sin(t*math.pi*.9)-.055*t**2; yo=.02*math.sin(t*math.pi)
                for j in range(na):
                    a=2*math.pi*j/na; x=ch*math.cos(a)+xo; y=th*math.sin(a)*(1 if math.cos(a)<0 else 1.25)+yo; v.append((x,sd*y,-t*L))
                    inn=math.sin(a)<-.1; edge=math.cos(a)<-.975; c.append(np.array([.80,.79,.76]) if (inn and t<.97) or edge else SLATE*.75)
            f=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nl) for j in range(na)]+[tuple(range(na))]
            o=obj('flipper',v,f,self.skin,True,r,col=np.array(c)); self.fl.append((sd,r))
            # short scale-like feathers
            n=9000; q=RNG.integers(0,nl-1,n); j=RNG.integers(0,na,n); V=np.array(v).reshape(nl+1,na,3); C=np.array(c).reshape(nl+1,na,3); u=RNG.random(n)[:,None]; w=RNG.random(n)[:,None]
            p0=(V[q,j]*(1-u)+V[q+1,j]*u)*(1-w)+(V[q,(j+1)%na]*(1-u)+V[q+1,(j+1)%na]*u)*w; cen=V.mean(1); nn=p0-(cen[q]*(1-u)+cen[q+1]*u); nn[:,2]=0; nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
            d=np.array([-.25,0,-1.])+RNG.normal(0,.12,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; l=(.007+.004*RNG.random(n))[:,None]; pts=np.stack([p0,p0+d*l*.5+nn*.0008,p0+d*l+nn*.0006],1)
            cu=bpy.data.hair_curves.new('ff'); cu.add_curves([3]*n); cu.materials.append(fm); h=bpy.data.objects.new('ff',cu); bpy.context.collection.objects.link(h); h.parent=r
            cu.attributes['position'].data.foreach_set('vector',pts.astype(np.float32).ravel()); cu.attributes.new('radius','FLOAT','POINT').data.foreach_set('value',np.tile(np.array([.0014,.0014,.0004],np.float32),n))
            cc=np.ones((n,4),np.float32); cc[:,:3]=C[q,j]*(1+.2*RNG.normal(0,1,(n,1))); cu.attributes.new('Col','FLOAT_COLOR','CURVE').data.foreach_set('color',np.clip(cc,.002,1).ravel())
    def _tail(self):
        self.tail=bpy.data.objects.new('tail',None); bpy.context.collection.objects.link(self.tail); self.tail.parent=self.root; m=mat('quill',(.012,.013,.017),rough=.45)
        for k in range(16):
            a=(k-7.5)/7.5; l=.215*(1-.25*a*a)+.012*((k*7)%3); d=np.array([-1,.34*a,-.62+.05*((k*5)%3)]); d/=np.linalg.norm(d); P=[np.array([-.02,.045*a,0])+d*l*t+np.array([0,0,-.02*t*t]) for t in np.linspace(0,1,8)]
            v,f=tube(P,[.0085*(1-t**3)+.0008 for t in np.linspace(0,1,8)],8); obj('q',v,f,m,True,self.tail)
    def pose(self,**k):
        p=dict(lean=0,bend=0,pitch=0,yaw=0,roll=0,flapL=10,flapR=10,sweepL=0,sweepR=0,liftL=0,liftR=0,strideL=0,strideR=0,jaw=0,stretch=1.,ruffle=0); p.update(k)
        pos,_=self._surf(self.ss,self.aa,p); self.body.data.vertices.foreach_set('co',pos.astype(np.float32).ravel()); self.body.data.update()
        s,a,l=self.hs,self.ha,self.hl[:,None]; e=.004
        q,R=self._surf(s,a,p); ds=self._surf(s-e,a,p)[0]-q; da=self._surf(s,a+e,p)[0]-q; n=np.cross(ds,da); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; out=q-self._at(self._frames(p),s)[0]; n*=np.sign((n*out).sum(1))[:,None]
        t=ds/(np.linalg.norm(ds,axis=1)[:,None]+1e-12); lift=.10+p['ruffle']; d=t+self.hr*.065; d/=np.linalg.norm(d,axis=1)[:,None]
        P=np.stack([q-n*.001,q+d*l*.33+n*l*lift*.55,q+d*l*.68+n*l*lift*.85,q+d*l+n*l*lift*.8],1); cu=self.hair.data; cu.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel()); cu.update_tag()
        o,R=self._at(self._frames(p),np.array([self.H,.60,.085])); 
        def quat(M): return Matrix([list(r) for r in M]).to_quaternion()
        self.head.location=o[0]; self.head.rotation_quaternion=quat(R[0]); self.jaw.rotation_euler=(0,math.radians(p['jaw']),0)
        for sd,r in self.fl:
            fl,sw=(p['flapL'],p['sweepL']) if sd>0 else (p['flapR'],p['sweepR']); r.location=o[1]+R[1]@np.array([.005,sd*(float(_sp[2](.60))-.006),0]); r.rotation_quaternion=quat(R[1])@Euler((math.radians(sd*(fl+13)),math.radians(sw),0)).to_quaternion()
        for sd,r in self.feet:
            li,st=(p['liftL'],p['strideL']) if sd>0 else (p['liftR'],p['strideR']); r.location=(.035+st,sd*.088,li); r.rotation_euler=(0,math.radians(-140*li),math.radians(sd*11))
        self.tail.location=o[2]+R[2]@np.array([-.15,0,.035]); self.tail.rotation_euler=(0,math.radians(p['lean']),0)
    def place(self,x,y,heading,z=0,roll=0,pitch=0):
        """heading in degrees: 0 faces +X, 90 faces +Y."""
        self.root.location=(x,y,z); self.root.rotation_euler=(math.radians(roll),math.radians(pitch),math.radians(heading))
def walk(ph,amp=1.):
    """Waddle at phase ph (1 = both steps) -> pose dict, body roll, yaw wobble."""
    a=2*math.pi*ph; s=math.sin(a); L=max(0,math.sin(a)); R=max(0,-math.sin(a)); c=math.cos(a)
    return dict(liftL=.045*L*amp,liftR=.045*R*amp,strideL=-.085*c*amp,strideR=.085*c*amp,roll=-5*s*amp,pitch=2*abs(s)*amp,flapL=20+7*s,flapR=20-7*s,lean=2),7.5*s*amp,5*c*amp
