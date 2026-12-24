"""The teal stage as part of the 3D scene, so soft edges and motion blur stay clean. Display colours are matched through the view transform."""
import bpy, json, os
import numpy as np
CORN=dict(light=[(66,124,126),(124,158,156),(0,84,98),(10,92,104)],dark=[(42,88,90),(72,120,120),(0,62,74),(2,44,56)])   # top left, top right, bottom left, bottom right
HERE=os.path.dirname(os.path.abspath(__file__))
def nodes(w,cols,exp):
    t=w.node_tree; t.nodes.clear(); n=lambda k,**a:(lambda x:[setattr(x,q,v) for q,v in a.items()] and x or x)(t.nodes.new('ShaderNode'+k)); L=t.links.new
    tc=n('TexCoord'); sp=n('SeparateXYZ'); L(tc.outputs['Window'],sp.inputs[0])
    def mx(f,a,b):
        m=n('Mix',data_type='RGBA'); L(f,m.inputs[0])
        for k,v in((6,a),(7,b)):
            if isinstance(v,bpy.types.NodeSocket): L(v,m.inputs[k])
            else: m.inputs[k].default_value=(*[float(q) for q in v],1)
        return m.outputs[2]
    c=mx(sp.outputs[1],mx(sp.outputs[0],cols[2],cols[3]),mx(sp.outputs[0],cols[0],cols[1]))
    e=n('Background'); L(c,e.inputs[0]); d=n('Background'); d.name='fill'; d.inputs[0].default_value=(.055,.065,.062,1); d.inputs[1].default_value=exp; lp=n('LightPath'); ad=n('Math',operation='MAXIMUM'); L(lp.outputs['Is Camera Ray'],ad.inputs[0]); L(lp.outputs['Is Transmission Ray'],ad.inputs[1])
    m=n('MixShader'); L(ad.outputs[0],m.inputs[0]); L(d.outputs[0],m.inputs[1]); L(e.outputs[0],m.inputs[2]); o=n('OutputWorld'); L(m.outputs[0],o.inputs[0])
def solve(kind):
    """find scene colours that come out of the view transform as the wanted screen colours"""
    f=f'{HERE}/stage-{kind}.json'
    if os.path.exists(f): return json.load(open(f))
    s=bpy.context.scene; r=s.render; keep=(r.resolution_x,r.resolution_y,s.cycles.samples,s.cycles.use_denoising,r.film_transparent); r.resolution_x,r.resolution_y=64,36; s.cycles.samples=1; s.cycles.use_denoising=False; r.film_transparent=False
    want=np.array(CORN[kind],float)/255; x=want**2.2; hid=[o for o in s.objects if not o.hide_render]
    for o in hid: o.hide_render=True
    from PIL import Image
    for i in range(40):
        nodes(s.world,x,0); r.filepath='/tmp/_st.png'; bpy.ops.render.render(write_still=True); a=np.asarray(Image.open('/tmp/_st.png').convert('RGB'),float)/255; got=np.array([a[0,0],a[0,-1],a[-1,0],a[-1,-1]]); x=np.clip(x*((want+.02)/(got+.02))**1.5+(want-got)*.01,-.02,4)
    print('stage',kind,np.abs(got-want).max()*255)
    for o in hid: o.hide_render=False
    r.resolution_x,r.resolution_y,s.cycles.samples,s.cycles.use_denoising,r.film_transparent=keep; json.dump(x.tolist(),open(f,'w')); return x.tolist()
def apply(kind,fill=.35): c=solve(kind); s=bpy.context.scene; s.render.film_transparent=False; nodes(s.world,c,fill)
