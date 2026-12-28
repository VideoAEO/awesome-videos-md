# Tile Chain, the 3D part: a chain of icon tiles runs along a curve and stacks into your logo.
from lib import *
which,mode,arg=cli();IN=which=='intro'
s=reset(samples=8)
T_SN=1.12 if IN else 1.42      # all tiles are one
END=T_SN+.18
Z1=10.;cam=camera(30);UPP=2*Z1*math.tan(math.radians(15))/1080;TS=300*UPP
# ---- materials
def gl(n,c,r=.22,e=0):return mat(n,c,r,e,c,coat=.6)
mW=gl('w',(.86,.90,1,1),.3);mS=gl('s',lin(LIGHT));mI=gl('i',lin(DEEP));mB=gl('b',lin(TILE));mD=mat('d',lin(mix(DARK,LIGHT,.12)),.5,0,lin(DARK),coat=.12)
mC=gl('c',lin(PALE))
# ---- icons, drawn as flat shapes then raised. tile size 1
H=.10
def tri(cx,cy,r,k=.2,rot=0):
    q=[(cx+r*math.cos(rot+i*2*math.pi/3),cy+r*math.sin(rot+i*2*math.pi/3)) for i in range(3)];o=[]
    for i in range(3):
        p,a,b=q[i],q[i-1],q[(i+1)%3];A=[L(p[j],a[j],k) for j in(0,1)];B=[L(p[j],b[j],k) for j in(0,1)]
        for n in range(9):
            t=n/8;o.append(tuple((1-t)**2*A[j]+2*t*(1-t)*p[j]+t*t*B[j] for j in(0,1)))
    return o
def ln(*a):return capsule(*a)
def star(r,k=.26,w=.05,n=10):
    o=[]
    for i in range(4):
        a=i*math.pi/2
        for t in[j/n for j in range(n)]:
            p0=(r*math.cos(a),r*math.sin(a));p2=(r*math.cos(a+math.pi/2),r*math.sin(a+math.pi/2));c=(k*.3*r*math.cos(a+math.pi/4),k*.3*r*math.sin(a+math.pi/4))
            o.append(tuple((1-t)**2*p0[j]+2*t*(1-t)*c[j]+t*t*p2[j] for j in(0,1)))
    return o
def bubble(w,h,r,cx=0,cy=0):
    p=rrect(w,h,r,10,cx,cy);x,y=cx-w/2+r,cy-h/2;i=33
    return p[:33]+[(x+.10,y),(x-.02,y-.15),(x-.02,y)]+p[33:]
I=[ # (tile colour, [(shapes, icon colour)])
 (mW,[([rrect(.62,.44,.11)],mB,0),([tri(.02,0,.13)],mW,.04)]),                                  # video
 (mI,[([circle(.2,-.06,.06),circle(.125,-.06,.06)[::-1]],mW,0),([ln((.10,-.10),(.24,-.24),.05)],mS,0)]), # search
 (mS,[([bubble(.62,.42,.14,0,.05)],mW,0),([circle(.04,-.14,.05)],mI,.03),([circle(.04,0,.05)],mI,.03),([circle(.04,.14,.05)],mI,.03)]), # answer
 (mD,[([star(.33)],mC,0)]),                                                                     # spark
 (mW,[([ln((-.2,-.2),(-.2,-.06),.055)],mS,0),([ln((0,-.2),(0,.08),.055)],mB,0),([ln((.2,-.2),(.2,.22),.055)],mI,0)]), # results
 (mI,[([rrect(.44,.58,.07)],mW,0),([ln((-.12,.16),(.12,.16),.026)],mB,.03),([ln((-.12,.05),(.12,.05),.02)],mS,.03),([ln((-.12,-.05),(.12,-.05),.02)],mS,.03),([ln((-.12,-.15),(.02,-.15),.02)],mS,.03)]), # article
 (mB,[([ln((x,-h),(x,h),.036)],mW,0) for x,h in((-.26,.05),(-.13,.16),(0,.26),(.13,.12),(.26,.06))]), # voice
 (mS,[([circle(.28),circle(.235)[::-1]],mI,0),([[(x*.5,y) for x,y in circle(.26)],[(x*.36,y*.9) for x,y in circle(.26)][::-1]],mI,0),([ln((-.24,0),(.24,0),.022)],mI,0)]), # web
 (mW,[([circle(.27),circle(.205)[::-1]],mI,0),([ln((0,0),(0,.13),.03)],mB,0),([ln((0,0),(.09,-.05),.03)],mB,0)]), # time
 (mD,[([ln((-.2,.02),(-.06,-.14),.05)],mS,0),([ln((-.06,-.14),(.22,.18),.05)],mS,0)]),          # done
]
D=.2
def tile(k,c,parts):
    g=empty(f'tile{k}');g.scale=(TS,)*3
    curve_shape('t',[rrect(1,1,min(RAD,.4999),20)],D,.03,c,g,res=6)
    for j,(sh,m,z) in enumerate(parts):curve_shape('i',sh,H,.016,m,g,z=D/2+z)
    return g
