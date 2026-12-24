"""The made-up module, a gilded round sensor, as a stack of real parts in Blender. Every part hangs from an empty so shots can move it.
Radius 1, axis Z, face up. build(tex_dir) returns {part name: empty}, plus 'root'."""
import bpy, bmesh, math, os
import numpy as np
from mathutils import Matrix, Vector, Euler
sc=lambda:bpy.context.scene
def link(o): sc().collection.objects.link(o); return o
def empty(n,parent=None): o=link(bpy.data.objects.new(n,None)); o.parent=parent; return o

# ---------- materials ----------
class M:
    def __init__(s,n,base=(.5,.5,.5),rough=.4,metal=0.,**k):
        s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.set('Base Color',(*base,1)); s.set('Roughness',rough); s.set('Metallic',metal)
        for a,v in k.items(): s.set(a.replace('_',' '),v)
    def set(s,a,v): s.b.inputs[a].default_value=v
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
def turned(m,strength=.75):
    """lathe-turned metal: the highlight becomes two bright wedges that sweep round as the part turns"""
    tg=m.n('Tangent',direction_type='RADIAL',axis='Z'); m.l(tg.outputs[0],m.b.inputs['Tangent']); m.set('Anisotropic',strength)
    tc=m.n('TexCoord'); ln=m.n('VectorMath',operation='LENGTH'); sx=m.n('VectorMath',operation='MULTIPLY'); sx.inputs[1].default_value=(1,1,0); m.l(tc.outputs['Object'],sx.inputs[0]); m.l(sx.outputs[0],ln.inputs[0])
    nz=m.n('TexNoise',noise_dimensions='1D'); nz.inputs['Scale'].default_value=130; nz.inputs['Detail'].default_value=3; m.l(ln.outputs['Value'],nz.inputs['W'])
    mr=m.n('MapRange'); mr.inputs['To Min'].default_value=.26; mr.inputs['To Max'].default_value=.44; m.l(nz.outputs[0],mr.inputs[0]); m.l(mr.outputs[0],m.b.inputs['Roughness'])
    bp=m.n('Bump'); bp.inputs['Strength'].default_value=.05; bp.inputs['Distance'].default_value=.002; m.l(nz.outputs[0],bp.inputs['Height']); m.l(bp.outputs[0],m.b.inputs['Normal'])
