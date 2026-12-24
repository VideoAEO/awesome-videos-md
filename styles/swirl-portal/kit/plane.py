"""A paper plane that follows a drawn line. python plane.py <world|cut> <first> <last> <outdir> [samples] [scale%]
cut = the plane alone on a clear background (for the drawing stage); world = the same curve over the dunes."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3 import *
import json
look,F0,F1,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; smp=int(sys.argv[5]) if len(sys.argv)>5 else 24; pct=int(sys.argv[6]) if len(sys.argv)>6 else 100
S=reset(samples=smp); S.render.resolution_percentage=pct; os.makedirs(out,exist_ok=True); H=hexc
# the curve, in screen pixels of a 1280 x 720 frame (the page draws the same points)
KEY=[(235,470),(330,520),(450,500),(560,400),(660,270),(790,210),(900,270),(905,370),(815,405),(745,340),(800,235),(930,170),(1080,130),(1260,90),(1420,70)]
def cr(p,t):
    i=min(len(p)-2,int(t)); u=t-i; a,b,c,d=[p[max(0,min(len(p)-1,k))] for k in(i-1,i,i+1,i+2)]
    return tuple(.5*((2*b[k])+(-a[k]+c[k])*u+(2*a[k]-5*b[k]+4*c[k]-d[k])*u*u+(-a[k]+3*b[k]-3*c[k]+d[k])*u**3) for k in(0,1))
P=[cr(KEY,i/60) for i in range((len(KEY)-1)*60+1)]; acc=[0]
for q,w in zip(P,P[1:]): acc.append(acc[-1]+math.hypot(w[0]-q[0],w[1]-q[1]))
def at(d): 
    d=max(0,min(acc[-1],d)); i=int(np.searchsorted(acc,d)); return P[min(len(P)-1,i)]
json.dump([P[::6],acc[-1]],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'path.json'),'w'))
LENS=32; CAMZ=5.2; PITCH=math.radians(3.5); cam=camera((0,0,CAMZ),(0,10,CAMZ+10*math.tan(PITCH)),LENS); fpx=1280*LENS/36
from mathutils import Matrix
bpy.context.view_layer.update(); MW=cam.matrix_world.copy()
def world(px,py,d): return MW@Vector(((px-640)/fpx*d,-(py-360)/fpx*d,-d))
pap=mat('pap',H('#FFFDF6'),.85,bump=(20,.08,5,.01)); edge=mat('stripe',H('#FF5A4F'),.8); 
# dart, nose along +x, up +z
v=[(1.05,0,0),(-.95,.62,.10),(-.95,.10,.05),(-.95,-.62,.10),(-.95,-.10,.05),(-.88,0,-.34),(1.05,.0,.0)]
parts=[([v[0],v[1],v[2]],pap),([v[0],v[4],v[3]],pap),([v[0],v[2],v[5]],pap),([v[0],v[5],v[4]],pap)]; e=bpy.data.objects.new('pl',None); S.collection.objects.link(e)
for tri,m in parts:
    o=mesh('pf',tri,[(0,1,2)],m); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; o.parent=e
for sy in(-1,1):
    a=Vector((1.05,0,.008)); b=Vector((-.95,sy*.62,.108)); c=Vector((-.95,sy*.50,.102)); o=mesh('st',[a,b,c],[(0,1,2)],edge); o.parent=e; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.02
D=7.0; e.scale=(.72,)*3
def pose(d):
    p=at(d); q=at(d+14); r=at(d+70); A=world(*p,D+ -1.2*math.sin(d/acc[-1]*3)); B=world(*q,D-1.2*math.sin((d+14)/acc[-1]*3)); f=(B-A).normalized() if (B-A).length>1e-5 else Vector((1,0,0))
    turn=(q[0]-p[0])*(r[1]-q[1])-(q[1]-p[1])*(r[0]-q[0]); bank=max(-1,min(1,turn/900)); vw=(cam.location-A).normalized(); up=(Vector((0,0,1))+vw*.34); up=(up-f*up.dot(f)).normalized(); side=up.cross(f); M=Matrix((f,side,up)).transposed(); return A,M.to_quaternion()@__import__('mathutils').Quaternion((1,0,0),-bank*.7)
e.rotation_mode='QUATERNION'
if look=='cut':
    S.render.film_transparent=True; world_flat((1,1,1),.42); sun((math.radians(50),0,math.radians(-60)),2.0,(1,1,1),.1); S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.color_mode='RGBA'
    A,q=pose(0); e.location=A; e.rotation_quaternion=q; render(f'{out}/cut'); sys.exit()
def h(x,y):
    a=y*.045+1.9*fbm(x*.010,y*.012,1,3); w=x*.085+2.2*fbm(x*.012,y*.014,4,3); r=0
    for k,(s,am) in enumerate(((1.0,8.5),(2.3,1.6))):
        ph=(w*s+a*.55*s+k*1.7)/(2*math.pi)%1; r+=am*(ph/.68 if ph<.68 else (1-(ph-.68)/.32))**1.25
    far=max(0,min(1,(y-20)/60)); return -11.0+r*(.55+.6*far)+.10*math.sin((x*.9+y*2.6)+3*fbm(x*.08,y*.08,2,2))*.35
xs=np.linspace(-1,1,520); ys=np.linspace(0,1,560); V=[];n=520
for v_ in ys:
    y=6+230*v_**1.7; hw=9+y*.72
    V+=[(x*hw,y,h(x*hw,y)) for x in xs]
sand=mat('sand',H('#E9A05A'),.9,bump=(9,.22,8,.05)); t=sand.node_tree; no=N(t,'ShaderNodeTexNoise',Scale=.05,Detail=5); r=ramp(t,[(.35,H('#DE8A49')),(.65,H('#F3BC7B'))]); t.links.new(no.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
mesh('dunes',V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],sand,True)
world_ramp([(0,H('#FFE0BE')),(.06,H('#F9CFC0')),(.2,H('#8CBBE6')),(.55,H('#3474C8')),(1,H('#184A9C'))],.95,((1,.96,.93),.9,2.3))
sun((math.radians(74),0,math.radians(-72)),4.6,H('#FFDDB0'),.012)
TOT=63
for f in range(F0,F1,int(os.environ.get("STEP",1))):
    u=f/(TOT-1); d=acc[-1]*(.10*u+.90*(u**1.15)) if 0 else acc[-1]*u**1.12*.985; A,q=pose(d); e.location=A; e.rotation_quaternion=q
    render(f'{out}/{f:04d}')