order=list(range(10)) if IN else [6,3,0,7,2,9,4,1,8,5]
tiles=[tile(k,I[i][0],I[i][1]) for k,i in enumerate(order)]
lg,mb,mw=logo(D,emit=.55);lg.scale=(TS,)*3
back_=mat('bg',lin(mix(TILE,'#0a0a20',.80)),.85,.0,spec=.1)
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=60);bg=bmobj('bg',bm,back_);bg.location.z=-1.8
# ---- light
sp=bpy.data.lights.new('sp','SPOT');sp.energy=1400;sp.color=lin(mix(TILE,'#ffffff',.6))[:3];sp.spot_size=math.radians(100);sp.spot_blend=1;sp.shadow_soft_size=1;so=bpy.data.objects.new('sp',sp);bpy.context.collection.objects.link(so);so.location=(0,1,9)
world(lin(mix(TILE,'#ffffff',.85)),.42)
area((-5,8,8),3,1250,(1,1,1));area((7,3,7),3,140,lin(PALE));area((-3,-8,6),5,90,lin(PALE))
# ---- path: comes in huge past the camera, round one side, up into the middle
P_IN=[(6.6,-2.6,4.4),(4.4,.2,3.2),(1.9,1.35,2.2),(-1.2,1.45,1.5),(-3.3,.95,.9),(-3.75,-.6,.5),(-2.6,-1.6,.25),(-1.15,-1.2,.08),(0,0,0),(.9,1.3,0)]
P_OUT=[(-6.2,2.4,4.8),(-3.9,1.0,3.4),(-1.7,-.9,2.4),(.9,-1.5,1.7),(3.2,-1.05,1.0),(3.8,.4,.5),(2.7,1.6,.25),(1.25,1.25,.08),(0,0,0),(-.8,-1.4,0)]
pts=[V(p) for p in(P_IN if IN else P_OUT)]
def cr(p0,p1,p2,p3,t):return .5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)
smp=[];
ex=[pts[0]*2-pts[1]]+pts
for i in range(1,len(ex)-2):
    for n in range(60):smp.append(cr(ex[i-1],ex[i],ex[i+1],ex[i+2],n/60))
smp.append(pts[-2]);acc=[0]
for a,b in zip(smp,smp[1:]):acc.append(acc[-1]+(b-a).length)
TOT=acc[-1]
def at(d): # distance BEFORE the end of the path; past the start it runs straight on
    q=TOT-d
    if q<=0:return smp[0]+(smp[0]-smp[1]).normalized()*(-q)
    if q>=TOT:return smp[-1].copy()
    lo,hi=0,len(acc)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if acc[m]<=q:lo=m
        else:hi=m
    return smp[lo].lerp(smp[hi],(q-acc[lo])/(acc[hi]-acc[lo]+1e-9))
def ang(d):
    e=.05;v=at(max(0,d))-at(max(0,d)+e);return math.atan2(v.y,v.x)
A0=ang(0)
def update(t):
    # leader runs ahead and brakes; the gap between tiles closes last, so they stack like cards
    h=P(t,-.95,T_SN-.24);dl=(TOT+.6)*(1-h)**2.1 if h<1 else 0
    gp=1-ioC(P(t,T_SN-.72,T_SN+.02))
    for k,o in enumerate([lg]+tiles):
        d=dl+k*1.36*TS*gp*(1 if k else 0);p=at(d);fl=ioC(P(gp,.62,1));p.z*=fl   # the curve lies flat before the tiles overlap
        a=ang(d)-A0;a=(a+math.pi)%(2*math.pi)-math.pi
        w=min(1,d/(1.2*TS));a*=w
        sw=math.sin(t*5+k*1.1)*.10*fl
        sz=L(.05,1,fl) if k else 1;z=-(.17+.15*sz*k+.034*k)*min(1,k)
        q=1
        if k==0:
            b=P(t,T_SN-.04,T_SN+.46);q=1+.17*math.sin(math.pi*min(1,b*1.5))*(1-b)-.035*math.sin(math.pi*cl((b-.62)/.38))
        elif t>T_SN+.03:q=1e-3
        setm(o,M.Translation(p+V((0,0,z+(.35*(q-1)*3 if k==0 else 0))))@M.Rotation(a,4,'Z')@M.Rotation(sw+.22*gp*min(1,p.z/2),4,'Y')@M.Rotation(sw*.8-.18*gp*min(1,p.z/2),4,'X')@M.Diagonal((TS*q,TS*q,TS*q*sz,1)))
    k=oC(P(t,0,T_SN));look(cam,(L(-.5 if IN else .6,0,k),L(-.9,0,k),L(Z1+.6,Z1,k)),(0,0,0),L(-.10 if IN else .10,0,k))
N=round(END*FPS);bake(update,[cam,lg]+tiles,0,N,4)
if mode=='stills':render(HERE+'/stills3d/'+which,[round(float(x)*60) for x in arg.split(',')],size=40)
else:render(HERE+'/frames3d/'+which,range(N) if mode=='all' else sorted({min(N-1,round(float(x)*60)) for x in arg.split(',')}),size=100)
# ---- after the stack: the tile itself is drawn by the finish, so its soft shadow fades out over 12 frames onto the empty background
out=HERE+'/frames3d/'+which+'/'
if mode!='stills' and not os.path.exists(out+'plate.png'):
    s.frame_set(N);s.render.use_motion_blur=False
    def shot(name):s.render.filepath=out+name;bpy.ops.render.render(write_still=True)
    for o in lg.children:o.visible_camera=False
    for o in tiles+[c for q in tiles for c in q.children]:o.hide_render=True
    shot('shadow.png')
    for o in lg.children:o.hide_render=True
    shot('plate.png')
    from PIL import Image
    a,b=(Image.open(out+n).convert('RGB') for n in('shadow.png','plate.png'))
    for i in range(12):x=(i+1)/13;Image.blend(a,b,x*x*(3-2*x)).save(f'{out}{N+i:04d}.png')
