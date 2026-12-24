"""The stage: a horizon glow in the mist, a dark floor that fades into it, or a black track with teal streaks."""
from car import *
class Stage:
    def __init__(s,track=False):
        s.v={}; w=bpy.context.scene.world; t=w.node_tree; m=Mat.__new__(Mat); m.m=w; m.t=t; s.w=m; bg=t.nodes['Background']; geo=m.n('TexCoord'); sp=m.n('SeparateXYZ'); m.l(geo.outputs['Generated'],sp.inputs[0])
        e=sp.outputs[2]; hor=s.rgb(m,'hor'); zen=s.rgb(m,'zen'); glow=s.rgb(m,'glow'); hh=s.val(m,'height',.25)
        k=m.f('POWER',2.718,m.f('MULTIPLY',m.f('DIVIDE',m.f('MAXIMUM',e,0.),hh),-1.)); sky=m.mix(k,zen,hor)
        ax,ay=s.val(m,'gx',1.),s.val(m,'gy',0.); wd=s.val(m,'gw',.5); gh=s.val(m,'gh',.12); gz=s.val(m,'gz',0.)
        dt=m.f('ADD',m.f('MULTIPLY',sp.outputs[0],ax),m.f('MULTIPLY',sp.outputs[1],ay)); a=m.f('DIVIDE',m.f('SUBTRACT',1.,dt),wd); b=m.f('DIVIDE',m.f('SUBTRACT',e,gz),gh); g=m.f('POWER',2.718,m.f('MULTIPLY',m.f('ADD',m.f('MULTIPLY',a,a),m.f('MULTIPLY',b,b)),-1.))
        add=m.n('Mix',data_type='RGBA',blend_type='ADD'); m.l(g,add.inputs[0]); m.l(sky,add.inputs[6]); m.l(glow,add.inputs[7]); m.l(add.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=1
        f=Mat('floor'); s.f=f; g=f.n('NewGeometry'); P=g.outputs['Position']; q=f.n('SeparateXYZ'); f.l(P,q.inputs[0]); cd=f.n('CameraData'); s.fv={}
        dist=cd.outputs['View Distance']; lp=f.n('LightPath'); D_=s.val(f,'mist',16.); mist=f.f('MULTIPLY',f.f('SUBTRACT',1.,f.f('POWER',2.718,f.f('MULTIPLY',f.f('POWER',f.f('DIVIDE',dist,D_),1.6),-1.))),lp.outputs['Is Camera Ray']); em=f.n('Emission')
        # colour of the mist on the floor = the same horizon glow, seen along the ray
        inc=f.n('SeparateXYZ'); f.l(g.outputs['Incoming'],inc.inputs[0]); fx,fy=s.val(f,'gx',1.),s.val(f,'gy',0.); fw=s.val(f,'gw',.5); dt=f.f('MULTIPLY',f.f('ADD',f.f('MULTIPLY',inc.outputs[0],fx),f.f('MULTIPLY',inc.outputs[1],fy)),-1.); a=f.f('DIVIDE',f.f('SUBTRACT',1.,dt),fw); gg=f.f('MULTIPLY',f.f('POWER',2.718,f.f('MULTIPLY',f.f('MULTIPLY',a,a),-1.)),s.val(f,'gfloor',1.)); ad=f.n('Mix',data_type='RGBA',blend_type='ADD'); f.l(gg,ad.inputs[0]); f.l(s.rgb(f,'hor'),ad.inputs[6]); f.l(s.rgb(f,'glow'),ad.inputs[7]); f.l(ad.outputs[2],em.inputs[0]); s.fogk=s.val(f,'fog',1.); f.l(s.fogk,em.inputs[1])
        base=(.012,.016,.018,1); f.set(Roughness=.34); f.b.inputs['Base Color'].default_value=base; f.b.inputs['Specular IOR Level'].default_value=.15
        if track:
            sc=s.val(f,'scroll',0.); st=s.val(f,'streak',1.); x=f.f('ADD',q.outputs[0],sc); bend=f.f('MULTIPLY',f.f('SINE',f.f('MULTIPLY',x,.045)),s.val(f,'bend',2.2)); y=f.f('ADD',q.outputs[1],bend)
            c=f.n('CombineXYZ'); f.l(f.f('MULTIPLY',x,.022),c.inputs[0]); f.l(f.f('MULTIPLY',y,.62),c.inputs[1]); n=f.n('TexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=2.5; n.inputs['Roughness'].default_value=.55; f.l(c.outputs[0],n.inputs[0])
            lane=f.f('MULTIPLY',f.f('SUBTRACT',f.f('ABSOLUTE',y),s.val(f,'lane',2.9)),.45,clamp=True); band=f.f('MULTIPLY',f.f('POWER',f.f('MULTIPLY',f.f('SUBTRACT',n.outputs[0],.47),5.0,clamp=True),1.3),lane); band=f.f('MULTIPLY',band,st)
            c2=f.n('CombineXYZ'); f.l(f.f('MULTIPLY',x,.10),c2.inputs[0]); f.l(f.f('MULTIPLY',y,7.),c2.inputs[1]); n2=f.n('TexNoise'); n2.inputs['Scale'].default_value=1; n2.inputs['Detail'].default_value=3; f.l(c2.outputs[0],n2.inputs[0]); streaky=f.f('ADD',.35,f.f('MULTIPLY',n2.outputs[0],1.3)); band=f.f('MULTIPLY',band,streaky,clamp=True)
            grain=f.n('TexNoise'); grain.inputs['Scale'].default_value=38; grain.inputs['Detail'].default_value=5; f.l(P,grain.inputs[0]); gm=s.val(f,'grain',0.); a0=f.f('ADD',.012,f.f('MULTIPLY',f.f('MULTIPLY',f.f('POWER',grain.outputs[0],2.),gm),.07)); a0=f.f('ADD',a0,f.f('MULTIPLY',n2.outputs[0],.012)); cc=f.n('CombineColor'); [f.l(f.f('MULTIPLY',a0,k),cc.inputs[i]) for i,k in enumerate((.85,1.,1.1))]
            f.l(f.mix(band,cc.outputs[0],(.16,.66,.74,1)),f.b.inputs['Base Color']); f.set(Roughness=.62); f.b.inputs['Specular IOR Level'].default_value=.12; bp=f.n('Bump'); f.l(gm,bp.inputs['Strength']); bp.inputs['Distance'].default_value=.012; f.l(grain.outputs[0],bp.inputs['Height']); f.l(bp.outputs[0],f.b.inputs['Normal'])
        mx=f.n('MixShader'); f.l(mist,mx.inputs[0]); f.l(f.b.outputs[0],mx.inputs[1]); f.l(em.outputs[0],mx.inputs[2]); f.l(mx.outputs[0],f.o.inputs[0])
        bpy.ops.mesh.primitive_plane_add(size=1600 if track else 300); bpy.context.object.data.materials.append(f.m)
    def val(s,m,n,d): x=m.n('Value'); x.outputs[0].default_value=d; s.v.setdefault(n,[]).append(x); return x.outputs[0]
    def rgb(s,m,n): x=m.n('RGB'); x.outputs[0].default_value=(0,0,0,1); s.v.setdefault(n,[]).append(x); return x.outputs[0]
    def set(s,az=None,**k):
        if az is not None: k.update(gx=math.cos(math.radians(az)),gy=math.sin(math.radians(az)))
        for n,v in k.items():
            for x in s.v.get(n,[]): x.outputs[0].default_value=(*v,1) if isinstance(v,(tuple,list,np.ndarray)) else float(v)
