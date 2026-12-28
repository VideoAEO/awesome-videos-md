"""Plush Leap: the seven scenes. python scenes.py <scene> [--draft] [--every n] [--frames a,b,c] [--size 1280x720]"""
import sys,os,json,argparse; sys.path.insert(0,'.')
from plush import *
FPS=30; B=60/74
NF=dict(bench=122,beads=73,packs=122,bars=122,pair=122,lawn=98,dance=98)
PX=177.3
# ---------- props ----------
def rrect(w,h,r,n=10):
    o=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1): t=math.radians(a+90*k/n); o.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return o
class Phone:
    def __init__(s,W=4.4,case='#FF6B57'):
        H=W*1690/780; b=.17; s.H=H; rings=[(b*.96,.0),(b*.55,.045),(b*.18,.02),(0,-.07),(0,-.32),(.05,-.38),(.14,-.40)]; v=[]; n=0
        for ins,z in rings: o=rrect(W+2*b-2*ins,H+2*b-2*ins,.62-ins*.7); n=len(o); v+=[(x,y,z) for x,y in o]
        f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)[::-1] for j in range(len(rings)-1) for i in range(n)]; f.append(tuple(range((len(rings)-1)*n,len(rings)*n))[::-1])
        me=bpy.data.meshes.new('phone'); me.from_pydata(v,[],f); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(flat('case',case,.38,.10)); s.ob=bpy.data.objects.new('phone',me); bpy.context.scene.collection.objects.link(s.ob)
        o=rrect(W,H,.50); m2=bpy.data.meshes.new('scr'); m2.from_pydata([(x,y,.004) for x,y in o],[],[tuple(range(len(o)))]); uv=m2.uv_layers.new()
        for l,i in zip(m2.loops,range(len(m2.loops))): x,y=o[l.vertex_index]; uv.data[i].uv=(x/W+.5,y/H+.5)
        m=bpy.data.materials.new('scr'); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; s.tex=nt.nodes.new('ShaderNodeTexImage')
        mm=nt.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; mm.inputs[7].default_value=(.46,.46,.46,1); nt.links.new(s.tex.outputs[0],mm.inputs[6]); nt.links.new(mm.outputs[2],p.inputs['Base Color']); nt.links.new(s.tex.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.50; p.inputs['Roughness'].default_value=.5; p.inputs['Specular IOR Level'].default_value=.2
        m2.materials.append(m); s.so=bpy.data.objects.new('scr',m2); s.so.parent=s.ob; bpy.context.scene.collection.objects.link(s.so)
    def screen(s,path):
        o=s.tex.image; s.tex.image=bpy.data.images.load(path)
        if o: bpy.data.images.remove(o)
    def place(s,loc,scale=1,upright=True,tilt=0,roll=0,yaw=0):
        from mathutils import Matrix
        M=Matrix.Translation(loc)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Rotation(math.radians((90 if upright else 0)+tilt),4,'X')@Matrix.Scale(scale,4); s.ob.matrix_world=M
FELT={}
def felt(c,**k):
    if c not in FELT: FELT[c]=plush('f'+c,c,scale=60,bump=.3,sheen=.35,**k)
    return FELT[c]
class Plant:
    """felt sprout: stem, leaves, optional bloom or fruit; g = growth 0..1.2, sw = sway"""
    def __init__(s,kind,fuzz=1):
        s.k=kind; f=lambda n:int(n*fuzz); G={'basil':'#35B872','mint':'#22B79E','bean':'#5DBE3F','daisy':'#35B872','seed':'#6CBF3B','tomato':'#35B872'}[kind]
        s.stem=Part('st'+kind,felt(G),12,14,True,restgrid(12,14,.05,.8),f(500),.012); s.lv=[]
        L={'basil':[(-1,.95,.62,.30),(1,.95,.62,.30),(-1,.5,.42,.2),(1,.5,.42,.2)],'mint':[(-1,.45,.5,.24),(1,.45,.5,.24),(-1,.75,.42,.2),(1,.75,.42,.2),(0,1,.4,.2)],'bean':[(-1,.6,.5,.26),(1,.8,.5,.26)],'daisy':[(-1,.35,.5,.2),(1,.5,.5,.2)],'seed':[(-1,1,.34,.17),(1,1,.34,.17)],'tomato':[(-1,.6,.5,.2)]}[kind]
        s.L=L
        for i,_ in enumerate(L): s.lv.append(Part(f'lf{kind}{i}',felt(G),18,16,True,restgrid(18,16,.15,.5,i),f(900),.012))
        s.pt=[]; s.ct=None
        if kind=='daisy':
            s.pt=[Part(f'pt{i}',felt('#FFF8EC'),14,12,True,restgrid(14,12,.12,.4,i),f(700),.012) for i in range(10)]; s.ct=Part('ct',felt('#FFB31A'),24,14,True,restgrid(24,14,.2,.2),f(1500),.014)
        if kind=='bean': s.pt=[Part(f'bn{i}',felt('#FFB31A'),14,14,True,restgrid(14,14,.08,.4,i),f(500),.01) for i in range(2)]
    def set(s,base,g,sw=0,h=1.0,sc=1,face=V(0,-1,0),up=V(0,0,1),droop=0):
        hide=g<=.02; b=np.asarray(base,float); r=V(1,0,0)
        if hide:
            for p in [s.stem]+s.lv+s.pt+([s.ct] if s.ct else []): p.set(None,True)
            return
        H=h*g*sc; tip=b+up*H*(1-.55*droop)+r*(sw*.35+droop*.42)*H; c=curve(b,b+up*H*.45,b+up*H*(.9+.1*droop)+r*sw*.1*H+r*droop*.10*H,tip,14); s.stem.set(tube(c,np.linspace(.055,.035,14)*sc*min(1,g),12,r))
        for p,(sg,at,l,w) in zip(s.lv,s.L):
            i=at*13; o=np.array([np.interp(i,range(14),c[:,k]) for k in range(3)]); l=l*sc*max(0,min(1.15,g*1.3-.3)); w=w*sc*max(0,min(1.1,g*1.3-.3))
            d=(r*sg*.85+up*(.55-1.35*droop)+r*sw*.3+face*.25) if sg else up+face*.1; d=d/np.linalg.norm(d); u=np.linspace(0,1,16); cl=o+d*l*u[:,None]+up*(-.22*l*u**2)[:,None]
            rr=np.maximum(w*np.sin(np.clip(u,.0,1)**.8*np.pi)**.8,.001)*.95; sd=np.cross(d,face-d*(face@d)); p.set(tube(cl,rr+.002,18,sd,.16))
        if s.k=='bean':
            for i,p in enumerate(s.pt):
                o=c[7+4*i]; sg=-1 if i else 1; u=np.linspace(0,1,14); q=max(0,min(1,g*1.5-.6)); cl=o+face*.10*sc+r*sg*(.05+.12*np.sin(u*np.pi))[:,None]*sc-up*(.42*u*q)[:,None]*sc; p.set(tube(cl,.062*sc*q*np.sin(np.clip(u*np.pi,.05,3.09))**.5+.001,14,r))
        if s.k=='daisy': s.bloom(tip,max(0,g*1.4-.4),face,sc)
    def bloom(s,ctr,q,n,sc,flat_=False):
        n=n/np.linalg.norm(n); a=np.cross(n,V(1,0,0)); a=a/np.linalg.norm(a); b=np.cross(n,a)
        for i,p in enumerate(s.pt):
            t=2*np.pi*i/10; d=a*math.cos(t)+b*math.sin(t); u=np.linspace(0,1,12); cl=ctr+d*(.12+.40*u)[:,None]*sc*q+n*(.05*np.sin(u*3))[:,None]*sc; p.set(tube(cl,(.115*np.sin(np.clip(u*2.75+.2,0,3.09))**.7*np.sqrt(1-u**8)+.001)*sc*q,14,np.cross(d,n),.35))
        u=np.linspace(0,1,14); s.ct.set(tube(ctr+n*(-.04+.16*u)[:,None]*sc*q,.20*sc*q*np.sqrt(np.clip(1-u**3,.0001,1)),24,a))
def pot(loc,s=1,c='#E07A4B'):
    m=felt(c) if 0 else flat('pot'+c,c,.8); u=[(.0,.0),(.20,.0),(.215,.02),(.285,.40),(.33,.40),(.335,.42),(.335,.52),(.32,.54),(.27,.54),(.26,.47),(.0,.47)]; n=40
    v=[(r*math.cos(2*math.pi*k/n)*s+loc[0],r*math.sin(2*math.pi*k/n)*s+loc[1],z*s+loc[2]) for r,z in u for k in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(u)-1) for i in range(n)]
    me=bpy.data.meshes.new('pot'); me.from_pydata(v,[],f); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(m); 
    soil=flat('soil','#5A3A2C',1); me.materials.append(soil)
    for i,p in enumerate(me.polygons): p.material_index=int(i>=n*8.9)
    o=bpy.data.objects.new('pot',me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; md=o.modifiers.new('b','BEVEL'); md.width=.012*s; md.segments=2; return o
def cyl(loc,r,h,mat,rot_=(0,0,0),r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=[math.radians(a) for a in rot_]); o=bpy.context.object; o.data.materials.append(mat); m=o.modifiers.new('b','BEVEL'); m.width=.02; m.segments=3
    for p in o.data.polygons: p.use_smooth=True
    return o
def sceneobj(name,loc,r,major,mat,rot_=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=r,location=loc,rotation=[math.radians(a) for a in rot_],major_segments=40,minor_segments=12); o=bpy.context.object; o.data.materials.append(mat); 
    for p in o.data.polygons: p.use_smooth=True
    return o
def keylight(c=(0,0,1.2),k=1,far=1):
    area((c[0]-3.2,c[1]-4.2,c[2]+4.2),c,3.2,400*k,(1,.955,.89)); area((c[0]+4,c[1]-3.4,c[2]+1.6),c,3.4,150*k,(1,.95,.92)); area((c[0]+1,c[1]+3.6,c[2]+3),c,2.2,230*k)
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(1,.965,.93,1); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.72
def blinks(*ts):
    o=[]
    for t in ts: o+=[(t,{'lid':0},'l'),(t+.067,{'lid':1},'h'),(t+.134,{'lid':0},'h')]
    return o
def talk(t0,seq,dt=.1): return [(t0+i*dt,{'mouth':m},'h') for i,m in enumerate(seq)]
def on2(f): return f//2*2
# ---------- scenes ----------
class Scene:
    lens=50; fuzz=1.; cam_=None; step=1
    def __init__(s): s.h=None
    def tracks(s,tr,n,pre=0): 
        P=[tr.at((f)/FPS) for f in range(-pre,n)]; return P
class bench(Scene):
    step=2
    def build(s,fz):
        s.h=Hare(fuzz=fz); keylight((0,0,1.4),.86); wall=flat('wall','#1FA9F2',.9,.22); 
        rbox('wall',(16,.1,8),wall,(0,3.4,3.5),.01); rbox('floor',(16,14,.1),flat('fl','#EAF2F8',.6,.1),(0,-2,-.05),.01)
        wood=flat('wood','#E9C08D',.55); w2=flat('wood2','#D9A870',.6); steel=flat('steel','#9FB0C2',.35,0,.5); cream=flat('crm','#FFF4E2',.7)
        rbox('top',(3.9,1.05,.13),wood,(0,-.72,.72),.05); rbox('shelfb',(3.5,.8,.08),w2,(0,-.7,.16),.03)
        for x in(-1.75,1.75):
            for y in(-1.1,-.3): rbox('leg',(.13,.13,.68),w2,(x,y,.34),.02)
        for z,x0,x1 in((1.75,-4.4,-1.5),(1.75,1.7,4.6),(3.0,1.7,4.6)): rbox('sh',(x1-x0,.5,.10),wood,((x0+x1)/2,3.05,z),.03)
        # window
        rbox('win',(1.9,.08,1.7),flat('glass','#CFEDFF',.4,1.0),(-2.9,3.33,3.35),.02)
        for a in((-2.9,3.28,2.45,2.1,.14),(-2.9,3.28,4.25,2.1,.14)): rbox('wf',(a[3],.14,a[4]),cream,a[:3],.03)
        for x in(-3.88,-2.9,-1.92): rbox('wf',(.13,.14,1.9),cream,(x,3.28,3.35),.03)
        for x,z,c,q in((-3.7,1.8,'#E07A4B',1.),(-2.9,1.8,'#FFB31A',.8),(-2.1,1.8,'#E07A4B',1.1),(2.3,1.8,'#FF6B57',1.),(3.1,1.8,'#E07A4B',.8),(3.9,1.8,'#FFF4E2',1.05),(2.5,3.05,'#FFB31A',.9),(3.5,3.05,'#E07A4B',1.1)): pot((x,2.95,z),q,c)
        s.bg=[]
        for k,x,z,q in(('basil',-3.7,2.3,1.),('daisy',-2.1,2.3,1.1),('mint',2.3,2.3,1.),('bean',3.9,2.3,1.),('daisy',3.5,3.6,1.)): 
            p=Plant(k,.25*fz); p.set((x,2.95,z),1,.1,.75,q)
        # watering can, books, glove roll on bench
        tin=flat('tin','#7FD3C4',.45,0,.1); cx=1.60; cyl((cx,-.55,.79+.22),.23,.42,tin,r2=.20); cyl((cx+.36,-.58,1.06),.038,.52,tin,(0,48,0)); sceneobj('han',(cx-.25,-.55,1.04),.028,.15,tin,(90,0,0)); cyl((cx+.55,-.58,1.24),.085,.045,tin,(0,48,0))
        pot((-1.02,-.80,.785),.95); pot((-1.5,-.62,.785),.62,'#FFB31A')
        s.pl=Plant('seed',fz)
        for x,y,q,c in((-1.55,-3.7,1.0,'#E07A4B'),(1.75,-3.6,1.1,'#FFB31A')): pot((x,y,.42),q,c)
        s.ph=Phone(); s.cam=camera(50); s.cam.data.dof.use_dof=True; s.cam.data.dof.focus_distance=5.3; s.cam.data.dof.aperture_fstop=1.1
        K=[(0,dict(hpitch=17,lean=13,lid=.42,tilt=.35,mouth='sad',lx=-.75,ly=-.7,hyaw=-24,bt=-.45,brow=.2,ear=-.02,lhx=-.55,lhy=-.62,lhz=.92,rhx=.52,rhy=-.62,rhz=.92,lel=.2,rel=.2)),
           (.20,dict(lhx=-.55,lhz=.92)),(.38,dict(lhx=-.80,lhy=-.72,lhz=1.30),'o'),(.55,dict(lhx=-.72,lhz=1.18)),(.90,dict(lhx=-.55,lhy=-.62,lhz=.92)),
           (.55,dict(hz=0,lean=13,hpitch=17)),(.80,dict(hz=.03,lean=9,hpitch=12)),(1.05,dict(hz=-.05,lean=17,hpitch=22)),
           (.98,dict(hyaw=-24,lx=-.75,ly=-.7,lid=.42)),(1.10,dict(lid=1)),(1.24,dict(lid=.0,lx=0,ly=0,hyaw=4,hpitch=2,lean=4,hz=0),'o'),(1.24,dict(tilt=.35)),(1.4,dict(tilt=0)),
           (1.18,dict(lhx=-.55,lhy=-.62,lhz=.92,rhx=.52,rhy=-.62,rhz=.92,hroll=0,brow=.2)),(1.42,dict(lhx=-.86,lhy=-.38,lhz=1.34,rhx=.86,rhy=-.38,rhz=1.34,hroll=9,brow=1.0,hz=.03),'b'),(1.72,dict(lhz=1.30,rhz=1.30,hroll=9)),(1.86,dict(hroll=-6,lhz=1.36,rhz=1.36)),(2.05,dict(lhz=1.30,rhz=1.30,hroll=-6)),
           (2.30,dict(lhx=-.55,lhy=-.62,lhz=.92,rhx=.62,rhy=.02,rhz=.55,hroll=0,brow=.3,side=6,lean=8,hyaw=22,hpitch=14,lx=.8,ly=-.8)),
           (2.64,dict(rhx=.86,rhy=.06,rhz=1.20)),(2.52,dict(rhx=.66,rhy=.06,rhz=.50,side=8,z=0,ear=0,big=1,lx=.8,ly=-.8,hip=.44)),(2.74,dict(rhx=.92,rhy=-.62,rhz=1.42,side=-3,lean=0,z=.10,hip=.50,ear=1.0,big=1.13,hyaw=16,hpitch=-4,lx=.85,ly=.25,brow=1.3,bt=0),'b'),(2.90,dict(z=0)),(3.06,dict(ear=.62)),
           (3.16,dict(hyaw=16,lx=.85,ly=.25)),(3.30,dict(hyaw=-3,lx=0,ly=0,big=1.05,hroll=-5),'o'),(3.12,dict(lhx=-.55,lhy=-.62,lhz=.92)),(3.36,dict(lhx=-.72,lhy=-.55,lhz=1.42,lel=.3),'b'),(3.55,dict(rhz=1.42,lhz=1.32)),(3.70,dict(rhz=1.50,lhz=1.44)),(3.85,dict(rhz=1.42,lhz=1.32)),(4.0,dict(rhz=1.46,lhz=1.40))]
        K+=[(3.13,{'lid':0},'l'),(3.17,{'lid':1},'h'),(3.24,{'lid':0},'h')]+[(1.05,{'mouth':'sad'},'h')]+talk(1.24,['E','A','O','E','A','E','O','M','sob'],.1)+[(2.6,{'mouth':'oh'},'h'),(2.80,{'mouth':'wow'},'h')]+talk(3.24,['grin','E','A','E','O','A','E','grin'],.1)
        K.sort(key=lambda k:k[0]); s.T=Track(K); s.P=s.tracks(s.T,122); s.E=s.h.simears(s.P)
        s.shots=[('hold',{},'hold.jpg')]
    def update(s,f):
        t=on2(f)/FPS; s.h.pose(s.P[on2(f)],s.E[on2(f)]); q=s.P[on2(f)]
        if not s.ph.tex.image: s.ph.screen(TX+'hold.jpg')
        vis=t>2.45; s.ph.place((q['rhx']+.24,q['rhy']+.02,q['rhz']+.30+q['z']-.80*(1-ss((t-2.44)/.17))) if vis else (0,0,-20),.128,True,-6,8,-12)
        poke=ss((t-.36)/.1); wob=math.sin((t-.4)*17)*math.exp(-(t-.4)*3.2) if t>.4 else 0; perk=ss((t-2.72)/.3)+ (math.sin((t-2.75)*15)*math.exp(-(t-2.75)*5)*.25 if t>2.75 else 0)
        s.pl.set((-1.02,-.80,1.24),.98,0,.62,.95,droop=max(-.1,(.55+.40*poke+.12*wob)*(1-perk)))
        s.cam.data.dof.focus_distance=4.1 if t<1.2 else 4.5; aim(s.cam,*(((-.62,-4.6,1.5),(-.36,0,1.325)) if t<1.2 else ((.20,-5.05,1.78),(.17,0,1.50))))
class beads(Scene):
    lens=50
    def build(s,fz):
        s.h=Hare(fuzz=fz); keylight((0,0,1.4),.92); s.cam=camera(50)
        K=[(0,dict(ear=.35,lhx=-.80,lhz=1.15,rhx=.80,rhz=1.15,mouth='wow',big=1.08,lfx=-.20,rfx=.20,lfz=.06,rfz=.10,lfr=25,rfr=25,sq=1)),(.93,dict(sq=.86,scale=.93)),(1.03,dict(sq=1.10,scale=1.04)),(1.15,dict(sq=.97,scale=1)),(1.25,dict(sq=1,ear=1,mouth='grin',lhx=-.80,lhz=1.15,rhx=.80,rhz=1.15),'b'),(1.0,dict(lx=0,ly=0,hpitch=0)),
           (1.44,dict(hpitch=0,ear=1,ly=0,lx=0,lhz=1.15,rhz=1.15,z=0,roll=0)),(1.58,dict(hpitch=24,ly=-.95,ear=.2,z=.05)),(1.60,dict(mouth='oh'),'h'),(1.72,dict(hpitch=20,z=.10,brow=1)),(1.80,dict(hpitch=-6,ly=.1,big=1.18,mouth='wow',brow=1.5,z=.12,lhx=-.85,lhz=1.55,rhx=.85,rhz=1.55,lel=.4,rel=.4),'o'),(1.9,dict(lhz=1.3,rhz=1.6,lfy=-.25,rfy=.2)),(2.0,dict(lhz=1.6,rhz=1.3,lfy=.2,rfy=-.25)),(2.1,dict(lhz=1.3,rhz=1.6,lfy=-.25,rfy=.2)),(2.2,dict(lhz=1.6,rhz=1.35)),(2.4,dict(roll=24))]
        K+=blinks(1.32); K.sort(key=lambda k:k[0]); T=Track(K); s.P=s.tracks(T,73)
        for f,q in enumerate(s.P):
            t=f/FPS; q['z']+=.05*math.sin(t*5)*(t>1.0); 
            if t>1.86: q['z']-=9.0*(t-1.86)**2*1.6
        s.E=s.h.simears(s.P,g=1)
        r=np.random.default_rng(4); s.h.pose({**s.P[28],'sq':1,'scale':1}); pts=[]; cols=[]
        for k,p in s.h.P.items():
            if p.ob.hide_render or k in('lhi','rhi','mgap'): continue
            v=np.empty(len(p.me.vertices)*3,'f'); p.me.vertices.foreach_get('co',v); v=v.reshape(-1,3); A=v[p.F]; ar=np.linalg.norm(np.cross(A[:,2]-A[:,0],A[:,3]-A[:,1]),axis=1); n=int(ar.sum()*260)+3
            q=A[r.choice(len(A),n,p=ar/ar.sum())]; a=r.random((n,1)); b=r.random((n,1)); pt=(q[:,0]*(1-a)+q[:,1]*a)*(1-b)+(q[:,3]*(1-a)+q[:,2]*a)*b; pts.append(pt); m=p.me.materials[0]; c=np.array(m['col']); c=np.tile(c,(n,1))
            if k in('larm','rarm'): c[r.random(n)<.5]=hexc(COL['stripe'])
            cols.append(c)
        s.pt=np.concatenate(pts); s.cl=np.concatenate(cols); n=len(s.pt); print('beads',n)
        pc=bpy.data.pointclouds.new('b'); pc.resize(n); m=bpy.data.materials.new('bd'); m.use_nodes=True; bs=m.node_tree.nodes['Principled BSDF']; at=m.node_tree.nodes.new('ShaderNodeAttribute'); at.attribute_name='col'; m.node_tree.links.new(at.outputs[0],bs.inputs[0]); bs.inputs['Roughness'].default_value=.8; bs.inputs['Sheen Weight'].default_value=.5
        pc.materials.append(m); a=pc.attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',s.cl.astype('f').ravel()); s.ra=pc.attributes.get('radius') or pc.attributes.new('radius','FLOAT','POINT'); s.pc=pc; s.po=bpy.data.objects.new('b',pc); bpy.context.scene.collection.objects.link(s.po)
        s.th=r.uniform(0,2*np.pi,n); s.r0=r.uniform(1.2,3.6,n); s.dz=r.normal(0,.55,n); s.dl=(1-(s.pt[:,2]-s.pt[:,2].min())/np.ptp(s.pt[:,2]))*.26+r.uniform(0,.12,n); s.rd=r.uniform(.022,.032,n)*np.where(r.random(n)<.04,1.9,1); s.shots=[]
    def update(s,f):
        t=f/FPS; g=on2(f)
        if t<.90:
            p=np.clip((t+.10-s.dl)/.62,0,1); e=p*p*(3-2*p); c=V(0,0,1.25); d=s.pt-c; a1=np.arctan2(d[:,1],d[:,0]); r1=np.hypot(d[:,0],d[:,1]); dth=((s.th-a1+np.pi)%(2*np.pi))-np.pi
            sp=(1-e)*(2.6); rr=r1*e+(s.r0*(1-.25*p))*(1-e); a=a1+dth*(1-e)-sp; z=s.pt[:,2]*e+(1.25+s.dz+.55*np.sin(a*2+1))*(1-e)
            P=np.stack([rr*np.cos(a),rr*np.sin(a)*.8,z],1); s.pc.attributes['position'].data.foreach_set('vector',P.astype('f').ravel()); s.ra.data.foreach_set('value',(s.rd*(1+1.0*(1-e))).astype('f')); s.pc.update_tag(); s.po.hide_render=False; s.h.hide(True)
        else: s.po.hide_render=True; s.h.hide(False); s.h.pose(s.P[g],s.E[g])
        aim(s.cam,(0,-6.6,1.55),(0,0,1.32))
def cardpos(i): return V((40+(i%2)*360+170-390)/PX,(845-(215+(i//2)*362+128))/PX,0)
class packs(Scene):
    R=[0,3,4,7]; LT=[.405,1.216,2.027,2.838]
    def build(s,fz):
        s.h=Hare(fuzz=fz*.6); keylight((0,1,1),.98); s.ph=Phone(); s.ph.place((0,0,0),1,False); s.cam=camera(38); s.pl=[Plant(k,.5*fz) for k in('basil','mint','bean','daisy')]
        sc=.62; K=[(0,dict(scale=sc,mouth='wow',big=1.1,ear=.9,lhx=-.85,lhz=1.5,rhx=.85,rhz=1.5,hip=.5,lfr=20,rfr=20))]
        for j,(c,lt) in enumerate(zip(s.R,s.LT)):
            K+=[(lt-.03,dict(hip=.52,sq=1.06,lean=0,hpitch=4)),(lt+.05,dict(hip=.30,sq=.90,lean=16,lhx=-.62,lhz=.55,rhx=.62,rhz=.55,ear=.3,hpitch=8,lfr=0,rfr=0,lfy=0,rfy=0,lfz=0,rfz=0),'o'),(lt+.20,dict(hip=.51,sq=1.02,lean=0,hpitch=-10)),(lt+.27,dict(sq=1,hip=.5)),(lt+.04,{'mouth':'grin'},'h'),(lt+.17,{'mouth':['A','E','A','grin'][j]},'h')]
            if j<3:
                to=1 if s.R[j+1]%2 else -1; tk=s.LT[j+1]-.40
                K+=[(lt+.12,dict(yaw=0 if j==0 else -to*20,lx=0,ly=0)),(tk-.10,dict(yaw=to*32,hip=.33,sq=.92,lean=14,lx=to*.4,ly=-.7,lhx=-.60,lhy=.25,lhz=.60,rhx=.60,rhy=.25,rhz=.60)),(tk+.10,dict(hip=.54,sq=1.08,lean=-4,lhx=-.80,lhy=-.2,lhz=1.45,rhx=.80,rhy=-.2,rhz=1.45,ear=.2,lfy=-.22,rfy=.24,lfz=.12,rfz=.05,rfr=30),'o'),(tk+.0,{'mouth':'O'},'h'),(s.LT[j+1]-.06,dict(lfy=0,rfy=0,lfz=0,rfz=0))]
        l=s.LT[3]; K+=[(l+.27,dict(yaw=20)),(l+.45,dict(yaw=0,lhx=-.88,lhy=-.3,lhz=1.45,rhx=.88,rhy=-.3,rhz=1.45,hpitch=-15,ear=.8,hroll=7,big=1.05,lx=0,ly=0),'b'),(l+.8,dict(hroll=-6,lhz=1.35,rhz=1.35)),(l+1.1,dict(hroll=4,lhz=1.45,rhz=1.45)),(l+.45,{'mouth':'wow'},'h'),(l+.75,{'mouth':'grin'},'h')]
        K+=blinks(.70,2.33); K.sort(key=lambda k:k[0]); T=Track(K); s.P=s.tracks(T,122)
        pos=[cardpos(c)+V(0,-.30,.0) for c in s.R]
        for f,q in enumerate(s.P):
            t=f/FPS
            if t<s.LT[0]: u=t/s.LT[0]; p=pos[0]+V(-.5*(1-u),0,3.6*(1-u*u))
            else:
                j=max(i for i in range(4) if t>=s.LT[i]); p=pos[j]
                if j<3 and t>s.LT[j+1]-.40: u=(t-s.LT[j+1]+.40)/.40; p=pos[j]*(1-u)+pos[j+1]*u+V(0,0,1.15*4*u*(1-u))
            q['x'],q['y'],q['z']=p
        s.E=s.h.simears(s.P); s.pos=pos
        s.shots=[]
        for f in range(122):
            t=f/FPS; on=[0]*8; pr=[0]*8
            for c,lt in zip(s.R,s.LT):
                if t>=lt: on[c]=round(ease((t-lt)/.35,'o'),3); pr[c]=round(math.exp(-(t-lt)*9)*math.cos((t-lt)*22),3)
            s.shots.append(('list',dict(on=on,press=pr),f'packs{f:03d}.jpg'))
    def update(s,f):
        t=f/FPS; g=on2(f); s.h.pose(s.P[g],s.E[g]); s.ph.screen(TX+f'packs{f:03d}.jpg')
        for p,c,lt in zip(s.pl,s.R,s.LT):
            u=(g/FPS-lt-.10)/.42; gr=0 if u<=0 else ease(u,'b')*1.0; sw=0 if u<=0 else math.sin((g/FPS-lt)*13)*math.exp(-(g/FPS-lt)*2.6)*.7
            p.set(cardpos(c)+V(-.42 if c%2==0 else .42,.42,0),gr,sw,.95,.95)
        w=ss((t-.2)/3.4); a=s.pos; k=np.interp(t,[0]+[x+.0 for x in s.LT]+[4.1],[0,0,1,2,3,3]); k=ss(k-int(k))+int(k) if k<3 else 3
        k0=min(int(k),2); tg=a[k0]*(1-(k-k0))+a[k0+1]*(k-k0); tg=np.array([tg[0]*.45*(1-w)+.15,tg[1]*(1-w*.42)+.15*(1-w)-.1*w,.70*(1-w)+.32])
        d=np.array([.75,-4.25,3.05])*(1.0+.50*w); aim(s.cam,tg+d,tg,-6+4*w)
HB=[.9,1.35,1.8,2.25,2.7,3.15]
class bars(Scene):
    LT=[.27+.405*i for i in range(6)]
    def bar(s,i,t):
        lt=s.LT[i]
        if t<lt: return HB[i]*.72+.0
        u=t-lt; return HB[i]-.20*math.exp(-u*8)*math.cos(u*20)-(HB[i]*.0)
    def build(s,fz):
        s.h=Hare(fuzz=fz*.6); keylight((0,-1,0),.92); s.ph=Phone(); s.ph.place((0,0,0),1,True); s.cam=camera(50); sc=.56
        K=[(0,dict(scale=sc,yaw=62,mouth='A',ear=.3,lean=6))]
        for j,lt in enumerate(s.LT):
            a=1 if j%2 else -1; f1,f2=('l','r') if a>0 else ('r','l')
            K+=[(lt-.10,{f1+'fy':-.30,f2+'fy':.30,f1+'fr':-15,f2+'fr':40,'lhy':-.45*a,'rhy':.45*a,'lhz':.85,'rhz':.85,'hip':.54,'sq':1.05,'lhx':-.42,'rhx':.42}),(lt+.05,{f1+'fy':0,f2+'fy':.12,f1+'fr':0,f2+'fr':20,'hip':.36,'sq':.92,'lean':14,'lhy':0,'rhy':0,'lhz':.70,'rhz':.70},'o'),(lt+.17,{'hip':.52,'sq':1.04,'lean':6}),(lt+.02,{'mouth':['E','A','E','A','grin','wow'][j]},'h')]
        l=s.LT[5]; K+=[(l+.18,dict(yaw=62,lfy=0,rfy=0,lfr=0,rfr=0)),(l+.32,dict(yaw=8,hip=.50,sq=1,lean=0,lhx=-.55,rhx=.55,lhy=-.35,rhy=-.35,lhz=.95,rhz=.95,ear=.4)),(l+.42,dict(hip=.36,sq=.90,lean=10,lhz=.6,rhz=.6)),(l+.56,dict(hip=.54,sq=1.1,lean=-4,lhx=-.85,rhx=.85,lhz=1.6,rhz=1.6,lel=.5,rel=.5,ear=.2),'o'),(l+.68,dict(sq=1)),(l+.80,dict(hip=.38,sq=.92,lean=8,lhz=1.0,rhz=1.0)),(l+.30,{'mouth':'grin'},'h'),(l+.5,{'mouth':'wow'},'h'),(l+.55,{'happy':1},'h'),(l+.88,{'happy':0},'h'),
            (l+.95,dict(hip=.32,sq=.88,lean=20,yaw=50,lhx=-.5,rhx=.5,lhy=.4,rhy=.4,lhz=.6,rhz=.6)),(l+1.08,dict(hip=.54,sq=1.14,lean=0,lhy=-.5,rhy=-.5,lhz=1.5,rhz=1.5,lfy=.3,rfy=.34,lfr=50,rfr=50),'o')]
        K+=blinks(1.2); K.sort(key=lambda k:k[0]); T=Track(K); s.P=s.tracks(T,122); X=[(56+i*114+48-390)/PX for i in range(6)]; zb=(845-1290)/PX
        for f,q in enumerate(s.P):
            t=f/FPS; top=lambda i,t:zb+s.bar(i,t)
            if t<s.LT[0]: u=t/s.LT[0]; x=X[0]-1.5*(1-u); z=top(0,s.LT[0])+1.7*(1-u*u)
            else:
                j=max(i for i in range(6) if t>=s.LT[i]); x,z=X[j],top(j,t); u=0
                if j<5 and t>s.LT[j+1]-.27: u=(t-s.LT[j+1]+.27)/.27; x=X[j]*(1-u)+X[j+1]*u; z=top(j,t)*(1-u)+top(j+1,s.LT[j+1])*u+.38*4*u*(1-u)
                v=t-(s.LT[5]+.47)
                if 0<v<.33: z+=.50*4*(v/.33)*(1-v/.33)
                v=t-(s.LT[5]+1.0)
                if v>0: x+=5.2*v; z+=5.0*v-4.4*v*v
                if v>0: q['pitch']=360*ss(v/.75)*0+ -20*v
            q['x'],q['y'],q['z']=x,-.46,z
        s.E=s.h.simears(s.P); s.shots=[]
        for f in range(122):
            t=f/FPS; v=(t-s.LT[5]-1.05); st=0 if v<0 else ease(v/.28,'b'); n=sum(t>=x for x in s.LT)
            s.shots.append(('chart',dict(h=[s.bar(i,t) for i in range(6)],f=[ease((t-x)/.22,'o') for x in s.LT],prog=.12+.88*sum(ease((t-x)/.25,'o') for x in s.LT)/6,done=ss((t-s.LT[5]-.3)/.1),st=st),f'bars{f:03d}.jpg'))
    def update(s,f):
        t=f/FPS; g=on2(f); s.h.pose(s.P[g],s.E[g]); s.ph.screen(TX+f'bars{f:03d}.jpg')
        w=ss((t-.1)/3.0); x=np.interp(t,[0,.3,2.4,3.2,4],[-1.0,-.95,.45,.15,.15]); z=np.interp(t,[0,.3,2.4,3.2,4],[-1.15,-1.1,.85,1.68,1.74]); d=np.interp(w,[0,1],[6.6,10.6])
        aim(s.cam,(x+.25,-d,z+.25),(x,0,z))
class pair(Scene):
    def build(s,fz):
        s.step=2; s.h=Hare(fuzz=fz); s.b=Hare('Bit',fuzz=fz*.35); keylight((0,-.3,1.4),.92); s.cam=camera(50); s.ph=Phone(); s.top=1.10
        K=[(0,dict(x=-.50,y=-.22,reach=1.2,yaw=6,hyaw=-2,lhx=-.50,lhy=-.25,lhz=.58,rhx=.52,rhy=-.60,rhz=1.06,hroll=-5,ear=.15,mouth='A')),(.18,dict(rhx=.60,rhy=-.62,rhz=1.20,hroll=-5)),(.36,dict(rhx=.52,rhz=1.06,hroll=4,brow=.5)),(.56,dict(rhx=.58,rhz=1.16,hroll=2)),
           (.70,dict(hyaw=-2,lx=0,ly=0,ear=.15,hroll=2,brow=.5)),(.86,dict(hyaw=24,lx=.85,ly=.05,ear=.75,brow=1.3,big=1.1,hroll=6,hpitch=0),'b'),(1.18,dict(rhx=.52,rhy=-.60,rhz=1.06,ear=.5,hpitch=2)),(1.45,dict(rhx=.77,rhy=-.62,rhz=1.50,rel=0,hpitch=4),'b'),(1.62,dict(rhx=.75,rhz=1.48)),(1.76,dict(rhx=.95,rhz=1.82,hroll=6)),(1.95,dict(rhx=.90,rhz=1.70,hroll=11,ear=.8)),(2.2,dict(rhx=.52,rhy=-.60,rhz=1.06,hroll=6,ear=.5,rel=0)),
           (2.62,dict(hpitch=4,ly=.05,hyaw=24,lx=.85)),(2.95,dict(hpitch=13,ly=-.9,lx=.75,hyaw=20,lean=6)),(3.14,dict(hyaw=20,lx=.75,ly=-.9,hpitch=13,lean=6,ear=.5,lhx=-.50,lhy=-.25,lhz=.58)),(3.34,dict(hyaw=-4,lx=0,ly=0,hpitch=0,lean=0,ear=.9,hroll=-8,big=1.03,lhx=-.80,lhy=-.45,lhz=1.35,lel=.2),'b'),(3.62,dict(lhz=1.28,ear=.6)),(4.0,dict(hroll=-6,lhz=1.33))]
        K+=blinks(.30)[:]+talk(.0,['A','E','O','E','A','M','E'],.1)+[(.74,{'mouth':'M'},'h'),(.86,{'mouth':'oh'},'h'),(1.2,{'mouth':'smile'},'h'),(1.4,{'mouth':'E'},'h'),(1.74,{'mouth':'wow'},'h'),(1.76,{'happy':1},'h'),(2.12,{'happy':0},'h'),(2.1,{'mouth':'grin'},'h'),(2.6,{'mouth':'O'},'h'),(2.95,{'mouth':'oh'},'h'),(3.24,{'mouth':'grin'},'h'),(3.42,{'wink':1},'h'),(3.42,{'mouth':'A'},'h'),(3.78,{'wink':0},'h'),(3.7,{'mouth':'grin'},'h')]
        K.sort(key=lambda k:k[0]); s.P=s.tracks(Track(K),122); s.E=s.h.simears(s.P)
        sc=.31; X=.84; L=.80; K=[(0,dict(scale=sc,x=X,y=-.80,yaw=-10,mouth='wow',ear=.6,lhx=-.85,lhz=1.5,rhx=.85,rhz=1.5)),(L-.02,dict(hip=.52,sq=1.06)),(L+.07,dict(hip=.28,sq=.86,lean=16,lhx=-.7,lhz=.8,rhx=.7,rhz=.8,ear=0),'o'),(L+.25,dict(hip=.52,sq=1.03,lean=0)),(L+.33,dict(hip=.5,sq=1,yaw=-10)),(L+.48,dict(yaw=-38,ly=.6,lx=-.6,hpitch=-14)),(1.42,dict(hip=.5,lhx=-.7,lhz=.8,lhy=-.12)),(1.55,dict(hip=.32,sq=.9,lhz=.55)),(1.70,dict(hip=.54,sq=1.1,lhx=-.90,lhy=-.10,lhz=1.42,lel=.0),'o'),(1.95,dict(hip=.34,sq=.9,lhz=1.0,lhx=-.75,lhy=-.1)),(2.08,dict(hip=.5,sq=1,yaw=-38)),(2.28,dict(yaw=0,ly=0,lx=0,hpitch=0,lhx=-.75,rhx=.75,lhz=1.35,rhz=1.35)),(2.44,dict(hip=.32,sq=.88,lean=18,lhz=.6,rhz=.6)),(2.56,dict(hip=.54,sq=1.12,lean=0,lhx=-.25,rhx=.25,lhz=1.9,rhz=1.9,lel=.6,rel=.6,pitch=0),'o'),(2.86,dict(pitch=165)),
           (L+.05,{'mouth':'grin'},'h'),(1.7,{'mouth':'wow'},'h'),(1.7,{'happy':1},'h'),(2.05,{'happy':0},'h'),(2.1,{'mouth':'grin'},'h'),(2.5,{'mouth':'wow'},'h')]
        K.sort(key=lambda k:k[0]); s.Q=s.tracks(Track(K),122)
        for f,q in enumerate(s.Q):
            t=f/FPS; z=s.top-.012
            if t<L: u=max(0,(t-.45)/(L-.45)); z+=2.2*(1-u*u)
            if 1.60<t<1.92: u=(t-1.60)/.32; z+=.26*4*u*(1-u)
            if t>2.48: u=min(1,(t-2.48)/.42); z+=.95*u*(1-u)*2.2-1.02*u*u; q['y']=-.80-.55*math.sin(u*math.pi)*1.0-.02
            q['z']=z; q['x']=X+(.05 if t>2.48 else 0)*0
        s.EQ=s.b.simears(s.Q,k0=700,k1=160); s.shots=[]
        for f in range(0,122,2):
            t=f/FPS; v=np.interp(t,[0,.4,1.2,2.9,3.2],[.25,.25,.25,.25,.72]); s.shots.append(('sun',dict(v=float(v),a=t*.5,ok=bool(t>3.2),rp=max(0,(t-2.86)/.75)),f'pair{f:03d}.jpg'))
    def update(s,f):
        f=on2(f); t=f/FPS; s.h.pose(s.P[f],s.E[f]); vis=.45<t<2.90; s.b.hide(not vis)
        if vis: s.b.pose(s.Q[f],s.EQ[f])
        s.ph.screen(TX+f'pair{f:03d}.jpg'); sc=.40; w=math.exp(-(t-.8)*6)*math.sin((t-.8)*26)*.035 if t>.8 else 0; r=math.exp(-(t-2.9)*6)*math.sin((t-2.9)*24)*2.2 if t>2.9 else 0
        s.ph.place((.74,-.78,s.top-sc*(s.ph.H/2+.17)-abs(w)),sc,True,-1+r,0,-7); aim(s.cam,(.18,-6.3,1.50),(.14,0,1.27))
class lawn(Scene):
    LT=[.405,1.0,1.62]
    def build(s,fz):
        s.h=Hare(fuzz=fz*.6); keylight((0,0,1),.80); s.ph=Phone(); s.ph.place((0,0,.30),.72,False); s.cam=camera(40)
        bpy.ops.mesh.primitive_plane_add(size=70); o=bpy.context.object; m=bpy.data.materials.new('grid'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; o.data.materials.append(m); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.9
        g=N.new('ShaderNodeNewGeometry'); sp=N.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0])
        def M(op,a,b_=None,c=None):
            n=N.new('ShaderNodeMath'); n.operation=op
            for i,v in enumerate((a,b_,c)):
                if v is None: continue
                if hasattr(v,'is_output'): L(v,n.inputs[i])
                else: n.inputs[i].default_value=v
            return n.outputs[0]
        ln=lambda c:M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('MULTIPLY_ADD',c,.72,.5)),.5)),.016)
        grid=M('MAXIMUM',ln(sp.outputs[0]),ln(sp.outputs[1])); rad=M('SQRT',M('ADD',M('POWER',sp.outputs[0],2.),M('POWER',sp.outputs[1],2.)))
        rn=N.new('ShaderNodeValue'); s.rad=rn; ins=M('LESS_THAN',rad,rn.outputs[0])
        def mix(f,a,b_):
            n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L(f,n.inputs[0])
            for i,v in((6,a),(7,b_)):
                if hasattr(v,'is_output'): L(v,n.inputs[i])
                else: n.inputs[i].default_value=v
            return n.outputs[2]
        c=mix(ins,mix(grid,hexc('#DDE3EA'),hexc('#9FB6CB')),mix(grid,hexc('#2FAE6B'),hexc('#8FDDB2'))); L(c,b.inputs['Base Color']); L(c,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.42
        fade=N.new('ShaderNodeMapRange'); L(rad,fade.inputs[0]); fade.inputs[1].default_value=11; fade.inputs[2].default_value=26; fade.inputs[3].default_value=1; fade.inputs[4].default_value=0; L(fade.outputs[0],b.inputs['Alpha'])
        s.fl=Plant('daisy',fz); by=(845-900)/PX*.72; s.by=by; sc=.66; K=[(0,dict(scale=sc,mouth='grin',ear=.4,lhx=-.80,lhz=1.35,rhx=.80,rhz=1.35))]
        for j,lt in enumerate(s.LT):
            K+=[(lt-.05,dict(hip=.53,sq=1.07,lean=0)),(lt+.05,dict(hip=.27,sq=.84,lean=18,lhx=-.66,lhz=.6,rhx=.66,rhz=.6,ear=.3,lfz=0,rfz=0,lfr=0,rfr=0,lfx=-.2,rfx=.2),'o'),(lt+.03,{'mouth':'E'},'h')]
            if j<2: K+=[(lt+.20,dict(hip=.38,sq=.93,lean=14,ly=-.3)),(lt+.32,dict(hip=.55,sq=1.12,lean=-5,lhx=-.84,lhz=1.6,rhx=.84,rhz=1.6,lel=.5,rel=.5,lfz=.12,rfz=.12,lfr=25,rfr=25,lfx=-.24,rfx=.24,ly=0),'o'),(lt+.24,{'mouth':'A' if j==0 else 'wow'},'h')]
        l=1.62; K+=[(l+.20,dict(hip=.42,sq=.96,lean=8,ly=-.9,hpitch=14,big=1)),(l+.18,{'mouth':'oh'},'h'),(l+.30,dict(hip=.30,sq=.80,lean=4,hpitch=2,ly=0,big=1.18,lhx=-.80,lhz=.75,rhx=.80,rhz=.75,brow=1.5)),(l+.56,dict(hip=.40,sq=.92)),(l+.78,dict(hip=.54,sq=1.08,lhx=-.88,lhz=1.6,rhx=.88,rhz=1.6,ear=.9,big=1.08,lean=-3),'b'),(l+.95,dict(sq=1,hip=.5)),(l+.32,{'mouth':'wow'},'h'),(l+.98,{'mouth':'grin'},'h'),(l+.98,{'happy':1},'h'),(l+1.05,dict(hroll=8,lhz=1.45)),(l+1.3,dict(hroll=-8,lhz=1.6,rhz=1.42)),(l+1.55,dict(hroll=6,rhz=1.6))]
        K+=blinks(.62); K.sort(key=lambda k:k[0]); s.P=s.tracks(Track(K),98)
        for f,q in enumerate(s.P):
            t=f/FPS; z=0; A=s.LT
            if t<A[0]: z=2.6*(1-(t/A[0])**2)
            for a,b2,h in((A[0]+.24,A[1],.95),(A[1]+.24,A[2],1.6)):
                if a<t<b2: u=(t-a)/(b2-a); z=h*4*u*(1-u)
            q['z']=.31+z+s.lift(t); q['y']=by+.05; q['x']=0
        s.E=s.h.simears(s.P); s.shots=[]
        for f in range(98):
            t=f/FPS; s.shots.append(('water',dict(n=sum(t>=a for a in s.LT),r=[float(max(0,min(1,(t-a)/.55))) for a in s.LT],pr=float(sum(math.exp(-(t-a)*9) for a in s.LT if t>=a))),f'lawn{f:03d}.jpg'))
    def lift(s,t):
        u=(t-1.88)/.62
        if u<=0: return 0
        return 2.35*ease(u,'b')+.06*math.sin((t-1.9)*9)*math.exp(-(t-1.9)*1.2)
    def update(s,f):
        t=f/FPS; g=on2(f); s.h.pose(s.P[g],s.E[g]); s.ph.screen(TX+f'lawn{f:03d}.jpg'); s.rad.outputs[0].default_value=0 if t<1.62 else 26*ease((t-1.62)/.75,'i')*1.0+.6*min(1,(t-1.62)*8)
        L=s.lift(g/FPS); c=V(0,s.by,.31)
        if L<=.03: s.fl.set(c,0)
        else:
            cc=curve(c,c+V(0,0,L*.4),c+V(0,0,L*.8),c+V(0,0,L-.10),14); s.fl.stem.set(tube(cc,.085,12,V(1,0,0)))
            for p,sg,at in((s.fl.lv[0],-1,.35),(s.fl.lv[1],1,.55)):
                k=min(1,L/1.6); o=c+V(0,-.02,L*at); d=V(sg*.9,-.2,.5); d/=np.linalg.norm(d); u=np.linspace(0,1,16); p.set(tube(o+d*.8*k*u[:,None]-V(0,0,1)*(.25*k*u**2)[:,None],.25*k*np.sin(u**.8*np.pi)**.8+.002,18,np.cross(d,V(0,-1,.3)),.16))
            s.fl.bloom(c+V(0,0,L-.12),min(1,L/.8)*1.0,V(0,-.16,1),1.75)
        w=ss((t-1.76)/.55); aim(s.cam,(.0+.5*w,-7.7-.9*w,3.3-1.1*w),(0,0,1.25+1.45*w))
class dance(Scene):
    step=2
    def build(s,fz):
        s.h=Hare(fuzz=fz*.8); keylight((0,0,1.2),.95); s.cam=camera(50)
        bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.is_shadow_catcher=True
        h=B/2; Z=[]; 
        def key(i,e='s',**d): Z.append((i*h,d,e))
        dn=dict(hip=.42,sq=.96); up=dict(hip=.52,sq=1.03)
        for r in(-1,0,1):
            o=r*8
            key(o+0,side=-9,x=-.16,twist=-14,hroll=-9,lhx=-.84,lhy=-.42,lhz=.98,rhx=.70,rhy=.05,rhz=.66,hyaw=-6,lfx=-.24,rfx=.16,rfz=0,rfy=0,rfr=25,lfr=0,lfz=0,lfy=0,yaw=0,ear=.2,lel=0,rel=0,lean=4,**dn); key(o+.5,rfz=.06,**up)
            key(o+1,side=0,x=0,twist=0,hroll=0,lhx=-.58,lhy=-.4,lhz=.9,rhx=.58,rhy=-.4,rhz=.9,hyaw=0,lfx=-.18,rfx=.18,rfz=0,rfr=0,**dn); key(o+1.5,lfz=.06,**up)
            key(o+2,side=9,x=.16,twist=14,hroll=9,rhx=.84,rhy=-.42,rhz=.98,lhx=-.70,lhy=.05,lhz=.66,hyaw=6,rfx=.24,lfx=-.16,lfz=0,lfr=25,**dn); key(o+2.5,**up)
            key(o+3,side=0,x=.04,twist=0,hroll=0,lhx=-.75,lhy=-.25,lhz=.95,rhx=.75,rhy=-.25,rhz=.95,hyaw=0,lfr=0,rfx=.18,lfx=-.17,rfz=0,rfy=0,**dn)
            key(o+4,'o',rfy=-.42,rfz=.30,rfr=-40,rfx=.26,lean=-9,side=-7,lhx=-.86,lhz=1.32,rhx=.80,rhz=.75,hroll=-10,hyaw=10,**up); key(o+4.5,rfy=-.36,rfz=.24)
            key(o+5,rfy=0,rfz=0,rfr=0,rfx=.18,lean=8,side=0,hroll=0,x=0,hyaw=0,lhx=-.6,lhz=.7,rhx=.6,rhz=.7,yaw=0,ear=.1,**dn)
            key(o+5.35,yaw=-28,hip=.38,sq=.93); key(o+7.0,yaw=360,hip=.53,sq=1.05,lean=0,lhx=-.84,lhz=1.42,rhx=.84,rhz=1.42,lhy=-.15,rhy=-.15,ear=.55); key(o+7.4,yaw=360,**dn); Z.append(((o+8)*h-1e-3,dict(yaw=360),'s'))
            for i,mm in((0,'smile'),(1,'E'),(2,'smile'),(3,'E'),(4,'A'),(5,'grin'),(7,'wow')): Z.append(((o+i)*h,{'mouth':mm},'h'))
            Z+=[((o+5.2)*h,{'happy':1},'h'),((o+7.2)*h,{'happy':0},'h')]+blinks((o+2.4)*h)
        Z=[(t if abs((t/h+1e-6)%8)>2e-6 else t,d,e) for t,d,e in Z]; Z.sort(key=lambda k:k[0]); T=Track(Z)
        P=[T.at(f/FPS) for f in range(-60,98)]
        for i in range(1,len(P)): 
            while P[i]['yaw']-P[i-1]['yaw']<-180: P[i]['yaw']+=360
        E=s.h.simears(P); s.P=P[60:]; s.E=E[60:]; s.shots=[]
    def update(s,f):
        g=on2(f); s.h.pose(s.P[g],s.E[g]); aim(s.cam,(0,-9.2,2.0),(0,0,1.28))
TX='work/tx/'
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('scene'); ap.add_argument('--draft',action='store_true'); ap.add_argument('--every',type=int,default=0); ap.add_argument('--frames',default=''); ap.add_argument('--smp',type=int,default=20); ap.add_argument('--shots',action='store_true'); ap.add_argument('--size',default='1280x720'); ap.add_argument('--threads',type=int,default=0); a=ap.parse_args()
    RW,RH=map(int,a.size.split('x')); sc=setup(RW*3//8 if a.draft else RW,RH*3//8 if a.draft else RH,5 if a.draft else a.smp)
    if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
    S=globals()[a.scene](); S.build(.12 if a.draft else 1.)
    json.dump([(k,p,TX+n) for k,p,n in S.shots],open(f'work/tx/{a.scene}.json','w'),default=float)
    if a.shots: sys.exit()
    st=a.every or S.step; F=[int(x) for x in a.frames.split(',')] if a.frames else range(0,NF[a.scene],st)
    out=f"work/{'d' if a.draft else 'r'}/{a.scene}"; os.makedirs(out,exist_ok=True); import time
    for f in F:
        p=f'{out}/{f:04d}.png'
        if not a.draft and not a.frames and os.path.exists(p): continue
        t=time.time(); S.update(f); bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True); print('F',a.scene,f,round(time.time()-t,1),flush=True)
