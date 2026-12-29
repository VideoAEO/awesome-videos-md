"""Lower-half footage, made in Blender (free). python footage.py A|B <out dir> [frame,frame]   needs: pip install bpy pillow (Python 3.13)
A = a real-looking screen with an unanswered inbox. B = envelopes landing on a desk."""
import bpy,sys,os,math,random
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
which,out=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True); T='/tmp/ft_'+which+'_'; F=lambda n,s:ImageFont.truetype(f'{H}/fonts/{n}',s)
N={'A':1,'B':65}[which]; frames=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(1,N+1)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=28; S.cycles.use_denoising=True; S.cycles.device='CPU'; S.cycles.max_bounces=5
S.render.resolution_x,S.render.resolution_y={'A':(1400,1240),'B':(810,717)}[which]; S.render.fps=25; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95; S.render.use_persistent_data=True
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.4
def mat(n,col,rough=.5,metal=0,img=None,emit=0,bump=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if img:
        x=t.nodes.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(img); m['tex']=x.name
        if emit: p.inputs['Base Color'].default_value=(0,0,0,1); t.links.new(x.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
        else: t.links.new(x.outputs[0],p.inputs['Base Color'])
    return m
def box(n,loc,dim,m,bev=.004,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.scale=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    o.data.materials.append(m); return o
def light(loc,to,size,e,col):
    d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=size; d.color=col; o=bpy.data.objects.new('l',d); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cd.dof.use_dof=True
def look(loc,to,f,lens,fd,fr):
    cam.location=loc; cam.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cam.keyframe_insert('location',frame=fr); cam.keyframe_insert('rotation_euler',frame=fr); cd.lens=lens; cd.dof.aperture_fstop=f; cd.dof.focus_distance=fd; cd.dof.keyframe_insert('focus_distance',frame=fr)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; r=random.Random(5)
def linear(o):
    a=o.animation_data.action
    for c in a.layers[0].strips[0].channelbags[0].fcurves:
        for k in c.keyframe_points: k.interpolation='LINEAR'
if which=='A':
    w,h=2400,1500; im=Image.new('RGB',(w,h),'#0B1C20'); d=ImageDraw.Draw(im); b,m_,s=F('FiraSans-Bold.ttf',46),F('FiraSans-Medium.ttf',42),F('FiraSans-SemiBold.ttf',34)
    d.rectangle((0,0,430,h),fill='#0F272C'); d.text((60,60),'Leads',font=F('FiraSans-ExtraBold.ttf',70),fill='#F1FEFF')
    for i,(t,n) in enumerate([('Waiting','100'),('Replied','0'),('Won','0'),('Lost','0')]):
        y=200+i*92
        if i==0: d.rounded_rectangle((36,y-20,396,y+62),18,fill='#17414A')
        d.text((64,y),t,font=m_,fill='#DDF3F6' if i==0 else '#7FA0A6'); d.text((370,y),n,font=b,fill='#92D5E4' if i==0 else '#567278',anchor='ra')
    who=['Marta Lindqvist','Owen Pryce','Tomasz Hale','Priya Nand','Ellis Boone','Greta Falk','Hugo Marsh','Ines Calder','Noor Aziz','Felix Drury']; sub=['Just checking in','Circling back on this','Bumping this up','Just checking in','Any thoughts?','Just checking in','Following up again','Just checking in','Quick one','Just checking in']
    for i in range(10):
        y=190+i*142; d.line((470,y+128,w-40,y+128),fill='#1C353A',width=3); d.rounded_rectangle((490,y+14,582,y+106),20,fill=['#92D5E4','#5CBDD0','#CDEFF5'][i%3]); d.text((536,y+60),''.join(q[0] for q in who[i].split()),font=b,fill='#0A2B31',anchor='mm')
        d.text((620,y+10),who[i],font=b,fill='#F1FEFF'); d.text((620,y+66),'You: '+sub[i],font=m_,fill='#8FB0B6'); d.text((1980,y+38),f'{9+i*3} days',font=m_,fill='#8FB0B6',anchor='ra'); d.rounded_rectangle((2040,y+26,2330,y+94),16,fill='#4A2A2E'); d.text((2185,y+60),'No reply',font=s,fill='#FFB3A8',anchor='mm')
    im.save(T+'ui.png')
    dark=mat('d',(.012,.014,.017),.35); scr=mat('s',(0,0,0),.25,img=T+'ui.png',emit=1.5); box('bez',(0,.02,.42),(1.30,.03,.83),dark,.012)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-.0005,.42),rotation=(math.pi/2,0,0)); p=bpy.context.object; p.scale=(1.25,.781,1); p.data.materials.append(scr)
    box('foot',(0,.12,-.1),(.12,.05,.4),dark,.01); box('desk',(0,0,-.32),(4,2.4,.05),mat('w',(.10,.045,.02),.32),.01)
    for i in range(9): box('k%d'%i,(-.5+i*.12,-.55,-.28),(.09,.09,.02),mat('kk',(.05,.055,.06),.5),.01)
    bpy.ops.mesh.primitive_cylinder_add(radius=.06,depth=.16,location=(.62,-.30,-.215)); o=bpy.context.object; o.data.materials.append(mat('mug',(.55,.8,.86),.25)); bpy.ops.object.shade_smooth()
    box('wall',(0,1.6,.6),(8,.05,5),mat('wa',(.10,.09,.2),.9),0); bg.inputs[0].default_value=(.02,.025,.05,1); bg.inputs[1].default_value=.5
    light((-2,.8,1.4),(0,1.5,.5),.6,60,(.35,.25,1)); light((2.2,-.8,1.6),(0,0,.2),.6,28,(1,.66,.4))
    look((-.60,-1.02,.69),(0,0,.42),2.2,37,1.1,1); S.cycles.samples=64; S.render.use_motion_blur=False
else:
    def env(k,col,add):
        im=Image.new('RGB',(1200,760),col); d=ImageDraw.Draw(im); d.rectangle((1010,50,1140,210),fill='#0FA0B4'); d.rectangle((1022,62,1128,198),fill='#92D5E4'); d.text((1075,130),'25',font=F('FiraSans-ExtraBold.ttf',64),fill='#F1FEFF',anchor='mm')
        d.text((420,340),add,font=F('FiraSans-SemiBold.ttf',58),fill='#26383C')
        for j,q in enumerate((430,330)): d.rounded_rectangle((420,430+j*66,420+q,446+j*66),8,fill='#9DB0B4')
        d.rounded_rectangle((60,60,330,78),9,fill='#B7C6C9'); d.rounded_rectangle((60,96,250,114),9,fill='#B7C6C9'); im.save(f'{T}{k}.png'); return mat('e%d'%k,(1,1,1),.65,img=f'{T}{k}.png')
    M=[env(0,'#EDEBE4','M. Lindqvist'),env(1,'#D5E9ED','O. Pryce'),env(2,'#EDEBE4','P. Nand'),env(3,'#BFDDE4','E. Boone')]
    wood=mat('wood',(.16,.07,.03),.38); t=wood.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=9; mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,9,1); co=t.nodes.new('ShaderNodeTexCoord'); cr=t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.055,.022,.01,1); cr.color_ramp.elements[1].color=(.25,.115,.05,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.72
    t.links.new(co.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs[0]); t.links.new(n.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    box('desk',(0,0,-.03),(5,3.4,.06),wood,.01); th=.006
    def letter(i,z,x,y,a):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(.24,.152,th*.7); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); uv=o.data.uv_layers[0].data
        for p in o.data.polygons:
            for li in p.loop_indices: v=o.data.vertices[o.data.loops[li].vertex_index].co; uv[li].uv=(v.x/.24+.5,v.y/.152+.5)
        b=o.modifiers.new('b','BEVEL'); b.width=.0015; o.data.materials.append(M[i%4]); o.rotation_euler=(0,0,a); return o
    for i in range(9): letter(i,.003+i*th,(r.random()-.5)*.09,(r.random()-.5)*.07,(r.random()-.5)*.7)
    for i in range(11):
        f0=2+i*5; z=.003+(9+i)*th; x,y,a=(r.random()-.5)*.13,(r.random()-.5)*.09,(r.random()-.5)*.9; o=letter(i+2,z,x,y,a); D=9
        for f in range(0,D+1): q=f/D; u=1-q*q; o.location=(x+.16*(1-q),y-.05*(1-q),z+.62*u); o.rotation_euler=(.5*u,-.35*u,a+.5*(1-q)); o.keyframe_insert('location',frame=f0+f); o.keyframe_insert('rotation_euler',frame=f0+f)
    bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=.11,location=(.36,.22,.055)); o=bpy.context.object; o.data.materials.append(mat('mug',(.12,.42,.48),.2)); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=.004,location=(.36,.22,.1095)); bpy.context.object.data.materials.append(mat('tea',(.05,.02,.008),.08))
    box('phone',(-.35,.06,.006),(.075,.15,.009),mat('ph',(.01,.012,.015),.12),.006,(0,0,.25))
    bg.inputs[0].default_value=(.10,.09,.22,1); bg.inputs[1].default_value=.35; light((.9,.7,1.0),(0,0,0),.25,22,(1,.70,.42)); light((-1.2,.3,.9),(0,0,0),.8,12,(.42,.36,1))
    look((.10,-.62,.47),(.01,.0,.05),2.8,42,.76,1); look((.02,-.56,.43),(.01,.01,.07),2.8,42,.69,N); linear(cam); linear(cd)
for f in frames:
    if os.path.exists(f'{out}/{f:04d}.jpg'): continue
    S.frame_set(f); S.render.filepath=f'{out}/{f:04d}'; bpy.ops.render.render(write_still=True)
if which=='A': # one large picture, then a slow sub-pixel push across it
    im=Image.open(f'{out}/0001.jpg').convert('RGB')
    for i in range(70):
        q=i/69; w=1340-110*q; h=w*956/1080; x=20+75*q; y=22+45*q; im.transform((1080,956),Image.EXTENT,(x,y,x+w,y+h),Image.BICUBIC).save(f'{out}/{i+1:04d}.jpg',quality=94)
