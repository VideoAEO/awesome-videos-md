"""Render one 3D shot of the film:  python shots.py <shot> <outdir> [first last step] [samples]
Every shot is a set of plain functions of time, baked to keyframes so Cycles gives real motion blur."""
import sys,os,json,time,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recorder import *
from glyphs import *
from bpy_extras.object_utils import world_to_camera_view
FPS=25
cl=lambda x:max(0.,min(1.,x))
out3=lambda x:1-(1-cl(x))**3
out5=lambda x:1-(1-cl(x))**5
def io(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
mix=lambda a,b,k:a+(b-a)*k
def mixv(a,b,k): return tuple(mix(p,q,k) for p,q in zip(a,b))

def studio(k=1.0):
    bg=world(.80*k); L=[area((-9,6,12),(0,0,0),9,255*k),area((10,-3,7),(0,0,0),3,150*k,sy=12),area((0,14,4),(0,2,0),10,260*k,sy=2)]
    return bg,L
def key_all(objs,n,setter):
    """setter(t) poses everything; we store each pose as a linear keyframe."""
    last={}
    for f in range(-1,n+2):
        setter(f/FPS)
        for o,paths in objs:
            for p in paths:
                if p=='rotation_quaternion':
                    q=o.rotation_quaternion.copy()
                    if o in last and last[o].dot(q)<0: q.negate(); o.rotation_quaternion=q
                    last[o]=q
                o.keyframe_insert(p,frame=f)
    for o,_ in objs:
        ad=getattr(o if hasattr(o,'animation_data') else o.id_data,'animation_data',None); a=ad.action if ad else None
        if a:
            for fc in a.layers[0].strips[0].channelbags[0].fcurves:
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'

def lamp(R,v): R['lamp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v

def macro(view):
    """Fast macro cuts. Each lands at speed, settles, drifts, then whips away."""
    def go(n):
        R=build('silver'); studio(); cam=camera(80,.5)
        z=T/2
        if view=='key': area((17,-1,5),(3,2,0),5,900,sy=9)
        V={'dial':((7.0,-10.5,8.2),(6.0,-9.4,8.8),(1.35,-1.75,.7),(1.0,-1.95,.7),-16,(1.3,-3.2,.9)),
           'grille':((-7.8,-7.5,9.0),(-7.0,-8.4,8.6),(-.55,-2.75,.5),(-.95,-2.65,.5),20,(-1.4,-2.6,.62)),
           'key':((15.5,3.2,4.6),(14.6,1.0,5.6),(2.3,1.9,.0),(2.2,1.75,.1),6,(3.25,1.7,0))}[view]
        D=n/FPS
        def st(t):
            k=out5(t/.55)*.86+.14*cl(t/D); w=cl((t-(D-.14))/.14)**2
            p=mixv(V[0],V[1],k); q=mixv(V[2],V[3],k)
            q=(q[0]-(1-out5(t/.32))*1.6+w*2.0,q[1]+(1-out5(t/.32))*.9-w*1.2,q[2])
            look(cam,p,q,V[4]+(1-k)*7,V[5])
            R['dial'].rotation_euler=(0,0,math.radians(40-70*io(t/D)))
            kx=.078*io((t-.62)/.10)*(1-io((t-.92)/.16)); R['key'].location=(W/2-kx,1.75,0)
        key_all([(cam,['location','rotation_quaternion']),(cam.data.dof,['focus_distance']),(R['dial'],['rotation_euler']),(R['key'],['location'])],n,st)
        return [R],cam,lambda t:(set_window(R['win'],meter(t+3)),lamp(R,1.0))
    return go

def window(n):
    R=build('silver'); studio(); cam=camera(74,.55)
    def st(t):
        k=out5(t/.7); d=t/(n/FPS); w=cl((t-(n/FPS-.2))/.2)**3
        look(cam,mixv((-3.6,-10.2,7.6),(-6.4,-8.6,10.2),k*.93+.07*d),mixv((.0,1.3,.4),(.85,1.75,.35),k*.94+.06*d),mix(4,24,k*.94+.06*d)-w*9,(-.7,2.2,.65))
        cam.location=tuple(c*(1-.34*w) for c in cam.location)
    key_all([(cam,['location','rotation_quaternion']),(cam.data.dof,['focus_distance'])],n,st)
    def tick(t):
        set_window(R['win'],bird_hop(t) if t<1.52 else meter(t))
        lamp(R,0.0 if t<1.52 else (1.0 if (t-1.52)%.64<.40 else .12))
    return [R],cam,tick

def thin(n):
    R=build('silver'); studio(); cam=camera(100); root=R['root']
    from mathutils import Euler,Matrix
    root.rotation_mode='QUATERNION'
    def st(t):
        k=out5(t/1.35); a=mix(-38,-89.3,k)-.7*cl(t/3); sw=mix(-14,0,out3(t/1.1))
        m=Matrix.Rotation(math.radians(a),4,'X')@Matrix.Rotation(math.radians(90+sw),4,'Z')
        root.rotation_quaternion=m.to_quaternion(); root.location=(0,0,0)
        look(cam,(0,0,mix(50,54,k)),(0,0,0),up=(0,1,0))
    key_all([(root,['rotation_quaternion']),(cam,['location','rotation_quaternion'])],n,st)
    return [R],cam,lambda t:(set_window(R['win'],meter(t)),lamp(R,1.0))

def light(n):
    R=build('silver'); bg,L=studio(); cam=camera(85); base=[l.data.energy for l in L]; root=R['root']
    def lv(t): return io((t-.35)/1.75)
    def st(t):
        k=lv(t)
        look(cam,(mix(1.2,0,out3(t/2.4)),mix(-5.5,0,out3(t/2.4)),mix(17,50,io((t+.5)/2.9))),(mix(1.2,0,out3(t/2.2)),mix(-2.0,-.0,out3(t/2.2)),.3),up=(0,1,0))
        R['dial'].rotation_euler=(0,0,math.radians(130-260*k))
        root.rotation_euler=(math.radians(-24*io((t-2.35)/1.1)),math.radians(20*io((t-2.35)/1.1)),0)
    key_all([(cam,['location','rotation_quaternion']),(R['dial'],['rotation_euler']),(root,['rotation_euler'])],n,st)
    def tick(t):
        k=lv(t); g=.012+.988*k**1.6; bg.inputs[1].default_value=.80*max(.02,k**1.8)
        for i,(l,b) in enumerate(zip(L,base)): l.data.energy=b*(g if i!=1 else .10+.90*k)
        set_window(R['win'],dial_level(k,t)*(.35+.65*k)); lamp(R,.08+.92*k)
    return [R],cam,tick

def trio(n):
    fin=['sage','silver','ink']; Rs=[build(f,f) for f in fin]; studio(); cam=camera(100)
    for i,R in enumerate(Rs): R['root'].location=((i-1)*7.5,0,0)
    def st(t):
        for i,R in enumerate(Rs):
            q=t-.05-i*.30; k=out5(q/.95)
            R['root'].rotation_euler=(math.radians(-96*(1-k)),0,math.radians(0))
            R['root'].location=((i-1)*7.5,(1-k)*-24,0)
        look(cam,(0,-.0,mix(86,80,cl(t/(n/FPS)))),(0,0,0),up=(0,1,0))
    key_all([(cam,['location','rotation_quaternion'])]+[(R['root'],['rotation_euler','location']) for R in Rs],n,st)
    def tick(t):
        set_window(Rs[0]['win'],bird_hop(t)); set_window(Rs[1]['win'],dial_level(io((t-.6)/1.8),t)); set_window(Rs[2]['win'],moon(t))
        for i,R in enumerate(Rs): lamp(R,1.0 if (t+i*.2)%.8<.5 else .1)
    return Rs,cam,tick

def capsule(n):
    """Black stage: the microphone comes together along one axis, turns, and the gold disc lights up."""
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.0
    glass=mat('g',(.96,.98,1),0,.03,trans=1,ior=1.47); steel=mat('s',(.72,.75,.78),1,.17); dk=mat('d',(.10,.105,.115),1,.28); clear=mat('c',(.9,.95,1),0,.10,trans=1,ior=1.4)
    gold=bpy.data.materials.new('gold'); gold.use_nodes=True; nt=gold.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(.62,.34,.08,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.24
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.26,.26,.26); mp.inputs['Location'].default_value=(.5,.5,0)
    gr=nt.nodes.new('ShaderNodeTexGradient'); rp=nt.nodes.new('ShaderNodeValToRGB'); mp.inputs['Rotation'].default_value=(0,0,.7)
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],gr.inputs[0]); nt.links.new(gr.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs['Emission Color'])
    e=rp.color_ramp.elements; e[0].position=.12; e[0].color=(.02,.10,.09,1); e[1].position=.92; e[1].color=(1,.80,.42,1)
    for p,c in ((.42,(.50,.15,.02,1)),(.68,(.95,.47,.07,1))): q=e.new(p); q.color=c
    ax=bpy.data.objects.new('ax',None); bpy.context.collection.objects.link(ax); ax.rotation_mode='QUATERNION'
    P=[]
    def part(*obs):
        h=bpy.data.objects.new('h',None); bpy.context.collection.objects.link(h); h.parent=ax
        for o in obs: o.parent=h
        P.append(h)
    # back to front; each: rest z inside the finished capsule
    rest=[]
    def add(z,*o): rest.append(z); part(*o)
    lug=[prism('l',rrect(.42,.5,.08,cx=2.12*math.cos(a),cy=2.12*math.sin(a)),-.9,-.2,steel,.05,3) for a in (0,math.pi/2,math.pi,1.5*math.pi)]
    add(-1.3,ring('barrel',1.75,2.05,-1.1,.6,.07,steel),*lug,prism('bk',circ(1.76),-1.05,-.85,dk,.03,3))
    bp=prism('plate',circ(1.62,96),-.09,.09,steel,.03,3)
    vs=[];fs=[]
    for rr,m in ((.45,6),(.9,12),(1.32,18)):
        for i in range(m):
            a=2*math.pi*i/m; k=len(vs); pp=circ(.10,20,rr*math.cos(a),rr*math.sin(a)); vs+=[(x,y,-1) for x,y in pp]+[(x,y,1) for x,y in pp]
            fs+=[tuple(k+j for j in range(19,-1,-1)),tuple(k+20+j for j in range(20))]+[(k+j,k+(j+1)%20,k+20+(j+1)%20,k+20+j) for j in range(20)]
    me=bpy.data.meshes.new('h'); me.from_pydata(vs,[],fs); hh=bpy.data.objects.new('hh',me); bpy.context.collection.objects.link(hh); me.materials.append(dk); hh.parent=bp; cut(bp,hh); bp.modifiers.move(1,0)
    add(-.55,bp)
    add(-.25,ring('sp1',1.50,1.72,-.05,.05,.02,dk))
    add(.02,prism('dia',circ(1.60,128),-.012,.012,gold,0),ring('diar',1.58,1.76,-.07,.07,.03,steel))
    add(.28,ring('gl1',1.30,1.78,-.12,.12,.05,glass))
    add(.52,ring('sp2',1.55,1.76,-.04,.04,.015,dk))
    add(.80,ring('gl2',1.52,1.92,-.16,.16,.07,clear),ring('gs',1.92,2.0,-.10,.10,.03,steel))
    add(1.12,ring('top',1.55,2.08,-.13,.13,.06,steel))
    bake(ax)
    area((-7,5,8),(0,0,0),1.2,900,sy=9); area((8,-4,5),(0,0,0),1.0,760,sy=9); area((0,9,-4),(0,0,0),7,700,sy=1.2); area((-3,-8,-3),(0,0,0),6,230,sy=1)
    area((2,2,14),(0,0,0),3,45)
    cam=camera(60,1.0); D=n/FPS; TT=1.95
    from mathutils import Quaternion,Vector
    side=Quaternion((0,1,0),math.radians(74)); up=Quaternion((0,0,1),math.radians(-20))
    face=Quaternion((0,1,0),math.radians(-13))@Quaternion((1,0,0),math.radians(-15))
    def st(t):
        k=out3((t-.0)/TT)          # spread closes
        spread=mix(3.6,0,io((t+.35)/(TT+.35))); m=len(P)
        for i,h in enumerate(P):
            h.location=(0,0,rest[i]+(i-3)*spread)
            h.rotation_euler=(0,0,math.radians((1 if i%2 else -1)*46*(1-k)))
        tr=io((t-1.55)/.95); a0=Quaternion((0,0,1),math.radians(mix(-26,24,cl(t/TT))))@side
        ax.rotation_quaternion=a0.slerp(face,tr)
        run=mix(-13.5,0,io((t+.5)/(TT+.5)))       # the train slides through frame
        ax.location=a0@Vector((0,0,run))*(1-tr)
        z=mix(21,mix(20,18.4,cl((t-2)/2)),io(t/2.4)); look(cam,(0,0,z),(0,-.35,0),0,(0,0,.2),up=(0,1,0))
    key_all([(cam,['location','rotation_quaternion']),(cam.data.dof,['focus_distance']),(ax,['location','rotation_quaternion'])]+[(h,['location','rotation_euler']) for h in P],n,st)
    def tick(t): b.inputs['Emission Strength'].default_value=0.55*io((t-2.25)/.75)
    return [],cam,tick

