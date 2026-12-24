# 3D plates. Usage: python plates3d.py <name> <out.png> [width] [samples]
import sys,math,numpy as np
sys.path.insert(0,'.')
from noise import *; from rim import *; from mathutils import Matrix
name,out=sys.argv[1:3]; W=int(sys.argv[3]) if len(sys.argv)>3 else 1920; S=int(sys.argv[4]) if len(sys.argv)>4 else 96
reset(S,W,W*9//16); rg=np.random.default_rng(7); q=W/1920
def G(d=1.,**k): f=max(.55,min(1.,q*1.3))*d; return uv(int(1700*f),int(1150*f),**k)

def dune():
    U,V=G(); w=fbm(U*.35,V*.35,3,3)*1.6; big=fbm(U*.16+3,V*.13,3,9)*.55
    p=(V*1.35+U*.22+w)*5.2; s=(p/np.pi/2)%1; rip=np.where(s<.72,s/.72,(1-s)/.28); rip=ss(0,1,rip); amp=.055*ss(-.6,1.2,V+fbm(U*.5,V*.5,2,5)*1.5)+.012
    h=big*ss(-1,5,V)+rip*amp+rg.normal(0,.0022,U.shape); g=rg.normal(0,.035,U.shape)[...,None]
    c=ramp(rip*.6+fbm(U,V,4,2)*.5+.3,[(0,'9a4a22'),(.5,'d98644'),(1,'f4bd7c')])+g
    skin(U,V,h,c,mat(.9)); area((-16,-3,3.2),5200,2.5,(1,.80,.58),(0,-3,-1)); area((14,-14,9),700,9,(.45,.62,1)); world((.10,.16,.30),.5); dof(2.2)
def moss():
    U,V=G(.5); h0=fbm(U*.55,V*.55,4,4)*.85; skin(U,V,h0-.12,ramp(np.zeros(U.shape),[(0,'16210a'),(1,'16210a')]),mat(1.))
    n=int(230000*max(.4,q)); u=rg.uniform(-7.4,7.4,n).astype(np.float32); v=(rg.uniform(-1.4,9.2,n)).astype(np.float32); h=fbm(u*.55,v*.55,4,4)*.85-.1; L=(.26+.16*rg.random(n)+.25*ss(.1,.5,fbm(u*1.3,v*1.3,2,8))).astype(np.float32)
    b=sph(u,v,h); nrm=(b-C)/np.linalg.norm(b-C,axis=1,keepdims=True); d=nrm+rg.normal(0,.34,(n,3)); s=np.linspace(0,1,5,dtype=np.float32)[None,:,None]
    P=b[:,None]+d[:,None]*L[:,None,None]*s+rg.normal(0,.05,(n,1,3))*s**2; w=.014*(1-s[...,0]**2*.85)*np.ones((n,1)); t=np.clip(s[...,0]*.75+rg.uniform(-.12,.2,(n,1))+fbm(u,v,3,1)[:,None]*.5,0,1); c=ramp(t,[(0,'1b2a0a'),(.45,'55751a'),(.8,'a5c13a'),(1,'e2e27a')])
    m=mat(.65); m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.0; ribbons(P.astype(np.float32),w.astype(np.float32),c,m)
    # sporophytes: thin red stalks with a capsule
    k=46; u=rg.uniform(-6.6,6.6,k); v=rg.uniform(-.8,1.6,k); b=sph(u.astype(np.float32),v.astype(np.float32),np.zeros(k,np.float32)); s=np.linspace(0,1,14)[None,:,None]; bend=rg.normal(0,.30,(k,1,3)); nr=(b-C)/np.linalg.norm(b-C,axis=1,keepdims=True); LL=rg.uniform(.9,1.75,k)[:,None,None]; P=b[:,None]+nr[:,None]*s*LL+bend*s**2; ribbons(P.astype(np.float32),np.full((k,14),.014,np.float32),ramp(np.broadcast_to(s[...,0],(k,14)),[(0,'6b2410'),(1,'c8642a')]),mat(.5))
    cm=mat(.35); cm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.45,.16,.03,1)
    for l in cm.node_tree.links:
        if l.to_socket.name=='Base Color': cm.node_tree.links.remove(l); break
    for i in range(k): bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.062,location=P[i,-1]); o=bpy.context.object; o.scale=(.8,.8,1.7); o.rotation_euler=(rg.normal(0,.6),rg.normal(0,.6),0); o.data.materials.append(cm); bpy.ops.object.shade_smooth()
    # dew
    g=bpy.data.materials.new('w'); g.use_nodes=True; b_=g.node_tree.nodes['Principled BSDF']; b_.inputs['Transmission Weight'].default_value=1; b_.inputs['Roughness'].default_value=.0; b_.inputs['IOR'].default_value=1.33; b_.inputs['Base Color'].default_value=(1,1,1,1)
    for i in range(70):
        u,v=rg.uniform(-6.6,6.6),rg.uniform(.2,5.5); r=rg.uniform(.05,.17); bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=sph(np.float32(u),np.float32(v),np.float32(fbm(np.float32([u*.55]),np.float32([v*.55]),4,4)[0]*.85+.34))); bpy.context.object.data.materials.append(g); bpy.ops.object.shade_smooth()
    area((-9,4,11),3400,5,(1,.93,.75)); area((9,-10,7),700,7,(.7,.9,1)); world((.5,.6,.55),.35); dof(1.4)
