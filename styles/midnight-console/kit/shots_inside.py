"""The insides: x-ray stills, exploded layers, low flight over the board, chip stills. Same arguments as shots_product.py."""
from lib import *
import lib
R=random.Random(4)
def texmat(name,h,m,scale):
    """Board: dark lacquer, traces stand up a little, pads are bare metal."""
    a=mat(name,(.010,.013,.022),0,.34,.5); t=a.node_tree; b=t.nodes['Principled BSDF']
    co=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; t.links.new(co.outputs['Object'],mp.inputs[0])
    def im(f):
        n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(os.path.join(TEX,f)); n.image.colorspace_settings.name='Non-Color'; t.links.new(mp.outputs[0],n.inputs[0]); return n
    H_,M_=im(h),im(m)
    mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.010,.013,.022,1); mx.inputs[7].default_value=(.085,.105,.16,1); t.links.new(H_.outputs[0],mx.inputs[0])
    m2=t.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=(.75,.77,.82,1); t.links.new(M_.outputs[0],m2.inputs[0]); t.links.new(mx.outputs[2],m2.inputs[6]); t.links.new(m2.outputs[2],b.inputs['Base Color'])
    t.links.new(M_.outputs[0],b.inputs['Metallic']); bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.01; t.links.new(H_.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal']); return a
PRO={}
def protos():
    PRO.clear(); far=(0,0,-500)
    def j(objs):
        for o in bpy.context.selected_objects: o.select_set(False)
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); me=objs[0].data; bpy.data.objects.remove(objs[0]); return me
    def smd(l,w,h,m): return j([slab('a',l*.56,w,0,h,.004,.004,M(m),None,2,2),*[_mv(slab('b',l*.24,w*1.03,0,h*1.03,.006,.006,M('solder'),None,2,2),(s*l*.39,0,0)) for s in (-1,1)]])
    PRO['r']=smd(.10,.05,.035,'black'); PRO['c']=smd(.10,.055,.055,'ceramic'); PRO['c2']=smd(.20,.125,.12,'ceramic'); PRO['r2']=smd(.18,.10,.05,'black')
    def ic(a,b,h,pins):
        o=[slab('a',a,b,.02,h,.015,.012,M('chip'),None,2,2)]; o.append(_mv(cyl('d',.018,0,.004,M('solder'),.001,12),(-a/2+.07,b/2-.07,h)))
        for s in (-1,1):
            for k in range(pins): o.append(_mv(slab('p',.035,.09,0,.03,.004,.004,M('solder'),None,1,1),((k-(pins-1)/2)*a*.86/max(1,pins-1),s*(b/2+.03),0)))
        return j(o)
    PRO['ic']=ic(.55,.42,.09,8); PRO['ic2']=ic(.9,.9,.10,12); PRO['ic3']=ic(.32,.26,.08,4)
    PRO['ind']=j([slab('a',.42,.42,.02,.26,.05,.03,M('steel'),None,4,3),_mv(slab('b',.46,.2,0,.05,.01,.01,M('solder'),None,2,2),(0,0,0))])
    PRO['cap']=j([cyl('a',.17,.04,.42,M('solder'),.03,32),slab('b',.38,.38,0,.05,.03,.01,M('black'),None,3,2),_mv(cyl('t',.15,0,.003,M('black'),.001,32),(0,0,.42))])
    PRO['con']=j([slab('a',1.5,.34,.0,.17,.02,.02,M('black'),None,2,2)]+[_mv(slab('p',.03,.12,0,.05,.003,.003,M('solder'),None,1,1),((k-13)*.052,.2,0)) for k in range(27)]+[slab('i',1.4,.12,.15,.175,.01,.002,M('hole'),None,1,1)])
    PRO['screw']=j([ring('s',[(.09,0),(.09,.05),(.14,.09),(.21,.09),(.24,.05),(.24,0)],M('steel'),40),cyl('q',.09,0,.03,M('hole'),.005,6)])
def _mv(o,p): o.data.transform(Matrix.Translation(p)); return o
def put(k,x,y,z,a=0,parent=None):
    o=link(bpy.data.objects.new(k,PRO[k]),parent); o.location=(x,y,z); o.rotation_euler=(0,0,a); return o
