# Chip Melt, the 3D part: chips light up in the shape of your logo, then melt into it.
from lib import *
from mathutils import noise
which,mode,arg=cli();IN=which=='intro'
s=reset(samples=10);s.cycles.max_bounces=3
SZ=6.;N_=30;PX=SZ/N_                        # logo tile size, chips across it
T_MELT=1.02 if IN else 1.42;T_FLAT=T_MELT+.46;END=T_FLAT+.10
FLATPX=760
random.seed(11)
mk=pixels('mark');mh_,mw_=mk.shape
def mark(x,y): # -.5..+.5
    X=int((x+.5)*mw_);Y=int((y+.5)*mh_);return mk[min(mh_-1,max(0,Y)),min(mw_-1,max(0,X))]
def sdf(x,y,h=.5,r=RAD):
    qx=abs(x)-h+r;qy=abs(y)-h+r;return math.hypot(max(qx,0),max(qy,0))+min(max(qx,qy),0)-r
# ---------- materials. "R" is the light wave: a chip is on once the wave has passed it
waves=[]
def waved(name,base,rough,on,off,hot,kon,khot,obj=True,width=.5,trail=None,metal=0):
    m=mat(name,base,rough,metal=metal);nt=m.node_tree;N=nt.nodes;K=nt.links;b=N['Principled BSDF']
    if obj:p=N.new('ShaderNodeObjectInfo').outputs['Location']
    else:p=N.new('ShaderNodeNewGeometry').outputs['Position']
    def ma(op,a,b_=None,c=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,v in enumerate((a,b_,c)):
            if v is None:continue
            if isinstance(v,(int,float)):n.inputs[i].default_value=v
            else:K.new(v,n.inputs[i])
        return n.outputs[0]
    sub=N.new('ShaderNodeVectorMath');sub.operation='SUBTRACT';K.new(p,sub.inputs[0]);sub.inputs[1].default_value=(ORG[0],ORG[1],0)
    ml=N.new('ShaderNodeVectorMath');ml.operation='MULTIPLY';K.new(sub.outputs[0],ml.inputs[0]);ml.inputs[1].default_value=(1,1,0)
    ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';K.new(ml.outputs[0],ln.inputs[0])
    nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.55;nz.inputs['Detail'].default_value=2;K.new(p,nz.inputs['Vector'])
    d=ma('ADD',ln.outputs['Value'],ma('MULTIPLY',nz.outputs[0],2.2))
    R=N.new('ShaderNodeValue');waves.append(R.outputs[0]);x=ma('SUBTRACT',R.outputs[0],d)       # >0 once passed
    lit=ma('MULTIPLY',x,4);lit=ma('MINIMUM',ma('MAXIMUM',lit,0),1)
    ho=ma('MAXIMUM',ma('SUBTRACT',1,ma('DIVIDE',ma('ABSOLUTE',ma('SUBTRACT',x,width*.5)),width)),0);ho=ma('MULTIPLY',ho,ho)
    if trail:lit=ma('MULTIPLY',lit,ma('ADD',trail,ma('MULTIPLY',ma('MAXIMUM',ma('SUBTRACT',1,ma('DIVIDE',x,2.6)),0),1-trail)))
    mx=N.new('ShaderNodeMixRGB');K.new(ho,mx.inputs[0]);mx.inputs[1].default_value=on;mx.inputs[2].default_value=hot;K.new(mx.outputs[0],b.inputs['Emission Color'])
    K.new(ma('ADD',ma('ADD',ma('MULTIPLY',lit,kon),ma('MULTIPLY',ho,khot)),off),b.inputs['Emission Strength'])
    return m
ORG=(0,.9) if IN else (-2.5,-2.2)
body=mat('body',(.010,.012,.018,1),.38,coat=.25)
leg=mat('leg',(.62,.60,.56,1),.28,metal=1)
gold=mat('gold',(.80,.50,.20,1),.3,metal=1)
board=mat('board',(.0045,.010,.022,1),.42,coat=.35)
mc=lin(BRAND['mark']);white=(mc[0]*.80,mc[1]*.90,mc[2],1)   # chips inside the mark light up in the mark's colour
gB=waved('glowB',(.004,.02,.08,1),.18,BLUE,.02,lin(mix(TILE,'#ffffff',.74)),1.5,4.5)
gW=waved('glowW',(.25,.27,.32,1),.2,white,.0,(1,1,1,1),1.5,5)
tr=waved('trace',(.03,.045,.08,1),.35,lin(mix(TILE,'#ffffff',.15)),0,lin(mix(TILE,'#ffffff',.83)),.9,7,obj=False,width=.7,trail=.10,metal=.6)
# ---------- meshes
def box(bm,cx,cy,z0,w,h,d,mi,bev=0):
    r=bmesh.ops.create_cube(bm,size=1);vs=r['verts']
    for v in vs:v.co=(cx+v.co.x*w,cy+v.co.y*h,z0+(v.co.z+.5)*d)
    fs={f for v in vs for f in v.link_faces}
    if bev:
        e=bmesh.ops.bevel(bm,geom=list({x for f in fs for x in f.edges}),offset=bev,segments=2,affect='EDGES');fs={f for v in e['verts'] if v.is_valid for f in v.link_faces}|{f for f in fs if f.is_valid}
    for f in fs:f.material_index=mi
def chipmesh(name,mats,kind):
    bm=bmesh.new();a=PX
    if kind==0: # chip with legs and a lit window
        box(bm,0,0,.02,a*.70,a*.80,a*.30,0,a*.04);box(bm,0,0,.02+a*.30,a*.52,a*.60,a*.07,2,a*.03)
        for i in(-1,0,1):
            for sd in(-1,1):box(bm,sd*a*.41,i*a*.24,.0,a*.16,a*.11,a*.13,1)
    elif kind==1: # two small parts side by side
        for sd in(-1,1):
            box(bm,sd*a*.22,0,.01,a*.34,a*.46,a*.30,2,a*.04)
            for e in(-1,1):box(bm,sd*a*.22,e*a*.31,.01,a*.35,a*.15,a*.31,1,a*.03)
    else: # square chip with legs on all four sides
        box(bm,0,0,.02,a*.66,a*.66,a*.24,0,a*.04);box(bm,0,0,.02+a*.24,a*.46,a*.46,a*.08,2,a*.03)
        for i in(-1.5,-.5,.5,1.5):
            for sd in(-1,1):box(bm,sd*a*.38,i*a*.15,.0,a*.14,a*.07,a*.10,1);box(bm,i*a*.15,sd*a*.38,.0,a*.07,a*.14,a*.10,1)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    for m in mats:me.materials.append(m)
    return me
MB=[chipmesh(f'b{k}',(body,leg,gB),k) for k in range(3)];MW=[chipmesh(f'w{k}',(body,leg,gW),k) for k in range(3)]
def put(me,x,y,z=0,rot=0,sc=1):
    o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,0,rot);o.scale=(sc,)*3;return o
