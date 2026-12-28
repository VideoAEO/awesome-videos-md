"""Countertop Cast film. python3 film.py <shot> <first> <last> [step] [w] [h] [spp]"""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time,os
from kitchen import *
FPS=24
# ---------- acting ----------
def ease(u,e):
    if e=='l': return u
    if e=='i': return u*u*u
    if e=='o': return 1-(1-u)**3
    if e=='b': c=1.9; return 1+(c+1)*(u-1)**3+c*(u-1)**2      # overshoot, settle
    if e=='s': return 0. if u<1 else 1.
    return u*u*u*(u*(6*u-15)+10)
def K(t,ks):
    """keys: (time,value[,ease into it])"""
    if t<=ks[0][0]: return ks[0][1]
    for a,b in zip(ks[:-1],ks[1:]):
        if t<=b[0]:
            u=ease((t-a[0])/(b[0]-a[0]),b[2] if len(b)>2 else 'io'); A=np.asarray(a[1],float);B=np.asarray(b[1],float); r=A+(B-A)*u
            return float(r) if r.ndim==0 else r
    v=ks[-1][1]; return v if np.isscalar(v) else np.asarray(v,float)
VIS={'a':(.125,.062,.32,.25),'e':(.150,.036,.5,0),'i':(.150,.030,.6,0),'o':(.082,.062,0,.25),'u':(.066,.044,0,0),'m':(.115,.009,0,0),'f':(.115,.020,.8,0),'l':(.115,.036,.35,.45),'s':(.135,.026,.9,0),'_':(.115,.010,0,0)}
def visemes(text):
    o=[]
    for w in text.lower().split():
        for c in w:
            v={'a':'a','e':'e','i':'i','o':'o','u':'u','y':'i','w':'u','m':'m','b':'m','p':'m','f':'f','v':'f','l':'l','s':'s','t':'s','z':'s','c':'s','.':'_',',':'_','?':'_'}.get(c)
            if v and (not o or o[-1]!=v): o.append(v)
        if w[-1] in '.,?': o+=['_']
    return o+['_']
def talk(t,t0,t1,text,rest,emo=0.):
    """mouth dict; rest = resting mouth. emo = smile while talking"""
    if t<t0-.04 or t>t1+.08: return rest
    V=visemes(text); x=(t-t0)/(t1-t0)*(len(V)-1); 
    def at(i): return np.array(VIS[V[int(np.clip(i,0,len(V)-1))]])
    i=math.floor(x); u=np.clip((x-i-.25)/.5,0,1); w,h,te,to=at(i)*(1-u)+at(i+1)*u
    return dict(w=w*rest.get('k',1),h=h,teeth=te,tongue=to,smile=emo,skew=rest.get('skew',0))
def blink(t,ts):
    b=0
    for x in ts: b=max(b,K(t,[(x,0),(x+.07,1),(x+.11,1),(x+.22,0)]))
    return b
def step(t,f,ph=0):
    """one foot of a run: returns (forward -1..1, lift 0..1)"""
    u=(t*f+ph)%1; return (1-4*u,0) if u<.5 else (-1+4*(u-.5),math.sin((u-.5)*2*math.pi))
def feet(pos,yaw,a,t=None,f=0,stride=.3,lift=.22,floor=0):
    c,s=math.cos(R(yaw)),math.sin(R(yaw)); out={}
    for k,sg,ph in(('L',-1,0),('R',1,.5)):
        fw,l=step(t,f,ph) if f else (0,0); x=sg*a*.52; y=-fw*stride
        out['ft'+k]=(pos[0]+c*x-s*y,pos[1]+s*x+c*y,floor+l*lift)
    return out
SOAPS=(('#c9a7d8',(.5,.46)),('#f3cf6b',(.38,.58)),('#f0a7a0',(.46,.5)),('#9fd0d8',(.43,.54)),('#f2ead8',(.5,.5)),('#e8b27a',(.4,.56)))
def soap(i,dens=4200,**k): c,s=SOAPS[i]; return Char('c%d'%i,col=c,seed=3+i,size=s,dens=dens,**k)
def nub(**k): return Char('nub',**k)
def bristle(**k): return Char('br','brush',limbcol='#3f7fb5',size=(.42,.6),seed=2,**k)
def swab(name='swab',L=1.5):
    e=bpy.data.objects.new(name,None); link(e); st=tube(name+'s',np.array([[0,0,-L*.2],[0,0,L*.4],[0,0,L*.8]]),.032,pmat('stick','#f0ede2',.4))
    m=pmat('cotton','#fbfaf6',.95,bump=.8,bscale=14,bdist=.05,Sheen_Weight=.6)
    for z in(-L*.22,L*.84): o=ellipsoid(name+'c',m,20,14); o.location=(0,0,z); o.scale=(.085,.085,.16); o.parent=e
    st.parent=e; return e
def put_stick(e,p,d): e.location=tuple(p); e.rotation_euler=Vector(tuple(d)).to_track_quat('Z','Y').to_euler()
def drop(name='drop'):
    m=bpy.data.materials.get('water') or pmat('water','#dff3ff',.0,Transmission_Weight=1.,IOR=1.33); o=ellipsoid(name,m,64,40); o.visible_shadow=False; return o
def bub(name,r):
    m=bpy.data.materials.get('bubble')
    if not m:
        m=bpy.data.materials.new('bubble'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; N=nt.nodes.new
        o=N('ShaderNodeOutputMaterial'); mx=N('ShaderNodeMixShader'); ad=N('ShaderNodeAddShader'); t=N('ShaderNodeBsdfTransparent'); e=N('ShaderNodeEmission'); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.05; g.inputs['Color'].default_value=(.12,.12,.12,1)
        lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.22; rp=N('ShaderNodeValToRGB'); c=rp.color_ramp.elements; c[0].color=hexc('#9fd8ff'); c[1].color=hexc('#ffd0ea'); k=c.new(.6); k.color=hexc('#fff3c8'); L(lw.outputs['Facing'],rp.inputs[0]); L(rp.outputs[0],e.inputs[0]); e.inputs[1].default_value=.9
        L(lw.outputs['Facing'],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],ad.inputs[0]); L(g.outputs[0],ad.inputs[1]); L(ad.outputs[0],o.inputs[0])
    o=ellipsoid(name,m,40,24); o.scale=(r,r,r); o.visible_shadow=False; return o