def honey():
    U,V=G(1.1); r=.62; P=[]; 
    for j in range(-6,26):
        for i in range(-16,17): P.append(((i+(j%2)*.5)*r,j*r*.866))
    P=np.array(P)+rg.normal(0,.012,(len(P),2)); e,i=edge(U,V+fbm(U*.4,V*.4,2,6)*.12,P); full=rg.random(len(P))[i]; wall=1-ss(.035,.075,e); wob=fbm(U*2,V*2,3,2)
    cap=(full>.80); depth=np.where(cap,.05,.30+.16*full); men=ss(.05,.30,e); h=-depth*(1-wall)+np.where(cap,.05*men,-.05*men)+wob*.02+fbm(U*.2,V*.2,2,1)*.3
    c=ramp(wob*.8+.5,[(0,'c98a2c'),(1,'f3cf77')]); hc=ramp(full*1.2,[(0,'b04a06'),(.5,'e07a08'),(1,'ffb52a')]); inn=(1-wall)*(~cap); c=mix(c,hc,inn[...,None]); em=inn*(.25+.75*ss(.0,.28,e))*(.5+full)
    m=mat(.4,('Rough','Emit'),emit=.55,Coat_Weight=.4,Subsurface_Weight=.0); skin(U,V,h,c,m,Rough=mix(.55,.06,inn),Emit=em,ECol=tolin(hc)); area((-10,3,9),3000,3,(1,.86,.62)); area((9,-9,8),900,6,(1,.75,.5)); world((.25,.16,.08),.5); dof(2.)
def yarn():
    U,V=G(1.1); a=V*1.0+fbm(U*.12,V*.12,2,4)*1.8; layer=np.zeros(U.shape,np.float32)-1; col=np.zeros((*U.shape,3),np.float32); pal=['7c1030','a81a3c','c93a4a','8e1450','5e0c2c','e0705a']
    for k in range(26):
        ang=rg.uniform(-.55,.55); off=rg.uniform(-5,11); wd=rg.uniform(.7,1.7); n=np.cos(ang)*V-np.sin(ang)*U*.6-off+fbm(U*.25+k*3,V*.25,2,k)*.35; band=ss(wd,wd*.72,np.abs(n)); z=k*.028*band+band*.10; d=.21; s=(n/d)%1; r=np.sqrt(np.clip(1-(2*s-1)**2,0,1)); tw=np.sin((U*np.cos(ang)*3.4+s*1.1+np.floor(n/d)*.37)*2*np.pi); hh=z+r*.105+tw*.026*r
        m=(band>.02)&(hh>layer); cc=ramp(np.clip(r*.75+tw*.16+.08,0,1),[(0,'1a0208'),(1,pal[k%6])])*(1+rg.normal(0,.08,U.shape))[...,None]; layer=np.where(m,hh,layer); col=np.where(m[...,None],cc,col)
    layer=np.maximum(layer,-.1)-.35; f=fbm(U*16,V*26,3,9)*.012; skin(U,V,layer+f,col,mat(.85,Sheen_Weight=.6,Sheen_Roughness=.4)); 
    n=3200; u=rg.uniform(-7.4,7.4,n).astype(np.float32); v=rg.uniform(-.9,7.,n).astype(np.float32); b=sph(u,v,.3+rg.uniform(-.2,.12,n).astype(np.float32)); s=np.linspace(0,1,7)[None,:,None]; P=b[:,None]+rg.normal(0,.07,(n,1,3))*s+rg.normal(0,.16,(n,1,3))*s**2; ribbons(P.astype(np.float32),np.full((n,7),.0032,np.float32),np.broadcast_to(hexc('d8707a'),(n,7,3)).copy(),mat(.8))
    area((-11,1,10),3600,3,(1,.9,.8)); area((10,-8,6),900,6,(1,.6,.7)); world((.2,.1,.14),.4); dof(2.)
