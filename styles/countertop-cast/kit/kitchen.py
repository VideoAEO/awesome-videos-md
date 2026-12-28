"""Sunny counter set: tile wall, oak counter, sponge benches, crock, plant, slate, tap, window light."""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
from cast import *
from PIL import Image, ImageDraw, ImageFont
import os
TMP=HERE+'/tmp/'; FD=HERE+'/fonts/'
def rbox(name,sx,sy,sz,bev,mat,seg=4):
    v=[(x*sx/2,y*sy/2,z*sz/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    o=mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,False)
    m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.harden_normals=False
    o.data.polygons.foreach_set('use_smooth',[True]*6); return o
def lathe(name,prof,mat,n=56,cap=True):
    v=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in np.arange(n)*2*np.pi/n]; m=len(prof)
    return mesh(name,v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)],mat)
def picmat(name,img,rough=.7):
    m=bpy.data.materials.get(name)
    if m: return m
    m=pmat(name,'#ffffff',rough); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
def card(name,w,h,img,loc,rot=(0,0,0),curl=.0,rough=.7,n=12):
    v=[];f=[]
    for i in range(n+1):
        for j in range(n+1):
            x=(i/n-.5)*w; z=(j/n-.5)*h; v.append((x,-curl*((j/n-.5)*2)**2*(1 if j<n/2 else .2)-curl*.5*((i/n-.5)*2)**2,z))
    for i in range(n):
        for j in range(n): f.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
    o=mesh(name,v,f,picmat(name+'m',img,rough)); uv=o.data.uv_layers.new()
    for l in o.data.loops: i,j=divmod(l.vertex_index,n+1); uv.data[l.index].uv=(i/n,j/n)
    o.location=loc; o.rotation_euler=[R(x) for x in rot]; return o
def font(n,s): return ImageFont.truetype(FD+n,s)
def tile_mat(c):
    m=pmat('tile'+c,c,.16,Coat_Weight=.5,Coat_Roughness=.06,bump=.5,bscale=1.3,bdist=.12,vary=.12); return m
def wall(y=5.2,tw=2.5,th=1.25,x0=-22,x1=22,z1=15,cols=('#4b9a96','#418b89','#5aa8a2','#3a7f7e')):
    rs=np.random.RandomState(3); g=rbox('grout',x1-x0+4,.4,z1+4,.01,pmat('grout','#cfc6b4',.9,bump=.6,bscale=5)); g.location=(0,y+.30,z1/2)
    base=[rbox('tile%d'%i,tw-.09,.22,th-.09,.05,tile_mat(c),3) for i,c in enumerate(cols)]
    for b in base: b.hide_render=True
    r=0;z=th/2
    while z<z1:
        x=x0+(tw/2 if r%2 else 0)
        while x<x1:
            o=inst('t',base[rs.choice(4,p=[.35,.25,.25,.15])]); o.location=(x,y+rs.uniform(-.015,.015),z); o.rotation_euler=(R(rs.normal(0,.8)),R(rs.normal(0,.25)),R(rs.normal(0,.8))); x+=tw
        z+=th;r+=1
def counter(y0=-9,y1=5.3,x0=-24,x1=24):
    rs=np.random.RandomState(5); mats=[wood('oak%d'%i,a,b,scale=.42,rough=.42,axis=0,bump=.25,coat=.35) for i,(a,b) in enumerate((('#c98f55','#93602f'),('#bd8148','#83501f'),('#d6a068','#9e6a38')))]
    y=y0;r=0
    while y<y1:
        w=1.5; x=x0+rs.uniform(-6,0)
        while x<x1:
            l=rs.uniform(7,13); o=rbox('plank',l,w-.012,.8,.02,mats[rs.randint(3)],2); o.location=(x+l/2,y+w/2,-.4); x+=l
        y+=w
