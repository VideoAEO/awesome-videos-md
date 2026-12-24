"""Round things filmed from straight above, all centred. python match.py <item> <out.png> [samples] [scale%] [iris openness 0..1]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3 import *
item,out=sys.argv[1:3]; smp=int(sys.argv[3]) if len(sys.argv)>3 else 32; pct=int(sys.argv[4]) if len(sys.argv)>4 else 100
S=reset(1600,900,smp); S.render.resolution_percentage=pct; H=hexc; rng=np.random.default_rng(5); GA=math.pi*(3-math.sqrt(5)); cos,sin,pi=math.cos,math.sin,math.pi
def petal(L,W,cup,curl,n=9,m=7,tip=1.0,thick=0):
    """leaf along +x, base at the origin; cup bends the sides up, curl bends the tip"""
    v=[];f=[]
    for i in range(n):
        u=i/(n-1); w=W*(sin(pi*min(1,u*.93+.04))**.7)*(1-.25*u*tip); 
        for j in range(m):
            q=j/(m-1)*2-1; v.append((L*u*cos(curl*u*.5),q*w,cup*W*q*q+L*u*sin(curl*u*.5)))
    for i in range(n-1):
        for j in range(m-1): a=i*m+j; f.append((a,a+m,a+m+1,a+1))
    return v,f
def rosette(count,r0,spread,L0,L1,W0,W1,tilt0,tilt1,m,cup=.5,curl=.4,thick=.02,z0=0,zk=0,pw=.5,sub=1):
    for k in range(count):
        q=k/count; r=r0+spread*q**pw; a=k*GA; L=L0+(L1-L0)*q**pw; W=W0+(W1-W0)*q**pw; ti=tilt0+(tilt1-tilt0)*q**.6
        v,f=petal(L,W,cup,curl); o=mesh('pt',v,f,m if not callable(m) else m(q),True); o.rotation_euler=(0,-ti,a); o.location=(r*cos(a),r*sin(a),z0+zk*(1-q))
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=thick; ss=o.modifiers.new('u','SUBSURF'); ss.levels=ss.render_levels=sub
def grad(name,c0,c1,L,rough=.5,sss=.15,**k):
    """colour runs along the petal"""
    m=mat(name,(1,1,1),rough,Subsurface_Weight=sss,**k); t=m.node_tree; tc=N(t,'ShaderNodeTexCoord'); sx=N(t,'ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'],sx.inputs[0]); r=ramp(t,[(0,H(c0)),(1,H(c1))]); dv=N(t,'ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=L; t.links.new(sx.outputs[0],dv.inputs[0]); t.links.new(dv.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
top=lambda z=14,lens=50,f=None,foc=None: camera((0,-.001,z),(0,0,0),lens,f,foc)
world_flat((.7,.8,1),.35)
if item=='dahlia':
    m=grad('d','#A01668','#FF5FA8',1.5,.5,.2); ball('bud',.8,(0,0,.45),mat('bud',H('#8E1660'),.6),4); rosette(340,.03,3.9,.42,1.7,.16,.46,1.35,.16,m,1.1,.5,.015,0,1.9); area((-6,5,8),(0,0,0),4,1500,H('#FFF0E0')); area((7,-4,5),(0,0,0),3,500,H('#FF9CC8')); area((0,1,13),(0,0,0),5,1100,H('#FFD9EC')); box('b',(40,40,.1),(0,0,-1.2),mat('b',H('#2A0A2C'),.9)); top(14,50,1.2,12.6)
elif item=='succulent':
    m=grad('s','#5FA392','#B9DCC4',1.7,.45,.25,Sheen_Weight=.3); t=m.node_tree; r=[n for n in t.nodes if n.type=='VALTORGB'][0].color_ramp; e=r.elements.new(.86); e.color=(*H('#A8D6BC'),1); r.elements[-1].color=(*H('#FF5C7C'),1)
    ball('bud',.95,(0,0,.62),grad('bg','#5FA392','#7DBBA0',9),4,(1,1,1.0)); rosette(120,.02,3.3,.55,2.3,.26,.80,1.42,.22,m,.55,.35,.14,0,1.7,.56); area((0,1,13),(0,0,0),4,1000,H('#F2FFF4')); area((-6,5,8),(0,0,0),3,1500,H('#FFF6E8')); area((7,-5,4),(0,0,0),3,300,H('#A9C8FF')); box('b',(40,40,.1),(0,0,-1.0),mat('b',H('#172421'),.9)); top(14,50,1.2,12.6)
elif item=='stairs':
    n=26; con=mat('c',H('#F3E7D6'),.8,bump=(4,.1)); wood=mat('w',H('#B8662F'),.4,bump=(5,.2)); rail=mat('r',H('#D8A23F'),.25,1.0); 
    for k in range(n*5):
        a=k*2*pi/n; z=-k*.17; R0,R1=1.25,3.15; da=2*pi/n*1.03
        v=[];
        for zz in(z,z-.17):
            for a_ in np.linspace(a,a+da,4): v+=[(R0*cos(a_),R0*sin(a_),zz),(R1*cos(a_),R1*sin(a_),zz)]
        f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]+[(8+2*i,10+2*i,11+2*i,9+2*i) for i in range(3)]+[(0,8,9,1),(0,2,10,8),(2,4,12,10),(4,6,14,12),(1,9,11,3),(3,11,13,5),(5,13,15,7),(6,7,15,14)]; mesh('st',v,f,wood if 1 else con)
        for r_ in(R0+.05,): tube('bal',[(r_*cos(a),r_*sin(a),z),(r_*cos(a),r_*sin(a),z+.8)],.018,rail,res=2)
    q=[(cos(k*2*pi/60)*(1.30),sin(k*2*pi/60)*1.30,-k*.17*n/60+.8) for k in range(60*5)]; tube('hr',q,.05,rail)
    q=[(cos(k*2*pi/60)*(1.22),sin(k*2*pi/60)*1.22,-k*.17*n/60-.1) for k in range(60*5)]; tube('str',q,.12,con)
    lathe('well',[(3.18,1.5),(3.18,-24)],con,96); lathe('up',[(3.18,.9),(12,.9)],mat('fl',H('#E9724C'),.7),96); lathe('flr',[(0,-22.4),(3.2,-22.4)],mat('f2',H('#1D5E63'),.3),64); point((0,0,2.6),260,H('#FFE9C8'),.5); point((0,0,-8),420,H('#FFD9A0'),.4); point((0,0,-17),420,H('#9BE0E6'),.4); area((-6,6,9),(0,0,0),5,700,H('#FFF0DC')); top(8.2,34)
elif item=='turbine':
    ti=mat('ti',(.62,.66,.72),.24,1.0,bump=(2,.05)); dk=mat('dk',(.05,.055,.07),.35,.8)
    for k in range(22):
        a0=2*pi*k/22; v=[];f=[];nr=14
        for i in range(nr):
            u=i/(nr-1); r=.95+u*3.0; tw=1.15-.75*u; sw=.42*sin(u*pi*.9)-.25*u; ch=.30+.62*u**.8
            for j,q in enumerate(np.linspace(-1,1,7)): b=.07*(1-q*q); x=q*ch*cos(tw)*.62; z=-q*ch*sin(tw)*.75+b; a=a0+sw+x/r; v.append((r*cos(a),r*sin(a),z))
        for i in range(nr-1):
            for j in range(6): p=i*7+j; f.append((p,p+7,p+8,p+1))
        o=mesh('bl',v,f,ti,True); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03
    lathe('spin',[(0,1.35),(.25,1.28),(.6,.95),(.9,.45),(1.02,0),(1.0,-.6)],mat('sp',(.03,.035,.05),.28,.6,Coat_Weight=1),96)
    q=[]; 
    for i in range(80): u=i/79; a=u*2*pi*1.15; r=.12+.82*u; z=1.35-.36*(r/.6)**2 if r<.6 else .95-(r-.6)*1.62; q.append((r*cos(a),r*sin(a),z+.03))
    tube('swirl',q,.05,mat('wh',H('#FFFFFF'),.4))
    lathe('cowl',[(4.0,-1),(4.02,.3),(4.25,1.1),(4.75,1.5),(5.4,1.4),(6.2,.4),(6.6,-1)],mat('cw',H('#2B59C3'),.18,.3,Coat_Weight=1),128); lathe('lip',[(4.02,.32),(4.24,1.12),(4.75,1.53),(5.1,1.52)],mat('lp',(.9,.9,.92),.1,1),128); lathe('back',[(0,-1.4),(4.1,-1.4)],dk)
    world_ramp([(0,H('#2B4A7A')),(.4,H('#9CC4F0')),(1,H('#FFFFFF'))],1.1,((1,1,1),.8,2)); area((-7,5,9),(0,0,0),4,1600,H('#FFE0BC')); top(15.5,46)
elif item=='orange':
    pulp=mat('pulp',H('#FF8A14'),.22,Subsurface_Weight=.6,Coat_Weight=.7); pulp.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.4,.1); pith=mat('pith',H('#FFE9BE'),.6,Subsurface_Weight=.4); skin=mat('skin',H('#FF7A00'),.45,bump=(9,.6,2,.06))
    lathe('pith',[(0,-.05),(3.62,-.05),(3.74,-.2),(3.74,-.9),(0,-.9)],pith,128); lathe('skin',[(3.60,-.02),(3.72,.03),(3.86,-.06),(3.9,-.3),(3.9,-.9)],skin,160)
    vm=ball('vp',1,(0,0,-40),pulp,2).data
    for s in range(11):
        a0=2*pi*s/11; h=2*pi/11/2; 
        for k in range(150):
            r=.35+3.1*math.sqrt(rng.random()); w=h*r-.10; 
            if w<.05: continue
            y=rng.uniform(-w,w); L=rng.uniform(.28,.55); 
            if r+L*.5>3.52 or r-L*.5<.22: continue
            o=bpy.data.objects.new('ves',vm); S.collection.objects.link(o); c,sn=cos(a0),sin(a0); o.location=(r*c-y*sn,r*sn+y*c,.0+rng.uniform(-.03,.05)); wd=min(.105,max(.03,w-abs(y)+.03)); o.scale=(L*.5,wd,.10); o.rotation_euler=(0,rng.uniform(-.1,.1),a0+math.atan2(y,r)*.9)
    mesh('bg',[(-20,-20,-.9),(20,-20,-.9),(20,20,-.9),(-20,20,-.9)],[(0,1,2,3)],mat('bg',H('#0C7F86'),.5,bump=(2,.05))); area((-5,6,7),(0,0,0),2,900,H('#FFF6E4')); area((6,-6,5),(0,0,0),2,260,H('#FFD0A0')); top(14,50)
elif item=='umbrella':
    pal=['#FF5A4F','#FFF4E4','#FFC02E','#FFF4E4','#12B5A6','#FFF4E4','#6E56F8','#FFF4E4']; n=16; ms=[mat('u%d'%i,H(c),.55,Coat_Weight=.25,bump=(22,.12,3,.02)) for i,c in enumerate(pal)]
    for k in range(n):
        v=[];f=[]
        for i in range(16):
            r=3.75*i/15; 
            for j in range(9):
                q=j/8; a=2*pi*(k+q)/n; sag=.13*sin(pi*q)*(i/15)**1.5; rr=r*(1-.05*sin(pi*q)*(i/15)**4); v.append((rr*cos(a),rr*sin(a),1.9*cos(r/3.75*1.2)-sag))
        for i in range(15):
            for j in range(8): p=i*9+j; f.append((p,p+9,p+10,p+1))
        mesh('pan',v,f,ms[k%8],True); a=2*pi*k/n; tube('rib',[(3.8*i/11*cos(a),3.8*i/11*sin(a),1.9*cos(3.8*i/11/3.75*1.2)+.012) for i in range(12)],.018,ms[1])
    ball('tip',.13,(0,0,2.0),mat('tp',H('#B8662F'),.3),3); 
    drop=mat('dr',(1,1,1),.02,Alpha=.28,Coat_Weight=1); dm=ball('dp',1,(0,0,-40),drop,2).data
    for _ in range(420): r=3.6*math.sqrt(rng.random()); a=rng.uniform(0,2*pi); s=rng.uniform(.015,.05); q=(a*n/2/pi)%1; o=bpy.data.objects.new('d',dm); o.location=(r*cos(a),r*sin(a),1.9*cos(r/3.75*1.2)-.13*sin(pi*q)*(r/3.75)**1.5+.005); o.scale=(s,s,s*.6); S.collection.objects.link(o)
    st=mat('street',H('#23262E'),.12,bump=(1.1,.3,8,.06)); mesh('bg',[(-20,-20,-1),(20,-20,-1),(20,20,-1),(-20,20,-1)],[(0,1,2,3)],st); 
    for x in np.arange(-12,13,1.05):
        for y in np.arange(-7,8,1.6): box('pv',(1.0,1.54,.1),(x+.02,y+(int(round(x/1.05))%2)*.8,-.98+rng.uniform(-.012,.012)),st,.03)
    area((-6,6,9),(0,0,0),3,1300,H('#E8F0FF')); area((8,-3,4),(0,0,0),1.5,500,H('#FFB56B')); top(14,50)
elif item=='basket':
    P_=[('#E8B36B',),('#C4793A',),('#2B59C3',),('#E8B36B',)]; m1=[mat('ro%d'%i,H(c[0]),.85,bump=(34,.7,3,.03)) for i,c in enumerate(P_)]; 
    turns=13; r0=.0; w=.29; T_=turns*2*pi
    for s in range(3):       # three strands twisted round a flat spiral
        for part in range(turns):
            pts=[]
            for k in range(111):
                th=part*2*pi+2*pi*k/110; r=.14+w*th/2/pi; ln=.14*th+w*th*th/4/pi; ph=ln*2*pi/.72+s*2*pi/3; b=.075; rr=r+b*cos(ph); z=b*sin(ph)*1.0+.012*r*r*.6; pts.append((rr*cos(th),rr*sin(th),z))
            tube('rp',pts,.088,m1[0 if part in(0,1,2,4,5,8,9,10) else (2 if part in(3,7,12) else 1)],res=3)
    mesh('bg',[(-20,-20,-.15),(20,-20,-.15),(20,20,-.15),(-20,20,-.15)],[(0,1,2,3)],mat('bg',H('#F2DCC2'),.9,bump=(3,.3,8,.05))); area((-7,5,4),(0,0,0),1.6,900,H('#FFF0DA')); area((6,-6,8),(0,0,0),4,260,H('#BFD6FF')); top(14,50)
elif item=='iris':
    op=.35; bls=[]; bl=mat('bl',(.30,.31,.35),.3,.85,bump=(1.2,.04)); n=9
    def blade(k,rho):      # one straight-edged blade, tilted so each one tucks under the next
        a=2*pi*k/n; s0=-rho*math.tan(pi/n)-.45; P=[]
        for sv in np.linspace(s0,5.2,12):
            for w in(0,.05,1.2,4.6): x=rho+w; P.append((x*cos(a)-sv*sin(a),x*sin(a)+sv*cos(a),.05*(sv-s0)-(.02 if w==0 else 0)))
        return P
    for k in range(n):
        P=blade(k,.8); f=[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for i in range(11) for j in range(3)]; o=mesh('blade',P,f,bl); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; bls.append(o)
    g_=mat('glow',(1,1,1)); t=g_.node_tree; ge=N(t,'ShaderNodeNewGeometry'); sx=N(t,'ShaderNodeSeparateXYZ'); t.links.new(ge.outputs['Position'],sx.inputs[0]); mr=N(t,'ShaderNodeMapRange'); mr.inputs[1].default_value=-3; mr.inputs[2].default_value=3; t.links.new(sx.outputs[1],mr.inputs[0]); r_=ramp(t,[(0,H('#FF5A4F')),(.5,H('#FFC02E')),(1,H('#FFF4D8'))]); t.links.new(mr.outputs[0],r_.inputs[0]); em=N(t,'ShaderNodeEmission'); em.inputs[1].default_value=2.4; t.links.new(r_.outputs[0],em.inputs[0]); t.links.new(em.outputs[0],[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0]); mesh('glowp',[(-6,-6,-2.5),(6,-6,-2.5),(6,6,-2.5),(-6,6,-2.5)],[(0,1,2,3)],g_)
    lathe('mask',[(3.0,.55),(3.8,.62)],mat('mask',(.012,.012,.016),.4),160)
    ring=mat('ring',(.05,.05,.06),.3,.6); lathe('barrel',[(3.75,.1),(3.75,1.2),(4.1,1.5),(4.5,1.5),(4.6,1.3),(5.3,1.3),(5.4,1.0),(7.5,1.0)],ring,160)
    for r in(4.3,4.95,5.8): lathe('ln',[(r,1.52 if r<4.6 else 1.32 if r<5.3 else 1.02),(r+.035,1.52 if r<4.6 else 1.32 if r<5.3 else 1.02)],mat('l%d'%int(r*10),H('#FFC02E' if r>5 else '#E9E9EE'),.3,emit=.6),160)
    for k in range(72):
        a=2*pi*k/72; box('tk',(.28 if k%6 else .5,.03,.02),(5.0*cos(a),5.0*sin(a),1.31),mat('tk',(.9,.9,.92),.4) if k==0 else bpy.data.materials['tk'],0,rot=(0,0,a))
    lathe('glass',[(0,1.25),(1.5,1.12),(2.8,.75),(3.75,.25)],mat('gl',(1,1,1),.0,Transmission_Weight=1.0,IOR=1.45),128) if 0 else None
    area((-6,6,8),(0,0,0),3,900,H('#BFD0FF')); area((7,-2,5),(0,0,0),2,700,H('#FF8FB8')); area((0,-8,6),(0,0,0),2,400,H('#8F7BFF')); top(14,50); world_flat((.2,.25,.5),.25)
if item=='iris' and len(sys.argv)>6:      # match.py iris <outdir> samples scale first last
    f0,f1=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(out,exist_ok=True); S.render.resolution_x,S.render.resolution_y=1280,720
    for f in range(f0,f1,int(os.environ.get("STEP",1))):
        t=f/48; rho=2.5*(1-min(1,t/.92)**1.35)-.01; e=t*t*(3-2*t)
        for k,o in enumerate(bls):
            for v_,q in zip(o.data.vertices,blade(k,max(-.01,rho))): v_.co=q
            o.data.update(); o.rotation_euler=(0,0,.9*t)
        S.camera.location.z=15.5-6.5*e; S.camera.rotation_euler=(0,0,-.5*e); render(f'{out}/{f:04d}')
else: render(out)