def coral():
    n=420; A=np.ones((n,n*2),np.float32); B=np.zeros_like(A); B+=(rg.random(A.shape)>.985); 
    from scipy.ndimage import convolve,map_coordinates,gaussian_filter
    B=gaussian_filter(B,1.5,mode='wrap')*3; B=np.clip(B,0,1); L=lambda a:(np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))*.2+(np.roll(np.roll(a,1,0),1,1)+np.roll(np.roll(a,1,0),-1,1)+np.roll(np.roll(a,-1,0),1,1)+np.roll(np.roll(a,-1,0),-1,1))*.05-a
    for _ in range(5000): r=A*B*B; A+=.9*(1.0*L(A)-r+.029*(1-A)) ; B+=.9*(.5*L(B)+r-.086*B)
    B=gaussian_filter(B,1.,mode='wrap'); B=(B-B.min())/(B.max()-B.min()); U,V=G(1.1); sc=n/9.; x=(U+fbm(U*.4,V*.4,2,1)*.4+8)*sc; y=(V+3)*sc; b=map_coordinates(B,[y%n,x%(2*n)],order=1,mode='wrap'); top=ss(.15,.7,b); pol=fbm(U*14,V*14,2,5)
    h=top*.30+fbm(U*.5,V*.5,3,8)*.6+pol*.018*(1+top)-.1; c=ramp(top+fbm(U*.6,V*.6,3,3)*.35,[(0,'0a3d4a'),(.35,'1f8f86'),(.7,'e05a5a'),(1,'ff9f7a')])*(1+pol*.18)[...,None]
    skin(U,V,h,c,mat(.45,('Emit',),emit=.22,Coat_Weight=.35,Coat_Roughness=.25),Emit=(1-top)*.8,ECol=tolin(np.broadcast_to(hexc('12b0a0'),c.shape))); area((-7,-2,11),1900,3,(.80,.95,1)); area((11,-6,4),1500,4,(1,.45,.65)); world((.05,.16,.28),.7); dof(1.8)
def kintsugi():
    U,V=G(1.3); P=poisson((-9,9),(-3,10),2.3,5); e,i=edge(U+fbm(U*.9,V*.9,4,1)*.35,V+fbm(U*.9+5,V*.9,4,2)*.35,P); P2=poisson((-9,9),(-3,10),.36,8); e2,_=edge(U+fbm(U*2,V*2,3,4)*.15,V+fbm(U*2+9,V*2,3,5)*.15,P2)
    w=.040+.022*fbm(U*2.2,V*2.2,2,7); gold=1-ss(w,w+.012,e); cr=1-ss(.003,.011,e2); lift=(rg.random(len(P))[i]-.5)*.045
    h=lift*(1-gold)+gold*np.sqrt(np.clip(1-(e/(w+.012))**2,0,1))*.05+fbm(U*.3,V*.3,2,3)*.10; c=ramp(fbm(U*.5,V*.5,4,6)+.5,[(0,'86b3a6'),(.5,'a9cdbf'),(1,'d5e6d8')]); c=mix(c,hexc('4c6f66'),(cr*.55)[...,None]); c=mix(c,hexc('e8b04a'),gold[...,None])
    skin(U,V,h,c,mat(.2,('Rough','Metal'),Coat_Weight=.0),Rough=mix(.12,.24+.1*fbm(U*9,V*9,2,2),gold),Metal=gold); area((-9,-3,10),2600,2.2,(1,.96,.9)); area((9,-10,5),1500,7,(1,.86,.66)); area((0,2,14),1200,8); world((.42,.44,.46),.45); dof(2.4)