def populate(x0,y0,x1,y1,z,n,keep,parent=None,clusters=True):
    """Fill a board: rows of small parts, some chips, coils and cans, keeping clear of the listed boxes."""
    used=[list(k) for k in keep]
    def free(x,y,w,h):
        if x-w<x0 or x+w>x1 or y-h<y0 or y+h>y1: return False
        return all(x+w<u[0] or x-w>u[2] or y+h<u[1] or y-h>u[3] for u in used)
    size={'ic':(.38,.33),'ic2':(.62,.62),'ic3':(.25,.22),'ind':(.28,.28),'cap':(.24,.24),'con':(.85,.35),'c2':(.13,.09),'r2':(.12,.08),'c':(.07,.05),'r':(.07,.05)}
    for k,q in (('ic2',.018),('con',.012),('ic',.05),('ind',.035),('cap',.03),('ic3',.05)):
        for _ in range(int(n*q)):
            for _t in range(30):
                x,y=R.uniform(x0,x1),R.uniform(y0,y1); a=R.choice((0,math.pi/2)); w,h=size[k]; w,h=(w,h) if a==0 else (h,w)
                if free(x,y,w,h): put(k,x,y,z,a,parent); used.append([x-w,y-h,x+w,y+h]); break
    for _ in range(int(n*.16)):
        for _t in range(12):
            k=R.choice(('r','c','c','c2','r2')); m=R.randint(2,7); a=R.choice((0,math.pi/2)); w,h=size[k]; x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            pit=2*h+.02; W_=(w,pit*m/2) if a==0 else (pit*m/2,w)
            if free(x,y,*W_):
                for i in range(m):
                    d=(i-(m-1)/2)*pit; put(k,x+(d if a else 0),y+(0 if a else d),z,a,parent)
                used.append([x-W_[0],y-W_[1],x+W_[0],y+W_[1]]); break
def soc(x,y,z,parent=None,s=1.0):
    """The light engine chip: substrate, four memory chips, a bare die."""
    g=empty('soc',parent); g.location=(x,y,z); g.scale=(s,)*3
    slab('sub',3.4,3.4,0,.09,.08,.02,mat('subm',(.02,.05,.06),0,.35),g,3,2)
    d=mesh('die',[(-.8,-1.15,.17),(.8,-1.15,.17),(.8,1.15,.17),(-.8,1.15,.17)],[(0,1,2,3)],None,0,g); dm=mat('diem',(.5,.5,.5),.75,.22,.6); d.data.materials.append(dm)
    uv=d.data.uv_layers.new(); 
    for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    t=dm.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(os.path.join(TEX,'die.png')); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    slab('dieb',1.62,2.32,.08,.168,.02,.004,M('steel'),g,2,1)
    for sx in (-1,1):
        for sy in (-1,1): _mv(slab('mem',.62,1.2,.08,.17,.03,.015,M('chip'),g,3,2),(sx*1.25,sy*.72,0))
    for k in range(26):
        for s_ in (-1,1): put('c',(k-12.5)*.125,s_*1.55,.09,math.pi/2,g)
    return g
def fan(parent=None,r=2.75,blades=61):
    g=empty('fan',parent); rot=empty('rot',g); v=[];f=[]
    for k in range(blades):
        a0=2*math.pi*k/blades; b=len(v); n=9
        for j in range(n+1):
            q=j/n; rr=lerp(r*.50,r*.93,q); a=a0+.42*math.sin(q*2.2)-.1*q
            for z in (.08,.62): v.append((rr*math.cos(a),rr*math.sin(a),z))
        for j in range(n): f.append((b+2*j,b+2*j+1,b+2*j+3,b+2*j+2))
    o=mesh('bl',v,f,mat('fanm',(.55,.57,.62),.9,.35),40,rot); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.075
    cyl('hub',r*.50,.05,.60,M('black'),.06,96,rot); ring('hr',[(r*.44,.60),(r*.44,.63),(r*.47,.63),(r*.47,.60)],M('steel'),96,rot); cyl('hc',.16,.6,.66,M('steel'),.02,32,rot)
    ring('fr',[(r*.90,.02),(r*.90,.10),(r*.95,.10),(r*.95,.02)],M('steel'),96,rot)
    ring('hs',[(r*1.0,0),(r*1.0,.72),(r*1.05,.76),(r*1.09,.72),(r*1.09,0)],M('steel'),128,g)
    for a in (40,130,220,310):
        x,y=r*1.2*math.cos(math.radians(a)),r*1.2*math.sin(math.radians(a)); q=cyl('lug',.34,0,.5,M('bodydark'),.04,32,g); q.location=(x,y,0); put('screw',x,y,.5,0,g)
    return g,rot
