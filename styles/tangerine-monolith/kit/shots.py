"""Render one shot:  python shots.py <shot> <outdir> <first> <last> <step> [samples]
Each shot sets its scene once, then a pose function runs before every frame."""
from hall import *
from penguin import Penguin,walk
from PIL import Image
from glob import glob
import time
PICS={os.path.basename(f)[:-4]:np.asarray(Image.open(f).convert('RGB')) for f in glob(HERE+'/art/*.jpg')}
from config import LEN,BOX,HIT,STILL
LAND=63.4                                                      # resting angle of the fallen 7
def blend(a,b,k): return {n:mix(a.get(n,0),b.get(n,0),k) for n in set(a)|set(b)}
def tip(t):
    """Lean of the 7 in degrees during 'topple': it hangs, thinks about it, then goes."""
    if t<.52: return 6.4-.7*io(t/.26)+1.3*io((t-.26)/.26)
    if t<HIT: k=(t-.52)/(HIT-.52); return 7+(LAND-7)*(.10*k+.90*k**3.1)
    b=t-HIT
    for a,d in ((4.2,.26),(1.3,.15),(.35,.09)):
        if b<d: return LAND-a*4*(b/d)*(1-b/d)
        b-=d
    return LAND
def shake(t):
    b=t-HIT; return 0 if b<0 else math.exp(-b*7)*math.sin(b*46)

def arrive():
    H=hall(PICS); R,L=numeral(); p=Penguin(110000); c=camera(26,3.2); D=mat('arch',(.02,.019,.017),rough=.45); y=-6.6; hw=1.08
    path=[(-hw,0),(-hw,2.3)]+[(-hw*math.cos(a),2.3+hw*math.sin(a)) for a in np.linspace(0,math.pi,41)[1:-1]]+[(hw,2.3),(hw,0)]; n=len(path); o=[(x*2.6,z*1.0 if z<2.3 else 2.3+(z-2.3)*2.6) for x,z in path]
    v=[(x,y,z) for x,z in path]+[(x,y,z) for x,z in o]+[(x,y+.5,z) for x,z in path]; obj('arch',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(i,2*n+i,2*n+i+1,i+1) for i in range(n-1)],D,False)
    lathe('urn',[(0,0),(.30,0),(.30,.06),(.16,.12),(.12,.24),(.34,.52),(.40,.78),(.30,.98),(.24,1.04),(.33,1.12),(.30,1.13),(0,1.0)],H['mats']['pale'],56,(-1.62,-5.35,0)); area((1.2,-7.2,2.6),(-.3,-3.5,.5),1.2,120,(1,.95,.88))
    def f(t):
        q,r,w=walk(1.7*t+.2); q['pitch']-=10*io((t-1.6)/1.4); p.pose(**q); yy=-4.55+.55*t; p.place(-.42+.05*math.sin(t),yy,86+w,roll=r); k=out3(t/4.4)
        look(c,(.35-.15*k,mix(-8.62,-7.05,k),mix(1.02,.86,k)),(.10,0,mix(1.38,1.62,k)),(-.4,yy+.6*k,.7))
    return f
def lookup():
    H=hall(PICS); R,L=numeral(); p=Penguin(150000); c=camera(38,1.8); m=H['mats']; column(-2.55,-3.60,m['dark'],m['pale'],m['gilt'])
    def f(t):
        g=1-io((t-.55)/.25); q,r,w=walk(1.7*min(t,.8)+.1,g); y=-1.95+.55*min(t,.68)
        up=curve([(0,0),(.95,0),(1.5,-30),(1.85,-27),(2.3,-40)],t); q['pitch']=q['pitch']*g+up; q['bend']=.18*up; q['yaw']=curve([(1.55,0),(1.9,9),(2.6,4)],t); q['roll']=q['roll']*g+curve([(1.6,0),(1.95,-13),(2.7,-9)],t); q['flapL']=q['flapR']=mix(8,q['flapL'],g)
        p.pose(**q); p.place(-.22,y,90+w*g,roll=r*g); k=t/2.8; look(c,mixv((-4.25,-3.35,.50),(-4.0,-3.25,.46),k),mixv((.0,-.75,1.02),(.0,-.75,1.14),io(k)),(-.2,y,.8))
    return f