def pages():
    U,V=G(1.5); u=U+fbm(U*.35,V*.12,3,2)*.35*ss(-1,6,V); d=.075; k=np.floor(u/d); s=(u/d)%1; r=rg.random(4096); ln=r[(k.astype(int))%4096]; ln2=r[(k.astype(int)*7+3)%4096]; h=(ln-.5)*.16*(ln2>.35)+(ln>.965)*.16-.10*(np.abs(2*s-1)**3)+fbm(U*3,V*.4,2,5)*.02
    mx,my=k*d*1.0,V; f=fbm(mx*.30+fbm(mx*.28,my*.28,2,3)*1.5,my*.30+fbm(mx*.28+7,my*.28,2,4)*1.5,2,6); b=np.sin(f*21); mar=ramp(b*.5+.5,[(0,'123a5c'),(.25,'1f6f8c'),(.42,'f1e2c2'),(.55,'d8472f'),(.75,'e9a13a'),(1,'0f2c45')]); c=mar*(.80+.25*ln2)[...,None]; c*=1.25*(1-.6*np.abs(2*s-1)**4)[...,None]
    skin(U,V,h,c,mat(.75)); area((-13,-3,7),3600,2.5,(1,.92,.8)); area((9,-10,8),1300,6,(.85,.92,1)); world((.4,.4,.42),.4); dof(2.4)
def lava():
    U,V=G(1.2); x,y=U+fbm(U*.7,V*.7,4,1)*.7,V+fbm(U*.7+4,V*.7,4,2)*.7; P=poisson((-10,10),(-4,11),1.25,3); e,i=edge(x,y,P); P2=poisson((-10,10),(-4,11),.42,4); e2,_=edge(x,y,P2); t=rg.random(len(P))[i]; crust=ss(.03,.22,e); c2=ss(.0,.05,e2); n=fbm(U*3,V*3,5,6)
    h=crust*(.22+.22*t)+n*.10*crust+c2*.035*crust-.25+fbm(U*.3,V*.3,2,9)*.25; heat=(1-ss(.0,.10+.05*t,e))+.28*(1-ss(.0,.022,e2))*(t>.55)*crust; ec=ramp(np.clip(heat+n*.3,0,1),[(0,'3a0400'),(.35,'d42a00'),(.7,'ff8a12'),(1,'ffe08a')])
    skin(U,V,h,ramp(n+.5,[(0,'0b0a0c'),(1,'35302f')]),mat(.55,('Emit',),emit=5.5),Emit=np.clip(heat,0,1.2)**1.6,ECol=tolin(ec)); area((-12,2,8),1500,3,(.65,.72,1)); area((10,-6,5),400,5,(1,.5,.3)); world((.03,.03,.05),.4); dof(2.)