# ---------- shots: each returns (frames, pose(t), cam(t)) ----------
def s_open():
    kitchen(); N=nub(); B=bristle(); A=soap(0); Y=soap(1); P=soap(2)
    def pose(t):
        t=t+.45
        x=K(t,[(0,9.6),(3.05,2.35,'l'),(3.35,1.95,'o')]); run=t<3.05; f=2.7 if run else 0; pos=(x,-.2+.25*math.sin(x*.7),1.08)
        q=(t*2.7*2)%1; bob=.07*abs(math.sin(math.pi*q)) if run else 0; yaw=K(t,[(0,-62),(2.95,-62),(3.35,6,'b')]); hz=(math.sin(t*2.7*2*math.pi))
        sk=K(t,[(0,0),(3.0,0),(3.14,1,'o'),(3.5,0,'b')])
        d=dict(pos=(pos[0],pos[1],1.06+bob),yaw=yaw,pitch=0,roll=(7*hz if run else 0)+sk*16,sq=1-.08*sk+ (.03*math.sin(2*math.pi*q) if run else 0),look=K(t,[(0,(-.7,0)),(3.0,(-.8,0)),(3.3,(.2,.5)),(3.75,(.2,.5)),(3.9,(.0,-.1))]),
            mouth=dict(w=.12,h=.045 if t<3.6 else .012,teeth=.6 if t<3.6 else 0,smile=K(t,[(0,-.5),(3.5,-.5),(3.8,1.05)])),brow=K(t,[(0,.03),(3.3,.09),(3.9,.02)]),browt=K(t,[(0,14),(3.9,4)]),blink=blink(t,[1.2,3.62]),fL='open',fR='open')
        if run: d.update(hL=(-.66,-.35-.35*hz,.12+.25*hz),hR=(.66,-.35+.35*hz,.12-.25*hz),bendL=(-.6,.6,-.8),bendR=(.6,.6,-.8)); d.update(feet(pos,yaw,.44,t,2.7,.30,.30))
        else:
            w=K(t,[(3.05,(.8,-.2,.55)),(3.5,(.62,-.3,-.45),'b')]); d.update(hR=tuple(w),hL=(-w[0],w[1],w[2])); d.update(feet((K(t,[(3.05,2.35),(3.3,1.95,'o')]),pos[1]),yaw,.44))
        N.pose(d)
        hl=lambda dl:tuple(K(t,[(0,(-.9,.1)),(2.2,(.9,-.1)),(3.2,(.8,-.3))]))
        B.pose(dict(pos=(.75,3.0,1.2),yaw=-6,roll=2*math.sin(t*2),lid=.38,tilt=10,look=K(t,[(0,(.8,0)),(2.4,(.8,-.1)),(3.2,(.7,-.4))]),mouth=dict(w=.1,h=.011,smile=-.9),browt=-16,hL=(-.62,-.25,-.45),hR=(.62,-.25,-.45),blink=blink(t,[1.6,3.4])))
        for c,p,y,k in((A,(-2.95,2.2,.98),16,0),(Y,(-1.72,2.7,1.1),8,1),(P,(-.55,2.5,1.02),4,2)):
            c.pose(dict(pos=(p[0],p[1],p[2]+.012*math.sin(t*3+k)),yaw=y+K(t,[(0,16),(2.6,10),(3.2,-6)]),roll=2*math.sin(t*1.7+k),look=hl(k*.1),mouth=dict(w=.1,h=.011,smile=.4),blink=blink(t,[.5+k*.7,2.7+k*.2]),brow=K(t,[(0,0),(3.0+k*.08,0),(3.2+k*.08,.06,'b')])))
    def cam(t):
        a=np.array([[-3.2,-25,7.4],[-.2,3,3.1]]);b=np.array([[-2.2,-6.4,1.35],[.15,2.2,1.55]])
        a[0]+=[.25*t,.35*t,-.03*t]; u=K(t,[(0,0),(1.05,0),(1.95,1,'io')]); b=b+np.array([[.12,.22,0],[0,0,0]])*max(0,t-1.7)
        q=a*(1-u)+b*u; return dict(loc=q[0],to=q[1],lens=35,focus=(K(t,[(0,1.),(1.05,1.),(1.95,.4)]),K(t,[(0,2.),(1.05,2),(1.95,.2)]),1.2),f=K(t,[(0,5.),(1.05,5),(1.9,2.0)]),blur=1.05<t<2.0)
    return 90,pose,cam