TAPS=(.42,.80,1.26)
def nudge():
    H=hall(PICS); R,L=numeral(); p=Penguin(190000); c=camera(58,2.2); L0=L.location.copy()
    def f(t):
        hit=0
        for i,h in enumerate(TAPS):
            d=t-h; hit=max(hit,math.exp(-(d/.055)**2) if d<0 else math.exp(-(d/(.075 if i<2 else .30))**2))
        s=0 if t<TAPS[2] else .205*(.62*out3((t-TAPS[2])/.30)+.38*io((t-TAPS[2]-.5)/.5)); s+=.012*(t>TAPS[0])+.012*(t>TAPS[1]); L.location=(0,s,0)
        push=min(s,.12); q=dict(lean=mix(3,9,hit),bend=mix(4,9,hit),pitch=mix(6,6,hit),flapL=14+20*hit,flapR=5); e=io((t-1.95)/.3); q['roll']=16*e; q['yaw']=-20*e; q['lean']-=3*e
        p.pose(**q); p.place(-.10,-.985-.03*(1-hit)+push*.7*hit,90); k=t/2.6; look(c,mixv((-2.35,-2.05,1.02),(-2.2,-1.85,.98),k),(-.08,-.78,.66),(-.16,-.60,.75))
    return f
def lean():
    H=hall(PICS); R,L=numeral(); L.location=(0,.217,0); p=Penguin(170000); c=camera(34,2.2); area((-1.5,-5.3,1.25),(-.75,-2.4,.88),.45,30,(1,.96,.9))
    def f(t):
        g=1-io((t-1.0)/.25); q,r,w=walk(1.7*min(t,1.25)+.3,g); y=-1.9-.55*min(t,1.12); q['flapL']=q['flapR']=mix(8,q['flapL'],g)
        q['yaw']=curve([(1.3,0),(1.55,-24),(1.95,-24),(2.15,3)],t); q['pitch']=q['pitch']*g+curve([(1.3,0),(1.55,-6),(1.95,-6),(2.15,4)],t); q['roll']=q['roll']*g+curve([(1.3,0),(1.6,-6),(2.0,-6),(2.2,0)],t)
        a=curve([(.2,0),(.75,2.2),(1.0,2.0),(1.6,4.8),(1.8,4.6),(2.5,6.4)],t); R.rotation_euler=(0,math.radians(a),0)
        p.pose(**q); p.place(-.75,y,-86+w*g,roll=r*g); k=t/2.6; look(c,(-.35,mix(-5.9,-5.65,k),.62),(.05,0,mix(1.62,1.66,k)),(-.75,y-.2,.8))
    return f