def scales():
    # butterfly wing: rows of overlapping shingles
    n=0; rows=np.arange(-1.6,10.4,.235); V4=[];F=[];Cc=[];pr=[]; nu=9; s=np.linspace(0,1,9); w=np.linspace(-1,1,9); SS,WW=np.meshgrid(s,w,indexing='ij'); prof=np.where(SS<.75,.80+.2*np.sin(SS/.75*np.pi/2),np.sqrt(np.clip(1-((SS-.75)/.27)**2,0,1))); notch=0
    N=0; allc=[]
    for j,v0 in enumerate(rows):
        us=np.arange(-7.3,7.3,.205)+(j%2)*.10; k=len(us); us=us+rg.normal(0,.014,k); L=.52*(1+rg.normal(0,.07,k)); wd=.128*(1+rg.normal(0,.06,k)); rot=rg.normal(0,.07,k); tilt=rg.normal(.10,.03,k)
        a=SS[None]*L[:,None,None]; b=WW[None]*prof[None]*wd[:,None,None]; uu=us[:,None,None]+b*np.cos(rot)[:,None,None]+a*np.sin(rot)[:,None,None]; vv=v0-a*np.cos(rot)[:,None,None]+b*np.sin(rot)[:,None,None]; hh=.02+a*tilt[:,None,None]*1.4-.05*(WW[None]**2)+.03*np.sin(WW*26)[None]*.12-(SS[None]**3)*.05+fbm(us*.5,np.full(k,v0)*.5,2,3)[:,None,None]*.3
        co=sph(uu.astype(np.float32),vv.astype(np.float32),hh.astype(np.float32)).reshape(-1,3); q_=fbm(us*.42,np.full(k,v0*.42),3,8)+rg.normal(0,.10,k); eye=np.hypot(us-1.7,(v0-4.0)*1.0)*.72; t=np.clip(q_*.8+.45,0,1); c=ramp(t,[(0,'120a3c'),(.3,'2b2fc0'),(.6,'1c86e8'),(.85,'3fd6d8'),(1,'b9f4d2')]); c=np.where((eye<1.25)[:,None],hexc('ff9d2e'),c); c=np.where((eye<.8)[:,None],hexc('150a20'),c); c=np.where((eye<.33)[:,None],hexc('eafcff'),c); c=np.where(((eye>=1.25)&(eye<1.5))[:,None],hexc('150a20'),c); c=c*(1+rg.normal(0,.10,(k,1)))
        cc=c[:,None,None]*(.55+.5*SS[None,...,None])*(1+.10*np.sin(WW*24))[None,...,None]; idx=np.arange(k*81).reshape(k,9,9)+N; F.append(np.stack([idx[:,:-1,:-1],idx[:,1:,:-1],idx[:,1:,1:],idx[:,:-1,1:]],-1).reshape(-1,4)); V4.append(co); allc.append(cc.reshape(-1,3)); N+=k*81
    m=mat(.34,Metallic=.55,Coat_Weight=.3,Coat_Roughness=.2); mesh('s',np.concatenate(V4),np.concatenate(F),dict(Col=tolin(np.concatenate(allc))),True,m); U,V=G(.4); skin(U,V,np.full(U.shape,-.25,np.float32),np.zeros((*U.shape,3))+.02,mat(1.))
    area((-9,-3,9),3600,3.5,(1,.97,.93)); area((10,-9,5),2200,6,(.9,.6,1)); area((0,-20,8),900,8); world((.25,.25,.4),.5); dof(1.6)
def mosaic():
    rows=np.arange(-1.4,9.2,.27); co=[];F=[];cl=[];mt=[];N=0; bx=np.array([[-1,-1,0],[1,-1,0],[1,1,0],[-1,1,0],[-.88,-.88,1],[.88,-.88,1],[.88,.88,1],[-.88,.88,1]],np.float32); fc=np.array([[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]); out=[]
    for j,v0 in enumerate(rows):
        u=-7.4
        while u<7.4:
            wd=rg.uniform(.20,.34); uc=u+wd/2; u+=wd+.030; wave=v0-3.4-.75*math.sin(uc*.95+.6); star=math.hypot(uc+2.9,(v0-3.0)); 
            if abs(wave)<.30: c='e9c04e';me=1
            elif abs(wave)<.60: c='f3ead2';me=0
            elif wave<0: c=['123a8c','1b52b0','0e2a66','2f74c8'][rg.integers(4)];me=0
            else: c=['0f6e63','168f7c','0b4f4c','3fb39a','c2452e'][rg.choice(5,p=[.3,.3,.2,.14,.06])];me=0
            if v0<.05: c='e9c04e' if (j+int(uc*3.2))%5 else 'b4331f'; me=1 if c=='e9c04e' else 0
            a=bx.copy(); a[:,0]*=wd/2*.98; a[:,1]*=.118; a[:,2]=a[:,2]*.16; th=rg.normal(0,.05); a[:,:2]=a[:,:2]@np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]]); a[:,2]+=(a[:,0]*rg.normal(0,.05)+a[:,1]*rg.normal(0,.07))+rg.normal(0,.010)
            co.append(sph((uc+a[:,0]).astype(np.float32),(v0+a[:,1]).astype(np.float32),a[:,2].astype(np.float32))); F.append(fc+N); N+=8; k=hexc(c)*(1+rg.normal(0,.11)); cl.append(np.repeat(k[None],8,0)); mt.append(np.full(8,me))
    m=mat(.16,('Metal','Rough')); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4; mt=np.concatenate(mt); o=mesh('t',np.concatenate(co),np.concatenate(F),dict(Col=tolin(np.concatenate(cl)),Metal=mt,Rough=np.where(mt>0,.30,.16)),False,m)
    bv=o.modifiers.new('b','BEVEL'); bv.width=.012; bv.segments=2
    U,V=G(.7); skin(U,V,.045+fbm(U*6,V*6,3,3)*.025,ramp(fbm(U*3,V*3,3,1)+.5,[(0,'6e675c'),(1,'a89f8f')]),mat(.95)); area((-10,-2,9),3300,2.5,(1,.90,.74)); area((9,-11,6),1100,6,(.7,.82,1)); world((.4,.38,.36),.4); dof(2.)
