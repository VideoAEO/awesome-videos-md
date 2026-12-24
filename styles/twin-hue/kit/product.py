"""A made-up pocket projector ("Orrin") built from code: slab body, metal rail, knurled lens turret."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
FONT=os.environ.get("TH_FONT",ROOT+"/fonts/Manrope-600.ttf")
tau=math.tau

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------- materials ----------
FIN={"cobalt":dict(back=(.105,.215,.66),rail=(.12,.25,.78),edge=(.27,.43,1.0)),
     "lilac": dict(back=(.60,.285,.56),rail=(.60,.27,.53),edge=(1.0,.58,.90))}
def _mat(n):
    m=bpy.data.materials.get(n)
    if m: return m,None,None
    m=bpy.data.materials.new(n); m.use_nodes=True
    return m,m.node_tree,m.node_tree.nodes["Principled BSDF"]
def metal(n,col,rough,metallic=1.,grain=0.,brushed=False):
    m,nt,b=_mat(n)
    if nt is None: return m
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Metallic"].default_value=metallic
    b.inputs["Roughness"].default_value=rough
    if grain or brushed:
        N=nt.nodes; L=nt.links
        tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); no=N.new("ShaderNodeTexNoise"); bu=N.new("ShaderNodeBump")
        if brushed:
            L.new(tc.outputs["UV"],mp.inputs["Vector"]); mp.inputs["Scale"].default_value=(1.2,170,1); no.inputs["Scale"].default_value=2.2
            bu.inputs["Strength"].default_value=.10; bu.inputs["Distance"].default_value=.004
            rr=N.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value=rough-.07; rr.inputs["To Max"].default_value=rough+.10
            L.new(no.outputs["Fac"],rr.inputs["Value"]); L.new(rr.outputs["Result"],b.inputs["Roughness"])
        else:
            L.new(tc.outputs["Object"],mp.inputs["Vector"]); no.inputs["Scale"].default_value=700; no.inputs["Detail"].default_value=0
            bu.inputs["Strength"].default_value=grain; bu.inputs["Distance"].default_value=.0004
        L.new(mp.outputs["Vector"],no.inputs["Vector"]); L.new(no.outputs["Fac"],bu.inputs["Height"]); L.new(bu.outputs["Normal"],b.inputs["Normal"])
    return m
def black(n,rough=.08,col=.004,coat=0):
    m,nt,b=_mat(n)
    if nt is None: return m
    b.inputs["Base Color"].default_value=(col,col,col*1.15,1); b.inputs["Roughness"].default_value=rough
    b.inputs["Specular IOR Level"].default_value=0 if n in("hole","gap") else .45
    return m
def coated(n,col,base=.05,ior=1.55):
    """lens element: clear, with a coloured coating that only shows in reflections"""
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    o=N.new("ShaderNodeOutputMaterial"); mix=N.new("ShaderNodeMixShader"); tr=N.new("ShaderNodeBsdfTransparent"); gl=N.new("ShaderNodeBsdfGlossy")
    fr=N.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value=ior; ad=N.new("ShaderNodeMath"); ad.inputs[1].default_value=base
    gl.inputs["Color"].default_value=(*col,1); gl.inputs["Roughness"].default_value=.015; tr.inputs["Color"].default_value=(.93,.95,1,1)
    L.new(fr.outputs[0],ad.inputs[0]); L.new(ad.outputs[0],mix.inputs[0]); L.new(tr.outputs[0],mix.inputs[1]); L.new(gl.outputs[0],mix.inputs[2]); L.new(mix.outputs[0],o.inputs[0])
    return m
def lamp_mat(n):
    """emission whose power is the object's colour alpha, so it can be keyed per object"""
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    o=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); oi=N.new("ShaderNodeObjectInfo")
    L.new(oi.outputs["Color"],e.inputs["Color"]); L.new(oi.outputs["Alpha"],e.inputs["Strength"]); L.new(e.outputs[0],o.inputs[0])
    return m

# ---------- geometry ----------
def add(name,bm,mats,parent=None,angle=28):
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(angle))
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    if parent: ob.parent=parent
    return ob
def rrect(w,h,r,n=40,k=2.35):
    """rounded rectangle with soft (superellipse) corners -> points, normals"""
    P=[];hx,hy=w/2-r,h/2-r
    for q,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for i in range(n+1):
            a=(q+i/n)*math.pi/2; c,s=math.cos(a),math.sin(a)
            x=math.copysign(abs(c)**(2/k),c)*r if abs(c)>1e-9 else 0; y=math.copysign(abs(s)**(2/k),s)*r if abs(s)>1e-9 else 0
            P.append((sx*hx+x,sy*hy+y))
    m=len(P);Nn=[]
    for i in range(m):
        a,b=P[i-1],P[(i+1)%m]; t=Vector((b[0]-a[0],b[1]-a[1])).normalized(); Nn.append((t.y,-t.x))
    return P,Nn
