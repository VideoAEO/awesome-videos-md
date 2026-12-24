"""Every 3D shot of the film. python shots.py <shot> <outdir> [--every N] [--scale .5] [--samples 32]
Times are in seconds inside the shot; the film runs at 24 fps."""
import sys, math, os, argparse; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, studio as S, puck
from mathutils import Euler, Quaternion, Vector, Matrix
A=argparse.ArgumentParser(); A.add_argument('shot'); A.add_argument('out'); A.add_argument('--every',type=int,default=1); A.add_argument('--scale',type=float,default=1); A.add_argument('--samples',type=int,default=32); A.add_argument('--a',type=int,default=0); A.add_argument('--b',type=int,default=9999); A.add_argument('--tex',default='tex'); a=A.parse_args(); FPS=24
D=math.radians; cl=lambda x:max(0.,min(1.,x)); u=lambda t,a,b:cl((t-a)/(b-a))
io=lambda x:x*x*x*(x*(6*x-15)+10); out=lambda x,p=4:1-(1-x)**p; inn=lambda x,p=3:x**p; mix=lambda p,q,x:p+(q-p)*x; mv=lambda p,q,x:[mix(i,j,x) for i,j in zip(p,q)]
LEN=dict(rim=2.2,turn=5.4,whip=20/24,burst=3.6,coil=2.4,pins=2.4,cell=2.4,seat=3.7,front=5.2,push=1.3,away=1.7)
sh=a.shot; s=S.setup(a.samples,(int(1280*a.scale),int(720*a.scale)),FPS); P=puck.build(a.tex); R=P['root']; R.rotation_mode='QUATERNION'; N=round(LEN[sh]*FPS); C=S.cam(85); s.cycles.adaptive_threshold=.035
Q=lambda x,y,z:Euler((D(x),D(y),D(z))).to_quaternion()
key=lambda o,f,*c:[o.keyframe_insert(k,frame=f) for k in c]
def dim(f,g,edge=1):      # turn every lamp down to a share g of its power; the edge lamp keeps the rim readable
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']:
        e=o.get('e0') or o.data.energy; o['e0']=e; o.data.energy=e*(g if not o.get('edge') else edge); o.data.keyframe_insert('energy',frame=f)
def rig(k=1,strip=True):
    S.soft((-3,2.6,6),(0,0,0),(3,3),400*k,(1,.96,.90)); S.soft((5,3,3),(0,0,0),(1.2,5),240*k,(.86,.95,1)); S.soft((0,-6,1.5),(0,0,0),(5,1),80*k,(1,.88,.76))
rest={n:o.location.copy() for n,o in P.items() if hasattr(o,'location')}; br=[o.location.copy() for o in P['bolts']]; sr=[o.location.copy() for o in P['small']]
if sh=='rim':        # the edge skims past, almost black, one crescent of light running round it
    C.data.dof.use_dof=True; C.data.dof.aperture_fstop=.9
    top=S.soft((-3,4.2,-.6),(0,0,0),(3.0,1.0),1100,(1,.93,.80)); S.soft((3.5,3.2,-1.6),(0,0,0),(1,3),260,(.8,.95,1))
    def pose(t,f):
        x=io(u(t,-.6,2.8)); R.rotation_quaternion=Q(mix(-20,-9,x),mix(18,6,x),mix(0,26,x)); R.location=(mix(.15,-.10,x),mix(-.62,-.70,x),0); key(R,f,'location','rotation_quaternion'); S.aim(C,(0,.0,3.35),(0,0,0)); C.data.dof.focus_distance=3.1; key(top,f,'location')
        top.location=(mix(-4.5,2.2,x),4.2,-1.3); key(top,f,'location')
elif sh=='turn':     # back plate: two wedges of light sweep round it; then a fast flip to the open face
    k=S.soft((-4,1,4.5),(0,0,0),(1.7,2.6),330,(1,.94,.84)); k2=S.soft((4,-3,4),(0,0,0),(1.0,3),110,(1,.86,.70)); S.soft((3,5,-1),(0,0,0),(4,.7),160,(.8,.95,1))
    def pose(t,f):
        fl=u(t,2.45,3.35); e=out(inn(fl,1.6) if fl<.5 else fl,2.6); a0=180+mix(-7,6,u(t,0,2.45)); tail=out(u(t,3.0,5.6),2)
        R.rotation_quaternion=Quaternion(Vector((.42,.908,0)).normalized(),D(a0+174*io(fl)+7*tail))@Q(0,0,mix(-26,8,t/5.4)); R.rotation_quaternion=Q(*mv((13,-15,0),(-13,14,0),io(fl)))@R.rotation_quaternion; R.location=(0,.02*math.sin(t),0); key(R,f,'location','rotation_quaternion')
        th=mix(195,25,io(u(t,-.5,2.7))) if t<2.7 else mix(205,118,out(u(t,2.7,5.4),2)); k.location=(5*math.cos(D(th)),3.6*math.sin(D(th))+.6,4.2); k.rotation_euler=(-k.location).to_track_quat('-Z','Y').to_euler(); key(k,f,'location','rotation_euler'); k.data.energy=mix(0,330,io(u(t,0,.5)))*mix(1,.0,u(t,2.45,2.85))+mix(0,380,io(u(t,2.95,4.0))); k.data.keyframe_insert('energy',frame=f)
        S.aim(C,(0,0,11.2),(0,0,0))
