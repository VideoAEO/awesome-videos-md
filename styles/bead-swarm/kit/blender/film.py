# the lifelike scenes. python film.py scene outdir w h spp f0 f1 [step]
import sys; sys.path.insert(0,'.'); from lib import *; import lib
from pics import bokeh,noise
R=random.Random(11)
def workshop(night=True):
    world('#0B1830',.5); W=mat('bench','#6A4327',.5,wood=True,bs=5,bump=.12)
    box((9,2.4,.16),(0,0,-.08),W,.02); wall=mat('wall','#3B4650',.9,bump=.1,bs=20); box((3.2,.1,5),(-3.6,2.2,1.5),wall); box((3.0,.1,5),(2.95,2.2,1.5),wall); box((9,.1,1.1),(0,2.2,-.15),wall)
    fr=mat('fr','#14181C',.5); [box((.09,.12,3.6),(x,2.15,2.1),fr) for x in(-2.0,-.85,.3,1.45)]; [box((3.5,.12,.08),(-.27,2.15,z),fr) for z in(.42,1.7)]
    bokeh(9,90,['#FFC36B','#FF9A55','#9AC7FF','#FFE3B0'],sx=7,z0=.2,z1=3.4,r=(.03,.08),e=7)
    sh=mat('sh','#7A5233',.6,wood=True); [box((2.3,.5,.06),(2.75,1.75,z),sh,.01) for z in(.75,1.6)]
    cs=['#E9E1D2','#B5372B','#23443F','#D9A441','#7F9BB0','#E9E1D2']
    for i in range(6): lamp((i*2+1)%5,(1.95+.72*(i%3),1.7,.78+.85*(i//3)),.62,cs[i],'#D8CBB4')
    steel=mat('st','#9AA0A6',.35,1); hd=mat('hd','#B4472F',.45)
    box((1.5,.05,1.15),(-3.2,2.1,1.25),mat('pg','#8A6B48',.8))
    for i in range(6): x=-3.75+i*.22; tube([(x,2.04,1.55),(x,2.03,1.15)],.018,steel); tube([(x,2.03,1.15),(x,2.03,.92)],.032,hd)
    # pendant over the bench
    tube([(-1.05,.5,5),(-1.05,.5,1.95)],.012,fr); lathe([(.34,1.6),(.1,1.88),(.04,1.96)],mat('pd','#1E5A54',.35,coat=.5),(-1.05,.5,0)); ball(.075,(-1.05,.5,1.64),mat('pb','#000',em=22,emc='#FFC98A')); light('SPOT',(-1.05,.5,1.58),260,'#FFB56B',.08,(-.8,.2,0),2.4); light('AREA',(-3.5,-3,3),45,'#FFB980',2,(.5,1,.5)); light('AREA',(4,-1.5,2.5),40,'#FFC08A',1,(3,2,1))
    # things on the bench
    pp=mat('pp','#EFE8D8',.85); [box((.62,.44,.004),(x,y,.003+.004*i),pp,0,(0,0,a)) for i,(x,y,a) in enumerate([(-1.25,-.15,.2),(-1.0,-.32,-.12),(-1.6,-.4,.5)])]
    tube([(-.75,-.45,.02),(-.38,-.62,.02)],.012,mat('pen','#D9A441',.4)); lathe(smooth([(0,0),(.13,0),(.14,.1),(.13,.27),(.12,.27),(.12,.03),(0,.02)]),mat('jar','#5C7C8A',.3,coat=.4),(-2.05,.25,0))
    for i in range(6): a=i*1.1; tube([(-2.05+.05*math.cos(a),.25+.05*math.sin(a),.05),(-2.05+.14*math.cos(a),.25+.14*math.sin(a),.52)],.011,mat('pc%d'%i,['#B5372B','#D9A441','#2E4E5E','#E9E1D2'][i%4],.5))
    for i,c in enumerate(['#B5372B','#D8B36A','#2F5D62']): lathe([(.13,0),(.13,.02),(.07,.03),(.07,.15),(.13,.16),(.13,.18),(0,.18)],mat('sp%d'%i,c,.6,bump=.6,bs=60),(1.25+.3*i,-.35+.12*i,0))
    light('AREA',(.5,5,3.5),70,'#6FA0FF',3,(0,0,.4))
def bench(f,ctx={}):
    if not ctx:
        workshop(); lamp(2,(.42,-.1,0),1.05,'#CFC6B6','#E8DFCF'); ctx['c']=cam((0,-4,1),(0,0,.5),40,2.0,(.42,-.1,.5))
    t=f/100; e=t*t*(3-2*t); l=(-1.05+.85*e,-4.7+1.3*e,1.35-.35*e); to=(-.25+.35*e,.1,.72-.1*e); aim(ctx['c'],l,to); ctx['c'].data.dof.focus_distance=(Vector((.42,-.1,.5))-Vector(l)).length
def paper(f,c={}):   # drawing on the bench, close
    if not c:
        workshop(); plane(1.15,.8125,(-.1,-.45,.012),img('dw','../tex/draw.png',r=.85),(0,0,.16)); tube([(.42,-.86,.035),(.78,-.5,.035)],.02,mat('pn','#D9A441',.4)); lathe([(.0,0),(.02,.06)],mat('tip','#2B2320',.5),(.42,-.86,.02)); light('AREA',(-1.5,-.2,1.6),14,'#FFC08A',.6,(0,-.5,0)); c['c']=cam((.55,-1.75,.62),(-.08,-.45,.0),62,1.3)
    aim(c['c'],(.55-.1*f/50,-1.75,.62-.03*f/50),(-.08,-.45,0))
def cord(f,c={}):
    if not c:
        workshop(); 
        for i,q in enumerate(['#C8402F','#E0B04E','#2F7C80','#EADFCB','#3A4C74']): lathe([(.0,0),(.17,0),(.17,.03),(.09,.05)]+[(.13+.012*(k%2),.05+k*.012) for k in range(20)]+[(.09,.29),(.17,.31),(.17,.34),(0,.34)],mat('s%d'%i,q,.65,bump=.7,bs=50),(-.9+.42*i,-.5+.1*(i%2),0),sm=False)
        tube([(-.4,-.6,.02),(0,-.9,.02),(.5,-.82,.02),(.9,-1.05,.02)],.014,mat('cr','#C8402F',.6)); light('AREA',(-1.8,-1.4,1.4),22,'#FFC08A',.6,(0,-.5,.1)); c['c']=cam((.7,-1.9,.42),(0,-.5,.16),60,1.2)
    aim(c['c'],(.7-.12*f/50,-1.9,.42),(-.02,-.5,.16))
def bulb(f,c={}):
    if not c:
        workshop(); g=mat('gl','#FFFFFF',.02,trans=1,ior=1.12); lathe(smooth([(.07,.12),(.075,.17),(.16,.34),(.17,.44),(.1,.56),(0,.59)]),g,(0,-.4,0)); lathe([(.0,0),(.05,.01)]+[(.07+.006*(k%2),.02+k*.012) for k in range(9)]+[(.075,.13)],mat('br','#C79A54',.25,1),(0,-.4,0),sm=False)
        fm=mat('fil','#000',em=30,emc='#FF9A3C'); P=[(.075*math.cos(k*.9)*(1),-.4+.075*math.sin(k*.9),.26+.2*abs(math.sin(k*1.57))) for k in range(13)]; tube(P,.0022,fm); setattr(light('POINT',(0,-.4,.38),5,'#FFA050',.02),'visible_transmission',False); c['c']=cam((-.35,-1.7,.42),(0,-.4,.34),62,1.4)
    aim(c['c'],(-.35+.1*f/50,-1.7,.42),(.02,-.4,.34))
def key(f,c={}):
    if not c:
        world('#0A1626',.5); d=mat('kb','#1A1E24',.45,bump=.05,bs=80); k=mat('kc','#2B3038',.5); box((9,6,.2),(0,0,-.16),d,.05); g=mat('go','#E9F4FA',.4,em=.25,emc='#A9CEE0')
        for i in range(-4,5):
            for j in range(-3,4):
                if (i,j) in((0,0),(1,0)): continue
                box((.86,.86,.3),(i*.96,j*.96,.1),k,.1)
        c['k']=box((1.82,.86,.34),(.48,0,.12),g,.1); t=bpy.data.curves.new('x','FONT'); t.body='make it'; t.size=.34; t.align_x='CENTER'; t.align_y='CENTER'; t.font=bpy.data.fonts.load(os.path.abspath('../fonts/HK500.ttf')); T=add(bpy.data.objects.new('x',t),mat('tx','#101820',.6),(.48,0,.2935),sm=False); c['t']=T
        light('AREA',(-3,2.5,3),130,'#FFB877',1.2,(0,0,0)); light('AREA',(4,3,2.5),120,'#7FB4FF',2,(0,0,0)); c['l']=light('POINT',(.48,0,.05),0,'#BFE4F5',.3); c['c']=cam((-1.3,-3.3,2.0),(.42,0,.1),62,1.1); c['g']=g
    p=0
    if f>=9: p=min(1,(f-9)/2.5) if f<14 else max(0,1-(f-14)/4)
    c['k'].location.z=.12-.13*p; c['t'].location.z=.2935-.13*p; c['l'].data.energy=160*p+(30 if f>13 else 0); c['g'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25+2.2*p+(.5 if f>13 else 0)
    aim(c['c'],(-1.3+.012*f,-3.3+.012*f,2.0-.008*f),(.42,0,.1))
SH=[(0,'#E9583F','#FFE3B8'),(2,'#F1E9DA','#FFD9B0'),(4,'#C79A54','#CFE9E0'),(3,'#23443F','#FFE0BC'),(1,'#D9A441','#FFF0D9')]
def shelf(which,bases=None):
    """five lamps in a row. which=-1 room light only, 0..4 one lamp alone"""
    world('#0E1B33',.35 if which<0 else 0); w=mat('w','#2C4A50',.9,bump=.1,bs=14); box((9,.1,6),(0,.7,1.5),w); box((5.6,.75,.1),(0,.3,-.05),mat('s','#8A5A34',.45,wood=True,bs=5),.02)
    for i,(k,b,s) in enumerate(SH): lamp(k,(-2+i-(.12 if k==5 else 0),.25,0),.95,b,s,2.4 if i==which else 0,power=1.3)
    if which<0: light('AREA',(-3,-3,4),60,'#A9C6FF',2,(0,0,.4))
    cam((0,-7.2,.62),(0,.25,.56),49)
if __name__=='__main__':
    n,o,w,h,s,a,b=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]); st=int(sys.argv[8]) if len(sys.argv)>8 else 1; os.makedirs(o,exist_ok=True); lib.sc=reset(); globals()['sc']=lib.sc
    import pics; pics.sc=lib.sc
    if n=='shelf':
        for i in range(a,b): lib.sc=reset(); globals()['sc']=lib.sc; shelf(i); lib.sc.view_settings.view_transform='Standard'; lib.sc.view_settings.look='None'; lib.sc.render.image_settings.file_format='OPEN_EXR'; lib.render(f'{o}/s{i+1}.exr',w,h,s)
    elif n in('normals','lone','packs'):
        jobs=range(a,b)
        for i in jobs:
            lib.sc=reset(); sc=globals()['sc']=lib.sc; pics.sc=lib.sc
            if n=='normals': shelf(-1)
            if n=='lone': k=[0,2,5,3,1,4][i]; lamp(k,(0,0,0),1,'#888888','#aaaaaa'); cam((0,-5,.6),(0.05,0,.5),110)
            if n=='packs':
                k=i%6; cs=['#E9583F','#23443F','#D9A441','#F1E9DA','#4C6FA8','#C98BA0','#7C8F4E','#1E2A3A']; ss=['#F0C98A','#E79A86','#9CC7BB','#E8B93E','#B7A3D6']; world('#FFFFFF',.55); plane(40,40,(0,0,0),mat('f','#FFFFFF',.9)); lamp(k,(-.1 if k==5 else 0,0,0),1,cs[(i*3+i//6)%8],ss[i%5],0); light('AREA',(-2,-2,3),45,'#FFFFFF',1.2,(0,0,.4)); cam((0,-5,.95),(0,0,.5),135)
            if n!='packs':
                m=bpy.data.materials.new('n'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); g=t.nodes.new('ShaderNodeNewGeometry'); v=t.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; v.inputs[1].default_value=(.5,)*3; v.inputs[2].default_value=(.5,)*3; t.links.new(g.outputs['Normal'],v.inputs[0]); t.links.new(v.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
                sc.view_layers[0].material_override=m; sc.cycles.use_denoising=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.render.image_settings.file_format='PNG'; lib.render(f'{o}/{n}{i}.png',w,h,s)
            else: lib.render(f'{o}/{i:02d}.jpg',w,h,s)
            print(n,i,flush=True)
    else:
        for f in range(a,b,st):
            if os.path.exists(f'{o}/{f:04d}.jpg'): continue
            globals()[n](f); lib.render(f'{o}/{f:04d}.jpg',w,h,s); print(n,f,flush=True)