def insides():
    """Four groups that stack: base, board, optics, fan. Lid comes from device()."""
    protos(); z=1.0; G={}
    base=G['base']=empty('base'); tray=slab('tray',W-.2,D-.2,.5,.9,2.4,.05,M('bodydark'),base,20,3,.3)
    rim=loft('rim',[(rrect(W,D,2.5,20),.5),(rrect(W,D,2.5,20),3.22),(rrect(W-.35,D-.35,2.33,20),3.22),(rrect(W-.35,D-.35,2.33,20),.88)],M('body'),35,base,(False,False))
    cc=cyl('cut',1.98,-2.6,2.6,M('hole'),.01,96,axis='y'); cc.data.transform(Matrix.Translation((-5.6,-D/2,2.75))); cut(rim,[cc])
    for x,y in ((-9.8,5.8),(9.8,5.8),(-9.8,-5.8),(9.8,-5.8),(0,6.4),(0,-6.4)): q=cyl('post',.42,.8,2.0,M('bodydark'),.05,32,base); q.location=(x,y,0); put('screw',x,y,2.0,0,base)
    bat=slab('bat',8.6,3.0,.9,1.9,.3,.08,M('black'),base,6,3); _mv(bat,(-4.6,4.7,0)); _mv(slab('lab',7.6,.05,1.9,1.905,.02,.001,M('steel'),base,2,1),(-4.6,5.7,0)); _mv(slab('lab',5.0,.05,1.9,1.905,.02,.001,M('steel'),base,2,1),(-5.9,5.4,0))
    bd=G['board']=empty('board'); bm=texmat('bdm','board_h.png','board_m.png',.16)
    b1=slab('b1',10.4,5.8,1.15,1.28,.3,.02,bm,bd,4,2); _mv(b1,(5.2,3.6,0)); b2=slab('b2',9.4,3.0,1.15,1.28,.3,.02,bm,bd,4,2); _mv(b2,(-4.4,1.1,0))
    soc(3.6,3.5,1.28,bd); populate(.1,.9,10.2,6.4,1.28,520,[(1.7,1.6,5.5,5.4)],bd); populate(-9,-.3,.1,2.5,1.28,360,[],bd)
    op=G['optics']=empty('optics'); 
    for k,(r,a,b) in enumerate(((1.62,-6.5,-5.6),(1.75,-5.6,-3.6),(2.0,-3.6,-3.2),(1.6,-3.2,-1.6))):
        q=cyl('tube',r,a,b,M('black' if k%2 else 'steel'),.06,96,op,'y'); q.location=(-5.6,0,2.75); q.scale=(1,-1,1)
    for k in range(14): q=cyl('rib',1.86,-5.5+k*.13,-5.44+k*.13,M('steel'),.01,96,op,'y'); q.location=(-5.6,0,2.75); q.scale=(1,-1,1)
    _mv(slab('eng',4.6,1.6,1.6,3.6,.2,.08,M('bodydark'),op,4,3),(-5.6,-.7,0)); 
    for x in (-7.5,-3.7): put('screw',x,-.7,3.6,0,op)
    # heat pipes from chip to fan, and the fins
    fg,rot=fan(); G['fan']=fg; G['rot']=rot; fg.location=(3.6,-2.9,1.1)
    hp=G['pipes']=empty('pipes')
    cu=M('copper')
    for k in range(3):
        c=bpy.data.curves.new('hp','CURVE'); c.dimensions='3D'; c.bevel_depth=.21; c.bevel_resolution=6; s=c.splines.new('BEZIER'); s.bezier_points.add(3)
        P=[(2.0,4.3-k*.62,1.72),(6.2+k*.25,4.3-k*.62,1.72),(7.9+k*.55-.6,2.0-k*.4,1.72),(7.9+k*.55-.6,-5.6,1.72)]
        for p,co in zip(s.bezier_points,P): p.co=co; p.handle_left_type=p.handle_right_type='AUTO'
        o=link(bpy.data.objects.new('hp',c),hp); c.materials.append(cu); o.scale=(1,1,.7); o.location.z=.55
    for k in range(46): _mv(slab('fin',2.6,.035,1.4,2.5,.01,.004,M('steel'),hp,1,1),(8.7,-6.0+k*.115,0))
    return G