elif sh=='whip':     # joins turn to burst: from the open face, winding up into the spin that burst carries on
    rig(.9); S.soft((-6,1,2),(1,0,0),(2.5,4),420,(1,.94,.84)); S.soft((-1,-5,-1),(0,0,0),(5,2),200,(1,.8,.5)); S.soft((-4.5,3.2,-3.2),(0,0,0),(.8,3.5),260,(1,.90,.74))['edge']=1; T0=103/24; fl=u(T0,2.45,3.35)
    q0=Q(-13,14,0)@Quaternion(Vector((.42,.908,0)).normalized(),D(360+7*out(u(T0,3.0,5.6),2)))@Q(0,0,mix(-26,8,T0/5.4)); y0=.02*math.sin(T0); a1=-260*(1-io(.55/1.3))
    def pose(t,f):
        x=max(0,t*24/20); w=io(min(1,x)); R.rotation_quaternion=q0.slerp(Quaternion(),w)@Quaternion((0,1,0),D(-360+(360+a1)*x**1.54)); R.location=(0,y0*(1-w),0); key(R,f,'rotation_quaternion','location'); S.aim(C,(0,0,mix(11.2,9.6,w)),(0,0,0)); dim(f,.07)
elif sh=='burst':    # one more spin, then every layer slides off along the axis and floats
    rig(.9); S.soft((-6,1,2),(1,0,0),(2.5,4),420,(1,.94,.84)); S.soft((-1,-5,-1),(0,0,0),(5,2),200,(1,.8,.5)); S.soft((-4.5,3.2,-3.2),(0,0,0),(.8,3.5),260,(1,.90,.74))['edge']=1; ax={'body':-1.55,'board':-.62,'clampA':-.12,'clampB':-.02,'coil':.36,'cell':.88,'cover':1.42,'lens':1.88}
    def pose(t,f):
        sp=io(u(t,-.55,.75)); g=out(u(t,.62,1.75),4); dr=u(t,1.2,3.6)
        R.rotation_quaternion=Q(*mv((0,0,0),(-20,-56,0),io(u(t,.35,1.7))))@Quaternion((0,1,0),D(-(1-sp)*260))@Q(0,0,mix(0,34,t/3.6)); R.location=mv((0,0,0),(.10,.05,0),g); key(R,f,'rotation_quaternion','location')
        for n,z in ax.items(): o=P[n]; o.location=(0,0,z*g*(1+.10*dr)); key(o,f,'location')
        P['clampA'].location.y=.10*g; P['clampB'].location.y=-.10*g; key(P['clampA'],f,'location'); key(P['clampB'],f,'location')
        for i,(o,b) in enumerate(zip(P['bolts']+P['small'],br+sr)):
            q=out(u(t,.50+.02*(i%5),1.8),4); z=(1.30+.35*(i%3)) if i<4 else (1.05+.33*((i*5)%4)); o.location=(b.x*(1+(.1 if i<4 else .75)*q),b.y*(1+(1.5 if i<4 else .75)*q),b.z+z*q*(1+.12*dr)); o.rotation_euler=(D(22*q*((i%3)-1)+8*dr),D(18*q*((i%2)*2-1)),D(520*q+30*dr)); key(o,f,'location','rotation_euler')
        S.aim(C,(0,0,mix(9.6,11.0,g)-.5*dr),(0,0,0)); dim(f,mix(.07,1,io(u(t,.30,1.0))),1-io(u(t,.35,.95)))
