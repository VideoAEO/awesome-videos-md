"""The museum hall, the block numeral and the pictures on the walls. The numeral stands at the origin and faces -Y."""
from base import *
CELL=.205; COLS,ROWS,DEEP=14,20,5
WX,WY,WH=8.2,5.6,6.6     # half width, back wall, height
rng=np.random.default_rng(11)

def seven():
    """Set of filled cells (col,row) for a stepped 7. Row 0 is the floor."""
    c={(x,y) for y in (16,17,18,19) for x in range(COLS)}
    for y in range(16): x0=2+round(y*.44); c|={(x,y) for x in range(x0,x0+5)}
    return c
HOLE=(6,3)           # the loose block, low on the right of the foot
FOOT=(7*CELL-COLS*CELL/2,DEEP*CELL/2)      # x of the foot's right edge; half depth
def tints(n,m,seed):
    """Patchwork of rectangles in a handful of tangerine tints, as linear RGB."""
    r=np.random.default_rng(seed); g=np.zeros((n,m),int)
    for _ in range(int(n*m*.75)): w,h=r.choice([1,1,2,2,3],2); a,b=r.integers(0,n),r.integers(0,m); g[a:a+w,b:b+h]=r.integers(1,8)
    pal=np.array([(.90,.150,.006),(.93,.185,.010),(.80,.100,.004),(.95,.235,.018),(.68,.070,.003),(.88,.140,.006),(.96,.270,.030),(.84,.118,.005)]); return pal[g]*.86
def paint_mat():
    m=mat('paint',rough=.36,attr='Col',spec=.42); bump(m,240,.10,.002,3); return m
def cube_mesh(cells,col_of,name,m,b=.0028,parent=None):
    """Bevelled cubes joined in one mesh; col_of(cell,axis,side)->rgb per face, bevels take a lighter tint."""
    h=CELL/2; q=h-b; V=[];F=[];C=[]
    dirs=[(0,1),(0,-1),(1,1),(1,-1),(2,1),(2,-1)]; allc=set(cells)
    for (i,j,k) in cells:
        if all((i+a,j+bb,k+c) in allc for a,bb,c in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))): continue
        o=np.array([(i+.5)*CELL-COLS*CELL/2,(j+.5)*CELL-DEEP*CELL/2,(k+.5)*CELL]); idx={}; n0=len(V)
        for ax,sd in dirs:
            u,v=[(1,2),(2,0),(0,1)][ax]
            for su,sv in ((-1,-1),(1,-1),(1,1),(-1,1)):
                p=np.zeros(3); p[ax]=sd*h; p[u]=su*q; p[v]=sv*q; idx[(ax,sd,su,sv)]=len(V); V.append(o+p); C.append(col_of((i,j,k),ax,sd))
            f=[idx[(ax,sd,su,sv)] for su,sv in ((-1,-1),(1,-1),(1,1),(-1,1))]; F.append(f if sd>0 else f[::-1])
        # edge strips
        for ax in range(3):
            u,v=[(1,2),(2,0),(0,1)][ax]
            for su in (-1,1):
                for sv in (-1,1):
                    def g(a,s,sgn_ax,sgn_other):
                        uu,vv=[(1,2),(2,0),(0,1)][a]; d={ax:sgn_ax}; other=u if a==v else v; d[other]=sgn_other; return idx[(a,s,d[uu],d[vv])]
                    f=[g(u,su,-1,sv),g(u,su,1,sv),g(v,sv,1,su),g(v,sv,-1,su)]; F.append(f if su*sv<0 else f[::-1])
    return obj(name,V,F,m,False,parent,col=np.array(C)) if V else None
