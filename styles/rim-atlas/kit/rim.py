# The one stage every 3D plate shares: a ball whose top edge is always the same arc in the frame.
import bpy,numpy as np,math,sys
from mathutils import Vector
R=15.; D=40.; CZ=-15.10  # rim sits just under the middle of the frame
C=np.array([0,0,CZ],np.float32)
def reset(spp=96,w=1920,h=1080,look='Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.adaptive_threshold=.03
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - '+look; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.image_settings.color_depth='16'
    s.cycles.max_bounces=8; s.render.threads_mode='AUTO'; s.render.use_persistent_data=True
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-D,0); o.rotation_euler=(math.pi/2,0,0); c.sensor_width=36*1.1; c.lens=36*D/12.8  # 10% spare picture on every side; c.clip_end=200
    wd=bpy.data.worlds.new('w'); s.world=wd; return s
def world(col=(.05,.05,.06),k=1.):
    b=bpy.context.scene.world; b.use_nodes=True; n=b.node_tree.nodes['Background']; n.inputs[0].default_value=(*col,1); n.inputs[1].default_value=k
def dof(f,dist=None):
    c=bpy.context.scene.camera.data; c.dof.use_dof=True; c.dof.focus_distance=dist or D-2.2; c.dof.aperture_fstop=f
def area(loc,power,size,col=(1,1,1),target=(0,-3,-1.5),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sph(u,v,h=0.):
    th=u/R; ph=v/R; r=R+h; return np.stack([r*np.sin(th)*np.cos(ph),-r*np.sin(ph),CZ+r*np.cos(th)*np.cos(ph)],-1).astype(np.float32)
def uv(nu=1500,nv=1000,u=7.9,v=(-2.6,9.4)): return np.meshgrid(np.linspace(-u,u,nu,dtype=np.float32),np.linspace(v[0],v[1],nv,dtype=np.float32))
def mesh(name,co,faces,attrs=None,smooth=True,mat=None):
    co=np.asarray(co,np.float32).reshape(-1,3); faces=np.asarray(faces,np.int32); k=faces.shape[1]; m=bpy.data.meshes.new(name); m.vertices.add(len(co)); m.vertices.foreach_set('co',co.ravel()); m.loops.add(faces.size); m.loops.foreach_set('vertex_index',faces.ravel()); m.polygons.add(len(faces)); m.polygons.foreach_set('loop_start',np.arange(0,faces.size,k,dtype=np.int32)); m.update(calc_edges=True)
    if smooth: m.shade_smooth()
    else: m.shade_flat()
    for n,a in (attrs or {}).items():
        a=np.asarray(a,np.float32)
        if a.ndim>=2 and a.shape[-1]==3 and a.size==len(co)*3:
            q=m.attributes.new(n,'FLOAT_COLOR','POINT'); q.data.foreach_set('color',np.concatenate([a.reshape(-1,3),np.ones((len(co),1),np.float32)],1).ravel())
        else: q=m.attributes.new(n,'FLOAT','POINT'); q.data.foreach_set('value',a.ravel())
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    return o
def grid(co,attrs,mat,name='g'):
    nv,nu=co.shape[:2]; i=np.arange(nu*nv,dtype=np.int32).reshape(nv,nu); f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); return mesh(name,co,f,attrs,True,mat)
def skin(U,V,h,col,mat,**kw):
    # col in sRGB 0-1
    return grid(sph(U,V,h),dict(Col=tolin(col),**kw),mat)
def tolin(c): c=np.clip(np.asarray(c,np.float32),0,1); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(rough=.6,use=(),emit=0.,**kw):
    # use: names of float attributes wired in (Rough, Metal, Emit)
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']
    a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; t.links.new(a.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    for n,i in(('Rough','Roughness'),('Metal','Metallic')):
        if n in use: q=t.nodes.new('ShaderNodeAttribute'); q.attribute_name=n; t.links.new(q.outputs['Fac'],b.inputs[i])
    if 'Emit' in use:
        q=t.nodes.new('ShaderNodeAttribute'); q.attribute_name='Emit'; mm=t.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=emit; t.links.new(q.outputs['Fac'],mm.inputs[0]); t.links.new(mm.outputs[0],b.inputs['Emission Strength']); e=t.nodes.new('ShaderNodeAttribute'); e.attribute_name='ECol'; t.links.new(e.outputs['Color'],b.inputs['Emission Color'])
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m
def ribbons(P,W,cols,mat):
    # P: n x s x 3 points along each hair, W: n x s half widths; flat ribbons that face the camera
    n,s=P.shape[:2]; t=np.gradient(P,axis=1); side=np.cross(t,np.array([0,1,0],np.float32)); side/=np.maximum(np.linalg.norm(side,axis=-1,keepdims=True),1e-6)
    co=np.stack([P-side*W[...,None],P+side*W[...,None]],2).reshape(-1,3); b=(np.arange(n)[:,None]*s+np.arange(s-1)[None]).ravel()*2; f=np.stack([b,b+1,b+3,b+2],1); c=np.repeat(cols.reshape(n,s,1,3),2,2).reshape(-1,3)
    return mesh('r',co,f,dict(Col=tolin(c)),True,mat)
def render(path): s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