def loft(P,Nn,prof,matidx,cap_top=None,cap_bot=None):
    """prof: [(inset,z)] ; matidx: per segment"""
    bm=bmesh.new(); uv=bm.loops.layers.uv.new(); rings=[]; m=len(P)
    per=[0]
    for i in range(m): a,b=P[i],P[(i+1)%m]; per.append(per[-1]+math.dist(a,b))
    for ins,z in prof: rings.append([bm.verts.new((p[0]-n[0]*ins,p[1]-n[1]*ins,z)) for p,n in zip(P,Nn)])
    for j in range(len(rings)-1):
        for i in range(m):
            k=(i+1)%m; f=bm.faces.new((rings[j][i],rings[j][k],rings[j+1][k],rings[j+1][i])); f.material_index=matidx[j]
            for l,(u,v) in zip(f.loops,((per[i],prof[j][1]),(per[i+1],prof[j][1]),(per[i+1],prof[j+1][1]),(per[i],prof[j+1][1]))): l[uv].uv=(u,v)
    if cap_top is not None: f=bm.faces.new(rings[-1]); f.material_index=cap_top
    if cap_bot is not None: f=bm.faces.new(rings[0][::-1]); f.material_index=cap_bot
    return bm
def lathe(prof,matidx,n=160,centre=(0,0),z0=0):
    bm=bmesh.new(); rings=[]
    for r,z in prof:
        rings.append([bm.verts.new((centre[0],centre[1],z0+z))] if r<1e-6 else [bm.verts.new((centre[0]+r*math.cos(tau*i/n),centre[1]+r*math.sin(tau*i/n),z0+z)) for i in range(n)])
    for j in range(len(rings)-1):
        a,b=rings[j],rings[j+1]
        for i in range(n):
            k=(i+1)%n
            if len(b)==1: f=bm.faces.new((a[i],a[k],b[0]))
            elif len(a)==1: f=bm.faces.new((a[0],b[k],b[i]))
            else: f=bm.faces.new((a[i],a[k],b[k],b[i]))
            f.material_index=matidx[j] if isinstance(matidx,(list,tuple)) else matidx
    return bm
def arc(cx,cz,r,a0,a1,n=7):
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def dome(R,sag,z,n=14):
    rad=(R*R+sag*sag)/(2*sag); th=math.asin(R/rad)
    return [(rad*math.sin(th*(1-i/n)),z+rad*math.cos(th*(1-i/n))-(rad-sag)) for i in range(n+1)]
def text(s,size,mat,parent,loc,rot=0,depth=.0004,align="CENTER"):
    c=bpy.data.curves.new("t",'FONT'); c.body=s; c.size=size; c.extrude=depth; c.align_x=align; c.align_y='CENTER'
    c.font=bpy.data.fonts.get("Manrope-600.ttf") or bpy.data.fonts.load(FONT,check_existing=True); c.resolution_u=8
    c.materials.append(mat); o=bpy.data.objects.new("t",c); bpy.context.scene.collection.objects.link(o); o.parent=parent
    o.location=loc; o.rotation_euler=(0,0,rot); return o
from PIL import ImageFont
def ring_text(s,size,R,mid,mat,parent,centre,z,track=1.12):
    """letters set round a circle, reading left to right along the bottom"""
    f=ImageFont.truetype(FONT,200); adv=[f.getlength(ch)/200*size*track*.74/.74 for ch in s]; tot=sum(adv); x=-tot/2
    for ch,w in zip(s,adv):
        a=math.radians(mid)+(x+w/2)/R; x+=w
        if ch!=" ": text(ch,size,mat,parent,(centre[0]+R*math.cos(a),centre[1]+R*math.sin(a),z),rot=a+math.pi/2)

W,H,D=2.0,2.86,.40
TC=(0,.44); TR=.80; TH=.21
BIG=(-.13,.10,.47); SM=[(.50,.29,.155),(.555,-.10,.115)]
ZT=D/2+TH