def s_talk():
    """close-up on Nub, whip pan, Mrs Bristle at the slate"""
    kitchen(); N=nub(); B=bristle(); Y=soap(1); P=soap(2); S=swab()
    T=3.35
    def pose(t):
        L1="One pan? I can do that on my own."
        d=dict(pos=(-3.0,1.1,1.1),yaw=K(t,[(0,36),(1.1,44),(1.6,34),(2.4,40)]),roll=K(t,[(0,-3),(.35,-3),(.6,5,'b'),(1.3,4),(1.6,-5,'b'),(2.6,-4),(2.9,3)]),pitch=K(t,[(0,0),(1.4,-2),(1.65,-7,'b'),(2.6,-5)]),
            look=K(t,[(0,(-.1,0)),(.3,(-.1,0)),(.42,(-.65,.75)),(1.15,(-.5,.8)),(1.28,(.1,.0)),(2.5,(.1,.05)),(2.62,(.95,.15)),(3.4,(.95,.1))]),
            lid=K(t,[(0,.08),(1.35,.08),(1.6,.36),(2.45,.34),(2.65,.02,'b')]),mouth=talk(t,.32,2.35,L1,dict(w=.115,h=.011,smile=K(t,[(0,.2),(2.4,.95),(2.7,.85),(3.0,-.6)]),skew=K(t,[(0,0),(1.3,0),(1.6,.12)])),.4),
            brow=(K(t,[(0,0),(.35,0),(.5,.07,'b'),(1.3,.05),(1.6,.10,'b'),(2.6,.03)]),K(t,[(0,0),(.35,0),(.5,.07,'b'),(1.3,.05),(1.6,-.03,'b'),(2.6,.05)])),browt=K(t,[(0,0),(1.4,6),(1.6,-8),(2.6,-6),(2.8,10)]),blink=blink(t,[.05,1.2,2.5]),
            hR=tuple(K(t,[(0,(.60,-.25,-.5)),(1.25,(.60,-.25,-.5)),(1.6,(.30,-.42,-.42),'b'),(2.45,(.31,-.42,-.40)),(2.8,(.6,-.25,-.5))])),fR='thumb' if 1.4<t<2.6 else 'rest',hdR=(-.55,-.1,-.2) if 1.4<t<2.6 else None,hupR=(-.4,0,.9) if 1.4<t<2.6 else (0,-1,0),bendR=(1,.2,-.5),
            hL=tuple(K(t,[(0,(-.52,-.12,-.42)),(.4,(-.52,-.12,-.42)),(.62,(-.86,-.4,.12),'b'),(1.15,(-.84,-.4,.05)),(1.5,(-.52,-.12,-.42))])),fL='open')
        N.pose(d)
        u=t-T; L2="One hand on grease. One hand on water."
        tap=K(u,[(0,0),(.35,0),(.5,1,'i'),(.62,.55),(.75,1,'i'),(.95,.6),(1.55,.6),(1.75,2.,'b'),(2.3,2)])
        # stick tip targets on the slate
        tip=K(tap,[(0,(1.3,3.6,2.5)),(.55,(1.05,4.0,2.35)),(1,(1.08,4.33,2.28)),(2,(2.45,4.2,2.66))])
        hw=K(u,[(0,(.62,2.62,1.75)),(.5,(.55,2.75,1.72)),(1.55,(.55,2.72,1.75)),(1.78,(1.16,2.86,1.98),'b')])+np.array([0,0,.03*math.sin(u*9)*(1 if u<1.6 else 0)])
        dr=tip-hw; dr/=np.linalg.norm(dr)
        B.pose(dict(pos=(-.05,2.75,1.2),yaw=K(u,[(-.5,14),(.3,8),(.9,-4),(1.5,2),(1.8,12,'b')]),roll=K(u,[(0,-3),(.45,5,'b'),(1.4,4),(1.75,-6,'b'),(2.6,-4)]),pitch=K(u,[(0,3),(.5,-3),(1.7,2)]),lid=(K(u,[(0,.42),(1.6,.40),(1.8,.28),(2.4,.38)]),K(u,[(0,.42),(1.6,.40),(1.8,.2),(2.4,.38)])),lidlo=.14,tilt=10,
            look=K(u,[(-.3,(-.7,-.2)),(.3,(-.6,-.2)),(.42,(.8,.4)),(.9,(.7,.4)),(1.02,(-.65,-.2)),(1.5,(-.6,-.2)),(1.62,(.85,.5)),(2.1,(.8,.5)),(2.22,(-.6,-.25))]),mouth=talk(u,.25,2.35,L2,dict(w=.1,h=.011,smile=-.8),-.2),brow=K(u,[(0,-.01),(.45,.05,'b'),(1.4,0),(1.7,.06,'b'),(2.4,-.01)]),browt=K(u,[(0,-16),(1.7,-8),(2.4,-16)]),blink=blink(u,[.98,2.18]),hairlean=.25*math.sin(u*7)*math.exp(-2*max(0,u-.45)),
            hwR=hw,hdR=None,fR='fist',bendR=(.6,.3,-1),hL=(-.60,-.05,-.36),bendL=(-1,.3,.2),fL='fist'))
        put_stick(S,B.hand[1]+dr*.08,dr)
        for c,p,y,k in((Y,(3.3,2.4,1.1),-30,1),(P,(-6.2,3.0,1.02),30,2)): c.pose(dict(pos=p,yaw=y,look=(-.5,.3) if k==1 else (.6,0),roll=2*math.sin(t*2+k),blink=blink(t,[1.,4.4]),mouth=dict(w=.09,h=.02+.015*math.sin(t*3),smile=0)))
    def cam(t):
        u=K(t,[(0,0),(2.92,0),(3.28,1,'io')]); a=np.array([[-.9+.05*t,-1.65+.05*t,1.42],[-2.86,1.1,1.13]]); b=np.array([[-.25+.03*(t-3.3),-1.75,1.62],[.62,3.0,1.60]]); q=a*(1-u)+b*u
        return dict(loc=q[0],to=q[1],lens=45*(1-u)+38*u,focus=np.array([-2.95,.95,1.15])*(1-u)+np.array([.1,2.6,1.4])*u,f=1.6,blur=2.92<t<3.30)
    return 144,pose,cam

