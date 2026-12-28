# Maple Tabletop: the table, light, camera and props. 1 unit = 100 px of a 1920x1080 frame, table top at z=0.
import bpy,math,os,sys,numpy as np,time,hashlib,shutil
from mathutils import Vector,Matrix
D=os.path.dirname(os.path.abspath(__file__)); FPS=25
def P(x,y,z=0): return ((x-960)/100,(540-y)/100,z)
def srgb(h): return tuple((lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4))(int(h[i:i+2],16)/255) for i in(1,3,5))+(1,)
S=None
def setup(scale=1.,spp=40,table=True):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
    S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.adaptive_min_samples=8
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='BALANCED'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False
    S.render.use_persistent_data=True; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH',4)); S.render.resolution_x,S.render.resolution_y=1920,1080; S.render.resolution_percentage=int(scale*100); S.render.fps=FPS
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
    S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.93,.84,1); w.node_tree.nodes['Background'].inputs[1].default_value=.34
    if table:
        cam((0,0)); light('key',(-9,8,15),4.2,2350,(1,.95,.88)); light('top',(0,0,36),20,1700,(1,.93,.82)); light('fill',(10,-4,13),9,420,(1,.86,.70))
        pl=bpy.data.meshes.new('t'); pl.from_pydata([(-12,-6.75,0),(12,-6.75,0),(12,6.75,0),(-12,6.75,0)],[],[(0,1,2,3)]); uv(pl,[(0,0),(1,0),(1,1),(0,1)])
        o=obj('table',pl); o.data.materials.append(mat('wood',img=bpy.data.images.load(D+'/wood.jpg'),rough=.42,spec=.32,bump=.02))
    return S
def cam(xy,h=30.,w=19.2):
    c=bpy.data.objects.get('cam')
    if not c: c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); S.collection.objects.link(c); S.camera=c
    c.location=(xy[0],xy[1],h); c.data.angle=2*math.atan(19.2/2/30.); return c
def aim(o,to,roll=0): o.rotation_euler=(Vector(to)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def light(n,loc,size,power,col,to=(0,0,0)):
    l=bpy.data.lights.new(n,'AREA'); l.shape='DISK'; l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new(n,l); o.location=loc; S.collection.objects.link(o); aim(o,to); return o
def uv(me,co):
    u=me.uv_layers.new(name='u')
    for i,l in enumerate(me.loops): u.data[i].uv=co[l.vertex_index]
def obj(n,me): o=bpy.data.objects.new(n,me); S.collection.objects.link(o); o.rotation_mode='XYZ'; return o
def mat(n,col='#ffffff',img=None,rough=.6,spec=.5,metal=0,bump=0,emit=0,coat=0,alpha=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=N['Principled BSDF']
    b.inputs['Base Color'].default_value=srgb(col) if isinstance(col,str) else col; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value; b.inputs['Emission Strength'].default_value=emit
    if img:
        t=N.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Cubic'; t.extension='EXTEND'; K.new(t.outputs[0],b.inputs['Base Color']); m['tex']=t.name
        if alpha: K.new(t.outputs[1],b.inputs['Alpha'])
        if bump:
            u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; u.inputs['Distance'].default_value=bump; K.new(t.outputs[0],u.inputs['Height']); K.new(u.outputs[0],b.inputs['Normal'])
    return m
IM={}
def pic(n,pil):                                  # put a PIL picture into a Blender image (made once, then refreshed)
    a=np.asarray(pil.convert('RGBA'))[::-1].astype('f4')/255; h,w=a.shape[:2]
    old=IM.get(n); new=bpy.data.images.new(n,w,h,alpha=True); new.colorspace_settings.name='sRGB'; new.pixels.foreach_set(a.ravel()); new.pack(); IM[n]=new
    if old:                                      # a fresh image every time, so the renderer notices the change
        for m in bpy.data.materials:
            if m.use_nodes:
                for q in m.node_tree.nodes:
                    if q.type=='TEX_IMAGE' and q.image==old: q.image=new
        bpy.data.images.remove(old)
    return new
def paper(n,w,h,pil=None,col='#EFF0E6',thick=.012,curl=.05,rough=.88,edge=None,seed=1):
    """a sheet or card, w x h units, printed side up; curl lifts the corners a little"""
    nx,ny=28,20; r=np.random.default_rng(seed); k=r.uniform(.4,1,4)
    V=[];U=[];F=[]
    for z0 in(0,thick):
        for j in range(ny+1):
            for i in range(nx+1):
                x,y=i/nx,j/ny; c=sum(kk*max(0,1-math.hypot((x-a)*w,(y-b)*h)/(.34*min(w,h)+.2))**2 for kk,(a,b) in zip(k,((0,0),(1,0),(1,1),(0,1))))
                V.append(((x-.5)*w,(y-.5)*h,z0+.004+curl*c)); U.append((x,y))
    m=(nx+1)*(ny+1); g=lambda i,j,t:t*m+j*(nx+1)+i
    for j in range(ny):
        for i in range(nx): F.append((g(i,j,1),g(i+1,j,1),g(i+1,j+1,1),g(i,j+1,1)))
    top=len(F)
    for i in range(nx): F+=[(g(i,0,0),g(i+1,0,0),g(i+1,0,1),g(i,0,1)),(g(i+1,ny,0),g(i,ny,0),g(i,ny,1),g(i+1,ny,1))]
    for j in range(ny): F+=[(g(0,j+1,0),g(0,j,0),g(0,j,1),g(0,j+1,1)),(g(nx,j,0),g(nx,j+1,0),g(nx,j+1,1),g(nx,j,1))]
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); uv(me,U); o=obj(n,me)
    me.materials.append(mat(n,col,img=pic(n,pil) if pil else None,rough=rough,spec=.25)); me.materials.append(mat(n+'e',edge or col,rough=.9))
    for i,p in enumerate(me.polygons): p.material_index=0 if i<top else 1; p.use_smooth=i<top
    return o
def shape(n,pts,col,thick=.05,rough=.85,tex=None):
    """a flat cut-out from a list of points"""
    m=len(pts); V=[(x,y,z) for z in(.004,thick) for x,y in pts]; F=[tuple(range(m,2*m))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); o=obj(n,me); me.materials.append(mat(n,col,rough=rough,spec=.25)); me.validate(); 
    bpy.context.view_layer.objects.active=o; b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; return o
def lathe(n,prof,mats,seg=96,idx=None):
    """turn a profile [(r,z)] round the z axis; idx = material per band"""
    V=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for r,z in prof for i in range(seg)]; F=[];I=[]
    for j in range(len(prof)-1):
        for i in range(seg): F.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i)); I.append(idx[j] if idx else 0)
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); uv(me,[(i/seg,prof[j][1]) for j in range(len(prof)) for i in range(seg)]); o=obj(n,me)
    for m in mats: me.materials.append(m)
    for p,i in zip(me.polygons,I): p.material_index=i; p.use_smooth=True
    me.update(); o.modifiers.new('e','EDGE_SPLIT').split_angle=math.radians(38); return o