def edgeview(mode):
    """Flat colours that hold surface direction and height, for line drawing."""
    m=bpy.data.materials.new('ov'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); g=t.nodes.new('ShaderNodeNewGeometry'); a=t.nodes.new('ShaderNodeVectorMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=(.5,)*3; a.inputs[2].default_value=(.5,)*3
    t.links.new(g.outputs['Normal'],a.inputs[0]); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(a.outputs[0],sx.inputs[0]); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],sp.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=5; t.links.new(sp.outputs[2],mr.inputs[0])
    c=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(sx.outputs[0],c.inputs[0]); t.links.new(sx.outputs[1],c.inputs[1]); t.links.new(mr.outputs[0],c.inputs[2]); e=t.nodes.new('ShaderNodeEmission'); t.links.new(c.outputs[0],e.inputs[0]); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
def toplights():
    area((-20,14,26),(0,0,1),(8,22),4200,(.86,.92,1)); area((22,-12,18),(2,0,1),(4,20),2600,(.8,.88,1)); area((0,0,40),(0,0,0),(30,20),1500,(.8,.88,1))
def stills(what,out):
    """what: 'body' (all, fan hidden), 'fan' (blades only), 'chip' (close on the chip)."""
    s=bpy.context.scene; G=insides(); toplights(); c=camera(50); c.data.type='ORTHO'; s.render.resolution_x,s.render.resolution_y=2880,1620; s.render.use_motion_blur=False
    c.data.ortho_scale=26.4; c.location=(0,0,50)
    if what=='chip': c.data.ortho_scale=11.2; c.location=(4.6,3.5,50); G['pipes'].hide_render=True; [setattr(o,'hide_render',True) for o in G['pipes'].children]
    rot=[o for o in G['rot'].children_recursive]
    if what=='fan':
        for o in s.objects:
            if o.type in('MESH','CURVE') and o not in rot: o.hide_render=True
        s.render.film_transparent=True; c.location=(3.6,-2.9,50); c.data.ortho_scale=6.0; s.render.resolution_x=s.render.resolution_y=1100
    elif what=='body':
        for o in rot: o.hide_render=True
    os.makedirs(out,exist_ok=True)
    s.render.filepath=f'{out}/{what}.png'; bpy.ops.render.render(write_still=True)
    s.view_layers[0].material_override=edgeview(0); s.cycles.samples=8; s.cycles.use_denoising=False; s.render.filepath=f'{out}/{what}_n.png'; bpy.ops.render.render(write_still=True)
def shot_explode(n=84):
    """Layers hang apart, then snap together and the lid lands."""
    G=insides(); r=lib.device(); keep=('top','mk'); lidg=empty('lidg')
    for o in list(r.children_recursive):
        if o.name.split('.')[0] in keep: o.parent=lidg
        elif o.type=='MESH' : o.hide_render=o.name.split('.')[0] in ('low','seam','core','tong') 
    L=bpy.data.objects[r['lens']]; L.parent=G['optics']
    cam=camera(60); area((-30,-24,16),(0,0,6),(9,34),22000,(.84,.91,1)); area((30,10,26),(0,0,6),(7,34),15000,(.75,.85,1)); area((0,-30,-6),(0,0,4),(30,4),3500,(.7,.8,1))
    gaps={'base':0,'board':3.4,'fan':6.6,'pipes':8.4,'optics':11.4}
    def f(t):
        a=math.radians(lerp(-38,-20,t/2.8)); el=math.radians(lerp(14,24,ease((t-1.2)/1.2))); d=66
        cz=lerp(9.6,2.8,ease((t-1.35)/.6)); d=lerp(88,56,ease((t-1.35)/.9)); aim(cam,(d*math.cos(el)*math.sin(a),-d*math.cos(el)*math.cos(a),cz+d*math.sin(el)),(0,0,cz))
        for i,k in enumerate(gaps):
            u=ease((t-1.3-i*.05)/.42); G[k].location.z=(1.1 if k=='fan' else 0)+gaps[k]*(1-u)*(1+.03*math.sin(t*1.2+i))
        lidg.location.z=16.2*(1-ease((t-1.62)/.40)); G['rot'].rotation_euler=(0,0,-t*5)
    bake(n,f,[(cam,('location','rotation_quaternion'))]+[(G[k],('location',)) for k in gaps]+[(lidg,('location',)),(G['rot'],('rotation_euler',))])