for i in range(N_):
    for j in range(N_):
        x=(i+.5)/N_-.5;y=(j+.5)/N_-.5
        if sdf(x,y)>-.008:continue
        w=mark(x,y)>.45;k=random.choice((0,0,2)) if w else random.choice((0,0,1,2,2))
        put((MW if w else MB)[k],x*SZ,y*SZ,.05*w,random.choice((0,math.pi/2,math.pi)),1.04 if w else 1)
# ---------- the board around the logo
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=40);bmobj('board',bm,board)
rim=curve_shape('rim',[rrect(SZ+.34,SZ+.34,SZ*RAD+.17,24),rrect(SZ+.16,SZ+.16,SZ*RAD+.08,24)[::-1]],.05,.012,gold,z=.02)
occ=[]
def free(x,y,w,h):
    if sdf(x/SZ,y/SZ)*SZ<max(w,h)*.62+.45:return False
    return all(abs(x-a)>(w+c)/2+.10 or abs(y-b)>(h+d)/2+.10 for a,b,c,d in occ)
BIG=[(1.7,1.7,.26,'ic'),(1.3,2.3,.24,'ic'),(1.1,1.1,.22,'ic'),(.62,.62,.62,'cap'),(.62,.62,.62,'cap'),(.5,.5,.5,'cap'),(2.2,.5,.42,'conn'),(.9,.9,.42,'coil'),(.5,1.0,.2,'ic'),(.34,.2,.12,'smd'),(.34,.2,.12,'smd'),(.2,.34,.12,'smd'),(.34,.2,.12,'smd')]
alum=mat('alum',(.55,.58,.64,1),.34,metal=1);dark2=mat('dark2',(.02,.022,.03,1),.6);txt=mat('print',(.16,.19,.26,1),.6)
def comp(x,y,w,h,z,k):
    bm=bmesh.new()
    if k in('ic','conn'):
        box(bm,0,0,.04,w,h,z,0,.03);n=int(w/.13)
        for i in range(n):
            u_=(i+.5)/n*w-w/2
            for sd in(-1,1):box(bm,u_,sd*(h/2+.05),0,.06,.14,.10,1)
        n=int(h/.13)
        if k=='ic':
            for i in range(n):
                v_=(i+.5)/n*h-h/2
                for sd in(-1,1):box(bm,sd*(w/2+.05),v_,0,.14,.06,.10,1)
            for q in range(3):box(bm,-w*.12,h*.18-q*.12*h,z+.04,w*(.5-.12*q),.035,.003,2)
            box(bm,-w*.36,-h*.36,z+.04,.07,.07,.004,2)
        ms=(body,leg,txt)
    elif k=='cap':
        bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=w/2,radius2=w/2,depth=z);
        for v in bm.verts:v.co.z+=z/2+.05
        ed=[e for e in bm.edges if e.calc_length()<w*.2 and abs(e.verts[0].co.z-e.verts[1].co.z)<1e-4];bmesh.ops.bevel(bm,geom=ed,offset=.045,segments=3,affect='EDGES')
        for f in bm.faces:f.smooth=abs(f.normal.z)<.3
        box(bm,0,0,0,w*1.05,w*1.05,.06,1,.02);box(bm,0,0,z+.05,w*.62,.02,.004,1);box(bm,0,0,z+.05,.02,w*.62,.004,1);ms=(alum,dark2)
    elif k=='coil':
        box(bm,0,0,.02,w,h,z,0,.09);ms=(dark2,)
    else:
        box(bm,0,0,.01,w*.6,h*.98,z,0,.01)
        if w>h:
            for sd in(-1,1):box(bm,sd*w*.38,0,.01,w*.24,h,z*1.03,1,.01)
        else:
            for sd in(-1,1):box(bm,0,sd*h*.38,.01,w,h*.24,z*1.03,1,.01)
        ms=(dark2,leg)
    me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free()
    for m in ms:me.materials.append(m)
    put(me,x,y)