def rnd(prof,rad=.05,k=4):                       # round the corners of a profile
    out=[prof[0]]
    for a,b,c in zip(prof,prof[1:],prof[2:]):
        a,b,c=map(np.array,(a,b,c)); u,v=a-b,c-b; lu,lv=np.hypot(*u),np.hypot(*v); q=min(rad,lu*.45,lv*.45)
        p0,p1=b+u/lu*q,b+v/lv*q
        for i in range(k+1): t=i/k; out.append(tuple((1-t)**2*p0+2*t*(1-t)*b+t*t*p1))
    return out+[prof[-1]]
def coin(n,face,r=.62,h=.12):
    """brass coin; face = greyscale PIL height picture"""
    pr=rnd([(0.001,0),(r,0),(r,h),(r*.9,h),(r*.87,h*.78),(.001,h*.78)],.018,3); m=mat(n+'m','#D9A441',rough=.38,metal=1)
    N=m.node_tree.nodes;K=m.node_tree.links;b=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=pic('coinface',face)
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5/r,.5/r,1); mp.inputs['Location'].default_value=(.5,.5,0)
    K.new(tc.outputs['Object'],mp.inputs[0]); K.new(mp.outputs[0],t.inputs[0]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.9; u.inputs['Distance'].default_value=.045; K.new(t.outputs[0],u.inputs['Height']); K.new(u.outputs[0],b.inputs['Normal'])
    mx=N.new('ShaderNodeMixRGB'); mx.inputs[1].default_value=srgb('#9A6A1E'); mx.inputs[2].default_value=srgb('#E9B95A'); K.new(t.outputs[0],mx.inputs[0]); K.new(mx.outputs[0],b.inputs['Base Color'])
    return lathe(n,pr,[m])
def candle(n='candle',label=None,r=1.25,h=1.9):
    """ceramic jar with cream wax and a wick; parts are children of an empty"""
    e=bpy.data.objects.new(n,None); S.collection.objects.link(e)
    jar=lathe(n+'j',rnd([(.001,0),(r*.94,0),(r,.12),(r,h),(r*.90,h),(r*.90,h*.80)],.06),[mat(n+'c','#1F6E8C',rough=.34,spec=.5,coat=.25)])
    wax=lathe(n+'w',rnd([(r*.905,h*.80),(r*.86,h*.785),(r*.5,h*.775),(.001,h*.78)],.05),[mat(n+'x','#F3E3C0',rough=.45,spec=.5)])
    wick=lathe(n+'k',[(.035,h*.77),(.04,h*.97),(.02,h*.985),(.001,h*.985)],[mat(n+'b','#2A211C',rough=.9)],16)
    wick.rotation_euler=(0,.12,0); L=[jar,wax,wick]
    if label is not None:
        a0=math.radians(-90-52); a1=math.radians(-90+52); V=[];U=[];F=[]; q=48
        for j,z in enumerate((h*.2,h*.78)):
            for i in range(q+1): a=a0+(a1-a0)*i/q; V.append(((r+.012)*math.cos(a),(r+.012)*math.sin(a),z)); U.append((i/q,j))
        for i in range(q): F.append((i,i+1,i+q+2,i+q+1))
        me=bpy.data.meshes.new(n+'l'); me.from_pydata(V,[],F); uv(me,U); o=obj(n+'l',me); me.materials.append(mat(n+'lm',img=pic(n+'l',label),rough=.8,spec=.25)); [setattr(p,'use_smooth',True) for p in me.polygons]; L.append(o)
    for o in L: o.parent=e
    return e
def pen(n,kind='#18181c'):
    """marker (grey barrel) or highlighter; the tip is at the origin and the barrel runs along +z"""
    e=bpy.data.objects.new(n,None); S.collection.objects.link(e); e.rotation_mode='XYZ'
    if kind=='hl':
        y=mat(n+'y','#D9F500',rough=.4,emit=.12); L=[lathe(n+'b',rnd([(.001,0),(.10,.02),(.13,.22),(.15,.24),(.27,.62),(.36,1.0),(.38,5.2),(.33,5.35),(.001,5.35)],.05),[y,mat(n+'t','#E9FF3A',rough=.7,emit=.25)],64,None)]
        for v in L[0].data.vertices: v.co.x*=.72
    else:
        g=mat(n+'g','#8C9296',rough=.36,spec=.5); k=mat(n+'k',kind,rough=.45); w=mat(n+'w','#23262A',rough=.4)
        pr=[(.001,0),(.055,.015),(.085,.20),(.10,.22),(.19,.30),(.21,.62),(.33,.80),(.355,.84),(.355,1.0),(.38,1.02),(.39,3.4),(.392,3.42),(.392,3.75),(.39,3.77),(.385,5.0),(.33,5.12),(.001,5.14)]
        idx=[1]*9+[0]*2+[2]*2+[0]*3; L=[lathe(n+'b',pr,[g,k,w],64,idx)]
    for o in L: o.parent=e
    return e
def ease(x): x=min(1,max(0,x)); return 1-(1-x)**3
def io(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def place(o,t,t0,a,b,d=.45,ra=0,rb=0,lift=.5):
    """slide an object from a to b (px), landing at t0+d; hidden off frame before"""
    k=ease((t-t0)/d); x=a[0]+(b[0]-a[0])*k; y=a[1]+(b[1]-a[1])*k; z=b[2] if len(b)>2 else 0
    o.location=P(x,y,z+lift*(1-k)); o.rotation_euler=(0,0,math.radians(ra+(rb-ra)*k))
def hold(o,x,y,h,lean=50,turn=-52,z=0):
    """stand a pen with its tip at page px (x,y); the barrel leans to the lower right"""
    o.location=P(x,y,z+h); o.rotation_euler=(0,math.radians(lean),math.radians(turn))
def box(o,px):
    """frame area (px) touched by a prop and its shadow"""
    M=Matrix.LocRotScale(o.location,o.rotation_euler,None); c=S.camera.location; X=[];Y=[]
    for m in ([o] if o.type=='MESH' else list(o.children)):
        L=Matrix() if m is o else Matrix.LocRotScale(m.location,m.rotation_euler,None)
        for q in m.bound_box:
            v=M@L@Vector(q); z=max(0,v.z); pen=.17*z+.12
            for a,b,h in((v.x,v.y,z),(v.x+.62*z+pen,v.y-.56*z-pen,0),(v.x-pen-.32*z,v.y+pen+.32*z,0)):
                k=30/(c.z-h); X.append(960+(a-c.x)*k*100); Y.append(540-(b-c.y)*k*100)
    return [max(0,min(X)-px),max(0,min(Y)-px),min(1920,max(X)+px),min(1080,max(Y)+px)]
def merge(B):
    B=[b for b in B if b[2]-b[0]>4 and b[3]-b[1]>4]; ch=True
    while ch:
        ch=False
        for i in range(len(B)):
            for j in range(i+1,len(B)):
                a,b=B[i],B[j]
                if a[0]<b[2]+30 and b[0]<a[2]+30 and a[1]<b[3]+30 and b[1]<a[3]+30:
                    B[i]=[min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])]; B.pop(j); ch=True; break
            if ch: break
    return B