def shot_fly(n=126):
    """Low flight along the board, banking round a cooler and landing on the chip."""
    protos(); bm=texmat('bdm','board_h.png','board_m.png',.10); b=slab('b',26,60,-.13,0,.3,.02,bm,None,4,2)
    soc(0,24,0,None,1.25); keep=[(-2.6,21.3,2.6,26.7),(-1.15,-30,1.15,21.3)]
    populate(-9,-14,9,30,0,2300,keep+[(-7.6,-1,-1.9,5.4)])
    fg,rot=fan(None,3.0); fg.location=(-4.4,2.2,.0)
    for s_ in (-1,1):                                            # light rails beside the lane
        for k in range(3):
            slab('rail',.05,60,.0,.03,.01,.005,mat(f'rl{s_}{k}',(.5,.55,.62),1,.2),None,1,1).location=(s_*(.35+k*.32),0,0)
    gl=emit('pulse',(.85,.92,1),2.6)
    for k in range(34): slab('pul',.022,R.uniform(.6,2.4),.031,.036,.01,.001,gl,None,1,1).location=(R.choice((-1,1))*(.35+R.randrange(3)*.32),R.uniform(-12,21),0)
    roof=slab('roof',26,40,3.2,3.4,.3,.05,M('bodydark'),None,2,2); roof.location.y=-9
    for k in range(5): slab('beam',26,.5,2.9,3.2,.1,.05,M('bodydark'),None,2,2).location=(0,-12+k*5,0)
    bpy.context.scene.render.motion_blur_shutter=.95
    cam=camera(24,1.6); cam.data.dof.aperture_fstop=.35
    ls=[area((x,y,2.7),(x*.2,y+2,0),(.5,5),p,(.86,.91,1)) for x,y,p in ((-6,-5,700),(6,3,800),(-6,12,700),(6,18,800),(0,29,900))]
    run=area((0,0,2.2),(0,4,0),(3.2,.25),420,(.9,.95,1))
    def f(t):
        u=t/4.2; v=u*u*(3-2*u)*.35+u*.65; y=lerp(-9.5,18.6,outc(v,1.5)); bank=math.exp(-((t-1.05)/.75)**2)
        x=-1.3*bank+.25*math.sin(t*1.7)*(1-u); z=.6+1.15*bank+3.1*ease((t-2.45)/1.75)
        aim(cam,(x,y,z),(x*.35-1.5*bank,y+6,lerp(.25,-.2,ease((t-2.6)/1.6))-1.2*bank),roll=-15*bank,focus=lerp(3.4,6.6,ease((t-2.2)/1.8)))
        rot.rotation_euler=(0,0,-t*16); run.location=(0,(t*13)%50-14,2.2)
    bake(n,f,[(cam,('location','rotation_quaternion')),(cam.data.dof,('focus_distance',)),(rot,('rotation_euler',)),(run,('location',))])
SHOTS={k[5:]:v for k,v in globals().items() if k.startswith('shot_')}
if __name__=='__main__':
    shot,fr,out=sys.argv[1:4]; sm=int(sys.argv[4]) if len(sys.argv)>4 else 32; pc=int(sys.argv[5]) if len(sys.argv)>5 else 100
    s=reset(sm); s.render.resolution_percentage=pc
    if shot=='still': stills(fr,out)
    else:
        SHOTS[shot](); render(shot,range(*[int(x) for x in fr.split(':')]) if ':' in fr else [int(x) for x in fr.split(',')],out)
