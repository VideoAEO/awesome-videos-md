"""The six 3D shots, rendered with a clear background.  python3 shots.py <shot> <outdir> [frames a,b,c]   PCT= size, SPP= samples"""
import sys,os,math,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy; from mathutils import Vector
import dev,json; from dev import *
from bpy_extras.object_utils import world_to_camera_view as w2c
TR={}                                     # where the spark is on screen, for the glow added later
X=HERE+'/../out/tex/'; FIELD=HERE+'/../out/fieldg/'; FPS=30
cl=lambda x:min(max(x,0.),1.)
def out(x,p=3): return 1-(1-cl(x))**p
def io(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def back(x,s=1.25): x=cl(x)-1; return 1+(s+1)*x**3+s*x*x
def mix(a,b,t): return a+(b-a)*t
def vmix(a,b,t): return tuple(mix(p,q,t) for p,q in zip(a,b))
def bez(ps,t):
    ps=[Vector(p) for p in ps]
    while len(ps)>1: ps=[a.lerp(b,t) for a,b in zip(ps,ps[1:])]
    return ps[0]
def pose(o,yaw=0,tilt=0,roll=0,loc=(0,0,0),f=None):
    o.rotation_mode='YXZ'; o.rotation_euler=(math.radians(tilt),math.radians(roll),math.radians(yaw)); o.location=loc
    if f is not None: o.keyframe_insert('rotation_euler',frame=f); o.keyframe_insert('location',frame=f)
def key(id,path,v,f): setattr(id,path,v); id.keyframe_insert(path,frame=f)
def glow(m,v,f): s=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; s.default_value=v; s.keyframe_insert('default_value',frame=f)
def studio(k=1,line=False):
    """big soft panels, plus two thin bright strips that draw clean lines on the metal"""
    softbox((-16,-22,18),(0,0,0),12,14,1000*k,(1,.97,1)); softbox((24,-10,2),(0,0,0),1.6,26,900*k,(1,.93,.98)); softbox((-24,-6,0),(0,0,0),1.2,26,800*k,(.93,.92,1)); softbox((0,14,24),(0,0,0),20,7,1100*k,(.93,.88,1)); softbox((20,20,4),(0,0,0),5,20,700*k,(.9,.86,1)); softbox((-20,20,4),(0,0,0),5,20,700*k,(1,.9,.95)); softbox((0,-10,-24),(0,0,0),16,6,350*k,(.8,.7,1))
    if line: softbox((-9,-24,3),(0,0,0),.7,30,700*k)
def word(n):
    D=Device('plum',X+'cover-plum.png',X+'inner.png'); studio(); cam=camera()
    for f in range(-1,n+2):
        t=f/FPS; D.fold(0,f); a=out(t/1.5,3); yaw=mix(172,82,a)-3*t; pose(D.root,yaw,mix(5,1,a),mix(-4,0,a),(2.6,0,0),f); glow(D.ci,1.02*io((t-.30)/.42),f)
        aim(cam,(0,-mix(66,53,io(.12+.88*t/(n/FPS))),1.2),(0,0,0),0,70,frame=f)
    return D
def thin(n):
    D=Device('plum',X+'cover-plum.png',X+'inner.png'); studio(); cam=camera()
    for o in D.P.children: o.hide_render=True                      # a clean edge for this shot
    for f in range(-1,n+2):
        t=f/FPS; D.fold(180,f); a=io((t-.15)/1.15); tilt=mix(-14,-94.2,a); glow(D.ii,1,f); pose(D.root,0,tilt,0,(0,0,mix(.2,-3.1,a)),f); aim(cam,(0,-mix(47,44,out(t/2.8)),mix(0,-3.1,a)*0),(0,0,0),0,70,frame=f)
    return D
def unfold(n):
    D=Device('plum',X+'cover-plum.png',X+'inner.png'); studio(1,True); cam=camera()
    l=bpy.data.lights.new('spark','POINT'); l.energy=0; l.color=(.78,.40,1); l.shadow_soft_size=.10; lo=bpy.data.objects.new('spark',l); sc_=bpy.context.scene; sc_.collection.objects.link(lo); lo.parent=D.root
    for f in range(-1,n+2):
        t=f/FPS; a=io((t-1.35)/1.15); o=io((t-1.42)/.95); D.fold(mix(0,180,o),f)
        yaw=mix(196+10*t,0+360,a) if False else mix(158-9*t,0,a); pose(D.root,yaw,0,0,(0,0,0),f)
        g=cl((t-.20)/1.05); lo.location=(0,1.15,mix(6.4,-6.4,g)); lo.keyframe_insert('location',frame=f); key(l,'energy',26*math.sin(math.pi*cl(g*1.0))**.5 if 0<g<1 else 0,f)
        c=bez([(-7+1.2*t,-10.5,5.5),(-9,-26,7),(0,-57,1.2)],a); r=mix(36+3*t,0,a); fo=mix((Vector(c)-Vector((0,-.5,.6))).length,57,a); aim(cam,c,vmix((0,-.4,.4),(0,0,-.1),a),r,mix(48,70,a),mix(2.2,11,a),fo,frame=f)
        bpy.context.view_layer.update(); w2=lambda z:(lambda v:(v.x,1-v.y))(w2c(sc_,cam,D.root.matrix_world@Vector((0,.45,z)))); TR[f]=[*w2(lo.location.z),*w2(lo.location.z-1),l.energy/26]
        glow(D.ci,1,f); glow(D.ii,mix(.2,1,io((t-1.4)/.4)),f)
    return D
def lens(n):
    D=Device('plum',X+'cover-plum.png',X+'inner.png'); studio(.9); softbox((6,-26,10),(0,0,4),1.2,9,240); cam=camera(); D.fold(0); D.root.rotation_euler=(0,0,math.radians(-90)); bpy.context.view_layer.update(); L=D.P.matrix_world.translation.copy()
    for f in range(-1,n+2):
        t=f/FPS; D.fold(0,f); pose(D.root,-90,0,0,(0,0,0),f); T_=n/FPS; a=io(-.02+t/(T_*.80)); z=io((t-(T_-.80))/.78); az=math.radians(mix(-83,14,a)); el=math.radians(mix(-10,16,a)); d=mix(10.5,11.5,a)
        p=L+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*d; P=vmix(p,(5,-56,2),z); tg=vmix(L+Vector((mix(-.6,.9,a),0,mix(-1.4,.1,a))),(-1.5,0,0),z)
        aim(cam,P,tg,mix(mix(38,24,a),8,z),mix(50,70,z),mix(3.2,12,z),(Vector(P)-L).length,frame=f)
    return D
def dive(n):
    D=Device('mist',X+'cover-mist.png',FIELD+'0000.png'); studio(); cam=camera()
    for f in range(-1,n+2):
        t=f/FPS; T_=n/FPS; D.fold(mix(3,96,io(t/(T_*1.08))**.9),f); glow(D.ii,1,f); pose(D.root,0,0,0,(0,0,0),f); a=io(t/T_*.96); z=cl((t-T_*.35)/(T_*.65))**2.2
        c=vmix((3.2,-6.0,21),(0,-1.5,6.35),a); aim(cam,c,vmix((.9,-3.9,5.8),(0,-.35,4.9),a),mix(82,-55,a**1.5),mix(42,30,a),mix(4,1.6,a),max((Vector(c)-Vector((0,-.6,5.8))).length,.35),frame=f)
    return D
def valley(n):
    D=Device('mist',X+'cover-mist.png',FIELD+'0000.png',seq=None); studio(); cam=camera(50); im=D.ii.node_tree.nodes
    for f in range(-1,n+2):
        t=f/FPS; a=io((t-.62)/1.25); D.fold(mix(150,180,io((t-.95)/1.0)),f); pose(D.root,mix(0,-5,a),mix(0,-3,a),0,(0,0,0),f); glow(D.ii,1,f)
        d=.0; near=13.1; aim(cam,(0,-near*(52/near)**a,mix(-.4,0,a)),(0,mix(1.2,0,a),mix(-.4,0,a)),0,mix(41,66,a),frame=f)
    D.seq=lambda f:max(0,min(54,f)); return D
def pair(n):
    A=Device('plum',X+'cover-plum.png',X+'inner.png'); B=Device('mist',X+'cover-mist.png',X+'inner.png'); studio(1.15); cam=camera()
    for f in range(-1,n+2):
        t=f/FPS; a=back((t-.10)/.72); b=back((t-.18)/.72); s=io((t-1.35)/1.1); w=io((t-1.45)/1.0); dr=t*1.6
        A.fold(0,f); B.fold(mix(0,94,w),f); glow(A.ci,1,f); glow(B.ci,1,f); glow(B.ii,1,f)
        pose(A.root,mix(80,-100,s)-dr*.6,2,0,(mix(-3,5.2,s),0,mix(27,.9,a)),f); pose(B.root,mix(82,4,w)+dr*.5,-3,0,(mix(7.2,12.5,w),mix(0,3,w),mix(-28,-1.2,b)),f); aim(cam,(2.2,-75,0),(2.2,0,0),0,70,frame=f)
    return A
SHOTS=dict(word=(word,78),thin=(thin,84),unfold=(unfold,112),lens=(lens,80),dive=(dive,36),valley=(valley,82),pair=(pair,108))
if __name__=='__main__':
    n,o=sys.argv[1:3]; fn,N=SHOTS[n]; os.makedirs(o,exist_ok=True); s=scene(1280,720,int(os.environ.get('SPP',40))); s.render.resolution_percentage=int(os.environ.get('PCT',100)); s.cycles.adaptive_threshold=.03
    D=fn(N); linear(); (json.dump(TR,open(o+'/spark.json','w')) if TR else 0); fr=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(N); q=getattr(D,'seq',None); t0=time.time()
    for f in fr:
        if os.path.exists(f'{o}/{f:04d}.png') and len(sys.argv)<4: continue
        if q:
            for nd in D.ii.node_tree.nodes:
                if nd.type=='TEX_IMAGE': nd.image.filepath=f'{FIELD}{q(f):04d}.png'; nd.image.reload()
        s.frame_set(f); s.render.filepath=f'{o}/{f:04d}.png'; bpy.ops.render.render(write_still=True); print(n,f,round(time.time()-t0,1),flush=True)