def fine(m,scale=260,st=.12,d=.0012):
    tc=m.n('TexCoord'); nz=m.n('TexNoise'); nz.inputs['Scale'].default_value=scale; m.l(tc.outputs['Object'],nz.inputs['Vector']); bp=m.n('Bump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=d; m.l(nz.outputs[0],bp.inputs['Height']); m.l(bp.outputs[0],m.b.inputs['Normal'])
def mats(tex):
    G=(.80,.60,.32); d={}
    d['brass']=M('brass',G,.30,1); turned(d['brass'])
    d['brass2']=M('brass2',(.84,.65,.35),.24,1); fine(d['brass2'],90,.05)
    d['gold']=M('gold',(.95,.70,.28),.20,1)
    d['fan']=M('fan',(1.0,.66,.24),.40,1)
    d['blush']=M('blush',(.74,.50,.47),.38,.85); fine(d['blush'],320,.10)
    d['ceramic']=M('ceramic',(.80,.79,.76),.35,0); fine(d['ceramic'],200,.05)
    d['die']=M('die',(.045,.032,.020),.22,.6,Coat_Weight=.5)
    d['steel']=M('steel',(.62,.60,.57),.25,1)
    d['etch']=M('etch',(.86,.85,.82),.45,.3)
    d['ink']=M('ink',(.012,.010,.010),.5,0)
    d['green']=M('green',(.010,.16,.085),.32,.1,Coat_Weight=.6)
    d['copper']=M('copper',(.93,.52,.30),.22,1)
    g=M('glass',(1,1,1),.02,0,Transmission_Weight=1.,IOR=1.45); d['glass']=g
    lp=g.n('LightPath'); tb=g.n('BsdfTransparent'); mx=g.n('MixShader'); g.l(lp.outputs['Is Shadow Ray'],mx.inputs[0]); g.l(g.b.outputs[0],mx.inputs[1]); g.l(tb.outputs[0],mx.inputs[2]); g.l(mx.outputs[0],g.t.nodes['Material Output'].inputs[0])
    b=M('board',(.01,.06,.32),.33,0,Coat_Weight=.5); im=lambda f:bpy.data.images.load(os.path.join(tex,f)); tc=b.n('TexCoord'); mp=b.n('Mapping'); mp.inputs['Scale'].default_value=(1/1.48,1/1.48,1); mp.inputs['Location'].default_value=(.5,.5,0); b.l(tc.outputs['Object'],mp.inputs[0])
    def ti(f): x=b.n('TexImage',image=im(f),extension='CLIP'); x.image.colorspace_settings.name='Non-Color'; b.l(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    gd,tr,sk,hh=map(ti,('gold.png','trace.png','silk.png','height.png'))
    def mix(f,a,c,sock):
        x=b.n('Mix',data_type='RGBA'); b.l(f,x.inputs[0]); 
        if hasattr(a,'links'): b.l(a,x.inputs[6])
        else: x.inputs[6].default_value=(*a,1)
        x.inputs[7].default_value=(*c,1); return x.outputs[2]
    c=mix(tr,(.008,.045,.27),(.025,.13,.52),0); c=mix(gd,c,(.95,.68,.28),0); c=mix(sk,c,(.8,.84,.86),0); b.l(c,b.b.inputs['Base Color']); b.l(gd,b.b.inputs['Metallic'])
    bp=b.n('Bump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.003; b.l(hh,bp.inputs['Height']); b.l(bp.outputs[0],b.b.inputs['Normal']); d['board']=b
    return {k:v.m for k,v in d.items()}

# ---------- shapes ----------
def circ(r,cx=0,cy=0,n=96): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def arcbar(r0,r1,a0,a1,n=48,c=.02):
    """a bar bent round the middle, with small round corners"""
    o=[]; da0,da1=c/r0,c/r1
    def corner(r,a,sr,sa,flip):
        k=[]
        for i in range(7):
            q=i/6*math.pi/2; u,v=1-math.sin(q),1-math.cos(q); u,v=(v,u) if flip else (u,v); k.append(((r+sr*c*u),(a+sa*c/r*v)))
        return k
    pts=corner(r1,a0,-1,1,False)[::1]+[(r1,a0+da1+(a1-a0-2*da1)*i/n) for i in range(1,n)]+corner(r1,a1,-1,-1,True)[::1]
    pts+=corner(r0,a1,1,-1,False)+[(r0,a1-da0-(a1-a0-2*da0)*i/n) for i in range(1,n)]+corner(r0,a0,1,1,True)
    return [(r*math.cos(a),r*math.sin(a)) for r,a in pts]
def capsule(cx,cy,l,w,rot=0,n=16):
    p=[(l/2+w/2*math.cos(a),w/2*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,n)]+[(-l/2+w/2*math.cos(a),w/2*math.sin(a)) for a in np.linspace(math.pi/2,3*math.pi/2,n)]
    c,s=math.cos(rot),math.sin(rot); return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in p]
def plate(n,loops,z0,z1,bev,mat,parent):
    """flat part cut from sheet: first loop is the outline, the rest are holes; edges are rounded"""
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for lp in loops:
        s=cu.splines.new('POLY'); s.points.add(len(lp)-1); s.use_cyclic_u=True; s.points.foreach_set('co',np.array([(x,y,0,1) for x,y in lp],np.float32).ravel())
    cu.extrude=(z1-z0)/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=3; cu.offset=-bev
    o=link(bpy.data.objects.new(n,cu)); o.location.z=(z0+z1)/2; o.parent=parent; cu.materials.append(mat)
    return o
def mesh(n,bm,mat,parent,smooth=30):
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.append(mat); o=link(bpy.data.objects.new(n,me)); o.parent=parent
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(smooth))
    return o
def lathe(n,prof,mat,parent,seg=256):
    bm=bmesh.new(); vs=[]
    for i in range(seg):
        a=2*math.pi*i/seg; vs.append([bm.verts.new((r*math.cos(a),r*math.sin(a),z)) for r,z in prof])
    k=len(prof)
    for i in range(seg):
        for j in range(k): bm.faces.new((vs[i][j],vs[(i+1)%seg][j],vs[(i+1)%seg][(j+1)%k],vs[i][(j+1)%k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return mesh(n,bm,mat,parent)
def ringbars(n,bars,z0,z1,mat,parent):
    """many thin curved bars in one mesh: (r0,r1,a0,a1)"""
    bm=bmesh.new()
    for r0,r1,a0,a1 in bars:
        k=max(1,int(abs(a1-a0)/.05)); prev=None; first=None
        for i in range(k+1):
            a=a0+(a1-a0)*i/k; c,s=math.cos(a),math.sin(a); q=[bm.verts.new((r*c,r*s,z)) for r,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1))]
            if prev:
                for j in range(4): bm.faces.new((prev[j],q[j],q[(j+1)%4],prev[(j+1)%4]))
            else: bm.faces.new(q)
            prev=q
        bm.faces.new(prev[::-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return mesh(n,bm,mat,parent,0)
def label(s,size,z,loc,rot,mat,parent,curve=None):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0006
    cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Medium.otf',check_existing=True); o=link(bpy.data.objects.new('t',cu)); o.location=(*loc,z); o.rotation_euler=(0,0,rot); o.parent=parent; cu.materials.append(mat); return o
def screw(n,r,h,mat,parent,slot=6):
    """cap screw standing on z=0 with its shaft below"""
    e=empty(n,parent); bm=bmesh.new(); hr=r
    prof=[(hr*.55,h),(hr*.92,h),(hr,h-hr*.08),(hr,hr*.06),(hr*.94,0)]
    seg=40; rows=[[bm.verts.new((a*math.cos(2*math.pi*i/seg),a*math.sin(2*math.pi*i/seg),z)) for i in range(seg)] for a,z in prof]
    hx=[]
    for z in(h,h*.35):
        hx.append([bm.verts.new((hr*.5*math.cos(q)/math.cos(((q+math.pi/slot)%(2*math.pi/slot))-math.pi/slot)*.9,hr*.5*math.sin(q)/math.cos(((q+math.pi/slot)%(2*math.pi/slot))-math.pi/slot)*.9,z)) for q in[2*math.pi*i/seg for i in range(seg)]])
    rr=[hx[1],hx[0]]+rows
    for a,b in zip(rr,rr[1:]):
        for i in range(seg): bm.faces.new((a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]))
    bm.faces.new(hx[1]); sr=hr*.52; L=h*2.6; pts=[(sr,0)]; k=11
    for i in range(k): z=-L*(.12+.80*i/k); pts+=[(sr*.99,z),(sr*.82,z-L*.035)]
    pts+=[(sr*.7,-L)]; ro=[rows[-1]]+[[bm.verts.new((a*math.cos(2*math.pi*i/seg),a*math.sin(2*math.pi*i/seg),z)) for i in range(seg)] for a,z in pts]
    for a,b in zip(ro,ro[1:]):
        for i in range(seg): bm.faces.new((a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]))
    bm.faces.new(ro[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(n,bm,mat,e,40); return e
pol=lambda r,a:(r*math.cos(a),r*math.sin(a))
RIM=[math.radians(15+30*i) for i in range(12)]           # portholes through the rim
BOLT=[math.radians(45+90*i) for i in range(4)]           # four long bolts

def build(tex):
    m=mats(tex); P={}; root=P['root']=empty('root'); p=lambda n:P.setdefault(n,empty(n,root))
    # housing: floor plate, rim wall, back mark
    h=p('body'); holes=[circ(.040,*pol(.872,a),40) for a in RIM if min(abs((a-b+math.pi)%(2*math.pi)-math.pi) for b in BOLT)>.1]+[circ(.034,*pol(.872,a),32) for a in BOLT]
    pins=[circ(.011,*pol(r,a),16) for r,a in((.62,.3),(.62,1.2),(.55,2.2),(.66,2.9),(.60,3.6),(.52,4.4),(.66,5.2),(.5,5.9),(.70,.75),(.70,3.95))]
    f=plate('floor',[circ(.995,n=256)]+holes+pins,-.13,-.06,.012,m['brass'],h)
    r=plate('rim',[circ(1.0,n=256),circ(.762,n=256)]+holes,-.07,.11,.022,m['brass'],h)
    for a in RIM: 
        if min(abs((a-b+math.pi)%(2*math.pi)-math.pi) for b in BOLT)>.1: plate('eye',[circ(.052,*pol(.872,a),40),circ(.036,*pol(.872,a),40)],-.137,-.125,.003,m['gold'],h); plate('eye',[circ(.052,*pol(.872,a),40),circ(.036,*pol(.872,a),40)],.105,.117,.003,m['gold'],h)
    ringbars('step',[(.735,.765,0,2*math.pi)],-.06,.055,m['brass2'],h)
    plate('mark',[[(.115*math.cos(q),.115*math.sin(q)+.012-.62) for q in np.linspace(0,math.pi,48)]],-.1335,-.129,.0008,m['etch'],h)   # back mark, low on the plate near the edge: half a disc on the surface, two strokes going deeper
    for w,y in((.150,-.034),(.060,-.082)): plate('mark',[capsule(0,y-.62,w,.026)],-.1335,-.129,.0008,m['etch'],h)
    # board
    b=p('board'); plate('pcb',[circ(.735,n=256)]+[circ(.016,*pol(.69,a),20) for a in BOLT],.0,.028,.003,m['board'],b)
    ringbars('pins',[(.700+.0,.712,a-.006,a+.006) for a in np.linspace(0,2*math.pi,168,endpoint=False)],.028,.040,m['gold'],b)
    # coil: flat spiral of copper wire on a green disc, seen when the stack opens
    c=p('coil'); plate('coilbed',[circ(.30,n=128),circ(.03,n=32)],.034,.044,.003,m['green'],c); cu=bpy.data.curves.new('sp','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0042; cu.bevel_resolution=3; s=cu.splines.new('POLY'); T=21; q=np.linspace(0,1,T*90); rr=.065+.215*q; aa=q*T*2*math.pi; s.points.add(len(q)-1); s.points.foreach_set('co',np.stack([rr*np.cos(aa),rr*np.sin(aa),np.full(len(q),.047),np.ones(len(q))],1).astype(np.float32).ravel()); o=link(bpy.data.objects.new('sp',cu)); o.parent=c; cu.materials.append(m['copper'])
    # sensing cell: ceramic ring, dark die, gold fan of curved electrodes, one raised pellet
    d=p('cell'); plate('cer',[circ(.262,n=128),circ(.205,n=128)],.052,.098,.010,m['ceramic'],d); plate('die',[circ(.212,n=128)],.056,.072,.002,m['die'],d)
    bars=[]
    for k in range(30):
        r0=.040+.0052*k; u=k/29
        for j in range(8):
            a=j*math.pi/4; w=(.36*(1-u)**.8+.03) if j%2==0 else (.05+.31*u); bars.append((r0,r0+.0030,a-w,a+w))
    ringbars('elec',bars,.072,.0765,m['fan'],d); ringbars('edge',[(.196,.2015,0,2*math.pi)]+[(.196+.0,.204,a-.012,a+.012) for a in np.linspace(0,2*math.pi,72,endpoint=False)],.072,.079,m['gold'],d)
    ringbars('spk',[(.040,.193,a-.004/.1,a+.004/.1) for a in[math.pi/8+j*math.pi/4 for j in range(8)]],.072,.074,m['brass2'],d); plate('pellet',[circ(.030,n=8)],.074,.106,.0035,m['gold'],d)
    # blush cover ring with a long window, and the sapphire disc
    k=p('cover'); plate('blush',[circ(.452,n=192),circ(.272,n=128),arcbar(.325,.400,math.radians(-24),math.radians(24),20,.030)]+[circ(.017,*pol(.415,a),24) for a in[math.radians(q) for q in(60,120,180,240,300)]],.066,.112,.007,m['blush'],k); plate('win',[arcbar(.315,.41,math.radians(-26),math.radians(26),20,.03)],.050,.062,.002,m['green'],k); plate('chip',[arcbar(.335,.39,math.radians(-13),math.radians(13),12,.012)],.062,.078,.003,m['ink'],k)
    g=p('lens'); plate('sap',[circ(.268,n=128)],.114,.128,.004,m['glass'],g); lathe('bez',[(.262,.110),(.290,.110),(.290,.126),(.284,.132),(.268,.132),(.262,.126)],m['brass2'],g,160)
    # two arc clamps with the name
    for n,s in(('clampA',1),('clampB',-1)):
        q=p(n); a=s*math.pi/2; e=math.radians; plate('bar',[arcbar(.555,.665,a-e(44),a+e(44),48,.022)]+[circ(.017,*pol(.61,a+e(x)),20) for x in(-39,39)],.040,.078,.005,m['brass2'],q); plate('bar2',[arcbar(.490,.535,a-e(30),a+e(30),40,.012)],.040,.066,.004,m['brass2'],q)
        txt='FATHREL' if s>0 else 'MODEL 3'
        for i,ch in enumerate(txt):
            aa=a-s*(i-(len(txt)-1)/2)*.062 if s>0 else a+(i-(len(txt)-1)/2)*.062; label(ch,.052,.0785,pol(.61,aa),aa-math.pi/2 if s>0 else aa+math.pi/2,m['ink'],q)
    # screws: four long bolts, eight small ones
    P['bolts']=[]; P['small']=[]
    for a in BOLT: s=screw('bolt',.055,.060,m['brass2'],root); s.location=(*pol(.872,a),.112); P['bolts'].append(s)
    for n,s in((math.pi/2,1),(-math.pi/2,1)):
        for x in(-39,39): w=screw('small',.026,.020,m['steel'],root); w.location=(*pol(.61,n+math.radians(x)),.078); P['small'].append(w)
    for q in(60,120,240,300): w=screw('small',.024,.018,m['steel'],root); w.location=(*pol(.415,math.radians(q)),.112); P['small'].append(w)
    P['mat']=m; return P