def lens(root,fin,c,R,big=False):
    x,y=c; z=ZT; e=metal(fin+"-edge",FIN[fin]["edge"],.10); bg=black("glassblack",.05); bf=black("baffle",.38,.010); bfs=black("baffle-edge",.16,.03)
    s=R/.47
    pr=[(R+.012,.0),(R+.010,.010),(R+.002,.013),(R-.006,.010),(R-.008,-.004)]
    add("rim",lathe(pr,0,200,(x,y),z),e,root)
    in_r=.60*R
    prof=[(R-.008,-.004),(in_r+.012*s,-.004),(in_r,-.012*s)]; mi=[0,2]
    r=in_r; zz=-.012*s
    steps=5 if big else 3
    for i in range(steps):
        prof+=[(r-.004*s,zz-.040*s),(r-.026*s,zz-.044*s)]; mi+=[1,2]; r-=.026*s; zz-=.044*s
    prof+=[(r-.01*s,-.42*s if big else -.24*s),(0,-.42*s if big else -.24*s)]; mi+=[1,1]
    add("well",lathe(prof,mi,200,(x,y),z),[bg,bf,bfs],root,angle=20)
    # stacked elements, each with its own coating colour
    add("e1",lathe(dome(in_r-.004*s,.055*s,-.052*s),0,120,(x,y),z),coated("coatA",(.40,.62,1.0),.015),root)
    add("e2",lathe(dome(in_r-.07*s,.075*s,-.19*s),0,120,(x,y),z),coated("coatB",(.62,.45,1.0),.04),root)
    add("e3",lathe(dome(in_r-.12*s,-.05*s,-.23*s) if False else dome(in_r-.12*s,.09*s,-.31*s),0,120,(x,y),z),coated("coatC",(.35,.95,.95),.05),root)
    if big:
        bm=bmesh.new(); rh=.085*s; o=[bm.verts.new((x+.16*s*math.cos(tau*i/7+.2),y+.16*s*math.sin(tau*i/7+.2),z-.335*s)) for i in range(7)]; q=[bm.verts.new((x+rh*math.cos(tau*i/7+.75),y+rh*math.sin(tau*i/7+.75),z-.35*s-.006*(i%2))) for i in range(7)]
        for i in range(7): bm.faces.new((o[i],o[(i+1)%7],q[(i+1)%7],q[i])).material_index=0
        ir=add("iris",bm,black("iris",.22,.05),root,angle=1)
        for zz,rr in ((-.07,.262),(-.115,.235),(-.16,.208)): add("ringlet",lathe([(rr*s,zz*s),((rr-.004)*s,(zz+.003)*s),((rr-.008)*s,zz*s)],0,160,(x,y),z),metal("ringlet",(.35,.42,.6),.18),root)
        l=add("lamp",lathe([(in_r-.10*s,-.40*s),(0,-.40*s)],0,64,(x,y),z),lamp_mat("lampM"),root); l.color=(1,.93,.80,0); return l