def s_class():
    kitchen(); N=nub(); B=bristle(); A=soap(0);Y=soap(1);P=soap(2); F1=soap(3);F2=soap(5); S=swab()
    def pose(t):
        L="So. Who has two hands?"
        j=K(t,[(0,0),(1.28,0),(1.40,-1,'o'),(1.55,1,'b'),(3,1)])
        B.pose(dict(pos=(.2,2.3+.0,1.2+.05*min(j,0)),yaw=K(t,[(0,12),(.5,-16),(.9,-14),(1.2,4)]),roll=K(t,[(0,-4),(.45,6,'b'),(1.1,-3),(1.5,3,'b')]),sq=1+.05*min(j,0),lid=.36,tilt=10,look=K(t,[(0,(-.8,-.1)),(.45,(-.8,-.1)),(.58,(.8,-.1)),(1.1,(.8,-.1)),(1.2,(0,-.2)),(2.1,(0,-.2)),(2.2,(-.8,-.25))]),mouth=talk(t,.1,1.25,L,dict(w=.12,h=.011,smile=K(t,[(0,-.6),(1.7,1.0)])),-.1),brow=K(t,[(0,0),(1.15,.07,'b'),(2,.0)]),browt=-12,blink=blink(t,[.5,1.95]),
            hL=tuple(K(t,[(0,(-.92,-.35,.1)),(.4,(-.9,-.35,.1)),(.62,(-.5,-.2,-.4)),(1.3,(-.5,-.2,-.4))])),fL='point',hR=tuple(K(t,[(0,(.55,-.25,-.35)),(.4,(.55,-.25,-.35)),(.62,(.92,-.4,.15),'b'),(1.1,(.9,-.4,.12)),(1.35,(.55,-.25,-.35))])),fR='fist'))
        h=B.hand[1]; put_stick(S,h,K(t,[(0,(-.1,-.2,1)),(.4,(-.1,-.2,1)),(.62,(.8,-.45,.35),'b'),(1.1,(.8,-.45,.35)),(1.4,(0,-.2,1))]))
        def up(c,p,y,t0,k,lo=.62,hi=.72):
            u=K(t,[(0,0),(t0,0),(t0+.08,-.12,'o'),(t0+.30,1,'b'),(9,1)]); a=c.a
            z=p[2]+.10*max(0,math.sin(np.clip((t-t0-.08)/.28,0,1)*math.pi))+.010*math.sin(3*t+k)
            c.pose(dict(pos=(p[0],p[1],z),yaw=y,roll=K(t,[(0,0),(t0,0),(t0+.3,(-5,5)[k%2],'b')])+1.5*math.sin(2*t+k),sq=1+.06*(u if u<0 else 0)*4+.03*math.sin(np.clip((t-t0)/.4,0,1)*math.pi*2),
                look=K(t,[(0,(-p[0]*.25,.1)),(t0-.1,(-p[0]*.25,.1)),(t0+.12,(.1,.9)),(t0+.6,(.1,.8)),(t0+.72,(-p[0]*.25,.1))]),hL=(-a-.30+.12*u,-.18,-.52+1.18*u+.03*math.sin(9*t+k)),hR=(a+.30-.12*u,-.18,-.52+1.18*u+.03*math.sin(9*t+k+2)),fL='open',fR='open',bendL=(-1,.2,-.3-.4*u),bendR=(1,.2,-.3-.4*u),
                mouth=dict(w=.10+.05*max(0,u),h=.011+.045*max(0,u),teeth=.35 if u>.3 else 0,tongue=.3 if u>.5 else 0,smile=.1+1.2*max(0,u)),brow=.07*max(0,u),blink=blink(t,[.3+k*.17,2.2+.1*k])))
        up(A,(-2.75,2.7,.98),14,1.36,0); up(Y,(2.55,2.6,1.1),-14,1.44,1); up(P,(4.0,3.2,1.02),-22,1.52,2)
        up(F1,(-2.85,-1.25,1.06),188,1.42,3); up(F2,(3.5,-1.3,1.08),170,1.34,4)
        # Nub is late: looks at own hands first
        t0=2.02; u=K(t,[(0,0),(t0,0),(t0+.1,-.1),(t0+.32,1,'b')]); ho=K(t,[(0,0),(1.5,0),(1.72,1,'b'),(t0,1),(t0+.1,0)])
        hl=lambda s:(s*(.72-.26*ho-.05*u),-.2-.32*ho,-.52+.30*ho+1.12*u)
        N.pose(dict(pos=(-1.15,1.75,1.08+.09*max(0,math.sin(np.clip((t-t0-.08)/.28,0,1)*math.pi))),yaw=K(t,[(0,10),(1.4,6),(1.7,0)]),pitch=6*ho,roll=K(t,[(0,2),(1.45,2),(1.7,-3),(t0+.3,5,'b')]),hL=hl(-1),hR=hl(1),fL='open',fR='open',hupL=(0,-.4,1) if ho>.4 else (0,-1,0),hupR=(0,-.4,1) if ho>.4 else (0,-1,0),
            look=K(t,[(0,(.6,.1)),(1.42,(.6,.1)),(1.54,(-.6,.3)),(1.62,(-.65,-.75)),(1.80,(-.65,-.75)),(1.88,(.65,-.75)),(t0,(.65,-.75)),(t0+.12,(0,.6))]),mouth=dict(w=.09+.06*max(0,u),h=.011+.02*ho+.05*max(0,u),teeth=.35*(u>.3),tongue=.3*(u>.5),smile=-.2+1.5*max(0,u)),brow=.05*ho+.08*max(0,u),browt=8*ho,blink=blink(t,[.7,1.48])))
    def cam(t): return dict(loc=(.35,-5.6+.10*t,1.28),to=(.35,2,1.62),lens=36,focus=(.2,2.1,1.3),f=1.8,blur=0)
    return 72,pose,cam