def crystal():
    pts=poisson((-7.4,7.4),(-1.6,9.2),.42,6); co=[];F=[];cl=[];N=0; a6=np.arange(6)*np.pi/3
    for u,v in pts:
        r=rg.uniform(.13,.30); L=rg.uniform(.35,1.15)*(1.35 if rg.random()<.12 else 1); b=sph(np.float32(u),np.float32(v),np.float32(-.55)); n=(b-C)/np.linalg.norm(b-C)+rg.normal(0,.20,3); n/=np.linalg.norm(n); t=np.cross(n,[.3,.5,.8]); t/=np.linalg.norm(t); bt=np.cross(n,t); rr=r*(1+rg.normal(0,.12,6)); ring=(np.cos(a6)*rr)[:,None]*t+(np.sin(a6)*rr)[:,None]*bt; off=ring[rg.integers(6)]*.25
        p=np.concatenate([b+ring,b+ring*.96+n*L,[b+n*(L+r*1.25)+off]]); f=[[i,(i+1)%6,6+(i+1)%6,6+i] for i in range(6)]+[[6+i,6+(i+1)%6,12,12] for i in range(6)]; co.append(p); F.append(np.array(f)+N); N+=13; k=rg.random(); lo=ramp(np.array([k]),[(0,'5a2aa0'),(.6,'9a52d8'),(1,'d9a8f2')])[0]; cl.append(np.concatenate([np.repeat(lo[None]*.35,6,0),np.repeat(lo[None],7,0)]))
    co=np.concatenate(co); F=np.concatenate(F); quad=F[F[:,2]!=F[:,3]]; tri=F[F[:,2]==F[:,3]][:,:3]; cl=np.concatenate(cl); m=mat(.06,Transmission_Weight=.55,IOR=1.54,Coat_Weight=.5); mesh('q',co,quad,dict(Col=tolin(cl)),False,m); mesh('p',co,tri,dict(Col=tolin(cl)),False,m)
    U,V=G(.5); skin(U,V,np.full(U.shape,-.42,np.float32)+fbm(U*3,V*3,3,2)*.1,ramp(np.zeros(U.shape),[(0,'2a1040'),(1,'2a1040')]),mat(.6)); area((-8,1,10),3800,2,(1,.93,1)); area((10,-6,3),2400,4,(.6,.7,1)); area((0,6,2),2500,6,(1,.5,.8),(0,0,-1)); world((.30,.2,.4),.6); dof(1.8)
def marble():
    U,V=G(1.1); a=fbm(U*.20,V*.20,2,1); b=fbm(U*.20+5,V*.20+2,2,2); c_=fbm(U*.22+a*2.4,V*.22+b*2.4,2,3); f=fbm(U*.17+c_*2.2+a,V*.17+a*2.0-b,2,4); t=(f*2.1+.5)%1.0; c=ramp(np.clip(f*1.5+.5,0,1),[(0,'1a0a5e'),(.22,'5a1fd0'),(.36,'e0217a'),(.48,'ff6a3c'),(.58,'ffd24a'),(.70,'fff3dc'),(.82,'18b7c4'),(1,'063b6e')]); c=c*(1-.35*(np.abs(np.sin(f*60))**16))[...,None]
    skin(U,V,fbm(U*.25,V*.25,2,8)*.05,c,mat(.13,Coat_Weight=.9,Coat_Roughness=.03)); area((-8,-6,9),1800,3); area((10,-6,6),900,3); world((.5,.5,.55),.45); dof(2.6)
