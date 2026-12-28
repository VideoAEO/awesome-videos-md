import sys,json,os; sys.path.insert(0,'kit/blender')
import street
from street import *
from bpy_extras.object_utils import world_to_camera_view
def house(name,w,d,h,wallm,roofm,m,kind,seed):
    """prototype terrace house as one collection, front on -Y, origin at front left"""
    R=random.Random(seed); c=bpy.data.collections.new(name); before=set(bpy.data.objects)
    box(0,0,0,w,d,h,wallm)
    if kind=='gable':
        r=h+2.6; V=[(-.05,-.3,h),(w+.05,-.3,h),(w+.05,d+.3,h),(-.05,d+.3,h),(-.05,d/2,r),(w+.05,d/2,r)]; me=bpy.data.meshes.new('r'); me.from_pydata(V,[],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)]); me.materials.append(roofm); o=bpy.data.objects.new('r',me); bpy.context.collection.objects.link(o)
        box(w-.9,d/2-.5,h+1.2,w-.1,d/2+.5,r+.9,m['red']); 
        for i in range(3): cyl((w-.5,d/2-.32+.32*i,r+.9),(w-.5,d/2-.32+.32*i,r+1.3),.1,m['terra'],v=8)
    else:
        box(-.02,-.05,h,w+.02,.3,h+.5,m['stone']); box(0,.3,h-.1,w,d,h+.05,roofm); box(w*.3,d*.5,h,w*.3+1.6,d*.5+1.2,h+1.1,m['dark']); box(w*.6,d*.25,h,w*.6+1.4,d*.25+1.4,h+.35,m['glass'])
    k=2 if w<6 else 3
    for fl in range(int(h//3)):
        for i in range(k):
            x=w*(i+.5)/k; z=fl*3+1
            for yy,s in((-.03,-1),(d+.03,1)):
                lit=R.random()<.22; box(x-.55,min(yy,yy-.02*s),z,x+.55,max(yy,yy-.02*s)+.0,z+1.5,m['lit'] if lit else m['glass']); 
                box(x-.65,min(yy,yy+.06*s),z-.14,x+.65,max(yy,yy+.06*s),z,m['stone'])
    box(w*.12,-.05,0,w*.12+.95,0,2.1,m[R.choice(['dark','white','door1','door2'])])
    for o in set(bpy.data.objects)-before:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c,w
def inst(c,x,y,rz=0,s=1):
    e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=c; e.location=(x,y,0); e.rotation_euler=(0,0,rz); e.scale=(s,s,s); bpy.context.collection.objects.link(e)
def build(spp,q):
    s=reset(int(720*q),int(1280*q),spp,.55,'AgX - High Contrast'); m=mats(); street.LEAF=leafmat((.07,.12,.02)); L=street.LEAF
    m.update(terra=rough('terra',(.32,.12,.055),.8,3,.6),tile=rough('tile',(.23,.085,.045),.8,2,.6,30,.5),lit=M('lit',(.9,.6,.3),.5,Emission_Color=(1,.62,.25,1),Emission_Strength=2.6).m,door1=M('d1',(.03,.09,.16),.4).m,door2=M('d2',(.28,.05,.03),.4).m,flat=rough('flat',(.17,.17,.17),.9,1,.7,20),yard=rough('yard',(.10,.105,.06),.95,.25,.45,8),grass=rough('grass',(.045,.07,.018),.95,.02,.5,5))
    sky(17,62,.17,5.0,(1,.72,.42),.8); neighbours(m); shop(m); boxes(m,3.55,-.62)
    box(12.8,-.12,9,22,9,9.06,m['flat']); box(-16,-.12,7.4,-6.15,9,7.46,m['flat'])
    box(0.1,.4,7.3,5.5,8.9,7.36,m['flat']); box(3.3,4,7.3,4.9,6,7.75,m['glass'])
    box(-900,-600,-.6,900,1500,-.4,m['grass']); box(-260,-170,-.45,260,330,-.13,m['yard'])
    P=[house('h0',5.2,9,6.2,m['red'],m['slate'],m,'gable',1),house('h1',5.6,9,6.4,m['buff'],m['tile'],m,'gable',2),house('h2',6.4,9.5,9.2,m['cream'],m['slate'],m,'gable',3),house('h3',7.5,10,9.5,m['grey'],m['flat'],m,'flat',4),house('h4',5.0,8.5,6.0,m['cream'],m['tile'],m,'gable',5),house('h5',9.5,12,12.4,m['red'],m['flat'],m,'flat',6),house('h6',5.4,9,6.3,m['red'],m['tile'],m,'gable',7)]
    a=set(bpy.data.objects); leaves([(0,0,3.6,1.9,1.9,1.5),(.9,.3,4.6,1.3,1.3,1.1),(-.8,-.4,4.4,1.3,1.2,1.1)],1700,L,.26,3); cyl((0,0,0),(0,0,3),.15,m['wood']); T=bpy.data.collections.new('T')
    for o in set(bpy.data.objects)-a: bpy.context.collection.objects.unlink(o); T.objects.link(o)
    a=set(bpy.data.objects); K=[]
    for i,cc in enumerate([(.5,.5,.5),(.03,.03,.035),(.25,.03,.02),(.04,.10,.2),(.6,.6,.58)]):
        a=set(bpy.data.objects); cm=M('car',cc,.25,.3,Coat_Weight=.6).m; box(-2.1,-.88,.25,2.1,.88,.85,cm,.14); box(-1.2,-.75,.8,1.0,.75,1.42,m['glass'],.2); box(-.95,-.70,1.3,.75,.70,1.46,cm,.05); k=bpy.data.collections.new('K')
        for o in set(bpy.data.objects)-a: bpy.context.collection.objects.unlink(o); k.objects.link(o)
        K.append(k)
    R=random.Random(12); roofs=[]
    for r in range(-4,9):           # streets run along X, a pair of back-to-back terraces between them
        y0=r*36
        box(-260,y0-3.2,-.3,260,y0+.0,0,m['pave']); box(-260,y0-11,-.35,260,y0-3.2,-.12,m['road']); box(-260,y0-14,-.3,260,y0-11,0,m['pave'])
        for side in(0,1):
            x=-255
            while x<255:
                c,w=R.choice(P if R.random()<.8 else P[:2]); lane=abs(((x+w/2+20)%74)-37)>31.5
                if lane or (r==0 and side==0 and -17<x+w and x<13): x+=w if not lane else 3; continue
                if r==0 and side==1 and -6<x<16: x+=w; continue   # keep the view onto the door clear
                if side==0: inst(c,x,y0+R.uniform(-.1,.2))
                else: inst(c,x+w,y0-14,math.pi)
                roofs.append((x+w/2,y0+(4.5 if side==0 else -18.5),8)); x+=w+(.0 if R.random()<.9 else 2.5)
        for _ in range(36): inst(T,R.uniform(-240,240),y0+R.uniform(11.5,20),R.uniform(0,6),R.uniform(.6,1.25))
        for _ in range(12):
            x=R.uniform(-240,240)
            if r==0 and -14<x<22: continue
            inst(T,x,y0-2.2,R.uniform(0,6),R.uniform(.7,1))
        for _ in range(30):
            x=R.uniform(-240,240)
            if r==0 and -9<x<14: continue
            inst(R.choice(K),x,y0-R.choice([4.3,9.9]),0)
    for i in range(-4,5):
        x=i*74-20; x+=37*2 if False else 0
        box(x-3.5,-170,-.34,x+3.5,320,-.115,m['road'])
    for _ in range(9000):
        x,y=R.uniform(-800,800),R.uniform(-300,1300)
        if -270<x<270 and y<335: continue
        inst(T,x,y,R.uniform(0,6),R.uniform(1.6,3.4))
    for q in range(9): inst(T,R.choice([-5,-3,0,8,11,14])+R.uniform(-1,1),-22-R.uniform(0,14),q,.7)
    # church tower for scale
    box(-52,108,0,-44,116,22,m['stone']); cyl((-48,112,22),(-48,112,36),5.4,m['slate'],.05,v=4); box(-44,104,0,-22,118,11,m['stone'])
    return s,m,roofs
N=84
def cam(f):
    t=f/(N-1); e=t*t*(3-2*t); k=(math.exp(3.3*e)-1)/(math.exp(3.3)-1)
    a=Vector((1.6,-6.6,3.4)); b=Vector((44,-88,66)); la=Vector((2.1,0,2.7)); lb=Vector((-1,18,0))
    p=a.lerp(b,k); p.z=a.z+(b.z-a.z)*k**.80; p.x=a.x+(b.x-a.x)*k**1.15; return p,la.lerp(lb,min(1,k*1.1))
if __name__=='__main__':
    a,b,st,q,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); D='out/town'; os.makedirs(D,exist_ok=True)
    s,m,roofs=build(spp,q); s.cycles.max_bounces=4; c=camera((0,-9,3),(0,0,0),26); R=random.Random(5); R.shuffle(roofs)
    near=sorted(roofs,key=lambda p:(p[0])**2+(p[1]-15)**2)[:130]; R.shuffle(near); near=near[:60]; tr={}
    s.frame_start=0; s.frame_end=N
    for f in range(N):
        p,l=cam(f); aim(c,p,l); bpy.context.view_layer.update()
        w=lambda v:[round(x,5) for x in world_to_camera_view(s,c,Vector(v))]
        tr[f]=dict(door=w((2.1,-.1,3.1)),roof=w((2.8,4.5,7.4)),hz=w((c.location.x-(c.location.x+1)*20,c.location.y+2000,0)),r=[w(v) for v in near])
    json.dump(tr,open('out/town.json','w'))
    for f in range(a,b,st):
        p,l=cam(f); aim(c,p,l); render(f'{D}/{f:04d}.jpg')