def s_train():
    """three quick training shots, about 1.15 s each"""
    kitchen(); N=nub(); A=soap(0); C=1.17
    rl=thread_reel((0,0,.45),'#d9583f',1.); rl.scale=(1.05,1.05,2.0); D=drop(); D.scale=(.62,.62,.5); D.hide_render=True
    puddle=ellipsoid('pud',pmat('wet','#ffffff',.03,Transmission_Weight=1.,IOR=1.33),64,20); puddle.scale=(5.5,1.1,.05); puddle.visible_shadow=False
    drops=[ellipsoid('dr%d'%i,bpy.data.materials['wet'],16,10) for i in range(14)]; rs=np.random.RandomState(4); dv=rs.uniform((-1.6,-1.2,1.6),(1.6,.6,4.2),(14,3)); 
    for o in drops: o.visible_shadow=False
    def pose(t):
        i=int(t/C); u=t-i*C; w=lambda *o:None
        rl.location=(-9 if i else 0,-1.0,.462) if i else (.2,-1.0,.462); D.hide_render=(i!=1); A.hide(i!=1); puddle.location=(2.2,-1.2,0) if i==2 else (0,0,-5)
        for o in drops: o.hide_render=(i!=2)
        if i==0:      # log-running on a thread reel
            f=3.4; q=t*f*2; rl.rotation_euler=Euler((R(90),0,0)); 
            rl.rotation_euler=(Euler((0,R(90),0)).to_matrix()@Euler((0,0,-t*9.5)).to_matrix()).to_euler(); x=.2+.08*math.sin(t*5)
            hz=math.sin(2*math.pi*f*t); z=.46*1.05*.92+.02; pos=(x,-1.02,1.08+z+.05*abs(math.sin(math.pi*q)))
            d=dict(pos=pos,yaw=6,roll=9*math.sin(t*6.2),pitch=-4+3*math.sin(t*9),hL=(-.95,-.1,.15+.42*math.sin(t*11)),hR=(.95,-.1,.15-.42*math.sin(t*11+.6)),fL='open',fR='open',look=(.5*math.sin(t*5),-.75),mouth=dict(w=.14,h=.045,teeth=.75,smile=-.5),brow=.06,browt=14,blink=blink(t,[.55]),toeL=(-.2,-1,0),toeR=(.2,-1,0)); ft=feet((x,-1.02),0,.40,t,f,.20,.26,floor=z); 
            for k_ in('ftL','ftR'):
                fx,fy,fz=ft[k_]; ly=fz-z; dy=fy+1.0; ft[k_]=(fx,fy,.462+math.sqrt(max(0,.435**2-dy*dy))-.02+ly)
            d.update(ft); N.pose(d)
        elif i==1:    # holding up a big wobbling drop of water with a classmate
            wv=math.sin(u*13); z=2.06+.05*math.sin(u*9)+K(u,[(0,-.35),(.35,.05,'b')]); D.location=(0.05,-1.1,z); s=.05*wv; D.scale=(.74*(1+s),.70*(1+s),.60*(1-s)); D.rotation_euler=(0,.1*wv,0)
            for c,sg,k in((N,-1,0),(A,1,1)):
                ps=(sg*.80,-1.0,1.05-.04+.02*math.sin(u*21+k)); hw=np.array([sg*.66,-1.12,z-.30]); hw2=np.array([sg*.24,-1.25,z-.46]); 
                c.pose(dict(pos=ps,yaw=sg*-10,roll=sg*-7+1.5*math.sin(u*23+k),sq=.95+.012*math.sin(u*21),look=(-sg*.5,.95) if u<.75 or k else (.1,-.05),lid=.05 if k==0 else .25,lidlo=.22,mouth=dict(w=.14,h=.032,teeth=.95,smile=-.9) if k==0 else dict(w=.07,h=.04,smile=-.4),brow=.0,browt=-16,blink=blink(u,[.62+.2*k]),**({'hwL':hw,'hwR':hw2,'bendL':(-1,-.1,.1),'bendR':(1,-.2,.2)} if sg<0 else {'hwR':hw,'hwL':hw2,'bendR':(1,-.1,.1),'bendL':(-1,-.2,.2)}),fL='open',fR='open',hdL=(sg*-.4,0,.8),hdR=(sg*-.4,0,.8)))
        else:         # slide on his back through a puddle
            x=K(u,[(0,-3.6),(1.17,5.4,'l')]); sp=u*150
            N.pose(dict(pos=(x,-1.2,.40+.04*abs(math.sin(u*14))),pitch=-74,yaw=78+20*math.sin(u*7),roll=0,look=(-.2,.7),mouth=dict(w=.12,h=.085,teeth=.25,tongue=.3,smile=.2),brow=.1,browt=14,escale=(1.05,1.12),hL=(-.62,-.15,.72+.08*math.sin(u*30)),hR=(.62,-.15,.72-.08*math.sin(u*30)),fL='open',fR='open',ftlocal=1,ftL=(-.34,-.1+.12*math.sin(u*28),-1.12),ftR=(.34,-.1-.12*math.sin(u*28),-1.12),toeL=(-1,0,.4),toeR=(-1,0,.4)))
            for o,v in zip(drops,dv):
                g=(u*2.2+abs(v[0]))%1; o.location=(x-.6+v[0]*g*1.2,-1.4+v[1]*g,.15+v[2]*g*.55-1.9*g*g); r=.05+.03*abs(v[1]); o.scale=(r,r,r*1.3)
    rider.append((N,drops))
    def cam(t):
        i=int(t/C); u=t-i*C
        if i==0: return dict(loc=(-.9,-4.9,1.15),to=(.2,-1,1.42),lens=40,focus=(.2,-1.2,1.5),f=1.6,blur=0,roll=3)
        if i==1: return dict(loc=(.25,-5.7+.2*u,.95),to=(.05,-1,1.52),lens=42,focus=(0,-1.25,1.5),f=1.8,blur=0,roll=-2)
        x=K(u,[(0,-3.6),(1.17,5.4,'l')]); return dict(loc=(x*.72+.6,-6.0,1.7),to=(x*.8+.35,-1.2,.75),lens=42,focus=(x,-1.3,.6),f=2.,blur=1,ride=9/1.17)
    return 84,pose,cam