def numeral():
    """-> (root empty to tip over, loose block object). The root pivots on the bottom right edge of the foot."""
    m=paint_mat(); cells=seven(); root=bpy.data.objects.new('seven',None); bpy.context.collection.objects.link(root)
    fr,bk,sx,sz=tints(COLS,ROWS,3),tints(COLS,ROWS,4),tints(DEEP,ROWS,5),tints(COLS,DEEP,6)
    def col(c,ax,sd):
        i,j,k=c; return fr[i,k] if (ax==1 and sd<0) else bk[i,k] if ax==1 else sx[j,k] if ax==0 else sz[i,j]
    C=[(x,j,y) for x,y in cells for j in range(DEEP)]; loose={(HOLE[0],0,HOLE[1])}
    a=cube_mesh([c for c in C if c not in loose],col,'body',m,parent=root); light=np.array([.98,.40,.03])
    b=cube_mesh(list(loose),lambda c,ax,sd:light,'loose',m,parent=root)
    piv=Vector((FOOT[0],0,0)); 
    for o in (a,b): o.data.transform(Matrix.Translation(-piv))
    root.location=piv; dark=mat('hole',(.10,.010,.001),rough=.8); return root,b

# ---------------------------------------------------------------- pictures
def srgb(c): c=np.clip(c,0,1); return (np.where(c<=.0031308,12.92*c,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)*255).astype(np.uint8)
def floor_tex(px=4096,size=16.4):
    """Pale marble with grey-green bands, a checker border and an octagon inlay under the numeral. Covers x +-8.2, y -8.8..7.6 ."""
    from PIL import Image,ImageDraw,ImageFilter
    n=px; a=fbm(n,n,7,1,7); b=fbm(n,n,4,2,7); v=np.abs(fbm(n,n,5,3,7)-.5); vein=np.exp(-(v/.010)**2)*.8*np.clip(b*2.4-.6,0,1); base=np.array([.43,.42,.395])*(.55+.85*a[...,None]); pale=base*(1-vein[...,None]*np.array([.55,.52,.48]))
    d=np.abs(fbm(n,n,9,5,7)-.5); dv=np.exp(-(d/.010)**2)*np.clip(a*2-.6,0,1); dark=np.array([.028,.040,.036])*(.7+.8*b[...,None])+dv[...,None]*np.array([.34,.36,.33])*.8
    warm=np.array([.36,.27,.17])*(.7+.6*a[...,None])*(1-.4*vein[...,None])
    S=lambda m:m/size*n; X=lambda x:S(x+size/2); Y=lambda y:S(7.6-y)
    M=Image.new('L',(n,n),0); D=ImageDraw.Draw(M); W=Image.new('L',(n,n),0); E=ImageDraw.Draw(W)
    def octa(r,f,dr): dr.polygon([(X(r*math.cos(math.pi/8+k*math.pi/4)*1.0),Y(r*math.sin(math.pi/8+k*math.pi/4))) for k in range(8)],fill=f)
    for x in (-6.9,-4.6,4.6,6.9): D.rectangle((X(x-.16),0,X(x+.16),n),fill=255)
    for y in (4.6,-3.4,-6.2): D.rectangle((0,Y(y+.16),n,Y(y-.16)),fill=255)
    for x in (-5.75,5.75):
        for k in range(-9,8):
            y=k*1.15; r=.36; D.polygon([(X(x-r),Y(y)),(X(x),Y(y+r)),(X(x+r),Y(y)),(X(x),Y(y-r))],fill=255)
    octa(3.05,255,D); octa(2.86,0,D); octa(2.7,255,E); octa(2.45,0,E); octa(2.3,255,D); octa(2.22,0,D)
    m=np.asarray(M,np.float32)[...,None]/255; w=np.asarray(W,np.float32)[...,None]/255; c=pale*(1-m)+dark*m; c=c*(1-w)+warm*w
    J=Image.new('L',(n,n),0); D=ImageDraw.Draw(J)      # joints
    for k in range(-8,9): D.line((X(k*1.15+.575),0,X(k*1.15+.575),n),fill=130,width=2); D.line((0,Y(k*1.15),n,Y(k*1.15)),fill=130,width=2)
    c=c*(1-np.asarray(J,np.float32)[...,None]/255*.7); tone=.93+.14*rng.random((15,15)); 
    r=(.10+.16*fbm(n//4,n//4,22,8,5)); return srgb(c),(r*255).astype(np.uint8)

def frame(cx,cz,w,h,art,gold,y=WY,wall='back',tag=True,plate=None):
    """A carved gilt frame round art, hung on a wall. Returns its empty (rotate it to hang crooked)."""
    e=bpy.data.objects.new('pic',None); bpy.context.collection.objects.link(e); T=.11+.05*min(w,h)
    prof=[(0,.02),(.06,.055),(.16,.05),(.24,.085),(.40,.115),(.52,.10),(.60,.075),(.74,.12),(.88,.125),(.97,.09),(1,.0)]
    v=[];f=[]; N=len(prof); per=[]; seg=48
    for (x0,z0,x1,z1,mx,mz) in ((-1,-1,1,-1,0,-1),(1,-1,1,1,1,0),(1,1,-1,1,0,1),(-1,1,-1,-1,-1,0)):
        for i in range(seg):
            t=i/seg; per.append((mix(x0,x1,t),mix(z0,z1,t)))
    for q_,(px_,pz_) in enumerate(per):
        for u,d in prof:
            bumpy=(.012*abs(math.sin(q_*math.pi/3))*(1 if .3<u<.6 else 0)+.010*abs(math.sin(q_*math.pi/2+.5))*(1 if .7<u<.95 else 0))*T/.2; v.append((px_*(w/2+u*T),-(d*T/.2)-bumpy,pz_*(h/2+u*T)))
    n=len(per); f=[(i*N+k,((i+1)%n)*N+k,((i+1)%n)*N+k+1,i*N+k+1) for i in range(n) for k in range(N-1)]
    o=obj('frame',v,f,gold,True,e)
    c=obj('art',[(-w/2,-.02,-h/2),(w/2,-.02,-h/2),(w/2,-.02,h/2),(-w/2,-.02,h/2)],[(0,1,2,3)],art,parent=e,uv=[(0,0),(1,0),(1,1),(0,1)])
    if wall=='back': e.location=(cx,y-.03,cz)
    else: sd=1 if wall=='right' else -1; e.location=(sd*(WX-.03),cx,cz); e.rotation_euler=(0,0,math.radians(-90*sd))
    return e
def label(cx,cz,m,y=WY,wall='back'):
    if wall=='back': box('label',(cx-.09,y-.02,cz-.07),(cx+.09,y,cz+.07),m,.003)
    else: sd=1 if wall=='right' else -1; x=sd*WX; box('label',(min(x,x-sd*.02),cx-.09,cz-.07),(max(x,x-sd*.02),cx+.09,cz+.07),m,.003)

def column(x,y,dark,pale,gilt,h=WH,r=.30,ped=True):
    z=0
    if ped: box('ped',(x-.52,y-.52,0),(x+.52,y+.52,.92),dark,.015); box('cap',(x-.56,y-.56,.92),(x+.56,y+.56,1.0),pale,.02); z=1.0
    base=[(0,z),(r*1.62,z),(r*1.62,z+.10)]+[(r*1.42+.12*r*2*math.cos(a),z+.19+.09*math.sin(a)) for a in np.linspace(-1.5,1.5,9)]+[(r*1.22,z+.29),(r*1.12,z+.34)]+[(r*1.12+.10*r*2*math.cos(a),z+.41+.055*math.sin(a)) for a in np.linspace(-1.5,1.5,9)]+[(r*1.04,z+.49)]
    lathe('base',base,pale,64,(x,y,0)); lathe('shaft',[(r*1.0,z+.47,1),(r*.98,z+2,1),(r*.88,h-.55,1)],dark,160,(x,y,0),flute=20)
    lathe('capital',[(r*.88,h-.60),(r*1.05,h-.56),(r*.92,h-.5),(r*1.0,h-.36),(r*1.35,h-.16),(r*1.5,h-.10),(r*1.5,h)],gilt,48,(x,y,0))
def rope_post(x,y,brass):
    lathe('post',[(0,0),(.17,0),(.17,.02),(.10,.045),(.025,.07),(.022,.92),(.035,.93),(.04,.96),(.022,1.0),(.03,1.02),(.036,1.05),(.02,1.085),(0,1.09)],brass,40,(x,y,0))
def rope(a,b,m,sag=.28,z=.93):
    t=np.linspace(0,1,28); P=[(mix(a[0],b[0],k),mix(a[1],b[1],k),z-sag*4*k*(1-k)) for k in t]; obj('rope',*tube(P,[.022]*28,12),m,True)

def hall(pics,near=True,light=1.):
    """pics: dict of name -> sRGB array. Returns handles used by the shots."""
    H={}; ft,fr=floor_tex(); fm=imgmat('floor',ft,rough_arr=fr,spec=.5)
    s=8.2; obj('floor',[(-s,-8.8,0),(s,-8.8,0),(s,7.6,0),(-s,7.6,0)],[(0,1,2,3)],fm,uv=[(0,0),(1,0),(1,1),(0,1)])
    wall=mat('wall',(.185,.180,.165),rough=.85,spec=.2); bump(wall,55,.10,.004,5)
    dark=mat('dark',(.013,.019,.017),rough=.16,spec=.5); nt=dark.node_tree; tx=nt.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=2.6; tx.inputs['Detail'].default_value=9; tx.inputs['Distortion'].default_value=1.6; cr=nt.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements
    E[0].position=.485; E[0].color=(.011,.017,.015,1); E[1].position=.515; E[1].color=(.013,.020,.018,1); q=E.new(.50); q.color=(.20,.22,.20,1); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],tx.inputs['Vector']); nt.links.new(tx.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    pale=mat('pale',(.50,.45,.38),rough=.32); bump(pale,9,.06,.01,6); gilt=mat('gilt',(.62,.38,.14),1,.36); bump(gilt,38,.55,.02,5); brass=mat('brass',(.78,.53,.20),1,.18); white=mat('lab',(.75,.74,.70),rough=.6); rp=mat('rope',(.028,.075,.055),rough=.9,sheen=.6); wood=mat('wood',(.07,.035,.018),rough=.35)
    # back wall with an arched doorway in the middle
    aw,ah=1.45,3.55; y=WY; pts=[(-WX,0),(-aw,0),(-aw,ah)]+[(-aw*math.cos(a),ah+aw*math.sin(a)) for a in np.linspace(0,math.pi,33)[1:-1]]+[(aw,ah),(aw,0),(WX,0),(WX,WH),(-WX,WH)]
    top=ah+aw; arch=[(-aw*math.cos(a),ah+aw*math.sin(a)) for a in np.linspace(0,math.pi,33)]
    obj('bwL',[(-WX,y,0),(-aw,y,0),(-aw,y,WH),(-WX,y,WH)],[(0,1,2,3)],wall); obj('bwR',[(aw,y,0),(WX,y,0),(WX,y,WH),(aw,y,WH)],[(0,1,2,3)],wall)
    v=[(x,y,z) for x,z in arch]+[(x,y,WH) for x,z in arch]; n=len(arch); obj('bwT',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],wall)
    path=[(-aw,0),(-aw,1.6)]+arch+[(aw,1.6),(aw,0)]; m=len(path); 
    v=[(x,y-.0,z) for x,z in path]+[(x,y+.9,z) for x,z in path]; obj('jamb',v,[(i,m+i,m+i+1,i+1) for i in range(m-1)],pale,True)
    # moulding round the arch
    prof=[(0,0),(0,.10),(.07,.14),(.13,.10),(.22,.12),(.30,.05),(.30,0)]; v=[];c=np.array(path); K=len(prof)
    for i,(x,z) in enumerate(path):
        nx,nz=(np.sign(x),0) if z<=ah else (x/aw,(z-ah)/aw); v+=[(x+nx*u,y-d,z+nz*u) for u,d in prof]
    obj('mould',v,[(i*K+k,i*K+k+1,(i+1)*K+k+1,(i+1)*K+k) for i in range(m-1) for k in range(K-1)],pale,True)
    # room beyond
    far=mat('far',(.40,.38,.34),rough=.8); box('ff',(-3.2,y,-.1),(3.2,y+9,0),imgmat('ff',np.full((8,8,3),150,np.uint8),rough=.2)); box('fb',(-3.2,y+8.9,0),(3.2,y+9,5),far); box('fl',(-3.3,y+.9,0),(-3.2,y+9,5),far); box('fr',(3.2,y+.9,0),(3.3,y+9,5),far); box('fc',(-3.2,y+.9,5),(3.2,y+9,5.1),far)
    for x in (-2.0,2.0):
        for yy in (2.4,4.6,6.8): column(x,y+yy,pale,pale,pale,5,.2,False)
    area((0,y+5,4.8),(0,y+5,0),4,110*light,(1,.97,.92))
    # side walls
    for sd in (-1,1): obj('sw',[(sd*WX,-9,0),(sd*WX,y,0),(sd*WX,y,WH),(sd*WX,-9,WH)],[(0,1,2,3)],wall)
    obj('rear',[(-WX,-9,0),(WX,-9,0),(WX,-9,WH),(-WX,-9,WH)],[(0,1,2,3)],wall)
    def run(p,z0,z1,d,mt,b=.012):
        """a moulding along every wall, skipping the doorway"""
        for x0,x1 in ((-WX,-aw-.30),(aw+.30,WX)): box('r',(x0,y-d,z0),(x1,y+.01,z1),mt,b)
        for sd in (-1,1): a,bb=sorted((sd*WX,sd*(WX-d))); box('r',(a,-9,z0),(bb,y,z1),mt,b)
    run(0,0,.16,.10,pale); run(0,.16,.86,.05,dark,.004); run(0,.86,.96,.12,pale,.02); run(0,.96,1.0,.07,pale)
    run(0,WH-.75,WH-.62,.10,gilt,.02); run(0,WH-.62,WH-.1,.05,pale); run(0,WH-.16,WH,.34,pale,.05)
    obj('ceil',[(-WX,-9,WH),(WX,-9,WH),(WX,y,WH),(-WX,y,WH)],[(3,2,1,0)],mat('ceil',(.30,.28,.25),rough=.9))
    for x in (-2.35,2.35): column(x,y-.42,dark,pale,gilt,ped=False,r=.27)
    for x in (-WX+.45,WX-.45): column(x,y-.45,dark,pale,gilt,ped=False,r=.27)
    A={k:imgmat('art_'+k,a,rough=.34,coat=.25) for k,a in pics.items()}; H['pics']={}
    for k,(cx,cz,w,h,wa) in dict(storm=(-5.25,3.05,2.7,1.95,'back'),ruff=(3.55,2.85,.95,1.25,'back'),hat=(5.45,2.95,1.35,1.75,'back'),fish=(3.1,2.8,1.7,1.2,'left'),pearl=(-.2,2.9,1.2,1.55,'left'),moon=(3.0,2.9,2.1,1.5,'right'),duke=(-.4,2.9,1.25,1.65,'right')).items():
        if k in A: H['pics'][k]=frame(cx,cz,w,h,A[k],gilt,wall=wa)
    for x,z in ((-3.45,1.75),(4.35,1.75),(6.55,1.75)): label(x,z,white)
    for yy in (1.9,-1.3): label(yy,1.7,white,wall='left'); label(yy,1.7,white,wall='right')
    for sd in (-1,1):
        P=[(sd*1.9,4.35),(sd*3.9,4.35),(sd*5.9,4.35)]
        for p in P: rope_post(*p,brass)
        rope(P[0],P[1],rp); rope(P[1],P[2],rp)
    # light: a long soft skylight, warm wall washers, one key on the numeral
    H['sky']=area((0,-1.0,WH-.12),(0,-1.0,0),9,540*light,(1,.965,.91),sy=8)
    for x in (-5.2,4.6): area((x,y-2.2,WH-.35),(x,y,2.6),1.6,85*light,(1,.86,.66),sy=.4,spread=110)
    for yy in (1.4,): 
        for sd in (-1,1): area((sd*(WX-2.2),yy,WH-.35),(sd*WX,yy,2.6),3.0,80*light,(1,.86,.66),sy=.4,spread=110)
    H['key']=area((-3.6,-4.2,WH-.4),(0,0,1.8),1.3,240*light,(1,.95,.88),spread=75)
    H['mats']=dict(dark=dark,pale=pale,gilt=gilt,brass=brass); return H
