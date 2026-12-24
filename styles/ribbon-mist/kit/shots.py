"""Every Blender shot. python shots.py <shot> <car.npz> <outdir> <width> <samples> <frames: a:b:step | list of seconds like t1,t2>"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from stage import *
FPS=24; L=lambda a,b,k:(tuple(x+(y-x)*k for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*k)
cl=lambda x:min(max(x,0.),1.); seg=lambda t,a,b:cl((t-a)/(b-a)); ss=lambda k:k*k*(3-2*k); q5=lambda k:k**3*(k*(6*k-15)+10); eo=lambda k:1-(1-k)**3; ei=lambda k:k**3; expo=lambda k:1 if k>=1 else 1-2**(-9*k)
MINT=(.50,.80,.84); PALE=(.74,.93,.95); INK=(.0016,.0045,.0062); DEEP=(.010,.046,.062); RED=(.62,.010,.014)
mul=lambda c,k:tuple(x*k for x in c); K1,K2,K3=(.80,.96,1.),(.55,.86,.95),(1,.05,.04)
def curves(a):
    return [f for l in a.layers for st in l.strips for b in st.channelbags for f in b.fcurves]
class Shot:
    dur=4.; track=False
    def __init__(s,car,npz): s.c=car; s.s=Stage(s.track); s.build()
    def build(s): pass
class Lamp(Shot):
    dur=4.6
    def build(s): s.top=area((.6,0,3.4),(.9,0,.6),1.6,1.0,0,K2); s.edge=area((3.2,-5.5,1.9),(1.6,0,.6),3.5,.35,0,K2)
    def at(s,t):
        k=q5(seg(t,.35,3.4)); d=seg(t,3.2,4.6); on=expo(seg(t,.35,1.35)); fl=1 if t>.62 else (.35 if int(t*24)%4 in(0,1) else 1.)
        s.c.light(head=11*fl*(t>.33),sweep=.50+.42*on,ring=0,tail=0); r=ss(seg(t,1.25,2.9)); s.s.set(az=188,hor=mul(RED,.035*r),zen=(0,0,0),glow=mul(RED,.95*r),gw=.075,gh=.085,gz=.035,height=.12,gfloor=.5,mist=34.); s.top.data.energy=5+34*ss(seg(t,1.0,3.)); s.edge.data.energy=30*ss(seg(t,1.4,3.2))
        cam(L((2.86,.66,.60),(7.0,2.15-.35*d,.66),k),L((2.30,.70,.47),(.8,.02,.52),k),L(58,52,k),L(1.6,5.6,k),L((2.32,.72,.46),(2.1,.3,.5),k),L(-.10,0,k))
class Unveil(Shot):
    dur=4.8
    def build(s): s.a=area((-1.,0,4.4),(-.6,0,.6),5.5,1.5,0,K1); s.b=area((-4.6,-8,2.4),(0,0,.6),5,1.6,0,K1); s.r=area((-1.5,3.6,2.6),(-1.4,0,.8),4.5,.25,0,K2)
    def at(s,t):
        k=q5(seg(t,.55,3.7)); on=ss(seg(t,1.25,2.75)); d=seg(t,3.4,4.8); s.c.light(tail=7*expo(seg(t,3.0,3.5)),sweep=.05+.85*eo(seg(t,3.0,3.8)),head=0,ring=2.2*ss(seg(t,2.6,3.4)),cabin=.05*on,blade=6*expo(seg(t,3.3,3.7)))
        s.r.data.energy=34*ss(seg(t,-.2,.45)); s.r.location.x=-3.4+2.6*seg(t,0,2.2); s.a.data.energy=170*on; s.b.data.energy=230*on; s.s.set(az=52,hor=L(INK,mul(MINT,.40),on),zen=L((0,0,0),(.05,.15,.19),on),glow=mul(PALE,.80*on),gw=.16,gh=.30,gz=.10,height=.34,gfloor=.30,mist=70.)
        cam(L((-2.35,-2.25,1.42),(-7.3+.25*d,-6.9+.2*d,1.18),k),L((-1.45,-.72,.74),(-.25,0,.56),k),L(50,55,k),L(2.0,8,k),L((-1.5,-.75,.8),(-1,-.6,.5),k))
class Vent(Shot):
    dur=1.25
    def build(s): s.a=area((-3,-.6,2.),(-1.4,-.5,.8),.5,2.4,15,K1); s.b=area((-1.2,2.4,2.2),(-1.2,0,.8),4,.3,14,K2); s.g=area((0,-6,2.5),(-1,0,.6),6,2,16,K2)
    def at(s,t): k=t/s.dur; s.a.location.x=-2.9+3.1*k; s.s.set(hor=mul(DEEP,.8),zen=INK,mist=9.); cam(L((-.72,-1.62,1.50),(-1.02,-1.74,1.42),k),L((-1.30,-.47,.80),(-1.46,-.47,.80),k),62,1.8,(-1.42,-.50,.81),.16)
class Wheel(Shot):
    dur=1.25
    def build(s): area((2.6,-4,2.4),(1.46,-.9,.4),2.4,.7,70,K1); area((-1,-3.5,1.2),(1.2,-.9,.4),.5,2.,42,K2); s.sp=0
    def at(s,t):
        k=t/s.dur; s.c.light(ring=7*expo(seg(t,.18,.6)),head=6,sweep=2); s.s.set(hor=mul(DEEP,1.3),zen=INK,mist=9.); s.c.wheels[1].rotation_euler.y=-(.4*k+3.2*k*k); cam(L((2.55,-2.5,.42),(2.25,-2.62,.50),k),(1.52,-.92,.37),64,2.2,(1.46,-.93,.36),L(-.07,.02,k))
class Tail(Shot):
    dur=1.4
    def build(s): area((-2.6,0,3.),(-2.3,0,.7),2.6,.6,26,K1); area((-1,4,1.8),(-2.2,0,.7),3,.4,34,K2)
    def at(s,t): k=t/s.dur; o=seg(t,.12,.75); s.c.light(tail=10*(o>0),sweep=.88*eo(o),blade=9*expo(seg(t,.55,.8))); s.s.set(hor=mul(DEEP,.9),zen=INK,mist=9.); cam(L((-4.5,-1.75,1.02),(-4.75,-1.35,1.0),k),L((-2.75,-.30,.62),(-2.75,-.18,.63),k),46,2.4,(-2.7,-.4,.6),L(.05,.0,k))
class Outline(Shot):
    dur=4.8
    def build(s): s.a=area((-.2,0,5.8),(-.2,0,0),6.5,2.4,0,K1); s.b=area((-1,6,2.6),(0,0,.5),7,.8,0,K2); s.a.visible_glossy=True
    def at(s,t):
        k=q5(seg(t,1.35,3.9)); on=ss(seg(t,1.5,3.)); d=seg(t,3.6,4.8); s.c.light(outline=L(5.,1.1,on),sweepx=1.08-2.2*ss(seg(t,0,1.1)),cabin=.42*ss(seg(t,1.3,2.4)),head=9*expo(seg(t,3.,3.4)),sweep=.5+.5*eo(seg(t,3.,3.6)),tail=9*expo(seg(t,3.3,3.7)),ring=3*on,blade=6*on)
        s.a.data.energy=250*on; s.b.data.energy=130*on; s.s.set(hor=L((0,0,0),mul(DEEP,.55),on),zen=L((0,0,0),(.03,.06,.07),on),mist=30.)
        A=L(-.05,.50,k)+.05*d; r=L(2.75,1.7,k); cam((L(.35,-.35,k)-math.sin(A)*r*.6,-math.cos(A)*r-L(.0,0,k),L(1.55,10.2+.25*d,k)),L((.03,-.28,.84),(-.28,-.05,.3),k),L(52,40,k),L(2.4,9,k),(0,-.4,.85) if k<.5 else None,L(0,-.42,k)-.03*d)
class Run(Shot):
    track=True; v=46.; bend=0.
    def base(s,t,az=70,**k): s.s.set(**{**dict(az=az,hor=(.47,.66,.71),zen=(.050,.18,.29),glow=(.62,.60,.52),gw=.10,gh=.16,gz=.09,height=.21,gfloor=.30,mist=115.,scroll=s.v*t,bend=s.bend,streak=1.,fog=.92),**k}); [setattr(w.rotation_euler,'__class__',w.rotation_euler.__class__) if 0 else None for w in s.c.wheels]
    def spin(s,x): [w.rotation_euler.__setitem__(1,x/r) for w,r in zip(s.c.wheels,(.335,.335,.345,.345))]
    def build(s): s.k=link(D.objects.new('sun',D.lights.new('sun','SUN'))); s.k.data.energy=1.5; s.k.data.angle=.35; s.k.data.color=(1,.93,.84); s.k.rotation_euler=Vector((.35,-.55,.62)).to_track_quat('Z','Y').to_euler()
    bob=lambda s,t:.004*math.sin(t*31)+.003*math.sin(t*47+1)
class Side(Run):
    dur=3.2
    def at(s,t): k=q5(seg(t,.15,2.3)); d=seg(t,1.6,3.2); s.base(t); s.spin(s.v*t*.33); s.c.light(ring=L(7,3,k),head=9,sweep=2,tail=5,blade=5,cabin=.03); b=s.bob(t)*k; cam((L(1.46,-.15-.9*d,k),L(-4.6,-9.9,k),L(.335,.92,k)+b),(L(1.46,-.15-.7*d,k),0,L(.335,.72,k)+b),L(85,50,k))
class Chase(Run):
    dur=2.7; bend=2.6
    def at(s,t): k=ss(t/s.dur); s.base(t,az=-14,glow=(.75,.70,.58),gw=.05,mist=95.); s.spin(s.v*t*.33); s.c.light(tail=12,sweep=2,blade=10,ring=3); b=s.bob(t); cam((L(-6.1,-8.6,k),L(1.5,-1.1,k),L(2.5,1.15,k)+b),(L(-.6,.4,k),0,L(.42,.74,k)+b*1.5),L(42,46,k),roll=L(.05,-.02,k))
class Front(Run):
    dur=2.9; bend=2.0
    def at(s,t): k=ss(t/s.dur); A=math.radians(L(8,-46,k)); r=L(9.4,7.2,k); s.base(t,az=160,glow=(.55,.55,.50),gw=.10); s.spin(s.v*t*.33); s.c.light(head=12,sweep=2,ring=4,cabin=.03); b=s.bob(t); cam((r*math.cos(A)+.2,r*math.sin(A),L(.55,.95,k)+b),(L(.2,-.1,k),0,.66+b),50)
class Close(Run):
    dur=5.0; bend=6.5
    def at(s,t):
        k=q5(seg(t,.0,2.3)); d=seg(t,2.,5.); m=eo(seg(t,.5,2.7)); x=-15*(1-m); s.base(t,az=112,scroll=31.,grain=1.,mist=85.,glow=(.30,.31,.29),gw=.14,hor=(.40,.60,.67),zen=(.050,.17,.27),streak=1.7*(1-.82*ss(seg(t,1.3,2.9))),lane=2.6); s.c.root.location.x=x; s.spin(x); s.c.light(head=11,sweep=2,ring=3,tail=6,flank=2.*ss(seg(t,2.4,3.)),cabin=.03)
        cam((4.5-.35*d,-9.3+.35*d,1.45),(.25,0,L(6.6,1.42,k)),43)
SH=dict(lamp=Lamp,unveil=Unveil,vent=Vent,wheel=Wheel,tail=Tail,outline=Outline,side=Side,chase=Chase,front=Front,close=Close)
if __name__=='__main__':
    n,npz,out,W,spp,fr=sys.argv[1:7]; W=int(W); os.makedirs(out,exist_ok=True); sc=setup(W,W*9//16,int(spp)); C=SH[n]; T1=time.time() if 0 else 0; c=Car(npz,os.path.join(os.path.dirname(__file__),'../masks')); s=C(c,npz); N=int(round(C.dur*FPS))
    if ':' in fr: a,b,st=(int(v) if v else d for v,d in zip(fr.split(':'),(0,N,1))); F=range(a,min(b,N),st)
    else: F=[int(float(x)*FPS) for x in fr.split(',')]
    sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='ZIP'
    import time; mb=C.track; objs=[c.root,*c.wheels] if n=='close' else c.wheels; [setattr(k.cycles,'motion_steps',5) for w in c.wheels for k in w.children]; sc.render.use_motion_blur=mb; sc.render.motion_blur_shutter=.5
    for f in F:
        p=f'{out}/{n}{f:04d}.exr'
        if os.path.exists(p): continue
        open(p,'w').close()
        if mb:
            for g in(f-1,f+1,f):
                s.at(max(g,0)/FPS)
                for o in objs+[sc.camera]: o.keyframe_insert('location',frame=g); o.keyframe_insert('rotation_euler',frame=g)
            for o in objs+[sc.camera]:
                for fc in curves(o.animation_data.action):
                    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
            sc.frame_set(f)
        else: s.at(f/FPS)
        sc.render.filepath=p; T0=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',n,f,round(time.time()-T0,1),flush=True)
        if mb: [o.animation_data_clear() for o in objs+[sc.camera]]