def product(fin="cobalt",name="orrin"):
    F=FIN[fin]; root=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(root)
    back=metal(fin+"-back",F["back"],.40,.92,grain=.35); rail=metal(fin+"-rail",F["rail"],.27,brushed=True); edge=metal(fin+"-edge",F["edge"],.10)
    top=metal(fin+"-top",tuple(min(1,c*1.12) for c in F["back"]),.30,.96,grain=.25); gap=black("gap",.6,.002)
    P,Nn=rrect(W,H,.46); h=D/2; c=.052
    half=[(.046,h-.004),(.046,h-.018),(.040,h-.018),(.038,h)]           # groove round the back plate, then the polished lip
    lip=[(c-c*math.sin(math.radians(a))*1.0 if False else .038-(.038)*math.sin(math.radians(a)),h-.075*(1-math.cos(math.radians(a)))) for a in range(15,91,15)]
    up=half+lip                                                          # from top centre outwards
    prof=[(i,-z) for i,z in up]+[(0,-.045),(.006,-.041),(.006,-.033),(0,-.029)]+[(i,z) for i,z in reversed(up)]
    side=[(.010*(z/(h-.075))**2,z) for z in [-(h-.075)+i*(h-.12)/7 for i in range(1,7)]]
    nseg=len(prof)-1; mi=[]
    for j in range(nseg):
        z=(prof[j][1]+prof[j+1][1])/2; ins=(prof[j][0]+prof[j+1][0])/2
        mi.append(2 if ins>.0385 else (1 if ins>.024 else 0))
    bm=loft(P,Nn,prof,mi,cap_top=None,cap_bot=4)
    ring=[v for v in bm.verts if abs(v.co.z-(h-.004))<1e-6]; ring=ring[-len(P):] if len(ring)>len(P) else ring; rs=set(ring)
    es=[e for e in bm.edges if e.verts[0] in rs and e.verts[1] in rs]
    hv=[bm.verts.new((TC[0]+(TR-.08)*math.cos(tau*i/160),TC[1]+(TR-.08)*math.sin(tau*i/160),h-.004)) for i in range(160)]
    es+=[bm.edges.new((hv[i],hv[(i+1)%160])) for i in range(160)]
    for f in bmesh.ops.triangle_fill(bm,edges=es,use_beauty=True,use_dissolve=False,normal=(0,0,1))["geom"]:
        if isinstance(f,bmesh.types.BMFace): f.material_index=3; f.normal_update(); (f.normal.z<0) and f.normal_flip()
    add(name+"-body",bm,[rail,edge,gap,back,black("front",.12,.012)],root,angle=22)
    # turret: skirt, knurled ring, polished chamfer, satin top with holes
    n=720; prof=[(TR+.035,h-.004),(TR+.030,h+.012),(TR+.004,h+.026),(TR-.012,h+.030),(TR-.012,h+.044)]
    add("skirt",lathe(prof,[0,1,0,2],240,TC),[top,edge,gap],root,angle=20)
    bm=bmesh.new(); rings=[]; teeth=120
    def kn(z,amp):
        out=[]
        for i in range(teeth*8):
            a=tau*i/(teeth*8); f=abs(((i/8)%1)*2-1); out.append(bm.verts.new((TC[0]+(TR+.004-amp*f**1.6)*math.cos(a),TC[1]+(TR+.004-amp*f**1.6)*math.sin(a),z)))
        return out
    for z,amp in ((h+.044,.0),(h+.050,.018),(h+.132,.018),(h+.138,.0)): rings.append(kn(z,amp))
    m=teeth*8
    for j in range(3):
        for i in range(m): bm.faces.new((rings[j][i],rings[j][(i+1)%m],rings[j+1][(i+1)%m],rings[j+1][i]))
    add("knurl",bm,rail,root,angle=35)
    rt=TR-.045
    prof=[(TR+.004,h+.138),(TR+.004,h+.150),(TR-.006,h+.158),(rt+.006,ZT-.002),(rt,ZT)]
    add("chamfer",lathe(prof,[0,1,1,1],280,TC),[rail,edge],root,angle=14)
    bm=bmesh.new(); es=[]
    def loop(cx,cy,r,nn):
        v=[bm.verts.new((cx+r*math.cos(tau*i/nn),cy+r*math.sin(tau*i/nn),ZT)) for i in range(nn)]
        for i in range(nn): es.append(bm.edges.new((v[i],v[(i+1)%nn])))
    loop(TC[0],TC[1],rt,280); lens_c=[]
    for lx,ly,r in [BIG]+SM: loop(TC[0]+lx,TC[1]+ly,r+.012,200); lens_c.append(((TC[0]+lx,TC[1]+ly),r))
    bmesh.ops.triangle_fill(bm,edges=es,use_beauty=True,use_dissolve=False,normal=(0,0,1))
    for f in bm.faces:
        if f.normal.z<0: f.normal_flip()
    add("top",bm,top,root)
    lampo=lens(root,fin,*lens_c[0],big=True)
    for c_,r_ in lens_c[1:]: lens(root,fin,c_,r_)
    # inlaid words, polished so they flip from bright to dark as the light moves
    ink=metal("inlay",(.92,.94,1.0),.07)
    ring_text("ORRIN",.105,.672,-86,ink,root,TC,ZT+.0005,1.22)
    ring_text("400  LUMENS",.042,.672,-47,ink,root,TC,ZT+.0005,1.12)
    # speaker dots, status pill, side key
    bm=bmesh.new()
    for r in range(4):
        for q in range(11):
            x=(q-5)*.072+(.036 if r%2 else 0)-.018; y=-.98-r*.062
            bmesh.ops.create_circle(bm,cap_ends=True,radius=.0155,segments=24,matrix=Matrix.Translation((x,y,h-.0037)))
    add("dots",bm,black("hole",.5,.002),root)
    P2,N2=rrect(.055,.20,.0262,12,2); bm=loft(P2,N2,[(0,h-.004),(0,h+.003),(.005,h+.006)],[0,0],cap_top=1)
    pill=metal("pill",(1,.93,.80),.35,0); o=add("pill",bm,[edge,pill],root); o.location=(.74,-1.02,0)
    P3,N3=rrect(.62,.115,.057,14,2); bm=loft(P3,N3,[(0,0),(0,.016),(.004,.021),(.012,.024)],[2,1,1],cap_top=0)
    k=add("key",bm,[rail,edge,gap],root,angle=20); k.location=(W/2-.004,-.05,.055); k.rotation_euler=(math.pi/2,0,math.pi/2)
    root["lamp"]=lampo.name
    return root,lampo
