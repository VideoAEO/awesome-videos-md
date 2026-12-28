"""The real-looking night: a wooden figure wide awake in a dim bedroom. Normal perspective camera, low light."""
import sys; from clay import *; from mathutils import Vector,Euler
def bsdf(name,col,rough=.5,**k):
    M=bpy.data.materials.new(name); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(col),1); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return M
def texmat(name,arr,rough,rep=(1,1),bump=0,coord='UV'):
    M=bsdf(name,'#888888',rough); N=M.node_tree.nodes; L=M.node_tree.links; h,w=arr.shape[:2]; im=bpy.data.images.new(name,w,h); px=np.ones((h,w,4),np.float32); px[...,:3]=arr; im.pixels.foreach_set(px.ravel()); im.pack()
    t=N.new('ShaderNodeTexImage'); t.image=im; mp=N.new('ShaderNodeMapping'); tc=N.new('ShaderNodeTexCoord'); mp.inputs['Scale'].default_value=(*rep,1); L.new(tc.outputs[coord],mp.inputs[0]); L.new(mp.outputs[0],t.inputs[0]); L.new(t.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    if bump: b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.01; L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
    return M
def obj(me,ma,loc=(0,0,0),par=None,rot=(0,0,0),sc=(1,1,1)):
    o=bpy.data.objects.new('n',me); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=sc; o.parent=par
    if ma: me.materials.clear(); me.materials.append(ma)
    return o
def grid(nu,nv,fn,uv=True):
    V=np.array([fn(i/(nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)],np.float32); I=np.arange(nu*nv).reshape(nv,nu); F=np.c_[I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel()]; me=_m(V,F)
    l=me.uv_layers.new(); uvs=np.array([(i/(nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)],np.float32)[F.ravel()]; l.data.foreach_set('uv',uvs.ravel()); return me
from clay import _mesh
_m=lambda V,F:_mesh(V,F,'g')
def lathe(prof,n=40,flat=1.):
    P=spline(prof,8,False); m=len(P); return grid(n+1,m,lambda u,v:(P[round(v*(m-1))][0]*math.cos(u*2*math.pi),P[round(v*(m-1))][0]*math.sin(u*2*math.pi)*flat,P[round(v*(m-1))][1]))
def rbox(x,y,z,b=.03):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(x,y,z); bpy.ops.object.transform_apply(scale=True); m=o.modifiers.new('b','BEVEL'); m.width=b; m.segments=4; bpy.ops.object.modifier_apply(modifier='b'); me=o.data; bpy.data.objects.remove(o); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); return me
def empty(loc,par=None): o=bpy.data.objects.new('e',None); S.collection.objects.link(o); o.location=loc; o.parent=par; return o
R={}
def build(w,h,spp):
    setup(w,h,spp)
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    S.cycles.adaptive_threshold=.08; W=S.world.node_tree.nodes['Background']; W.inputs[0].default_value=(.10,.16,.34,1); W.inputs[1].default_value=.10
    # wood: long grain
    n=512; g=vnoise((n,n*2),90,1)[:, :n]*1.; yy,xx=np.mgrid[0:n,0:n]/n; gr=.5+.5*np.sin((yy*16+g*5+.25*np.sin(xx*6))*2*np.pi); gr=.62+.22*gr+vnoise((n,n),3,2)*.12
    wood=np.stack([gr*c for c in(1.0,.74,.46)],2); WD=texmat('wood',np.clip(wood,0,1),.38,(1,1)); DK=texmat('dark',np.clip(wood*np.array([.42,.33,.30]),0,1),.35,(2,1))
    # wallpaper: rows of small leaves on deep green
    wp=np.zeros((512,512,3),np.float32)+np.array([.055,.115,.10]); im=np.zeros((512,512),np.uint8)
    for cx,cy in((128,128),(384,384)):
        for a in range(0,360,45): q=math.radians(a); cv2.ellipse(im,(int(cx+62*math.cos(q)),int(cy+62*math.sin(q))),(44,15),a,0,360,190 if a%90 else 255,-1,cv2.LINE_AA)
        cv2.circle(im,(cx,cy),13,255,-1,cv2.LINE_AA)
    for cx,cy in((128,384),(384,128)): cv2.circle(im,(cx,cy),30,150,5,cv2.LINE_AA); cv2.circle(im,(cx,cy),10,220,-1,cv2.LINE_AA)
    wp+=(im/255.)[...,None]*np.array([.20,.21,.10]); WP=texmat('wall',np.clip(wp,0,1),.7,(9,6))
    obj(grid(2,2,lambda u,v:(-6+12*u,2.2,-1+7*v)),WP); obj(grid(2,2,lambda u,v:(-6+12*u,-5+8*v,-1)),bsdf('floor','#2a1c14',.5))
    # headboard, mattress, pillow
    obj(rbox(3.7,.16,1.7,.07),DK,(-.45,1.75,1.05)); LN=bsdf('linen','#D9D6CC',.85,Sheen_Weight=.4); obj(rbox(3.5,4.4,.5,.16),LN,(-.45,-.4,.25))
    def pil(u,v):
        a,b=2*u-1,2*v-1; e=(1-a**4)*(1-b**4); return (a*.98*(1-.06*b*b),b*.55*(1-.05*a*a),.34*max(0,e)**.55*(1+.10*math.sin(a*9+b*4)*.6))
    ph=grid(60,40,pil); obj(ph,LN,(-1.35,1.3,1.02),rot=(1.15,.05,.06)); obj(ph.copy(),LN,(.45,1.32,.98),rot=(1.05,-.05,-.08))
    # duvet with folds, tucked round the figure's waist
    fn=vnoise((200,200),46,3)*1.0+vnoise((200,200),20,5)*.42
    ridge=cv2.GaussianBlur((.17*(1-np.abs(np.clip(fn*2.6,-1,1)))**2).astype(np.float32),(0,0),2.2)
    def duv(u,v):
        x=-2.35+3.8*u; y=-2.9+3.65*v; leg=.36*math.exp(-((x+.42)/.55)**2)*(1 if y<.1 else max(0,1-(y-.1)/.9)); r=float(cv2.getRectSubPix(ridge,(1,1),(u*199,v*199))[0,0]); edge=max(0,abs(x+.45)-1.72); z=.58+leg+r-edge*3.2+(.07 if v>.95 else 0); return (x,y,z)
    obj(grid(220,220,duv),texmat('duvet',np.clip(np.stack([np.where((np.arange(512)//32)%4==0,1,.0)[None,:].repeat(512,0)*c+(1-np.where((np.arange(512)//32)%4==0,1,.0)[None,:].repeat(512,0))*d for c,d in((.62,.30),(.42,.34),(.10,.47))],2),0,1),.88,(4,4)))
    # wooden figure
    J={}; J['hip']=empty((-.42,.62,.72)); tor=J['hip']
    obj(lathe([(0,0),(.17,.02),(.2,.14),(.15,.28),(0,.3)],flat=.8),WD,(0,0,-.05),tor); J['chest']=empty((0,0,.26),tor); ch=J['chest']
    obj(lathe([(0,0),(.17,.03),(.27,.25),(.33,.48),(.27,.62),(.10,.68),(0,.68)],flat=.66),WD,(0,0,0),ch); J['neck']=empty((0,0,.70),ch); nk=J['neck']
    obj(lathe([(0,-.05),(.085,-.03),(.075,.05),(.085,.14),(0,.16)]),WD,(0,0,0),nk); J['head']=empty((0,0,.15),nk); J['head'].scale=(1.14,)*3; hd=J['head']
    obj(lathe([(0,-.02),(.10,.0),(.20,.16),(.255,.36),(.22,.54),(.11,.64),(0,.66)],56,1.02),WD,(0,-.01,0),hd)
    PIN=bsdf('pin','#0c0c10',.08,Coat_Weight=1.)
    for q in(-1,1): obj(lathe([(0,-.032),(.024,-.02),(.032,0),(.024,.02),(0,.032)]),PIN,(q*.088,-.243,.345),hd)
    obj(rbox(.075,.012,.012,.005),PIN,(0,-.192,.175),hd,(.25,0,0))
    KN=bsdf('knit','#D99A12',.9,Sheen_Weight=.6)
    CP=spline([(0,.42),(.0,.58),(.03,.74),(.16,.84),(.30,.74),(.37,.56),(.38,.44)],12,False); CT=np.gradient(CP,axis=0); CT/=np.linalg.norm(CT,axis=1)[:,None]
    def cap(u,v):
        i=round(v*(len(CP)-1)); c,t=CP[i],CT[i]; a=u*2*math.pi; r=(.275*(1-v)**.62+.028)*(1+.022*math.sin(a*26))*(1+.03*math.sin(v*17)); return (c[0]+r*math.cos(a)*t[1],r*math.sin(a),c[1]-r*math.cos(a)*t[0])
    obj(grid(140,73,cap),KN,(0,-.01,0),hd,(0,-.10,0)); obj(lathe([(.25,0),(.30,.015),(.305,.06),(.25,.08)],60),KN,(0,-.01,.41),hd,(0,-.08,0)); obj(lathe([(0,-.08),(.07,-.04),(.075,.03),(0,.08)]),LN,(.38,0,.38),hd)
    ball=lathe([(0,-.075),(.055,-.05),(.075,0),(.055,.05),(0,.075)])
    for s,nm in((-1,'L'),(1,'R')):
        sh=empty((s*.36,0,.52),ch); J['sh'+nm]=sh; obj(ball.copy(),WD,(0,0,0),sh); obj(lathe([(0,-.5),(.055,-.48),(.075,-.25),(.065,-.06),(0,-.04)]),WD,(0,0,0),sh); el=empty((0,0,-.55),sh); J['el'+nm]=el
        obj(ball.copy(),WD,(0,0,0),el,sc=(.85,)*3); obj(lathe([(0,-.46),(.04,-.44),(.065,-.2),(.055,-.05),(0,-.04)]),WD,(0,0,0),el); hn=empty((0,0,-.5),el); J['hn'+nm]=hn
        obj(ball.copy(),WD,(0,0,0),hn,sc=(.62,)*3); obj(rbox(.05,.13,.14,.022),WD,(0,0,-.10),hn)
        for i in range(4): obj(rbox(.036,.029,.13,.013),WD,(-s*.03,-.049+i*.033,-.215),hn,(0,s*.5,0))
        obj(rbox(.036,.034,.10,.013),WD,(-s*.01,-.085,-.12),hn,(-.6,0,0))
    MG=bsdf('mug','#C22A20',.18,Coat_Weight=.6); mg=empty((-.13,0,-.17),J['hnR']); J['mug']=mg; obj(lathe([(0,-.13),(.105,-.13),(.12,-.1),(.12,.12),(.112,.135),(.104,.12),(.10,-.09),(0,-.1)],48),MG,(0,0,0),mg)
    obj(lathe([(0,.085),(.1035,.085)]),bsdf('cof','#1d0d06',.08),(0,0,0),mg)
    # table, clock, lamp
    obj(rbox(1.25,.95,.09,.03),DK,(2.1,1.05,.82)); obj(rbox(1.1,.8,.8,.02),DK,(2.1,1.08,.38)); obj(lathe([(0,0),(.05,.01),(.05,.03),(0,.04)]),bsdf('brass','#B8862f',.25,Metallic=1.),(2.1,.64,.5),rot=(1.57,0,0))
    cl=empty((1.93,.72,1.04)); cl.rotation_euler=(-.10,0,-.24); obj(rbox(.72,.24,.34,.07),bsdf('clk','#15151a',.28),(0,0,0),cl); obj(rbox(.62,.02,.24,.01),bsdf('scr','#070203',.12),(0,-.118,0),cl); J['clock']=cl
    RD=bsdf('led','#ff2a14',.4,Emission_Strength=7.); RD.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.07,.03,1); R['RD']=RD
    SH=bsdf('shade','#C9B48A',.9); obj(lathe([(.13,.92),(.17,.80),(.27,.52)],48),SH,(2.45,1.25,.86)); obj(lathe([(0,0),(.13,.01),(.12,.05),(.03,.1),(.025,.5),(0,.52)]),bsdf('br2','#8d6a2c',.3,Metallic=1.),(2.45,1.25,.86))
    # light: cold moon from the left, red clock glow, faint warm fill
    def area(loc,to,size,p,col):
        l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=p; l.color=col; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-4.2,-2.4,4.2),(-.3,.6,1.1),1.0,250,(.62,.76,1)); area((1.9,.42,1.05),(-.3,.4,1.5),.34,5.5,(1,.12,.05)); area((3.2,-3.6,3.4),(.2,.8,1.),2.4,52,(1,.72,.45))
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cam.location=(.55,-5.9,2.0); cam.rotation_euler=(Vector((.38,.8,1.5))-cam.location).to_track_quat('-Z','Y').to_euler(); cd.lens=44; cd.dof.use_dof=True; cd.dof.focus_distance=6.5; cd.dof.aperture_fstop=1.6
    return J
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def digits(J,t):
    for o in R.get('dg',[]): bpy.data.objects.remove(o)
    R['dg']=[]; w,h=.075,.085; x=-.19
    for c in t:
        if c==':':
            for z in(-.035,.035): R['dg'].append(obj(rbox(.017,.006,.017,.002),R['RD'],(x-.028,-.131,z),J['clock']))
            x+=.035; continue
        for s in SEG[c]:
            px,pz,v={'a':(0,h,0),'d':(0,-h,0),'g':(0,0,0),'b':(w/2,h/2,1),'c':(w/2,-h/2,1),'f':(-w/2,h/2,1),'e':(-w/2,-h/2,1)}[s]; R['dg'].append(obj(rbox(*((.014,.006,.07) if v else (.062,.006,.014)),.003),R['RD'],(x+px,-.131,pz),J['clock']))
        x+=.135
def kfv(k,K): from_=__import__('cast').kf; return from_(k,K)
def pose(J,k):
    e=lambda n,x=0,y=0,z=0:setattr(J[n],'rotation_euler',(x,y,z)); r=np.random.RandomState(k); q=lambda a:(r.rand()-.5)*a; f=__import__('cast').kf; shake=(-1)**k*.035 if k>=31 else 0
    turn=f(k,[(0,0),(5,0),(9,.95),(17,.95),(19,.0)]); tilt=f(k,[(0,.10),(3,.0),(9,.08),(17,.08),(19,0),(26,0),(29,.12)])
    e('hip',.0,0,q(.006)); e('chest',.05+f(k,[(0,.12),(4,0)])+q(.008),shake*.3,turn*.14); e('neck',.0,0,turn*.3); e('head',tilt+q(.01),shake*.5+(.10 if 20<=k<27 else 0),turn*.62)
    up=f(k,[(0,0),(21,0),(27,1),(30,.92)]); e('shL',-.35,.22,0); e('elL',-1.0,-.35+q(.01),0); e('hnL',.1,0,0)
    e('shR',lp_(-.35,-.62,up),lp_(-.22,-.30,up)+shake*.6,0); e('elR',lp_(-1.3,-1.75,up),lp_(.3,.42,up)+shake,0); e('hnR',lp_(.0,.1,up),0,0); J['mug'].rotation_euler=(lp_(1.75,2.25,up),shake,0)
    digits(J,'3:07' if k<13 else '3:08')
def lp_(a,b,t): return a+(b-a)*t
if __name__=='__main__':
    test=sys.argv[1]=='t'; J=build(*((640,360,16) if test else (1440,810,16))); out=HERE+'/'+('t' if test else 'f')+'/night'; os.makedirs(out,exist_ok=True)
    ks=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(44)
    for k in ks:
        p=f'{out}/{k:03d}.jpg'
        if os.path.exists(p) and not test: continue
        pose(J,k); shoot(p)