def knit():
    U,V=G(1.3); w,hh=.42,.30; cu=U/w; k=np.floor(cu); x=cu-k-.5; side=np.sign(x); ax=np.abs(x); s=V/hh+ax*1.9; r=np.floor(s); y=s-r; e=np.sqrt(np.clip(1-((y-.5)/.56)**2,0,1))*np.sqrt(np.clip(1-((ax-.25)/.29)**2,0,1)); ply=np.sin((y*1.1+ax*5.2)*2*np.pi*1.25); h=e*.115+ply*.011*e
    ki,ri=k.astype(int),r.astype(int); pat=np.zeros(U.shape,int); rr=ri%16; kk=ki%8; d=np.abs(kk-4)+np.abs(rr-6); pat[(d<=4)&(d>=3)]=1; pat[d<=1]=2; pat[(rr==12)|(rr==13)&(kk%2==0)]=1; pat[(rr==14)]=2; cols=np.stack([hexc('1f3b57'),hexc('f2e6cf'),hexc('d9562f')]); jit=rg.random((997,))[(ki*31+ri*17)%997]; c=cols[pat]*(.82+.25*jit)[...,None]*(.35+.7*e+.07*ply)[...,None]
    h=h+fbm(U*20,V*20,2,3)*.012+fbm(U*.4,V*.4,2,4)*.25; skin(U,V,h,c,mat(.9,Sheen_Weight=.5)); n=9000; u=rg.uniform(-7.4,7.4,n).astype(np.float32); v=rg.uniform(-1.,7.,n).astype(np.float32); b=sph(u,v,fbm(u*.4,v*.4,2,4)*.25+.09); st=np.linspace(0,1,6)[None,:,None]; P=b[:,None]+rg.normal(0,.11,(n,1,3))*st+rg.normal(0,.12,(n,1,3))*st**2; ribbons(P.astype(np.float32),np.full((n,6),.0028,np.float32),np.broadcast_to(hexc('d9d2c4'),(n,6,3)).copy(),mat(.9))
    area((-11,0,9),3600,3,(1,.93,.82)); area((9,-9,7),1000,6,(.8,.9,1)); world((.4,.4,.42),.4); dof(2.2)
def pappus():
    n=330; u=rg.uniform(-7.2,7.2,n); v=rg.uniform(-1.6,8.8,n); L=rg.uniform(.75,1.2,n); b=sph(u.astype(np.float32),v.astype(np.float32),np.full(n,-.4,np.float32)); nr=(b-C)/np.linalg.norm(b-C,axis=1,keepdims=True); nr=nr+rg.normal(0,.10,(n,3)); nr/=np.linalg.norm(nr,axis=1,keepdims=True); tip=b+nr*L[:,None]; s=np.linspace(0,1,8)[None,:,None]
    ribbons((b[:,None]+(tip-b)[:,None]*s).astype(np.float32),np.full((n,8),.011,np.float32),np.broadcast_to(hexc('d9cdb8'),(n,8,3)).copy(),mat(.6)); H=78; P=[]
    for i in range(n):
        t=np.cross(nr[i],[.2,.9,.4]); t/=np.linalg.norm(t); bt=np.cross(nr[i],t); a=rg.uniform(0,2*np.pi,H); el=rg.uniform(.05,.55,H); ln=rg.uniform(.42,.62,H); d=(np.cos(a)*np.cos(el))[:,None]*t+(np.sin(a)*np.cos(el))[:,None]*bt+np.sin(el)[:,None]*nr[i]; P.append(tip[i]+d[:,None]*ln[:,None,None]*s+nr[i]*(s**2)*.10)
    P=np.concatenate(P).astype(np.float32); w=np.linspace(.0062,.0022,8,dtype=np.float32)[None]*np.ones((len(P),1),np.float32); ribbons(P,w,np.broadcast_to(hexc('fbf6ec'),(len(P),8,3)).copy(),mat(.5)); U,V=G(.6); skin(U,V,-.35+fbm(U*3,V*3,3,1)*.12,ramp(fbm(U*4,V*4,3,2)+.5,[(0,'3a2814'),(1,'9a7440')]),mat(.8)); area((-6,8,7),5200,3,(1,.88,.68)); area((9,-9,5),900,6,(.6,.8,1)); world((.10,.18,.22),.6); dof(1.2,D-1.2)
globals()[name](); render(out)