SHOTS={'dial':(macro('dial'),26),'grille':(macro('grille'),19),'key':(macro('key'),45),'window':(window,91),'thin':(thin,80),'capsule':(capsule,105),'light':(light,92),'trio':(trio,82)}
if __name__=='__main__':
    name,out=sys.argv[1:3]; fn,n=SHOTS[name]; a,b,step=(int(x) for x in sys.argv[3:6]) if len(sys.argv)>5 else (0,n-1,1)
    os.makedirs(out,exist_ok=True); s=reset(); s.cycles.samples=int(sys.argv[6]) if len(sys.argv)>6 else 40
    Rs,cam,tick=fn(n); s.render.use_motion_blur=True
    meta=json.load(open(out+'/meta.json')) if os.path.exists(out+'/meta.json') else {}
    for f in range(a,b+1,step):
        p=f'{out}/{f:04d}.png'
        if os.path.exists(p) and step==1: continue
        s.frame_set(f); tick(f/FPS); t0=time.time(); bpy.context.view_layer.update()
        def proj(R,pts): return [[(q:=world_to_camera_view(s,cam,R['root'].matrix_world@Vector(v))).x*1280,(1-q.y)*720] for v in pts]
        meta[f]=[dict(win=proj(R,[(PORT[0]+PORT_R*math.cos(i*math.pi/24),PORT[1]+PORT_R*math.sin(i*math.pi/24),T/2+.045) for i in range(48)]),
                 lamp=proj(R,[(LAMP[0]+x*.21,LAMP[1]+y*.21,T/2-.1) for x,y in ((1,1),(-1,1),(-1,-1),(1,-1))])) for R in Rs]
        s.render.filepath=p; bpy.ops.render.render(write_still=True); print('F',name,s.cycles.samples,f,round(time.time()-t0,1),flush=True)
        json.dump(meta,open(out+'/meta.json','w'))
