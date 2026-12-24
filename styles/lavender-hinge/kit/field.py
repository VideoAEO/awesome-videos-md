"""The valley on the screen: purple allium heads, grass, a small lake and hazy hills. python3 field.py <outdir> <frames a-b or a,b,c>"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,bmesh,numpy as np
from mathutils import Vector,Matrix,noise
import dev
from dev import aim
HAZE=(.80,.58,.80); FPS=30
def ease(x): x=min(max(x,0),1); return x*x*x*(x*(6*x-15)+10)
def hz(name,col,rough=.6,trans=0,var=.0,near=14,far=170,mx=.93,emis=0,grad=None):
    """a matt material that fades into lilac haze with distance"""
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; out=n.nodes['Material Output']; L=n.links.new
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.3; b.inputs['Subsurface Weight'].default_value=trans; b.inputs['Subsurface Radius'].default_value=(.02,.012,.02); b.inputs['Subsurface Scale'].default_value=.3
    rgb=n.nodes.new('ShaderNodeHueSaturation'); rgb.inputs['Color'].default_value=(*col,1); oi=n.nodes.new('ShaderNodeObjectInfo')
    if grad:
        ge=n.nodes.new('ShaderNodeNewGeometry'); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=grad[2]; no.inputs['Detail'].default_value=6; L(ge.outputs['Position'],no.inputs['Vector']); mx2=n.nodes.new('ShaderNodeValToRGB'); mx2.color_ramp.elements[0].position=.38; mx2.color_ramp.elements[1].position=.62; mx2.color_ramp.elements[0].color=(*grad[0],1); mx2.color_ramp.elements[1].color=(*grad[1],1); L(no.outputs[0],mx2.inputs[0]); L(mx2.outputs[0],rgb.inputs['Color'])
    if var:
        mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1-var; mr.inputs[4].default_value=1+var; L(oi.outputs['Random'],mr.inputs[0]); L(mr.outputs[0],rgb.inputs['Value']); m2=n.nodes.new('ShaderNodeMapRange'); m2.inputs[3].default_value=.5-var*.10; m2.inputs[4].default_value=.5+var*.12; L(oi.outputs['Random'],m2.inputs[0]); L(m2.outputs[0],rgb.inputs['Hue'])
    L(rgb.outputs[0],b.inputs['Base Color'])
    cd=n.nodes.new('ShaderNodeCameraData'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=near; mr.inputs[2].default_value=far; mr.inputs[4].default_value=1; pw=n.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.62; mu=n.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=mx
    e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*HAZE,1); ms=n.nodes.new('ShaderNodeMixShader'); L(cd.outputs['View Distance'],mr.inputs[0]); L(mr.outputs[0],pw.inputs[0]); L(pw.outputs[0],mu.inputs[0]); L(mu.outputs[0],ms.inputs[0]); L(b.outputs[0],ms.inputs[1]); L(e.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0]); return m
def height(x,y):
    r=math.hypot(x,y); a=min(max((y-10)/60,0),1); return .35*noise.noise((x*.08,y*.08,1))*min(r/6,1)+a*2.2*noise.noise((x*.02,y*.02,5))-1.1*math.exp(-((x-5)**2/140+(y-38)**2/110))
def petal(bm,M,l,w,mi):
    v=[bm.verts.new(M@Vector(p)) for p in((0,0,0),(-w*.7,.0,l*.45),(w*.7,.0,l*.45),(0,.0,l*.5),(-w*.55,.02*l,l*.8),(w*.55,.02*l,l*.8),(0,-.06*l,l))]
    for f in((0,3,1),(0,2,3),(1,3,6,4),(3,2,5,6)): q=bm.faces.new([v[i] for i in f]); q.material_index=mi; q.smooth=True
def allium(seed,mats,florets=130,R=.055):
    rnd=random.Random(seed); bm=bmesh.new()
    for i in range(florets):
        z=1-2*(i+.5)/florets; a=i*2.39996+rnd.uniform(-.15,.15); q=math.sqrt(1-z*z); d=Vector((q*math.cos(a),q*math.sin(a),z)); r=R*rnd.uniform(.86,1.08); M=Matrix.Translation(d*r)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(rnd.uniform(0,6),4,'Z')
        k=1 if rnd.random()<.75 else 0
        for j in range(6): petal(bm,M@Matrix.Rotation(j*math.pi/3,4,'Z')@Matrix.Rotation(math.radians(rnd.uniform(42,66)),4,'X'),.0165*rnd.uniform(.85,1.1),.0044,k)
        for j in range(3):                                                                                                  # little pale stamens
            t=Matrix.Rotation(rnd.uniform(0,6),4,'Z')@Matrix.Rotation(.45,4,'X'); p=M@t; w=.0006
            v=[bm.verts.new(p@Vector(c)) for c in((-w,0,0),(w,0,0),(w*1.8,0,.011),(-w*1.8,0,.011))]; f=bm.faces.new(v); f.material_index=3
        n=d.orthogonal().normalized()*.0009; v=[bm.verts.new(c) for c in(n*.6,-n*.6,d*r-n,d*r+n)]; f=bm.faces.new(v); f.material_index=2
    # stem
    H=.62; ring=[]; bx,by=rnd.uniform(-.05,.05),rnd.uniform(-.05,.05)
    for k in range(9):
        t=k/8; ring.append([bm.verts.new((bx*t*t+.0045*math.cos(a),by*t*t+.0045*math.sin(a),-H*t)) for a in(0,1.05,2.09,3.14,4.19,5.24)])
    for a,b in zip(ring,ring[1:]):
        for i in range(6): f=bm.faces.new((a[i],a[(i+1)%6],b[(i+1)%6],b[i])); f.material_index=2; f.smooth=True
    for v in bm.verts: v.co.z+=H
    me=bpy.data.meshes.new('allium'); bm.to_mesh(me)
    for m in mats: me.materials.append(m)
    o=bpy.data.objects.new('allium',me); return o
def tuft(seed,m,n=22,h=.34):
    rnd=random.Random(seed); v=[];f=[]
    for i in range(n):
        x,y=rnd.gauss(0,.05),rnd.gauss(0,.05); a=rnd.uniform(0,6.28); hh=h*rnd.uniform(.5,1.15); bend=rnd.uniform(.05,.20); w=rnd.uniform(.0022,.0045); c,s=math.cos(a),math.sin(a); b=len(v)
        for k in range(5): t=k/4; q=w*(1-t*.92); v+=[(x+c*bend*t*t-s*q,y+s*bend*t*t+c*q,hh*t*(1-.15*t)),(x+c*bend*t*t+s*q,y+s*bend*t*t-c*q,hh*t*(1-.15*t))]
        for k in range(4): f.append((b+2*k,b+2*k+1,b+2*k+3,b+2*k+2))
    me=bpy.data.meshes.new('tuft'); me.from_pydata(v,[],f); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return bpy.data.objects.new('tuft',me)
def scatter(child,pts,sc):
    """one tiny square per plant: place, size and turn of the copy"""
    v=[];f=[]
    for x,y,z,s,a,tx,ty in pts:
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(tx,4,'X')@Matrix.Rotation(ty,4,'Y')@Matrix.Rotation(a,4,'Z'); b=len(v); v+=[M@Vector((c*s/2,d*s/2,0)) for c,d in((-1,-1),(1,-1),(1,1),(-1,1))]; f.append((b,b+1,b+2,b+3))
    me=bpy.data.meshes.new('pts'); me.from_pydata(v,[],f); o=bpy.data.objects.new('pts',me); sc.collection.objects.link(o); sc.collection.objects.link(child); child.parent=o; o.instance_type='FACES'; o.use_instance_faces_scale=True; o.instance_faces_scale=1; o.show_instancer_for_render=False
def grid(name,f,x0,x1,y0,y1,nx,ny,m,sc):
    v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*(j/ny)**1.6,0) for j in range(ny+1) for i in range(nx+1)]; v=[(x,y,f(x,y)) for x,y,_ in v]; q=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],q); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(q)); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def build(w,h,spp):
    sc=dev.scene(w,h,spp); sc.cycles.adaptive_threshold=.05; sc.render.film_transparent=False; sc.render.image_settings.color_mode='RGB'; sc.cycles.max_bounces=5; sc.cycles.diffuse_bounces=3; sc.cycles.transparent_max_bounces=4; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
    n=sc.world.node_tree; r=[x for x in n.nodes if x.type=='VALTORGB'][0].color_ramp; 
    while len(r.elements)>2: r.elements.remove(r.elements[1])
    r.elements[0].position=.5; r.elements[0].color=(1,.70,.62,1); r.elements[1].position=.80; r.elements[1].color=(.30,.30,.78,1); m=r.elements.new(.58); m.color=(.80,.56,.86,1)
    n.nodes['Background'].inputs[1].default_value=.95
    s=bpy.data.lights.new('sun','SUN'); s.energy=6.2; s.angle=math.radians(1.2); s.color=(1,.76,.60); so=bpy.data.objects.new('sun',s); sc.collection.objects.link(so); so.rotation_euler=Vector((.62,-.70,-.42)).to_track_quat('-Z','Y').to_euler()     # low sun behind and to the left
    A=hz('petal a',(.40,.13,.70),.5,0,.35); B=hz('petal b',(.62,.29,.88),.5,0,.35); G=hz('stem',(.17,.30,.07),.5,0,.2); W=hz('stamen',(.95,.80,.95),.5); GR=hz('grass',(.12,.21,.055),.55,0,.4)
    gm=hz('ground',(.1,.1,.1),.9,grad=((.050,.085,.030),(.22,.10,.34),.55)); hm=hz('hills',(.1,.1,.1),.95,near=10,far=640,mx=.86,grad=((.10,.13,.09),(.26,.15,.36),.035))
    grid('ground',height,-90,90,-3,110,220,220,gm,sc)
    def hill(x,y): 
        d=max(y-70,0); return -1+min(d/60,1)*(7+16*abs(noise.noise((x*.006+3,y*.006,2)))+9*noise.noise((x*.013,y*.011,7)))*(.35+min(d/320,1)*2.4)
    grid('hills',hill,-520,520,60,620,240,160,hm,sc)
    wm=hz('lake',(.30,.26,.44),.06,near=20,far=300,mx=.55); wm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=1; grid('lake',lambda x,y:-.62,-40,50,20,60,2,2,wm,sc)
    rnd=random.Random(7); kids=[allium(i,[A,B,G,W]) for i in range(4)]; P=[[] for _ in kids]; path=lambda y:-.9+1.7*math.sin(y*.16+.3)+y*.10
    hero=[(-.05,.0,1.10),(.17,.10,.96),(-.27,.14,.90),(.36,.02,.80),(-.42,-.06,.74),(.06,.34,1.0),(-.14,.42,1.04),(.30,.42,1.02),(.55,.30,.9),(-.55,.36,.95)]
    for i,(x,y,s) in enumerate(hero): P[i%4].append((x,y,height(x,y),s,rnd.uniform(0,6),rnd.uniform(-.06,.06),rnd.uniform(-.06,.06)))
    c=0
    while c<9500:
        y=-2.6+rnd.random()**1.7*60; x=rnd.uniform(-1,1)*(2.6+max(y,0)*.95); z=height(x,y)
        if abs(x-path(y))<.38+.012*max(y,0) or z<-.55: continue
        if y<1.2 and math.hypot(x+.05,y-.1)<.9 and rnd.random()<.75: continue
        if y<.0 and abs(x)<.75+.25*max(-y-.3,0): continue
        if y<0: z-=.12
        den=.5+.9*noise.noise((x*.35,y*.35,9))+.35
        if rnd.random()>den: continue
        P[rnd.randrange(4)].append((x,y,z,rnd.uniform(.62,1.18)*(1+max(y,0)*.010),rnd.uniform(0,6),rnd.uniform(-.10,.10),rnd.uniform(-.10,.10))); c+=1
    for k,p in zip(kids,P): scatter(k,p,sc)
    tk=[tuft(i,GR) for i in range(3)]; Q=[[] for _ in tk]; c=0
    while c<24000:
        y=-3+rnd.random()**2.1*40; x=rnd.uniform(-1,1)*(1.6+max(y,0)*.95)
        z=height(x,y)
        if z<-.58: continue
        near=abs(x-path(y))<.32+.012*max(y,0); Q[rnd.randrange(3)].append((x,y,z,rnd.uniform(.25,.45) if near else rnd.uniform(.7,1.3)*(1+y*.01),rnd.uniform(0,6),rnd.uniform(-.15,.15),rnd.uniform(-.15,.15))); c+=1
    for k,p in zip(tk,Q): scatter(k,p,sc)
    return sc
HEAD=Vector((-.05,0,.62*1.10+.0)); N=54                          # first head; frames in the pull-back
def cam_at(f,N=N):
    t=f/N; e=ease(.10+.90*min(t,1))if t<1 else 1; e=(e-ease(.10))/(1-ease(.10)); d=.24*(3.3/.24)**e; z=HEAD.z+.02+e*.78; x=-.05+.10*(1-e)+.35*e; loc=Vector((x,-d,z)); drift=max(f-N,0)*.0022
    tgt=Vector((-.05+.045*(1-e)+.25*e,0+e*7,HEAD.z-.01-.20*e)); loc.y-=drift; return loc,tgt,(1.6+e*6.4),d+e*1.5,14*(1-e)
def main(out,frames,pct=100,spp=40):
    os.makedirs(out,exist_ok=True); sc=build(1120,784,spp); sc.render.resolution_percentage=pct; cam=dev.camera(35); fs=sorted(frames)
    for f in range(fs[0]-1,fs[-1]+2): l,t,fs_,fo,ro=cam_at(max(f,0)); aim(cam,l,t,ro,35,fs_,fo,frame=f)
    dev.linear(); import time
    for f in fs:
        if os.path.exists(f'{out}/{f:04d}.png'): continue
        t=time.time(); sc.frame_set(f); sc.render.filepath=f'{out}/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('field',f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=sys.argv[2]; fr=range(int(a.split('-')[0]),int(a.split('-')[1])+1) if '-' in a else [int(v) for v in a.split(',')]
    main(sys.argv[1],fr,int(os.environ.get('PCT',100)),int(os.environ.get('SPP',28)))