def topple():
    H=hall(PICS); R,L=numeral(); L.parent=None; L.data.transform(Matrix.Translation(-Vector((-.1025,-CELL*2,3.5*CELL)))); p=Penguin(110000); c=camera(27); PV=H['pics']
    def held(t):                                                   # the loose block rides in its hole, slides out of the front, then drops
        a=math.radians(tip(t)); x,z=-.1025,.7175; return (x*math.cos(a)+z*math.sin(a),mix(-.193,-.66,io((t-.44)/.24)),z*math.cos(a)-x*math.sin(a))
    HOP=[(0,held(0),0),(.68,held(.68),tip(.68)),(.98,(-.62,-1.05,CELL/2),-90),(1.20,(-.88,-1.27,CELL/2),-180),(1.36,(-1.0,-1.36,CELL/2),-270)]
    def f(t):
        R.rotation_euler=(0,math.radians(tip(t)),0)
        i=max(j for j in range(len(HOP)) if HOP[j][0]<=t); a=HOP[i]; b=HOP[min(i+1,len(HOP)-1)]; k=cl((t-a[0])/(b[0]-a[0])) if b[0]>a[0] else 0
        q=mixv(a[1],b[1],k); h={1:.10,2:.13,3:.05}.get(i,0)*4*k*(1-k); fall=i==1; z=mix(a[1][2],b[1][2],k**2 if fall else k)+h; L.location=held(t) if i==0 else (q[0],q[1],z); L.rotation_euler=(0,math.radians(tip(t) if i==0 else mix(a[2],b[2],k)),math.radians(22*io((t-.7)/.6)))
        b=t-HIT-.04; hop=.17*4*(b/.34)*(1-b/.34) if 0<b<.34 else 0; j=io(b/.10)*(1-io((b-.42)/.5)); land=math.exp(-((b-.38)/.05)**2) if b>0 else 0
        yaw=curve([(0,-52),(1.9,-52),(2.12,-58),(2.4,10),(3.6,10),(3.85,-34),(4.9,-34),(5.2,8),(7.0,8),(7.25,-12),(8.4,-12)],t); pit=curve([(0,-14),(1.3,-10),(1.9,8),(2.4,0),(3.65,0),(3.9,14),(4.9,12),(5.2,-2)],t); ro=curve([(2.5,0),(2.8,12),(3.5,12),(3.75,0),(5.5,0),(5.8,-9),(6.9,-9),(7.2,0)],t)
        sh=curve([(2.75,0),(2.95,1),(3.15,1),(3.4,0)],t)
        p.pose(yaw=yaw,pitch=pit,roll=ro,flapL=10+82*j+46*sh,flapR=10+82*j+46*sh,ruffle=.55*j,stretch=1+.05*(hop>0)-.05*land,liftL=.02*(hop>0),liftR=.02*(hop>0)); p.place(-1.95,-1.75,-62,z=hop)
        for n,a in dict(storm=-3.2,ruff=5.5,hat=-2.2).items(): b=t-HIT; PV[n].rotation_euler=(0,math.radians(a*(1-math.exp(-b*4)*math.cos(b*11)) if 0<b<1.1 else a if b>0 else 0),0)
        s=shake(t) if t<2.35 else 0; look(c,(.35,-8.35,1.42+.030*s),(.35,0,1.72-.035*s),roll=.25*s)
    return f
if __name__=='__main__':
    shot,out,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); smp=int(sys.argv[6]) if len(sys.argv)>6 else 20
    os.makedirs(out,exist_ok=True); s=reset(smp); f=globals()[shot](); s.cycles.adaptive_threshold=.07; s.render.resolution_percentage=int(os.environ.get('PCT','100'))
    for n in range(a,b,st):
        o=f'{out}/{n:04d}.png'
        if os.path.exists(o): continue
        t0=time.time(); mb=shot=='topple' and 13<=n<=33; s.render.use_motion_blur=mb
        if mb:        # real motion blur on the fall: key the neighbours, linear in between
            mv=[x for x in bpy.data.objects if x.name in ('seven','loose')]
            for d in (-1,0,1):
                f((n+d)/FPS)
                for x in mv: x.keyframe_insert('location',frame=n+d); x.keyframe_insert('rotation_euler',frame=n+d)
            for x in mv:
                for fc in x.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
                    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
            s.frame_set(n)
        else:
            for x in bpy.data.objects:
                if x.name in ('seven','loose'): x.animation_data_clear()
        f(n/FPS); s.render.filepath=o
        s.render.use_border=False
        if shot=='topple' and n>STILL and not os.environ.get('FULL'):       # after the room is still, only the penguin's patch is drawn again (FULL=1 draws it all, for stills)
            s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=BOX
        bpy.ops.render.render(write_still=True); print('F',shot,n,round(time.time()-t0,1),flush=True)