def sponge(name,sx,sy,sz,c1,c2,loc,rot=0):
    m=pmat('sp'+c1,c1,.95); nt=m.node_tree
    if not nt.nodes.get('vv'):
        v=nt.nodes.new('ShaderNodeTexVoronoi'); v.name='vv'; v.inputs['Scale'].default_value=11; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],v.inputs['Vector'])
        r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.22; r.inputs[2].default_value=.42; nt.links.new(v.outputs['Distance'],r.inputs[0])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.08; nt.links.new(r.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
        mx=nt.nodes.new('ShaderNodeHueSaturation'); mx.inputs['Color'].default_value=hexc(c1); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.45; nt.links.new(r.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],mx.inputs['Value']); nt.links.new(mx.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    a=rbox(name,sx,sy,sz*.74,.07,m); b=rbox(name+'s',sx+.01,sy+.01,sz*.26,.04,pmat('scr'+c2,c2,.95,bump=1.,bscale=30,bdist=.08))
    a.location=(loc[0],loc[1],loc[2]+sz*.37); b.location=(loc[0],loc[1],loc[2]+sz*.87)
    for o in(a,b): o.rotation_euler=(0,0,R(rot))
def leaf(name,L,W,mat):
    v=[];f=[];n=10
    for i in range(n+1):
        u=i/n; w=W*math.sin(math.pi*u**.8)**.8*(1-.1*u)
        for j,s in enumerate((-1,-.5,0,.5,1)): v.append((s*w,abs(s)*w*-.35+0,0) if 0 else (s*w,.35*L*u*u-abs(s)*w*.35,L*u*(1-.18*u)))
    for i in range(n):
        for j in range(4): f.append((i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j))
    return mesh(name,v,f,mat)
def plant(loc,s=1.,seed=0,pot='#c8683f',nl=26):
    rs=np.random.RandomState(seed); p=lathe('pot',[(0,0),(.62*s,0),(.66*s,.05*s),(.86*s,1.15*s),(.94*s,1.15*s),(.95*s,1.42*s),(.86*s,1.42*s),(.82*s,1.2*s),(0,1.2*s)],pmat('pot'+pot,pot,.8,bump=.3,bscale=6,vary=.15)); p.location=loc
    ms=[pmat('lf%d'%i,c,.35,Subsurface_Weight=.15,Subsurface_Scale=.1,vary=.2) for i,c in enumerate(('#4f8a3c','#3c7434','#6da04a'))]
    b=[leaf('leaf%d'%i,1.5*s,.36*s,m) for i,m in enumerate(ms)]
    for o in b: o.hide_render=True
    for i in range(nl):
        o=inst('lf',b[rs.randint(3)]); a=rs.uniform(0,360); t=rs.uniform(5,62); k=rs.uniform(.7,1.35)
        o.location=(loc[0]+.3*s*math.cos(R(a))*rs.uniform(0,1),loc[1]+.3*s*math.sin(R(a))*rs.uniform(0,1),loc[2]+1.2*s); o.rotation_euler=Euler((R(-t),0,R(a)),'XYZ'); o.scale=(k,k,k)
def poster(fn,draw,w=600,h=760,bg='#f4ead6'):
    im=Image.new('RGB',(w,h),bg); draw(ImageDraw.Draw(im)); im.save(TMP+fn); return TMP+fn
def slate(loc,rot=0,w=3.0,h=2.0,img=None):
    fr=wood('slatefr','#c99a62','#9a6a38',scale=1.2,rough=.6)
    e=bpy.data.objects.new('slate',None); link(e); e.location=loc; e.rotation_euler=(R(-9),0,R(rot))
    P=[(0,h/2+.08,w+.36,.2),(0,-h/2-.08,w+.36,.2)]
    for x,z,a,b in P: o=rbox('fr',a,.16,b,.04,fr); o.location=(x,0,z); o.parent=e
    for sx in(-1,1): o=rbox('fr',.2,.16,h-.02,.04,wood('slatefr2','#c99a62','#9a6a38',scale=1.2,rough=.6,axis=2)); o.location=(sx*(w/2+.08),0,0); o.parent=e
    o=card('slatepic',w,h,img,(0,-.03,0),rough=.85); o.parent=e; return e
def chalk(fn,stage=3):
    """chalk drawing: grease in the middle, small soaps round it, water outside"""
    W,H=1500,1000; rs=np.random.RandomState(1); im=Image.new('RGB',(W,H),'#2f3438'); d=ImageDraw.Draw(im)
    def line(P,c='#eceae0',w=11):
        P=np.array(P,float); 
        for a,b in zip(P[:-1],P[1:]):
            n=max(2,int(np.hypot(*(b-a))/3))
            for t in np.linspace(0,1,n): 
                x,y=a+(b-a)*t+rs.normal(0,.8,2); r=w/2*rs.uniform(.75,1.1); d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    cx,cy=560,520; t=np.linspace(0,2*np.pi,60); line([(cx+150*math.cos(a)*(1+.05*math.sin(3*a)),cy+140*math.sin(a)) for a in t],'#f0a24a',14)
    for k in range(9):
        a=k*2*np.pi/9; p=lambda r,q=0:(cx+r*math.cos(a+q),cy+r*math.sin(a+q)*.93)
        line([p(165),p(200,.05),p(235,-.04),p(262)],'#f0a24a',8); u=np.linspace(0,2*np.pi,24); X,Y=p(300); line([(X+38*math.cos(b),Y+38*math.sin(b)) for b in u],'#bfe0a0',11); 
    f=font('Gaegu-Bold.ttf',150); d.text((cx-62,cy-88),'oil',font=f,fill='#f0a24a')
    d.text((985,170),'grab oil',font=font('Gaegu-Bold.ttf',118),fill='#f0a24a'); d.text((985,300),'+ water',font=font('Gaegu-Bold.ttf',118),fill='#9fd0ea'); line([(990,450),(1390,444)],w=9); d.text((985,480),'= clean',font=font('Gaegu-Bold.ttf',130),fill='#eceae0')
    from PIL import ImageFilter
    sm=Image.effect_noise((W,H),38).filter(ImageFilter.GaussianBlur(18)).convert('RGB'); im=Image.blend(im,sm,.10); im.save(TMP+fn); return TMP+fn
def thread_reel(loc,c='#d9583f',s=1.,rot=(0,0,0)):
    e=bpy.data.objects.new('reel',None); link(e); w=wood('reelw','#dcb382','#b5814c',scale=2)
    a=lathe('ra',[(0,-.5),(.42,-.5),(.44,-.46),(.44,-.40),(.30,-.34),(.30,.34),(.44,.40),(.44,.46),(.42,.5),(0,.5)],w); th=lathe('rb',[(.30+.10+(.014 if i%2 else 0),-.34+.68*i/60) for i in range(61)],pmat('thr'+c,c,.6,Sheen_Weight=.4)); 
    for o in(a,th): o.parent=e
    e.location=loc; e.scale=(s,s,s); e.rotation_euler=[R(x) for x in rot]; return e
def sun(ang=0,power=6.5,win=True):
    """low warm sun through a two-pane window, plus soft sky fill"""
    d=Vector((-.62,-.55,.60)).normalized(); s=light('SUN',tuple(d*30),(0,0,0),power,'#ffd9a6',1.2)
    if win:
        g=pmat('gobo','#000000'); 
        C=Vector((0,1.,1.2))+d*22; q=d.to_track_quat('Z','Y')
        for (x,y,w,h) in ((-14,0,16,40),(14.5,0,16,40),(0,14.,16,14),(0,-14.5,16,14),(.2,0,.7,30),(0,1.,30,.6)):
            o=rbox('gob',w,h,.1,.01,g,1); o.location=C+q@Vector((x,y,0)); o.rotation_euler=q.to_euler(); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
    world('#a9c4d6',.32); light('AREA',(-9,-9,9),(0,0,1),420,'#ffe6c4',7); light('AREA',(9,-8,5),(0,0,1),170,'#bcd8ff',6); light('AREA',(5,3.5,6),(0,0,1.2),150,'#ffb566',2)
def brass(): return pmat('tap','#c99a4a',.18,Metallic=1.,bump=.05)
def tap(loc,s=1.):
    m=brass(); x,y,z=loc; P=bez(np.array([0,0,3.]),np.array([0,0,7.4]),np.array([0,-4.4,7.4]),np.array([0,-4.2,4.6]),30); P=np.vstack([[0,0,0],P])*s+np.array(loc)
    tube('tp',P,.36*s,m,24); o=lathe('tb',[(0,0),(.95*s,0),(.95*s,.18*s),(.62*s,.35*s),(.55*s,1.2*s),(.42*s,1.3*s),(0,1.3*s)],m); o.location=loc
    for sg in(-1,1):
        o=lathe('tb',[(0,0),(.7*s,0),(.7*s,.15*s),(.42*s,.3*s),(.36*s,1.1*s),(0,1.15*s)],m); o.location=(x+sg*2.2*s,y,z); 
        tube('th',np.array([[-.8,0,0],[.8,0,0]])*s+np.array([x+sg*2.2*s,y,z+1.2*s]),.15*s,m); tube('th',np.array([[0,-.8,0],[0,.8,0]])*s+np.array([x+sg*2.2*s,y,z+1.2*s]),.15*s,m)
def crock(loc,c='#e9dfc9',s=1.):
    o=lathe('crock',[(0,0),(1.2*s,0),(1.32*s,.1*s),(1.42*s,1.6*s),(1.36*s,3.1*s),(1.46*s,3.2*s),(1.44*s,3.34*s),(1.3*s,3.3*s),(1.26*s,1*s),(0,.9*s)],pmat('crk'+c,c,.3,Coat_Weight=.4,bump=.15,bscale=2,vary=.08)); o.location=loc
    w=wood('spoon','#c8935a','#94602f',scale=1.); rs=np.random.RandomState(2)
    for i in range(5):
        a=i*1.25; t=np.array([math.cos(a),math.sin(a),0]); b=np.array(loc)+t*.5*s+np.array([0,0,1.*s]); e=np.array(loc)+t*1.5*s+np.array([0,0,rs.uniform(5.6,6.8)*s]); tube('sp',np.array([b,(b+e)/2,e]),.13*s,w)
        q=ellipsoid('sph',w,20,12); q.location=e; q.scale=(.5*s,.15*s,.75*s); q.rotation_euler=(0,.2*math.cos(a),a)
def bottle(loc,c='#e58f6b',s=1.):
    m=pmat('btl',c,.12,Coat_Weight=1.,Subsurface_Weight=.4,Subsurface_Scale=1.); o=lathe('btl',[(0,0),(1.15*s,0),(1.28*s,.12*s),(1.3*s,4.0*s),(1.15*s,4.6*s),(.5*s,5.0*s),(.45*s,5.3*s),(0,5.3*s)],m); o.location=loc
    w=pmat('pump','#f1ece0',.3); o=lathe('pm',[(0,5.25*s),(.55*s,5.25*s),(.55*s,5.75*s),(.2*s,5.85*s),(.2*s,6.5*s),(.42*s,6.55*s),(.42*s,6.8*s),(0,6.85*s)],w); o.location=loc; tube('pn',np.array([[0,0,6.68],[-1.1,-.3,6.66],[-1.3,-.35,6.45]])*s+np.array(loc),.14*s,w)
def kitchen():
    counter(); wall(); sun()
    crock((-6.6,3.4,0)); plant((5.3,3.2,0),1.15,1); bottle((9.0,2.9,0)); tap((-13.2,3.2,0),1.15)
    b=lathe('plates',[(0,0)]+[(x,z) for k in range(5) for x,z in((1.6,.05+k*.24),(2.5,.24+k*.24),(2.5,.29+k*.24))]+[(0,1.3)],pmat('plate','#f3efe6',.15,Coat_Weight=.5)); b.location=(13.2,2.6,0)
    slate((1.55,4.55,2.05),-4,3.2,2.1,chalk('chalk.png'))
    for x in(.35,2.75): o=rbox('leg',.3,.5,1.0,.05,wood('slatefr2','#c99a62','#9a6a38',axis=2)); o.location=(x,4.5,.45)
    sponge('s1',2.3,1.1,.72,'#f0c24a','#4f8f4a',(-2.9,3.4,0),8); sponge('s2',2.2,1.1,.72,'#f09a86','#6d86b8',(-4.6,1.6,0),50)
    thread_reel((3.5,3.2,.55),'#d9583f',1.1); thread_reel((-1.35,4.3,.5),'#3f78a8',1.)
    f1=lambda d:(d.text((300,190),'GRAB',font=font('Baloo2.ttf',190),fill='#d9583f',anchor='mm'),d.text((300,370),'HOLD',font=font('Baloo2.ttf',190),fill='#2b7f80',anchor='mm'),d.text((300,550),'RINSE',font=font('Baloo2.ttf',178),fill='#e09a2a',anchor='mm'))
    card('post1',1.15,1.45,poster('p1.png',f1),(-1.7,5.02,2.75),(0,-3,0),.03)
    def f2(d):
        for i,c in enumerate(('#a9c98b','#c9a7d8','#f3cf6b','#f0a7a0')): x,y=90+(i%2)*220,120+(i//2)*270; d.rounded_rectangle((x,y,x+200,y+220),70,fill=c); d.ellipse((x+45,y+60,x+90,y+105),fill='#fff'); d.ellipse((x+110,y+60,x+155,y+105),fill='#fff'); d.ellipse((x+62,y+75,x+84,y+97),fill='#111'); d.ellipse((x+127,y+75,x+149,y+97),fill='#111')
    card('post2',1.0,1.27,poster('p2.png',f2,bg='#fffaf0'),(-3.15,5.02,3.1),(0,4,0),.03)
    for k,(x,z,c) in enumerate(((3.95,3.3,'#f4d84e'),(4.6,2.75,'#f5a3b5'),(4.05,2.35,'#9fd0ea'))):
        def f3(d,k=k): 
            for j in range(4): d.line([(90,190+j*110),(480-60*((j+k)%3),190+j*110+8)],fill='#3a3a3a',width=16)
        card('note%d'%k,.52,.6,poster('n%d.png'%k,f3,bg=c),(x,5.0,z),(0,(-5,4,-2)[k],0),.05)
if __name__=='__main__':
    import sys,time
    sc=reset(960,540,24); cam=camera(); kitchen()
    N=Char('nub'); Br=Char('br','brush',limbcol='#3f7fb5',size=(.42,.6),seed=2)
    cl=[Char('c%d'%i,col=c,limbcol='#ffa024',seed=3+i,size=s,dens=4500) for i,(c,s) in enumerate((('#c9a7d8',(.5,.46)),('#f3cf6b',(.38,.58)),('#f0a7a0',(.46,.5))))]
    N.pose(dict(pos=(-1.1,1.2,1.1),yaw=8,roll=3,look=(.7,.2),mouth=dict(w=.12,h=.05,teeth=.3,smile=.6)))
    Br.pose(dict(pos=(.55,2.2,1.2),yaw=-12,roll=5,lid=.35,tilt=10,look=(-.6,0),mouth=dict(w=.12,h=.04,teeth=.3),hR=(.9,-.2,.6),fR='point',browt=-14))
    for c,p,y in zip(cl,((-2.5,2.0,.98),(2.6,1.7,1.1),(3.9,2.4,1.02)),(14,-20,-30)): c.pose(dict(pos=p,yaw=y,look=(.2,.1)))
    v=sys.argv[1]
    if v=='a': aim(cam,(-3.5,-24,7.2),(-1.2,3,2.9),35,(0,2,1),4)
    if v=='b': aim(cam,(-1.35,-2.1,1.35),(-1.0,1.2,1.2),45,(-1.1,1.05,1.2),1.4)
    if v=='c': aim(cam,(.4,-5.2,1.5),(.4,2,1.45),36,(.55,2.0,1.3),2.)
    t=time.time(); render(TMP+'k%s.png'%v); print('T',time.time()-t)