elif sh in('coil','pins','cell'):
    C.data.dof.use_dof=True
    if sh=='coil':   # the copper spiral floats over the blue board
        for n in('cell','cover','lens'): P[n].location.z=9
        for o in P['small'][4:]: o.location.z=9
        P['coil'].location=(0,0,.20); C.data.lens=100; C.data.dof.aperture_fstop=.30
        l=S.soft((-2,3,2.2),(0,0,.2),(1.4,1.4),150,(1,.93,.82)); S.soft((3,.5,1.0),(0,0,.2),(.5,2.5),60,(.8,.95,1)); S.soft((0,-3,2.5),(0,0,.2),(3,.5),26,(1,.8,.6))
        def pose(t,f): x=t/2.4; S.aim(C,(mix(-.95,-.70,x),-1.55,1.35),(.24,-.03,.10),D(-14)); C.data.dof.focus_distance=(Vector(C.location)-Vector((.02,-.16,.25))).length; l.location=(mix(-2.6,-.6,x),3,2.2); key(l,f,'location')
    if sh=='pins':   # along the rim: contacts, clamp edge and a bolt head, focus pulls from front to back
        C.data.lens=95; C.data.dof.aperture_fstop=.60; l=S.soft((-2.5,2.0,2.4),(.4,.4,0),(1.2,1.2),46,(1,.93,.82)); S.soft((2.6,1.4,.9),(.4,.5,0),(.4,2.5),26,(.8,.95,1)); S.soft((.5,3.4,1.0),(.2,.6,0),(2.5,.5),40,(1,.86,.66))
        def pose(t,f):
            x=t/2.4; S.aim(C,(mix(-1.02,-.86,x),mix(-.72,-.80,x),.50),(.27,.62,.10),D(-6)); p=Vector((-.2075,.345,.125)).lerp(Vector((-.13,.596,.08)),io(u(t,.30,1.15))); C.data.dof.focus_distance=(p-Vector(C.location)).dot(C.rotation_quaternion@Vector((0,0,-1))); l.location=(mix(-3,-1.2,x),2.0,2.4); key(l,f,'location')
    if sh=='cell':   # low over the gold fan, pellet sharp
        P['lens'].location.z=9; C.data.lens=128; C.data.dof.aperture_fstop=.36; l=S.soft((-1.6,2.4,1.3),(0,0,.08),(1.0,.5),15,(1,.92,.78)); S.soft((2.2,1.2,1.4),(0,0,.08),(.4,2),8,(.85,.95,1))
        def pose(t,f): x=t/2.4; S.aim(C,(mix(.42,.56,x),-.98,.62),(.115,.02,.078),D(9)); C.data.dof.focus_distance=(Vector(C.location)-Vector((0,-.02,.10))).length; l.location=(mix(-2.1,.3,x),2.4,1.3); key(l,f,'location')
elif sh=='seat':     # low side view: cover drops, bolts drive home, camera climbs to look straight down
    rig(.62); S.soft((-6,-1.5,1.2),(0,0,0),(.8,4),120,(1,.9,.75)); S.soft((-7,3,5),(0,0,0),(.7,4),150)
    def pose(t,f):
        g=io(u(t,.0,1.0)); P['cover'].location.z=.34*(1-g); P['lens'].location.z=.52*(1-g); P['cell'].location.z=0
        for n in('cover','lens'): key(P[n],f,'location')
        for i,(o,b) in enumerate(zip(P['bolts'],br)): q=io(u(t,.15+.07*i,1.35+.07*i)); o.location=(b.x,b.y,b.z+.46*(1-q)); o.rotation_euler=(0,0,D(-900*(1-q))); key(o,f,'location','rotation_euler')
        for o,b in zip(P['small'],sr): q=g if abs(b.z-.112)<.01 else 1; o.location=(b.x,b.y,b.z+.60*(1-q)); key(o,f,'location')
        c=io(u(t,.75,3.7)); el=D(mix(9,90,c)); dist=mix(5.6,13.2,c); az=D(mix(-128,-90,c)); R.rotation_quaternion=Q(0,0,mix(-22,0,c)); key(R,f,'rotation_quaternion')
        cx=mix(0.12,1.45,c); up=Vector((0,1,0)); loc=Vector((math.cos(az)*math.cos(el)*dist,math.sin(az)*math.cos(el)*dist,math.sin(el)*dist)); fw=(-loc).normalized(); ref=Vector((0,0,1)).lerp(Vector((0,1,0)),c) ; rt=fw.cross(ref).normalized(); upv=rt.cross(fw); M=Matrix((rt,upv,-fw)).transposed(); loc=loc+rt*cx+upv*mix(.10,0,c); C.location=loc; C.rotation_mode='QUATERNION'; q=M.to_quaternion(); 
        if C.rotation_quaternion.dot(q)<0: q.negate()
        C.rotation_quaternion=q
elif sh in('front','push','away'):
    rig(.62); S.soft((-6,-1.5,1.2),(0,0,0),(.8,4),120,(1,.9,.75)); sw=S.soft((-7,3,5),(0,0,0),(.7,4),150)
    def pose(t,f):
        if sh=='front': d=mix(13.2,14.1,out(u(t,0,5.2),2)); x=1.45*d/13.2; sw.location=(mix(-7,7,t/5.2),3,5); sw.rotation_euler=(-sw.location).to_track_quat('-Z','Y').to_euler(); key(sw,f,'location','rotation_euler')
        elif sh=='away': d=mix(5.2,19.5,out(u(t,0,1.7),3.2)); x=0; sw.location=(-7,3,5)
        else: q=u(t,0,1.3); w=inn(q,2.4); d=14.1*(1.05/14.1)**w; x=1.45*14.1/13.2*(d/14.1)**1.05*(1-w)
        S.aim(C,(x,0,d),(x,0,0))
import stage; stage.apply('dark' if sh in('turn','whip','burst') else 'light',.05 if sh=='rim' else .35)
S.motion_blur(sh not in('coil','pins','cell','front'),.5)
for f in range(-1,N+1): pose(f/FPS,f); key(C,f,'location','rotation_quaternion'); C.data.dof.use_dof and C.data.dof.keyframe_insert('focus_distance',frame=f)
os.makedirs(a.out,exist_ok=True)
for f in range(a.a,min(N,a.b),a.every):
    p=f'{a.out}/{f:04d}.png'
    if os.path.exists(p): continue
    s.frame_set(f); S.render(p)
print('DONE',sh,N)