def pan_set(warm=0):
    """greasy steel pan at night"""
    m=pmat('steel','#56616f',.24,Metallic=1.); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if not nt.nodes.get('ring'):
        tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L=nt.links.new; L(tc.outputs['Object'],sx.inputs[0]); w=nt.nodes.new('ShaderNodeTexNoise'); w.name='ring'; w.inputs['Scale'].default_value=1.6; w.inputs['Detail'].default_value=3; L(tc.outputs['Object'],w.inputs['Vector'])
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.8; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.42; L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.05; L(w.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    if warm==2: b.inputs['Metallic'].default_value=.8
    lathe('pan',[(0,0),(9.5,0),(10.2,.12),(10.8,.6),(11.8,3.1),(12.1,3.2),(12.2,3.05),(11.2,.4)],m,128)
    if warm!=2:
        e=pmat('moonpane','#8fc0ff',.5); e.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc('#8fbcff'); e.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5.
        for i in range(3):
            for j in range(2): o=rbox('pane',5.6,.1,5.2,.02,e,1); o.location=(-9+i*6.3,34,7.+j*5.9)
        w=pmat('nightwall','#1d2c46',.8); o=rbox('nw',120,.5,60,.1,w,1); o.location=(0,35,10)
        sh=pmat('nightshelf','#22304a',.6)
        for i,(x,h,r) in enumerate(((13,6,1.5),(17,8,1.2),(20.5,5,1.8),(-17,7,1.6),(-21,5,2.),(-25,9,1.4))): o=lathe('nj',[(0,0),(r,0),(r,h),(r*.5,h+1),(0,h+1)],sh); o.location=(x,28,1)
        g=pmat('hob','#ff7a2a'); g.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc('#ff8a3a'); g.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=14
        for i in range(4): o=ellipsoid('led',g,16,10); o.scale=(.22,.22,.22); o.location=(9.5+i*1.5,22,3.9)
def grease_film():
    m=pmat('film','#d8921e',.05,Coat_Weight=1.); rs=np.random.RandomState(8); 
    for i in range(9):
        a=rs.uniform(0,6.28); r=rs.uniform(2.2,6.5); o=ellipsoid('gf',m,28,14); s=rs.uniform(.12,.5); o.scale=(s*1.3,s,s*.22); o.location=(r*math.cos(a),r*math.sin(a),.01)
def grub(**k): return Char('grub','blob',size=(.95,.72),eye=.23,eyez=.16,eyex=.29,mouthz=-.22,lipcol='#a8581c',brows=False,**k)

def s_pan():
    pan_set(); grease_film(); world('#2a4470',.9); N=nub(); G=grub()
    light('AREA',(-2,14,12),(0,0,.6),1500,'#8fbcff',7); light('AREA',(-9,-6,7),(0,0,.8),900,'#9dbcff',6); light('AREA',(5,-7,4),(0,0,.8),520,'#ffc48a',3)
    t0=1.75; tf=2.95   # push starts, slip
    def pose(t):
        push=K(t,[(0,0),(t0,0),(t0+.18,1,'b'),(tf,1.15)]); tr=math.sin(t*40)*.5
        nx=K(t,[(0,-3.9),(.95,-1.62,'l'),(1.62,-1.62),(1.84,-1.50),(9,-1.50)]); f=2.2 if t<.95 else (4.2 if t0+.1<t<tf else 0)
        G.pose(dict(pos=(.55+.10*push+(.02*tr if 0<push and t<tf else 0),0,.72),yaw=-20,roll=K(t,[(0,0),(t0,0),(t0+.2,5,'b'),(tf,6),(tf+.2,-4,'b'),(tf+.5,0)]),wob=t*3,wobamp=.02+.05*math.exp(-3*max(0,t-tf))*(t>tf),lid=K(t,[(0,.98),(1.32,.98),(1.5,.42,'b'),(2.3,.44),(3.3,.5)]),lidlo=K(t,[(0,.02),(1.4,.16)]),tilt=-6,look=K(t,[(0,(-.9,-.1)),(2.2,(-.95,-.1)),(3.0,(-.95,-.3)),(3.3,(-.95,-.75)),(3.75,(-.95,-.75)),(3.9,(-.1,0))]),
            mouth=dict(w=.16+.03*math.sin(t*3)*(t<1.3),h=K(t,[(0,.03),(.6,.055),(1.2,.03),(1.4,.012)]),smile=K(t,[(0,.1),(1.5,-.7),(3.1,-.6),(3.5,1.2)]),skew=.05),blink=blink(t,[1.75,3.78])))
        fall=K(t,[(0,0),(tf,0),(tf+.27,1,'i')]); bo=math.exp(-9*max(0,t-tf-.27))*abs(math.sin(16*max(0,t-tf-.27)))
        hz=math.sin(t*f*2*math.pi) if f else 0; pok=K(t,[(0,0),(1.05,0),(1.2,1,'o'),(1.28,.6),(1.36,1,'o'),(1.5,0)])
        z=K(fall,[(0,1.06),(1,.53,'l')])+.16*bo+(.03*abs(hz) if t<1 else 0)
        d=dict(pos=(nx-.50*fall,-.05,z),yaw=K(t,[(0,78),(1.0,66),(1.5,62),(t0,74),(tf,74),(tf+.27,16)]),pitch=K(t,[(0,4),(t0,4),(t0+.2,24,'b'),(tf,30),(tf+.27,-16,'i')])-10*bo,roll=4*hz,sq=1-.05*bo,look=K(t,[(0,(.3,0)),(1.5,(.3,.1)),(1.65,(-.6,.2)),(t0,(.4,0)),(tf,(.3,.3)),(tf+.27,(-.6,.6)),(tf+.40,(.6,.5)),(tf+.52,(.5,-.6)),(3.55,(-.3,-.2)),(3.66,(.0,.05))]),
            lid=K(t,[(0,.06),(t0,.06),(t0+.15,.36),(tf-.1,.36),(tf,.0,'b'),(tf+.5,.0),(3.6,.34)]),mouth=dict(w=K(t,[(0,.1),(t0,.1),(t0+.1,.14),(tf,.14),(tf+.05,.08)]),h=K(t,[(0,.011),(1.4,.011),(1.5,.04),(1.7,.012),(t0+.1,.034),(tf,.034),(tf+.06,.07),(tf+.4,.012)]),teeth=.95 if t0<t<tf else 0,smile=-.6),brow=K(t,[(0,0),(tf,0),(tf+.1,.10,'b'),(3.6,0)]),browt=K(t,[(0,0),(t0,-16),(tf,-16),(tf+.1,14)]),blink=blink(t,[.5,3.42]))
        if fall<.02:
            d.update(feet((nx-.32*min(push,1),-.05),d['yaw'],.44,t,f,.24 if t<1 else .34,.16 if t<1 else .10))
            gx=.55+.10*push-.76
            if push>0: d.update(hwL=(gx+.06,-.44,.66),hwR=(gx+.02,.26,.60),fL='open',fR='open',bendL=(0,-.3,-1),bendR=(.3,-.3,-1))
            else: d.update(hL=(-.55,-.2,-.5),hwR=tuple(np.array([nx+.42,-.52,.74])*(1-pok)+np.array([gx+.10,-.48,.74])*pok),fR='point' if .95<t<1.55 else 'rest',bendR=(.2,-1,-.6))
        else:
            sp=fall; e=K(t,[(tf,0),(tf+.19,1)]); mixh=lambda sg:tuple(np.array([sg*.30,-1.05,.05])*(1-e)+np.array([sg*(.62+.18*sp),-.1,.10-.55*sp+.9*bo])*e)
            d.update(hL=mixh(-1),hR=mixh(1),fL='open',fR='open',ftL=(nx-.95,-.78,.0+.35*bo),ftR=(nx+.10,-.86,.0+.45*bo),toeL=(-.35,-.3,1),toeR=(.25,-.3,1),bendL=(-1,0,-.4),bendR=(1,0,-.4))
            tw=.05*math.sin(t*30)*(t>3.5); d['hR']=(d['hR'][0],d['hR'][1]-tw,d['hR'][2])
        N.pose(d)
    def cam(t): return dict(loc=(-.75+.05*t,-6.3+.08*t,1.15),to=(-.75,0,1.0),lens=40,focus=(-1.2,-.3,1.0),f=1.5,blur=0)
    return 100,pose,cam

def s_ring():
    """top view: the class closes round the grease, heads out, hands and feet in, and lifts it"""
    pan_set(2); grease_film(); G=grub(rnd=1); cs=[nub(dens=4200),soap(0),soap(1),soap(2),soap(3),soap(4),soap(5)]; n=len(cs)
    world('#24406c',1.3); La=light('AREA',(-3,7,9),(0,0,0),1100,'#8fbcff',5); Lb=light('AREA',(6,-5,6),(0,0,0),300,'#ffb878',4); Lc=light('AREA',(-7,-5,7),(0,0,0),420,'#9dbcff',6)
    rs=np.random.RandomState(5); B=[bub('bb%d'%i,rs.uniform(.10,.34)) for i in range(34)]; ba=rs.uniform(0,6.28,34); br=rs.uniform(.6,4.6,34); bt=rs.uniform(1.75,3.6,34)
    order=[3,0,4,1,5,2,6]
    def pose(t):
        lift=K(t,[(0,0),(2.25,0),(2.45,-.10,'o'),(4.4,1,'io')]); spin=K(t,[(0,0),(2.3,0),(4.6,64,'i')])
        w=K(t,[(0,0),(2.1,0),(3.6,1)]); La.data.energy=1100+250*w; La.data.color=[a*(1-w)+b*w for a,b in zip(hexc('#8fbcff')[:3],hexc('#ffe2b4')[:3])]; Lb.data.energy=300+400*w; Lc.data.color=[a*(1-w)+b*w for a,b in zip(hexc('#7fa8f0')[:3],hexc('#fff0da')[:3])]
        bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=tuple(a*(1-w)+b*w for a,b in zip(hexc('#24406c'),hexc('#9fb0b4')))
        z0=.45+2.2*lift; got=sum(1 for k in range(n) if t>.30+order[k]*.20)
        sq=sum(.05*math.exp(-9*(t-(.42+o*.20)))*math.sin(26*(t-(.42+o*.20))) for o in range(n) if t>.42+o*.20)
        G.pose(dict(pos=(0,0,z0),pitch=-90,yaw=spin*.0,sq=1+sq,wob=t*4,wobamp=.02+.03*min(1,got/7),lid=K(t,[(0,.46),(.3,.46),(.5,.05,'b'),(2.2,.05),(2.6,.40)]),tilt=K(t,[(0,-8),(.4,-8),(.5,10),(2.6,14)]),look=K(t,[(0,(0,-.2)),(.38,(0,-.2)),(.46,(-.9,.1)),(.62,(-.9,.1)),(.70,(.6,.7)),(.86,(.6,.7)),(.94,(.9,-.4)),(1.1,(.9,-.4)),(1.2,(-.6,-.7)),(1.4,(-.6,-.7)),(1.5,(0,.9)),(1.75,(0,.9)),(1.85,(0,0)),(2.6,(0,0)),(2.8,(.3,.5))]),
            mouth=dict(w=K(t,[(0,.15),(.42,.15),(.5,.10)]),h=K(t,[(0,.012),(.42,.012),(.5,.06,'b'),(2.2,.05),(2.6,.012)]),smile=-.8),blink=blink(t,[1.42,2.5,3.5])))
        for k,c in enumerate(cs):
            a0=90-k*360/n+ (0 if k else 0); th=.12+order[k]*.20; r=K(t,[(0,8.2),(th,8.2),(th+.34,1.98,'o'),(2.3,1.98),(2.45,1.88,'o'),(2.8,1.98)]); a=R(a0-90+ 0); ang=a0+spin
            x,y=r*math.cos(R(ang)),r*math.sin(R(ang)); set_=K(t,[(0,0),(th+.20,0),(th+.42,1,'b')])
            H=lambda sg:(sg*(.62-.20*set_),-.20+.05*set_,.30-1.42*set_+(1-set_)*.12*math.sin(t*22+sg))
            # once he has a grip, one hand stays on the grease and the other reaches out into the water
            o_=K(t,[(0,0),(th+.58,0),(th+.84,1,'b')]); HR=tuple(np.array(H(1))*(1-o_)+np.array([.86+.05*math.sin(t*5+k),-.34-.30*math.sin(math.pi*min(1,max(0,o_))),.62+.07*math.sin(t*7+k*2)])*o_)
            c.pose(dict(pos=(x,y,z0-.10+.04*math.sin(t*3+k)),pitch=-90,yaw=ang-90,roll=6*math.sin(t*2.6+k)*(1-.5*set_),sq=1+.05*math.sin(np.clip((t-th-.2)/.3,0,1)*6.28),ftlocal=1,ftL=(-.24,.0,-c.b-.52),ftR=(.24,0,-c.b-.52),toeL=(.2*math.sin(R(ang)),-.2*math.cos(R(ang)),0),toeR=(-.2*math.sin(R(ang)),.2*math.cos(R(ang)),0),hL=H(-1),hR=HR,fL='open',fR='open',bendL=(-1,-.2,.1),bendR=(1,-.2,.1),
                look=K(t,[(0,(0,-.8)),(th+.5,(0,-.8)),(th+.62,((.7,-.7)[k%2],-.1)),(2.2,((.7,-.7)[k%2],-.1)),(2.3,(0,-.7)),(3.0,(0,-.6)),(3.1,(0,.3))]),mouth=dict(w=K(t,[(0,.12),(2.6,.13),(2.9,.16)]),h=K(t,[(0,.04),(th+.34,.04),(th+.44,.024),(2.7,.024),(2.95,.06)]),teeth=K(t,[(0,.7),(2.8,.8),(2.95,.35)]),tongue=.3 if t>2.95 else 0,smile=K(t,[(0,-.3),(2.6,-.3),(2.95,1.6,'b')])),brow=K(t,[(0,0),(2.7,-.02),(2.95,.07,'b')]),browt=K(t,[(0,-10),(2.7,-14),(2.95,0)]),blink=blink(t,[.9+k*.21,2.6+.1*k,3.7+.05*k])))
        for o,aa,rr,tt in zip(B,ba,br,bt):
            u=t-tt; o.hide_render=bool(u<0)
            if u>0: o.location=(rr*math.cos(aa+u*.5),rr*math.sin(aa+u*.5),.1+u*2.3+.4*u*u)
    def cam(t):
        u=K(t,[(0,0),(2.3,.12),(4.5,1,'io')]); return dict(loc=(0,-2.25,11.0+2.0*u),to=(0,-.05,.4+2.0*u),lens=36,focus=(0,0,K(t,[(0,.9),(2.4,.9),(4.4,3.)])),f=2.8,blur=0,roll=0)
    return 106,pose,cam

def s_end():
    kitchen(); N=nub(); A=soap(2); L=[]
    F=bpy.data.fonts.load(FD+'Baloo2-ExtraBold.ttf'); x=0; cols=['#f2ead8']*7
    for i,ch in enumerate('Sudwick'):
        cu=bpy.data.curves.new('l%d'%i,'FONT'); cu.body=ch; cu.font=F; cu.size=2.15; cu.extrude=.20; cu.bevel_depth=.075; cu.bevel_resolution=4; cu.resolution_u=8; cu.materials.append(soapmat('#f6efdf')); o=link(bpy.data.objects.new('l%d'%i,cu)); bpy.context.view_layer.update(); w=max(v[0] for v in o.bound_box)-min(v[0] for v in o.bound_box); mn=min(v[0] for v in o.bound_box); L.append([o,x-mn,w]); x+=w+.03
    for l in L: l[1]-=x/2
    def pose(t):
        up=K(t,[(0,-2.),(.5,-2.),(.8,.0,'b')]); wv=math.sin(t*13); hit=.62
        for i,(o,xx,w) in enumerate(L):
            z=K(t,[(0,5.2),(i*.05,5.2),(i*.05+.24,0,'i')]); b=max(0,t-(i*.05+.24)); bo=.16*math.exp(-9*b)*abs(math.sin(b*17)) if b>0 else 0
            o.location=(xx,-1.2,z+bo+.075); o.rotation_euler=(R(90),R(3.*math.exp(-6*b)*math.sin(b*22)*(1 if i%2 else -1)) if b else 0,0)
        px=L[3][1]+.95
        N.pose(dict(pos=(px,-.35,1.84+1.55*up),yaw=K(t,[(.6,-20),(1.0,0)]),roll=K(t,[(.6,0),(.95,5,'b'),(1.2,4),(3,-3)])+1.5*wv*(t>1),look=K(t,[(0,(0,.6)),(.9,(0,.6)),(1.05,(-.7,-.2)),(1.45,(-.7,-.2)),(1.57,(0,0))]),mouth=dict(w=.15,h=K(t,[(0,.012),(1.45,.012),(1.62,.058,'b')]),teeth=.35,tongue=.3 if t>1.5 else 0,smile=K(t,[(0,.6),(1.6,1.6)])),brow=K(t,[(0,0),(.9,.07),(1.5,.02)]),blink=blink(t,[1.42,2.5]),
            hwL=(px-.68,-1.05,1.36+1.55*min(up,0)),fL='rest',hdL=(-.1,-1,-.5),bendL=(-1,.2,.2),hR=tuple(K(t,[(0,(.6,-.2,-.4)),(1.4,(.6,-.2,-.4)),(1.62,(.72,-.25,.62),'b')])+np.array([.13*wv,0,.03*abs(wv)])*(t>1.5)),fR='open',bendR=(1,.2,-.8),ftlocal=1,ftL=(-.24,0,-1.05),ftR=(.24,0,-1.05)))
        A.pose(dict(pos=(4.55,-.1,1.02),yaw=-24,roll=3*math.sin(t*3),look=K(t,[(0,(-.6,.9)),(.6,(-.6,.6)),(1.4,(-.8,.2)),(1.6,(0,0))]),mouth=dict(w=.13,h=.02,smile=1.2),blink=blink(t,[.35,1.5,2.7]),hL=(-.5,-.25,-.45),hR=(.52,-.25,-.45)))
    def cam(t): return dict(loc=(.4,-10.6+.16*t,1.9),to=(.25,-1,1.62),lens=36,focus=(0,-1.4,1.3),f=2.4,blur=0)
    return 74,pose,cam
rider=[]
SHOTS=dict(open=s_open,talk=s_talk,klass=s_class,train=s_train,pan=s_pan,ring=s_ring,end=s_end)
if __name__=='__main__':
    a=sys.argv; nm=a[1]; f0,f1=int(a[2]),int(a[3]); st=int(a[4]) if len(a)>4 else 1; w,h,spp=(int(x) for x in (a[5:8] if len(a)>7 else (1280,720,28)))
    sc=reset(w,h,spp); cam=camera(); 
    if len(a)>8: sc.render.threads_mode='FIXED'; sc.render.threads=int(a[8])
    n,pose,cf=SHOTS[nm](); out=HERE+'/fr/%s_%d/'%(nm,w); os.makedirs(out,exist_ok=True)
    if rider:
        E=bpy.data.objects.new('ride',None); link(E); c,dr=rider[0]
        for o in c.objs+[c.fz.ob]+c.fz.core+[c.brows.ob]+c.brows.core+dr: o.parent=E
    def setc(q): aim(cam,tuple(q['loc']),tuple(q['to']),q['lens'],tuple(q['focus']),q['f'],q.get('roll',0))
    for i in range(f0,min(f1,n),st):
        p=out+'%04d.png'%i
        if os.path.exists(p): continue
        t=i/FPS
        if rider: E.animation_data_clear(); E.location=(0,0,0); bpy.context.view_layer.update()
        pose(t); q=cf(t); cam.animation_data_clear(); sc.render.use_motion_blur=bool(q['blur'])
        if q['blur']:
            for fr in(-1,0,1):
                setc(cf(t+fr/FPS)); cam.keyframe_insert('location',frame=10+fr); cam.keyframe_insert('rotation_euler',frame=10+fr)
            sc.frame_set(10); sc.render.motion_blur_shutter=.55; cam.data.lens=q['lens']; setc(q)
            cam.keyframe_insert('location',frame=10); cam.keyframe_insert('rotation_euler',frame=10)
            if q.get('ride'):
                for fr in(-1,0,1): E.location=(fr*q['ride']/FPS,0,0); E.keyframe_insert('location',frame=10+fr)
                for c in E.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
                    for kp in c.keyframe_points: kp.interpolation='LINEAR'
                sc.frame_set(10); pose(t)
        else: setc(q)
        t1=time.time(); render(p[:-4]+'.tmp.png'); os.rename(p[:-4]+'.tmp.png',p); print('F',nm,i,'%.1f'%(time.time()-t1),flush=True)
