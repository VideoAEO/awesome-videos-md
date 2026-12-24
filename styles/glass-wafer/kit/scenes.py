"""python scenes.py <scene> <variant> <outdir> <first> <last> [step]   scenes: launch inside pose dawn"""
import sys; from lib import *
name,var,d,f0,f1=sys.argv[1:6]; st=int(sys.argv[6]) if len(sys.argv)>6 else 1; frames=list(range(int(f0),int(f1)+1,st)); spp=int(os.environ.get('SPP','32'))
sc=start(spp=spp); cam=camera(50)
def launch():
    world('#ffffff','#c9dbfb','#5b6b92',.75); area((0,3.5,4),(0,0,0),4,150); area((-4,-1,3),(0,0,0),2,60,'#dfe8ff'); chip()
    gold=[area((0,-1.35,-.25),(0,-.9,.3),2.4,0,'#ffb45a',.4),area((0,0,-.6),(0,0,1),2.2,0,'#ffc27a')]
    def fn(t):
        k=io(.1,2.0,t,2.4); el=R(90-66*k-4*out(2,4,t)); az=R(-10*k-9*ss(1.6,4,t)); D=6.6-.9*k+.4*ss(2,4,t); aim(cam,(D*math.cos(el)*math.sin(az),-D*math.cos(el)*math.cos(az),D*math.sin(el)),(0,0,.0))
        if t==0 or el>R(89.9): aim(cam,(0,-1e-4,6.6),(0,0,0))
        g=ss(.9,1.7,t)*(1-.55*ss(2.3,3.4,t)); gold[0].data.energy=70*g; gold[1].data.energy=40*g
    return fn
def inner():
    world('#ffffff','#cfdcf8','#7d90bd',.72); backdrop('sky.png'); area((2.6,3.2,2.6),(0,0,0),1.6,120); area((-2,3,4),(0,0,0),3,45); area((-4,-2,3),(0,0,0),2,50,'#e6dcff'); device(None,var=='solid',108)
    def fn(t):
        k=io(-.6,3.6,t,2.6); D=1.75+5.7*k; el=R(68-14*k); az=R(24-10*ss(0,5.5,t)); look=Vector((0,.18,.1)).lerp(Vector((0,.22,.12)),k)
        aim(cam,look+D*Vector((math.cos(el)*math.sin(az),-math.cos(el)*math.cos(az),math.sin(el))),look,13-9*k)
    return fn
def pose():
    world('#ffffff','#c6d9fb','#46557e',.8); area((3,-4,5),(0,0,.4),3,190); area((-5,-2,3),(0,0,.5),2.5,90,'#cfe0ff'); area((0,4,4),(0,0,.5),4,120)
    root=empty(); 
    for i in range(3):
        a=empty(root); a.rotation_euler=(0,0,R(120*i)); q=device(a,True,97,f'screen{i+1}.png'); q.location=(0,-2.14,0)
    def fn(t):
        turn=io(1.45,2.05,t,2.6)+io(3.15,3.75,t,2.6); root.rotation_euler=(0,0,R(-10-120*turn+3*t))
        aim(cam,(0,-13.4,6.5),(1.52,-.5,.1),0)
    return fn
def dawn():
    world('#f4f6fa','#d9dee8','#8b93a5',.8); backdrop('mist.png'); area((0,3,3.5),(0,0,0),4,160); area((0,-3,-.8),(0,0,.2),3,26,'#ffd9b8')
    e=empty(); L=[]
    def lay(z): q=empty(e); L.append((q,z)); return q
    q=lay(-.62); slab(BW,BD,.05,ghost(a0=.2,a1=.9),(0,0,0),.12,.015,q)
    q=lay(-.18); inside(q,0,'#c9d2e2'); c=chip(q,.30,1.2); c.location=(0,.18,.07)
    q=lay(.42); slab(BW,BD,.05,ghost(a0=.10,a1=.8),(0,0,0),.12,.015,q); controls(q,False,.05)
    q=lay(.86); lid(q,False,128); q.children[0].location.z=0
    gl=bpy.data.lights.new('p','POINT'); gl.color=lin('#ffb27a')[:3]; gl.shadow_soft_size=.15; go=link(bpy.data.objects.new('p',gl)); go.location=(0,.1,.16); go.visible_glossy=False
    def fn(t):
        k=.10+.90*out(.0,2.2,t,3.2)
        for q,z in L: q.location.z=z*k+.02*math.sin(t*1.5+z*3)
        gl.energy=14*ss(.2,1.6,t); az=R(-16+7*ss(0,4,t)); D=10.6-.5*t/4; el=R(17); aim(cam,(D*math.cos(el)*math.sin(az),-D*math.cos(el)*math.cos(az),D*math.sin(el)+.1),(0,.1,.98))
    return fn
J=shoot(cam,frames,dict(launch=launch,inside=inner,pose=pose,dawn=dawn)[name](),d)
json.dump(J,open(f'{d}/cam-{f0}.json','w'))