for k in range(9000):
    w,h,z,kd=BIG[k%len(BIG)] if k<2600 else BIG[9+k%4]
    if random.random()<.5 and kd!='smd':w,h=h,w
    if kd=='conn' and h>w:kd='coil'
    x=round(random.uniform(-9.5,9.5)*10)/10;y=round(random.uniform(-7,7)*10)/10
    if free(x,y,w,h):occ.append((x,y,w,h));comp(x,y,w,h,z,kd)
# ---------- copper lines leaving the logo: straight, a 45 degree bend, straight again
cu=bpy.data.curves.new('tr','CURVE');cu.dimensions='3D';cu.bevel_depth=.016;cu.bevel_resolution=1;via=bmesh.new()
def poly(p):
    sp=cu.splines.new('POLY');sp.points.add(len(p)-1)
    for a,q in zip(sp.points,p):a.co=(q[0],q[1],.012,1)
    bmesh.ops.create_cone(via,cap_ends=True,segments=16,radius1=.05,radius2=.045,depth=.03,matrix=M.Translation((p[-1][0],p[-1][1],.012)))
for sd in range(4):
    n=34;
    for i in range(n):
        q=(i-(n-1)/2)*.125;a=SZ/2+.17;l1=.35+abs(q)*.22+(.25 if (i//4)%2 else 0);b=random.choice((.5,.9,1.3)) if (i//4)%2 else .8;sg=1 if q>0 else -1;l2=random.uniform(1.2,5)
        p=[(a,q),(a+l1,q),(a+l1+b,q+sg*b),(a+l1+b+l2,q+sg*b)];an=sd*math.pi/2;poly([(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an)) for x,y in p])
for i in range(90): # short ones among the parts
    x,y=random.uniform(-9,9),random.uniform(-6,6);
    dx,dy=random.choice(((1,0),(0,1),(-1,0),(0,-1)));l=random.uniform(.5,2);b=random.uniform(.2,.7);p=[(x,y),(x+dx*l,y+dy*l),(x+dx*(l+b)+dy*b,y+dy*(l+b)+dx*b)]
    if min(sdf(L(u[0],v[0],k/8)/SZ,L(u[1],v[1],k/8)/SZ) for u,v in zip(p,p[1:]) for k in range(9))<.06:continue   # none may touch the logo
    poly(p)
o=bpy.data.objects.new('tr',cu);bpy.context.collection.objects.link(o);cu.materials.append(tr);bmobj('via',via,gold,False)
# ---------- the melt: one liquid surface that carries the flat logo and rises through the chips
G=150;bm=bmesh.new();vs={};
def snap(x,y):
    d=sdf(x,y)
    for _ in range(3):
        if d<=0:break
        e=1e-3;gx=(sdf(x+e,y)-sdf(x-e,y));gy=(sdf(x,y+e)-sdf(x,y-e));l=math.hypot(gx,gy);x-=gx/l*d;y-=gy/l*d;d=sdf(x,y)
    return x,y
for i in range(G+1):
    for j in range(G+1):
        x,y=i/G-.5,j/G-.5
        if sdf(x,y)<1.5/G:x,y=snap(x,y);vs[i,j]=bm.verts.new((x*SZ,y*SZ,0))
for i in range(G):
    for j in range(G):
        q=[vs.get(k) for k in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
        if all(q) and sdf((i+.5)/G-.5,(j+.5)/G-.5)<0:bm.faces.new(q)
bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
bed=[e for e in bm.edges if len(e.link_faces)==1];r=bmesh.ops.extrude_edge_only(bm,edges=bed)
for v in r['geom']:
    if isinstance(v,bmesh.types.BMVert):v.co.z=-1
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
lm=mat('liquid',(0,0,0,1),.14,1,coat=1,spec=.6);nt=lm.node_tree;K=nt.links;N=nt.nodes;b=N['Principled BSDF']
fl=bpy.data.images.load(HERE+'/flat.png');ti=N.new('ShaderNodeTexImage');ti.image=fl;ti.extension='EXTEND'
at_=N.new('ShaderNodeAttribute');at_.attribute_name='luv';K.new(at_.outputs['Vector'],ti.inputs[0]);K.new(ti.outputs[0],b.inputs['Emission Color'])
liq=bmobj('liq',bm,lm);me=liq.data;V0=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',V0);V0=V0.reshape(-1,3);la=me.attributes.new('luv','FLOAT_VECTOR','POINT')
nzz=lambda sc,off:np.array([noise.noise(V((x*sc,y*sc,off))) for x,y,_ in V0],np.float32)   # broad, smooth waves only: small ones look like torn paper
n1,n2,n3,n4=nzz(.42,0),nzz(.42,7.3),nzz(.7,3.1),nzz(.7,9.9)
for n in(n1,n2,n3,n4):n/=np.abs(n).max()
top=PX*.42+.10
dist=np.hypot(V0[:,0]-ORG[0]*.5,V0[:,1]-ORG[1]*.5);dist/=dist.max()
FR=.34                                      # width of the rolling front, as a share of the way across
def melt(t):
    # one smooth front rolls outwards from the middle. ahead of it the chips stay dry, behind it they are fully covered
    p=min(1,max(0,(t-T_MELT)/(T_FLAT-T_MELT-.10)));q=1-(1-p)**1.5;live=1-p*p
    a=q*(1+FR)-dist+.07*n3*live;e=np.clip(a/FR,0,1);e=e*e*(3-2*e)
    lip=np.exp(-((a-.62*FR)/(.34*FR))**2)
    z=-.12+(top+.19)*e+live*((.20+.16*(1-p)**3)*lip+e*(.09*n1*math.cos(t*8)+.09*n2*math.sin(t*8)))
    ed=V0[:,2]<-.5;z=np.where(ed,-.2,z);c=V0.copy();c[:,2]=z;me.vertices.foreach_set('co',c.ravel())
    w=.05*np.clip(1.25-e*1.05,0,1)*live
    uv=np.stack([V0[:,0]/SZ+.5+w*(n3*math.cos(t*5)+n2),V0[:,1]/SZ+.5+w*(n4*math.sin(t*5+1)+n1),np.zeros(len(V0))],1).astype(np.float32);la.data.foreach_set('vector',uv.ravel())
    me.update();liq.hide_render=t<T_MELT-.02
# ---------- light and camera
world((.35,.5,1,1),.10)
lights=[area((-7,6,6),3,520,(.80,.88,1)),area((8,3,3.5),2,360,(.2,.42,1)),area((3,-8,4),2.5,200,(1,.72,.45)),area((0,1,11),5,120,(.7,.8,1))]
LE=[l.data.energy for l in lights]
FOV=30;cam=camera(FOV);ZF=SZ*s.render.resolution_y/FLATPX/(2*math.tan(math.radians(FOV/2)))+top+.07
cam.data.dof.use_dof=True
def cp(p,q,r,t):return p*(1-t)**2+q*2*t*(1-t)+r*t*t
def update(t):
    p=1-(1-P(t,-.05,T_FLAT-.08))**2.5
    if IN:c=cp(V((1.5,-3.2,.95)),V((.9,-5.6,6.2)),V((0,-.001,ZF)),p);g=cp(V((-.15,-.9,.1)),V((0,.1,.1)),V((0,0,top)),p);rl=L(.32,0,p)
    else:c=cp(V((-4.4,-1.6,1.25)),V((-5.6,2.6,7.5)),V((0,-.001,ZF)),p);g=cp(V((-1.7,-1.35,.1)),V((-.4,0,.1)),V((0,0,top)),p);rl=L(-.42,0,p)
    look(cam,c,g,rl);f=(V(c)-V(g)).length;cam.data.dof.focus_distance=f;cam.data.dof.aperture_fstop=L(.9,9,ioS(P(p,0,.8)))*1.0
Nf=round(END*FPS)
for f in range(Nf+2):
    t=f/FPS;update(t)
    for pth in('location','rotation_quaternion'):cam.keyframe_insert(pth,frame=f)
    cam.data.dof.keyframe_insert('focus_distance',frame=f);cam.data.dof.keyframe_insert('aperture_fstop',frame=f)
    R=(1.6 if IN else 1.4)+(L(0,15,iQ(P(t,0,1.5))) if IN else L(1.3,17,P(t,0,1.75)**1.7))
    for w in waves:keyval(w,f,R)
    dk=1-ioS(P(t,T_FLAT-.30,T_FLAT))
    near=ioS(P(t,T_MELT*.35,T_MELT*.9))   # the top light would haze the logo once the camera is overhead
    for l,e,far in zip(lights,LE,(.6,1,1,.12)):l.data.energy=e*dk*L(1,far,near);l.data.keyframe_insert('energy',frame=f)
    keyval(b.inputs['Coat Weight'],f,1-ioS(P(t,T_FLAT-.26,T_FLAT-.02)));keyval(b.inputs['Emission Strength'],f,L(.94,1,ioS(P(t,T_FLAT-.26,T_FLAT-.02))))
    keyval(b.inputs['Specular IOR Level'],f,.6*(1-ioS(P(t,T_FLAT-.26,T_FLAT-.02))))
def post(f):melt(f/FPS)
if mode=='stills':render(HERE+'/stills3d/'+which,[round(float(x)*60) for x in arg.split(',')],post,size=40)
else:render(HERE+'/frames3d/'+which,range(Nf) if mode=='all' else sorted({min(Nf-1,round(float(x)*60)) for x in arg.split(',')}),post,size=75)
