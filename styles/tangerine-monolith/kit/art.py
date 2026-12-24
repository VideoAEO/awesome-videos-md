"""Paint the pictures on the walls: small Blender scenes of the same penguin, then a brush filter."""
from penguin import *
from PIL import Image
from scipy.ndimage import uniform_filter,zoom
def oil(a,r=4,seed=0):
    """Kuwahara brush strokes, varnish tint, canvas weave and craquelure."""
    x=a.astype(np.float32)/255; h,w=x.shape[:2]; best=np.full((h,w),9.,np.float32); out=np.zeros_like(x)
    for dy in (-1,1):
        for dx in (-1,1):
            m=np.stack([uniform_filter(x[...,c],r+1,origin=0) for c in range(3)],-1); s=np.stack([uniform_filter(x[...,c]**2,r+1) for c in range(3)],-1); m=np.roll(m,(dy*r//2,dx*r//2),(0,1)); s=np.roll(s,(dy*r//2,dx*r//2),(0,1)); v=(s-m*m).sum(-1); k=v<best; best=np.where(k,v,best); out[k]=m[k]
    st=fbm(h,w,60,seed,3); out*=(.90+.2*st)[...,None]; yy,xx=np.mgrid[0:h,0:w]; out*=(1+.025*np.sin(yy*1.6)*np.sin(xx*1.6))[...,None]; crack=np.exp(-(np.abs(fbm(h,w,30,seed+1,3)-.5)/.004)**2)*.18; out*=(1-crack)[...,None]
    g=out.mean(-1,keepdims=True); out=out**.86; out=(out*.85+g*.15)*np.array([1.05,.97,.80])+np.array([.018,.012,.004]); return (np.clip(out,0,1)*255).astype(np.uint8)
def clay(n,c,r=.6,**k): return mat(n,c,rough=r,**k)
def ball(loc,r,m,sc=(1,1,1),par=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=48,ring_count=24,location=loc); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); 
    if par: o.parent=par
    return o
def scene(name):
    W,H={'storm':(900,650),'ruff':(570,750),'hat':(620,800),'duke':(610,800),'pearl':(600,775),'fish':(850,600)}[name]
    s=reset(20,W,H); s.view_settings.exposure=0; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.05
    if name=='storm':
        n=200; g=np.linspace(-1,1,n); X,Y=np.meshgrid(g*14,g*14+6); Z=1.0*np.sin(X*.8+Y*.5)*np.cos(Y*.55)+2.4*(fbm(n,n,5,3,5)-.5)-.4; Z*=np.clip((np.hypot(X,Y)-1.6)/3,0.15,1)
        obj('sea',np.stack([X,Y,Z-.3],-1).reshape(-1,3),[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)],clay('sea',(.03,.10,.12),.18),True)
        ice=[(1.9*math.cos(a)*(1+.18*math.sin(a*5)),1.1*math.sin(a)*(1+.2*math.cos(a*4))) for a in np.linspace(0,2*math.pi,22)[:-1]]; m=len(ice)
        obj('ice',[(x*1.05,y*1.05,-.5) for x,y in ice]+[(x,y,.12+.1*x) for x,y in ice],[tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],clay('ice',(.55,.72,.78),.35))
        for x,y,h,z,k in ((-.95,.1,-20,.0,dict(lean=14,flapL=60,flapR=50)),(-.2,.35,-30,.1,dict(lean=8,pitch=-10)),(.45,-.05,-15,.17,dict(lean=12,flapR=20,pitch=4)),(1.05,.3,-160,.22,dict(yaw=30))): p=Penguin(40000); p.pose(**k); p.place(x,y,h,z)
        obj('pole',*tube([(.15,.10,.1),(.30,.05,2.05)],[.026,.022],10),clay('pole',(.25,.14,.06)))        # a picnic parasol, for the joke
        N,K=16,10; pv=[(.30+1.25*math.sin(a)*math.cos(2*math.pi*j/N),.05+1.0*math.sin(a)*math.sin(2*math.pi*j/N),1.55+.62*math.cos(a)-.05*(k==K-1)*(j%2)+.12*math.sin(a)*math.cos(2*math.pi*j/N)) for k,a in enumerate(np.linspace(.01,1.45,K)) for j in range(N)]
        for q,co in enumerate(((.78,.70,.52),(.06,.20,.15))): obj('shade%d'%q,pv,[(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for k in range(K-1) for j in range(N) if (j//2)%2==q],clay('shade%d'%q,co,.8),True)
        sky=(fbm(256,512,4,9,6)); c=np.array([.16,.19,.22])*(1-sky[...,None])+np.array([.85,.72,.50])*np.clip((sky[...,None]-.5)*3.2,0,1); im=imgmat('sky',srgb8(c),rough=1); nt=im.node_tree; b=nt.nodes['Principled BSDF']; nt.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.7
        obj('sky',[(-16,18,-5),(16,18,-5),(16,18,14),(-16,18,14)],[(0,1,2,3)],im,uv=[(0,0),(1,0),(1,1),(0,1)]); area((-4,-3,5),(0,0,.5),2,700,(1,.85,.6)); area((5,3,4),(0,0,1),3,300,(.6,.75,1)); c=camera(42); look(c,(-.4,-6.2,1.0),(.05,0,1.02))
    elif name=='fish':
        box('t',(-3,-1,-.1),(3,1.2,0),clay('t',(.10,.045,.02),.4)); box('w',(-4,1.2,-1),(4,1.3,4),clay('w',(.05,.04,.03),.9))
        lathe('plate',[(0,.02),(.5,.02),(.72,.08),(.74,.075),(.5,0),(0,0)],mat('pl',(.75,.74,.70),rough=.2),64,(-.15,-.1,0)); sil=mat('sil',(.55,.60,.64),.75,.28); red=mat('lemon',(.85,.55,.03),rough=.4)
        for k,(x,y,z,a) in enumerate(((-.2,-.25,.12,8),(-.1,-.05,.15,-10),(-.2,.14,.12,14),(-.12,-.1,.27,3))):
            t=np.linspace(0,1,24); P=[(0,0,0)]*0; L=1.25; v,f=tube([((q-.5)*L,0,0) for q in t],[max(.004,.15*math.sin(math.pi*min(1,q*1.08))**.7*(1-.35*q)) for q in t],24); v=np.array(v); v[:,1]*=.5; v[:,2]*=1; o=obj('f',v,f,sil,True); o.location=(x,y,z); o.rotation_euler=(1.35,0,math.radians(a)); tl=obj('tl',[(.55,0,0),(.82,0,.17),(.74,0,0),(.82,0,-.17)],[(0,1,2,3)],sil,parent=o); ball((-.5,.075*1,.03),.022,mat('ey',(.01,.01,.01),rough=.1),par=o)
        ball((.95,-.15,.17),.17,red,(1.25,1,1)); ball((1.15,.2,.17),.17,red,(1,1.2,1)); lathe('jug',[(0,0),(.22,0),(.34,.25),(.33,.5),(.17,.78),(.16,.95),(.21,1.02),(.17,1.0),(.0,.9)],mat('jug',(.25,.10,.04),rough=.25,coat=.6),64,(-.95,.5,0)); lathe('glass',[(0,0),(.16,0),(.16,.02),(.02,.05),(.02,.4),(.13,.52),(.16,.75),(.14,.9)],mat('gl',(.12,.16,.10),rough=.08,coat=1),48,(.6,.6,0))
        area((-2.5,-2,2.6),(0,0,.2),1,230,(1,.85,.62)); c=camera(55); look(c,(.05,-3.7,1.35),(.05,0,.36))
    else:
        box('w',(-4,1.4,-1),(4,1.5,4),clay('w',dict(ruff=(.05,.04,.025),hat=(.09,.065,.035),duke=(.035,.05,.04),pearl=(.10,.16,.17))[name],.9)); p=Penguin(110000); h=p.head
        if name=='ruff':
            p.pose(yaw=8); p.place(0,0,-68); w=mat('ruff',(.80,.78,.72),rough=.8); v=[];N=240
            for i in range(N):
                a=2*math.pi*i/N; z=.022*math.sin(a*30)
                for r in (.10,.16,.225): v.append((r*math.cos(a),r*math.sin(a),.70+z*(r/.2)-.05*(r-.1)))
            for dz in (0,.022,.044): o=obj('r',[(x,y,z+dz) for x,y,z in v],[(i*3+k,((i+1)%N)*3+k,((i+1)%N)*3+k+1,i*3+k+1) for i in range(N) for k in range(2)],w,True,p.root)
            tgt,cam=(0,0,.70),(0,-2.35,.80)
        if name=='hat':
            p.pose(yaw=-14,pitch=-3,flapR=2); p.place(0,0,-62); b=mat('hat',(.02,.012,.01),rough=.8,sheen=.4); lathe('hat',[(0,.32),(.10,.315),(.135,.28),(.13,.13),(.20,.115),(.29,.14),(.292,.13),(.20,.10),(.0,.10)],b,64,(-.0,0,0),parent=h); lathe('band',[(.134,.13),(.137,.13),(.137,.165),(.134,.165)],mat('bd',(.65,.40,.08),1,.3),48,(0,0,0),parent=h)
            for i in range(40): a=2*math.pi*i/40; ball((.03+.185*math.cos(a),.20*math.sin(a),.60-.10*math.cos(a)*(1)),.017,mat('gd',(.80,.50,.12),1,.25),par=p.root) if i%1==0 else None
            tgt,cam=(0,0,.74),(0,-2.6,.86)
        if name=='duke':
            p.pose(yaw=10,pitch=-8); p.place(0,0,-100); g=mat('cr',(.85,.55,.14),1,.22); lathe('c',[(.088,.085),(.105,.085),(.112,.15),(.095,.15),(.088,.085)],g,64,(0,0,0),parent=h)
            for i in range(9): a=2*math.pi*i/9; obj('sp',*tube([(.10*math.cos(a),.10*math.sin(a),.14),(.128*math.cos(a),.128*math.sin(a),.225)],[.022,.004],10),g,True,h); ball((.13*math.cos(a),.13*math.sin(a),.232),.013,g,par=h)
            v=[];N=100;K=14
            for i in range(N+1):
                a=math.radians(38)+math.radians(284)*i/N
                for k in range(K): t=k/(K-1); r=mix(.17,.36,t**.7)*(1+.05*math.sin(a*16)*t); v.append((r*math.cos(a)-.01,r*1.02*math.sin(a),mix(.66,.05,t)))
            obj('cape',v,[(i*K+k,(i+1)*K+k,(i+1)*K+k+1,i*K+k+1) for i in range(N) for k in range(K-1)],mat('cape',(.32,.012,.014),rough=.7,sheen=.8),True,p.root)
            for i in range(26): a=math.radians(38+284*i/25); ball((.185*math.cos(a),.19*math.sin(a),.665),.036,mat('erm',(.78,.75,.68),rough=.95,sheen=1),par=p.root)
            tgt,cam=(0,0,.70),(0,-2.75,.80)
        if name=='pearl':
            p.pose(pitch=2); p.place(.06,0,180); r=mat('cap',(.42,.016,.012),rough=.75,sheen=.5); lathe('cap',[(0,.27),(.11,.262),(.135,.20),(.122,.105),(.10,.09),(.115,.085),(.135,.10),(.14,.14),(.128,.15)],r,64,(-.005,0,0),parent=h); obj('coll',*tube([(.15*math.cos(a),.17*math.sin(a),.655) for a in np.linspace(0,2*math.pi,60)],[.035]*60,12),r,True,p.root)
            tgt,cam=(0,0,.76),(0,-2.35,.80)
        area((-2,-2.4,2.4),(0,0,.7),.9,125,(1,.84,.62)); area((2,1,1.6),(0,0,.7),.6,22,(.8,.85,1)); c=camera(80); look(c,cam,tgt)
    f=f'/tmp/art_{name}.png'; s.render.filepath=f; os.path.exists(f) or bpy.ops.render.render(write_still=True); Image.fromarray(oil(np.asarray(Image.open(f).convert('RGB')),2 if name!='storm' else 3,hash(name)%99 if 0 else len(name)*7)).save(f'{HERE}/art/{name}.jpg',quality=93)
def srgb8(c): c=np.clip(c,0,1); return (c**(1/2.2)*255).astype(np.uint8)
def moon():
    h,w=600,840; yy,xx=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1); cl_=fbm(h,w,4,21,6); d=np.hypot((xx-.62)*w/h,yy-.27); a=np.array([.05,.09,.13])+np.array([.42,.46,.36])*np.exp(-d*3.6)[...,None]*(.35+cl_[...,None]); a=np.where((d<.055)[...,None],np.array([.98,.95,.78]),a)
    r=fbm(h,w,5,30,6)[0]*.22+.42; ice=yy>r[None,:]; ic=fbm(h,w,9,31,6); a=np.where(ice[...,None],(np.array([.07,.13,.18])+.32*np.array([.8,.95,1.])*np.clip(ic-.35,0,1)[...,None]*2),a); sea=yy>.62; gl=np.exp(-((xx-.62)/.07)**2)*(zoom(np.random.default_rng(4).random((h//5+1,w//22+1)),(5,22),order=0)[:h,:w]>.45); a=np.where(sea[...,None],np.array([.03,.07,.10])+.05*cl_[...,None]+gl[...,None]*np.array([.75,.72,.5]),a)
    Image.fromarray(oil((np.clip(a,0,1)*255).astype(np.uint8),3,5)).save(HERE+'/art/moon.jpg',quality=93)
os.makedirs(HERE+'/art',exist_ok=True)
for n in sys.argv[1:]: moon() if n=='moon' else scene(n)
