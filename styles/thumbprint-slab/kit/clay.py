"""Clay relief kit: turns flat 2D shapes into puffy plasticine pieces, filmed from straight above.
Every shape is a mask -> distance field -> rounded height -> mesh. Units: the frame is 16 x 9, z points at the camera."""
import bpy, numpy as np, cv2, math, functools, os
from PIL import Image, ImageDraw, ImageFont
from mathutils import Matrix
HERE=os.path.dirname(os.path.abspath(__file__))
SS=2048
# ---------- shapes: each returns (mask uint8, x0, y0, px per unit) ----------
def spline(pts,n=14,closed=True):
    P=np.array(pts,float); N=len(P); out=[]
    R=range(N) if closed else range(N-1)
    for i in R:
        g=(lambda k:P[k%N]) if closed else (lambda k:P[min(max(k,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return np.array(out)
def _canvas(lo,hi,pad=.12):
    lo=np.array(lo)-pad; hi=np.array(hi)+pad; s=min(400,1500/max(hi-lo)); w,h=np.ceil((hi-lo)*s).astype(int)+1
    return np.zeros((h,w),np.uint8),lo,s
def _p(P,lo,s): return np.round((np.asarray(P)-lo)*s*16).astype(np.int32)
def mask(spec):
    k=spec[0]
    if k=='poly':
        P=spline(spec[1]) if (len(spec)<3 or spec[2]) else np.array(spec[1],float)
        m,lo,s=_canvas(P.min(0),P.max(0)); cv2.fillPoly(m,[_p(P,lo,s)],255,cv2.LINE_AA,4)
    elif k=='ell':
        a=np.linspace(0,2*np.pi,72,endpoint=False); P=np.c_[np.cos(a)*spec[1],np.sin(a)*spec[2]]
        m,lo,s=_canvas(P.min(0),P.max(0)); cv2.fillPoly(m,[_p(P,lo,s)],255,cv2.LINE_AA,4)
    elif k=='coil':   # a rolled coil: points, radius at start, radius at end
        P=spline(spec[1],10,False) if len(spec[1])>2 else np.linspace(spec[1][0],spec[1][1],16)
        r0,r1=spec[2],spec[3]; R=max(r0,r1); m,lo,s=_canvas(P.min(0)-R,P.max(0)+R)
        for i,(x,y) in enumerate(P):
            r=r0+(r1-r0)*i/(len(P)-1); c=_p((x,y),lo,s); cv2.circle(m,tuple(int(v) for v in c),int(r*s*16),255,-1,cv2.LINE_AA,4)
            if i:
                q=(P[i]-P[i-1]); L=np.hypot(*q)+1e-9; nrm=np.array([-q[1],q[0]])/L; rp=r0+(r1-r0)*(i-1)/(len(P)-1)
                cv2.fillPoly(m,[_p([P[i-1]+nrm*rp,P[i]+nrm*r,P[i]-nrm*r,P[i-1]-nrm*rp],lo,s)],255,cv2.LINE_AA,4)
    elif k=='ring':   # closed outline with a coil
        P=spline(spec[1]); r=spec[2]; m,lo,s=_canvas(P.min(0)-r,P.max(0)+r)
        cv2.polylines(m,[_p(P,lo,s)],True,255,int(2*r*s),cv2.LINE_AA,4)
    elif k=='text':
        f=ImageFont.truetype(HERE+'/fonts/Fredoka.ttf',300)
        try: f.set_variation_by_axes([spec[3] if len(spec)>3 else 500,100])
        except Exception: f.set_variation_by_axes([100,500])
        b=f.getbbox(spec[1]); im=Image.new('L',(b[2]-b[0]+80,b[3]-b[1]+80)); ImageDraw.Draw(im).text((40-b[0],40-b[1]),spec[1],255,font=f)
        cap=f.getbbox('H'); s=(cap[3]-cap[1])/spec[2]; m=np.array(im)[::-1].copy(); base=(b[3]+40-b[1]-cap[3])
        lo=np.array([-(im.width/2)/s,-(b[3]-cap[3]+40)/s])
    return m,lo,s
# ---------- noise ----------
def vnoise(shape,cell,seed):
    r=np.random.RandomState(seed); h,w=shape; g=r.rand(int(h/cell)+4,int(w/cell)+4).astype(np.float32)
    return cv2.resize(g,None,fx=cell,fy=cell,interpolation=cv2.INTER_CUBIC)[int(cell):int(cell)+h,int(cell):int(cell)+w]-.5
# ---------- height mesh ----------
def _mesh(V,F,name):
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel())
    n=len(F); me.loops.add(n*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel())
    me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth',np.ones(n,bool)); return me
CACHE={}; THUMB={}
def piece(spec,H=.3,R=.3,seed=0,dent=.03,wob=.02,res=None,skirt=.25,flat=0.0):
    """H thickness, R edge roundness (>= half width makes a dome), dent = thumb dents, wob = uneven outline."""
    key=(spec,H,R,seed,dent,wob,res,skirt,flat)
    if key in CACHE: return CACHE[key]
    m,lo,s=mask(spec); h,w=m.shape; ext=max(w,h)/s
    d=(cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((m<=127).astype(np.uint8),cv2.DIST_L2,5))/s
    n=res or int(np.clip(ext*46,56,330)); c=ext/n
    gx=np.arange(0,w/s,c); gy=np.arange(0,h/s,c); X,Y=np.meshgrid(gx,gy)
    d=cv2.GaussianBlur(d.astype(np.float32),(0,0),max(.8,c*s*.5)); D=cv2.remap(d,(X*s).astype(np.float32),(Y*s).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if wob: D=D+vnoise(D.shape,max(3,.5/c),seed+5)*wob*2*min(1,ext/2)
    gy_,gx_=np.gradient(D,c); gl=np.sqrt(gx_**2+gy_**2)+1e-6
    ins=D>0; cell=ins[:-1,:-1]|ins[1:,:-1]|ins[:-1,1:]|ins[1:,1:]
    out=~ins; X2=X+np.where(out,np.clip(-D,0,2*c)*gx_/gl,0); Y2=Y+np.where(out,np.clip(-D,0,2*c)*gy_/gl,0)
    r=min(R,max(float(D.max()),1e-3)); t=np.clip(D/r,0,1); Z=H*np.sqrt(np.clip(1-(1-t)**2,0,1))
    if dent<0:   # big flat slab piece: same thumb presses as the background slab
        if seed not in THUMB: slab(seed)
        B,W_,H_=THUMB[seed]; Z=Z+cv2.remap(B,((X+lo[0]+W_/2)*30).astype(np.float32),((Y+lo[1]+H_/2)*30).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*np.clip(t*1.4,0,1)
    elif dent: Z=Z+(vnoise(D.shape,max(3,.42/c),seed)*dent*1.6+vnoise(D.shape,max(3,.16/c),seed+1)*dent*.6)*np.clip(t*1.4,0,1)
    idx=-np.ones(D.shape,int); used=np.zeros(D.shape,bool)
    for a,b in((0,0),(1,0),(0,1),(1,1)): used[a:a+cell.shape[0],b:b+cell.shape[1]]|=cell
    idx[used]=np.arange(used.sum()); V=np.c_[X2[used]+lo[0],Y2[used]+lo[1],Z[used]]
    i,j=np.nonzero(cell); F=np.c_[idx[i,j],idx[i,j+1],idx[i+1,j+1],idx[i+1,j]]
    # skirt: boundary edges go straight down into whatever is underneath
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]; code=E.min(1)*len(V)+E.max(1); u,ix,cn=np.unique(code,return_index=True,return_counts=True); B=E[ix[cn==1]]
    bv=np.unique(B); mp=-np.ones(len(V),int); mp[bv]=len(V)+np.arange(len(bv)); low=V[bv].copy(); low[:,2]-=skirt
    V=np.r_[V,low]; F=np.r_[F,np.c_[B[:,1],B[:,0],mp[B[:,0]],mp[B[:,1]]]]
    me=_mesh(V,F,'p'); CACHE[key]=me; return me
def slab(seed=0,amp=.05,W=20,Hh=12,scoop=.6):
    key=('slab',seed,amp,W,Hh,scoop)
    if key in CACHE: return CACHE[key]
    nx,ny=int(W*30),int(Hh*30); r=np.random.RandomState(seed); Z=np.zeros((ny,nx),np.float32); yy,xx=np.mgrid[0:ny,0:nx].astype(np.float32)/30
    for _ in range(int(W*Hh*.95*scoop)):  # broad thumb presses: a crisp crescent edge at the tip, fading out behind it
        cx,cy=r.rand()*W,r.rand()*Hh; a=r.rand()*6.28; k=r.rand(); rx,ry=.42+.5*k,.32+.34*k
        x0,x1,y0,y1=[int(v) for v in(max(0,(cx-1.3)*30),min(nx,(cx+1.3)*30),max(0,(cy-1.3)*30),min(ny,(cy+1.3)*30))]
        X=xx[y0:y1,x0:x1]-cx; Y=yy[y0:y1,x0:x1]-cy; u=(X*math.cos(a)+Y*math.sin(a))/rx; v=(-X*math.sin(a)+Y*math.cos(a))/ry; q=np.sqrt(u*u+v*v)
        i=np.clip((1-q)/.16,0,1); i=i*i*(3-2*i); g=np.clip(.5+.5*u,0,1)**1.4
        Z[y0:y1,x0:x1]=Z[y0:y1,x0:x1]*(1-.55*i*g)-i*g*(.35+.65*r.rand())*amp*.75+np.exp(-((q-1.07)/.09)**2)*g*amp*.14
    Z+=vnoise(Z.shape,75,seed)*amp*1.3
    V=np.c_[xx.ravel()-W/2,yy.ravel()-Hh/2,Z.ravel()]; I=np.arange(nx*ny).reshape(ny,nx)
    F=np.c_[I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel()]
    THUMB[seed]=(Z,W,Hh); me=_mesh(V,F,'slab'); CACHE[key]=me; return me
# ---------- clay material ----------
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
MATS={}
TEX={}
def tex():
    """One tileable clay surface, drawn once: soft lumps, tool scratches, patches of fingerprint, dust specks."""
    if TEX: return TEX
    n=1536; r=np.random.RandomState(7)
    def tile(cell,seed,sx=1,sy=1):
        g=np.random.RandomState(seed).rand(max(2,int(n/cell/sy)),max(2,int(n/cell/sx))).astype(np.float32); g=np.pad(g,2,mode='wrap'); k=(n/(g.shape[0]-4),n/(g.shape[1]-4))
        o=cv2.resize(g,(int(round(g.shape[1]*k[1])),int(round(g.shape[0]*k[0]))),interpolation=cv2.INTER_CUBIC); return o[int(2*k[0]):int(2*k[0])+n,int(2*k[1]):int(2*k[1])+n]-.5
    h=tile(110,1)*.34+tile(40,2)*.09+tile(5,3)*.03
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); lay=np.zeros((n,n),np.float32)
    for i in range(46):  # fingerprints: oval patches of curved ridges
        cx,cy=r.rand(2)*n; a=r.rand()*6.28; X=(xx-cx+n/2)%n-n/2; Y=(yy-cy+n/2)%n-n/2; u=X*math.cos(a)+Y*math.sin(a); v=-X*math.sin(a)+Y*math.cos(a)
        q=(u/62)**2+(v/44)**2; k=np.sqrt(u*u*.5+(v+30)**2*1.4); lay+=np.sin(k*2*np.pi/7.5)*np.exp(-q**2)*(.35+.65*r.rand())
    h+=lay*.03
    for i in range(260):  # scratches, any direction
        cx,cy=r.rand(2)*n; a=r.rand()*6.28; L=20+90*r.rand(); im=np.zeros((n,n),np.uint8) if i%65==0 else im
        cv2.line(im,(int(cx),int(cy)),(int(cx+L*math.cos(a)),int(cy+L*math.sin(a))),int(90+160*r.rand()),1,cv2.LINE_AA)
        if i%65==64: h-=cv2.GaussianBlur(im,(0,0),.8).astype(np.float32)/255*.15
    h=np.clip(h/1.1+.5,0,1); sp=np.zeros((n,n),np.uint8)
    for i in range(110): cv2.circle(sp,tuple(int(v) for v in r.rand(2)*n),int(1+r.rand()**3*2.4),int(120+130*r.rand()),-1,cv2.LINE_AA)
    mot=np.clip(.5+tile(110,5)*.7+tile(30,6)*.35,0,1)
    for nm,A in(('h',h),('c',mot)):
        im=bpy.data.images.new('clay_'+nm,n,n,float_buffer=True,is_data=True); px=np.ones((n,n,4),np.float32); px[...,0]=A; px[...,1]=sp/255.; px[...,2]=A; im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); TEX[nm]=im
    return TEX
def mat(col,gloss=0.,bump=1.,emit=0,scale=1.):
    key=(col,gloss,bump,emit,scale)
    if key in MATS: return MATS[key]
    M=bpy.data.materials.new('clay'); M.use_nodes=True; T=M.node_tree; N=T.nodes; L=T.links; b=N['Principled BSDF']; c=lin(col); X=tex()
    tc=N.new('ShaderNodeTexCoord'); oi=N.new('ShaderNodeObjectInfo'); mp=N.new('ShaderNodeMapping'); s=.16*scale; mp.inputs['Scale'].default_value=(s,s,0)
    mul=N.new('ShaderNodeVectorMath'); mul.operation='MULTIPLY'; L.new(oi.outputs['Color'],mul.inputs[0]); mul.inputs[1].default_value=(1,1,0); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mul.outputs[0],mp.inputs['Location'])
    def img(k):
        t=N.new('ShaderNodeTexImage'); t.image=X[k]; t.interpolation='Linear'; L.new(mp.outputs[0],t.inputs[0]); return t
    sep=N.new('ShaderNodeSeparateColor'); L.new(img('c').outputs[0],sep.inputs[0])
    m1=N.new('ShaderNodeMix'); m1.data_type='RGBA'; L.new(sep.outputs[0],m1.inputs['Factor']); m1.inputs[6].default_value=(*[x*.84 for x in c],1); m1.inputs[7].default_value=(*[min(1,x*1.1+.006) for x in c],1)
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=.6 if bump else 0; L.new(sep.outputs[1],mm.inputs[0]); L.new(mm.outputs[0],m2.inputs['Factor']); L.new(m1.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(*[x*.22 for x in c],1); L.new(m2.outputs[2],b.inputs['Base Color'])
    if bump:
        sh=N.new('ShaderNodeSeparateColor'); L.new(img('h').outputs[0],sh.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.62*bump; bp.inputs['Distance'].default_value=.12; L.new(sh.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.56-.44*gloss; b.inputs['Specular IOR Level'].default_value=.38+.3*gloss
    if gloss>.3: b.inputs['Coat Weight'].default_value=gloss*.7; b.inputs['Coat Roughness'].default_value=.12
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    MATS[key]=M; return M
# ---------- stage ----------
S=bpy.context.scene
def setup(w=1920,h=1080,samples=20):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    S.render.engine='CYCLES'; C=S.cycles; C.device='CPU'; C.samples=samples; C.use_adaptive_sampling=True; C.adaptive_threshold=.05; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'
    C.max_bounces=4; C.diffuse_bounces=2; C.glossy_bounces=2; C.transmission_bounces=2; C.caustics_reflective=False; C.caustics_refractive=False
    S.render.use_persistent_data=True; S.render.resolution_x=w; S.render.resolution_y=h; S.render.resolution_percentage=100; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cd.lens_unit='FOV'; cam.location=(0,0,34); cd.angle=2*math.atan(8/34); cd.clip_end=200
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.93,.95,1,1); W.node_tree.nodes['Background'].inputs[1].default_value=.42
    def area(loc,size,power,col):
        l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(-__import__('mathutils').Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-22,15,19),5,7600,(1,.96,.9)); area((14,-6,20),10,900,(.9,.95,1))
LIVE=[]
def clear():
    for o in LIVE: bpy.data.objects.remove(o)
    LIVE.clear()
def T(x=0,y=0,z=0,rot=0,sx=1,sy=None,sz=1):
    return Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Diagonal((sx,sy if sy is not None else sx,sz,1))
def put(me,ma,M=Matrix(),sd=None):
    if not me.materials: me.materials.append(None)
    o=bpy.data.objects.new('o',me); S.collection.objects.link(o); o.matrix_world=M; o.material_slots[0].link='OBJECT'; o.material_slots[0].material=ma; q=len(LIVE) if sd is None else sd; o.color=((q*.618)%1,(q*.377)%1,0,1); LIVE.append(o); return o
def shoot(path): S.render.filepath=path; bpy.ops.render.render(write_still=True)