def feather(sz,ox,oy,W,H,k=14):
    """soft edge (px) so a redrawn part never leaves a visible seam; hard where it meets the frame edge"""
    from PIL import Image
    r=lambda n,lo,hi: np.minimum(1,np.minimum((np.arange(n)+1)/k if lo else 1.,((n-np.arange(n))/k) if hi else 1.))*np.ones(n)
    return Image.fromarray((np.outer(r(sz[1],oy>0,oy+sz[1]<H),r(sz[0],ox>0,ox+sz[0]<W))*255).astype('uint8'))
def run(name,dur,pose,moving,tex=None,inkbox=None):
    """python <scene>.py <out> [t,t,...]   pose(t) sets every prop; tex(t) refreshes the ink.
    Only the parts of the frame that changed are rendered; the rest is kept from the frame before."""
    from PIL import Image
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); n=round(dur*FPS)
    fr=[round(float(x)*FPS) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(n)
    A=list(moving)+[S.camera]; T={}
    for f in range(-2,n+3):
        pose(f/FPS); T[f]={o.name:(tuple(round(v,4) for v in(*o.location,*o.rotation_euler)),None if o is S.camera else box(o,8)) for o in A}
        for o in A: o.keyframe_insert('location',frame=f+2); o.keyframe_insert('rotation_euler',frame=f+2)
    for o in A:
        a=o.animation_data.action
        for cu in (a.fcurves if hasattr(a,'fcurves') else [c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]):
            for kp in cu.keyframe_points: kp.interpolation='LINEAR'
    R=S.render; sc=R.resolution_percentage/100; W,H=int(1920*sc),int(1080*sc); R.image_settings.file_format='PNG'; R.image_settings.compression=5; R.use_border=True; R.use_crop_to_border=True
    SP0=S.cycles.samples; cur=None; last=None; T0=time.time(); px=0; tmp=f"{out.rstrip('/')}-tmp-{os.getpid()}.png"
    G0=int(os.environ.get('G0',0))                  # G0=40 carries on from frame 40 (frame 39 must be there)
    if G0: g=G0-1; fr=range(G0,n); cur=Image.open(f'{out}/{g:04d}.jpg').convert('RGB'); last=({o.name:tuple(T[q][o.name][0] for q in(g-1,g,g+1)) for o in A},tex(g/FPS,True) if tex else None,g)
    if 'F0' in os.environ: fr=range(int(os.environ['F0']),n)     # F0=100 starts fresh at frame 100, to split a scene over several runs
    for f in fr:
        st={o.name:tuple(T[g][o.name][0] for g in(f-1,f,f+1)) for o in A}; ik=tex(f/FPS,True) if tex else None
        if cur is None or st['cam']!=last[0]['cam']: B=[[0,0,1920,1080]]
        else:
            B=[]
            for o in A[:-1]:
                if st[o.name]!=last[0][o.name]:
                    b=[T[g][o.name][1] for g in(f-1,f,f+1,last[2]-1,last[2],last[2]+1)]; B.append([min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)])
            if ik!=last[1] and inkbox: B.append(inkbox(f/FPS))
            B=merge(B)
        if B and tex: tex(f/FPS,False)
        S.cycles.samples=SP0 if st['cam'][0]==st['cam'][2] else 8
        S.frame_set(f+2)
        for b in B:
            x0,y0,x1,y1=[int(v*sc) for v in(b[0],b[1],b[2],b[3])]; x1=min(W,x1+1); y1=min(H,y1+1)
            R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; R.filepath=tmp; bpy.ops.render.render(write_still=True)
            im=Image.open(tmp).convert('RGB'); px+=im.size[0]*im.size[1]
            if cur is None: cur=Image.new('RGB',(W,H))
            ox,oy=round(R.border_min_x*W),H-round(R.border_min_y*H)-im.size[1]; cur.paste(im,(ox,oy),feather(im.size,ox,oy,W,H))
        last=(st,ik,f); cur.save(f'{out}/{f:04d}.jpg',quality=95)
        if f%25==0: print('PROG',name,f,n,round(time.time()-T0),'s',flush=True)
    print('PROG',name,'done',round(time.time()-T0),'s, full frames drawn',round(px/W/H,1),flush=True)
