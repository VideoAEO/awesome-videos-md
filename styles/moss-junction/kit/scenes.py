# python scenes.py <move> <outdir> [frames a,b,c | a:b] [spp] [w]
import sys,os,time; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from sets import *
FPS=25; MV=sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
DUR=dict(town=4.8,passby=4.0,turn=4.0,route=5.4,stacks=4.2,board=4.6,wide=5.0)
A=sys.argv[3] if len(sys.argv)>3 else ':'; SPP=int(sys.argv[4]) if len(sys.argv)>4 else 28; W=int(sys.argv[5]) if len(sys.argv)>5 else 1280
FN=D+'/fonts/'
cl=lambda t,a,b:min(1,max(0,(t-a)/(b-a))); eo=lambda x:1-(1-x)**3; ei=lambda x:x*x*(3-2*x); mix=lambda a,b,p:a+(b-a)*p
reset()
def lights(k=1.,warm=(1,.95,.87),cool=(.72,.90,1),cx=0): 
    a=area((cx-16,-22,26),(cx,0,1),9,15000*k,warm); b=area((cx+20,18,20),(cx,2,1),6,5200*k,cool); return a,b
if MV=='passby':
    main,K=layout(fr_trees=[('bush',-13.5,-4.6,1.35),('round',-23.0,-7.4,.62),('bush',-3.4,-4.3,1.0),('bush',3.4,-5.4,1.3),('pine',-7.2,-6.6,.42)],front=-9.)
    tr=Train([loco(),wagon('open',seed=1),wagon('van',(.05,.20,.22),2),wagon('open',(.42,.10,.07),5),wagon('van',(.62,.52,.33),3)]); backdrop(cx=3,cz=7,r=19,teal=(.0,.17,.23)); world((.55,.75,.85),.22); lights(cx=-4)
    cam=camera((0,0,0),(0,1,0),62,None,.24)
    def F(t): u=main.L/2-16+t*4.6; tr.put(main,u); x=mix(-12.5,.6,t/4.2); aim(cam,(x-2.6,-19,3.5),(x,0,2.15),(x,-1.0,2),.24)
elif MV=='town':
    main,K=layout(front=-20.,back=9.,left=-26,right=35,town=False,trees=False,nt=7600,cross=-2.8)
    r=R(9); pts=[(-24,5,'pine',.62),(-21.5,3.6,'pine',.5),(-19,6.2,'round',.62),(-15.6,4.4,'round',.55),(-12.4,6.4,'round',.6),(-9.4,4.6,'round',.52),(-6.5,6.6,'pine',.58),(-3.4,5.0,'round',.5),(-.4,6.8,'round',.55),(2.6,4.6,'bush',1.2),(4.6,6.6,'pine',.5),(6.6,4.4,'round',.5),(-22,-5,'round',.55),(-17.4,-6.4,'round',.6),(-13.2,-4.6,'bush',1.3),(-10,-7,'round',.55),(-5.2,-5.4,'bush',1.4),(-1.6,-7.4,'round',.5),(2.8,-5.2,'bush',1.3),(6.2,-7.6,'round',.5),(-3,-13,'bush',1.5),(4.6,-13.5,'pine',.42),(-11,-14.5,'round',.42),(7.4,-12,'bush',1.4),(-6.4,-15.4,'bush',1.3),(-15.5,-9,'pine',.46),(.4,-9.4,'pine',.44),(-20,-11,'round',.55),(-13.5,-11.6,'pine',.45),(-7.6,-11,'round',.5),(1,-11.4,'round',.5),(17.5,-6.5,'bush',1.2),(22,-8,'round',.5),(18,-11,'round',.48)]
    for i,(x,y,k,s) in enumerate(pts): inst(K[k][i%len(K[k])],(9.2-x,y,-.05),(0,0,i*1.3),s)
    for k,x,y,s,a in(('mill',17.0,6.0,.50,.12),('pink',20.7,4.2,.60,.05),('cot',24.2,3.9,.62,0),('shop',21.6,8,.6,.1),('cot',18.2,-5.2,.56,.15),('cream',22.2,-5.6,.56,-.05),('pink',19.6,-10.5,.5,.1)): inst(HS(k),(9.2-x,y,-.03),(0,0,-a),s)
    tr=Train([loco(),wagon('open',seed=1),wagon('van',(.05,.20,.22),2),wagon('open',(.42,.10,.07),5)]); backdrop(cx=2,cz=5,r=21,teal=(.0,.15,.215)); world((.55,.75,.85),.24); lights(1.15)
    cam=camera((0,-46,8.6),(0,0,5),62,(1,-1,1),.24)
    def F(t): tr.put(main,18.5+t*3.6); x=mix(-.6,1.8,ei(t/4.8)); aim(cam,(x-1.2,-46,8.2),(x,0,4.75),(x,-1,2),.24)
elif MV=='turn':
    K=forest_kit(); PR=4.75; ANG={'in':180,'coast':28,'city':-32,'hills':78}; OUTA=-32
    g=Geo(); a=np.linspace(0,2*math.pi,73)[:-1]; e=groundmat('earthm','earth'); n=72; S=34; ring=[(PR+.55,-.03),(9,.04),(14,.0),(S,0)]; V=[(q*math.cos(x),q*math.sin(x),z+(gz(q*math.cos(x),q*math.sin(x))*.6 if q>9 else 0)) for q,z in ring for x in a]; g.add(V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)[::-1] for j in range(3) for i in range(n)],e,smooth=True)
    sill=paint('ringst',(.36,.34,.31),.85,0,.25); pit=paint('pit',(.16,.155,.15),.9,0,.3); g.lathe([(0.01,-.9),(PR,-.9),(PR,.12),(PR+.6,.12),(PR+.6,-.1)],pit,None,72,False,False); g.lathe([(PR,-.9),(PR+.001,.14),(PR+.55,.14),(PR+.56,-.1)],sill,None,72,False,False); g.lathe([(3.9,-.88),(3.9,-.74),(4.05,-.74),(4.05,-.88)],paint('rail',(.62,.47,.28),.28,1,.12),None,72,False,False); g.obj('pit')
    paths={k:Path([(math.cos(math.radians(v))*(PR+.02),math.sin(math.radians(v))*(PR+.02)),(math.cos(math.radians(v))*32,math.sin(math.radians(v))*32)]) for k,v in ANG.items()}
    for i,p in enumerate(paths.values()): track(p,0,True,i+3,stone=((.34,.17,.11),(.44,.26,.17),(.24,.13,.09)))
    dk=Geo(); D=paint('deck',(.33,.21,.115),.8,0,.2); [dk.box((x,0,-.02),(.33,3.0,.14),D,bev=.02) for x in np.arange(-PR+.25,PR-.1,.37)]; ST=paint('rail',(.62,.47,.28),.28,1,.12); [dk.box((0,q,.33),(2*PR-.08,.15,.18),ST) for q in(-.72,.72)]; [dk.box((0,q,-.3),(2*PR-.3,.25,.5),paint('black',(.026,.026,.028),.42)) for q in(-.72,.72)]; Y=paint('hand',(.72,.42,.03),.45)
    for q in(-1.45,1.45): [dk.cyl((x,q,0),(x,q,.8),.05,Y,8) for x in np.linspace(-4.2,4.2,8)]; dk.cyl((-4.2,q,.8),(4.2,q,.8),.05,Y,8)
    deck=dk.obj('deckt'); r=R(4); P=[]
    for i in range(3000):
        q,x=r.uniform(7.4,21),r.uniform(0,6.283); p=np.array([q*math.cos(x),q*math.sin(x)])
        if abs(p[0])>16 or abs(p[1])>10: continue
        if any(abs(-math.sin(math.radians(v))*p[0]+math.cos(math.radians(v))*p[1])<2.9 and math.cos(math.radians(v))*p[0]+math.sin(math.radians(v))*p[1]>0 for v in ANG.values()): continue
        if any(np.hypot(*(p-z[:2]))<1.45 for z in P): continue
        if min(np.hypot(p[0]-a_,p[1]-b_) for a_,b_ in((8.4,.6),(10.2,.6),(3.4,-6.5),(5.0,-6.5),(-3.4,6.3),(-1.8,6.3)))<2.1: continue
        P.append(p)
    for i,p in enumerate(P): k=('round','pine','round','bush')[i%4]; inst(K[k][i%len(K[k])],(*p,0),(0,0,i),dict(round=.50,pine=.42,bush=1.25)[k]*r.uniform(.85,1.15))
    q=r.uniform(0,6.28,5000); w=r.uniform(6,19,5000); Q=np.c_[w*np.cos(q),w*np.sin(q),.02*w]; stones(np.c_[Q[:,:2],0*w+.03],r.uniform(.04,.12,5000),((.34,.17,.11),(.44,.30,.2),(.25,.2,.12)),4); tufts(np.c_[Q[:1500,:2],0*w[:1500]],h=.3)
    card=paint('card',(.86,.85,.80),.6,0,.03); ink=plain('inkc',(.02,.05,.07),.6)
    for s,x,y,rot in(('COAST',9.3,.6,.0),('CITY',4.2,-6.5,.0),('HILLS',-2.6,6.3,.0)): g=Geo(); g.box((0,0,1.0),(3.1,1.35,.09),card,bev=.03); g.obj('sg',(x,y,0),(0,0,rot)); o=text3d(s,.95,ink,FN+'Urbanist-Bold.ttf'); o.location=(x,y,1.052); o.rotation_euler=(0,0,rot)
    en=loco(); w=[wagon('open',seed=1)]; world((.65,.75,.85),.35); lights(1.1); cam=camera((0,-.01,44),(0,0,0),57,(0,0,2),.35)
    inp=paths['in']; outp=paths['city']
    def place(o,pos,ang): o.body.location=(*pos,RAILZ); o.body.rotation_euler=(0,0,ang)
    def F(t):
        s=mix(-9.2,0,eo(cl(t,0,1.25))); rot=math.radians(OUTA)*ei(cl(t,1.4,2.75)); go=11.5*cl(t,2.85,4.15)**2.0; deck.rotation_euler=(0,0,rot); d=np.array([math.cos(rot),math.sin(rot)]); x=s+go; place(en,d*x if t>1.3 else (x,0),rot)
        for o in en.w: o.rotation_euler=(0,x/.52,0)
        for o,ph in en.rod: q=-x/.52; o.location=(.24*math.cos(q+ph),o.location[1],.52+.24*math.sin(q+ph))
        place(w[0],(-13.6+.25*0,0),0)
        cam.rotation_euler=(0,0,math.radians(mix(-3.,3.,ei(t/4.0))))
elif MV=='stacks':
    m=paint('table',(.80,.815,.825),.6,0,.01); g=Geo(); g.box((0,0,-.5),(400,300,1),m); g.obj('tb'); world((.90,.96,1.),.80); area((0,40,40),(0,60,0),50,42000,(.95,.98,1)); area((-14,-10,22),(0,0,1),10,6500,(1,.98,.95)); area((14,-14,16),(0,0,1),12,1600,(.9,.96,1))
    cam=camera((-3.4,-23,11.2),(0,.2,2.5),52,(0,-.5,2.6),.16); IT=[]; TXT=[]; X=(-7.3,-.7,5.9); N=(2,6,3); t0=.25; r=R(3)
    card=paint('card',(.86,.85,.80),.6,0,.02); ink=plain('inkc',(.02,.05,.07),.6); wood=paint('easel',(.52,.34,.18),.6,0,.12)
    pegs=[('c1',(.03,.13,.20),(.78,.32,.03),(.8,.70,.5)),('c2',(.03,.13,.20),(.78,.32,.03),(.8,.70,.5)),('c3',(.03,.13,.20),(.78,.32,.03),(.8,.70,.5))]
    tm=t0
    for i,x in enumerate(X):
        o=inst(peg('c',pegs[0][1],pegs[0][2],2.9,pegs[0][3]),(x-2.15,-.35,0),(0,0,.25)); IT.append((o,tm,o.location.copy(),7.)); tm+=.12
        g=Geo(); T=Matrix.Rotation(-.22,4,'X'); g.box((0,0,1.02),(1.95,.07,1.05),card,T,bev=.02); [g.box((q,.09,.85),(.09,.09,1.75),wood,T@Matrix.Rotation(q*.06,4,'Y')) for q in(-.55,.55)]; g.box((0,-.02,.44),(1.6,.22,.08),wood,T); g.box((0,.30,.6),(.09,.09,1.2),wood,Matrix.Translation((0,.35,0))@Matrix.Rotation(.3,4,'X')); eo_=g.obj('easel',(x+2.15,-1.5,0),(0,0,-.10+.05*i)); tx=text3d(('8 pm','2 am','7 am')[i],.62,ink,FN+'Urbanist-Bold.ttf'); tx.parent=eo_; tx.location=(0,.212,1.16); tx.rotation_euler=(math.pi/2-.22,0,0); IT.append((eo_,tm,eo_.location.copy(),7.)); TXT.append((tx,tm)); t2=text3d(('200','600','300')[i]+' parcels',.31,ink,FN+'Urbanist-Bold.ttf'); t2.parent=eo_; t2.location=(0,.126,.79); t2.rotation_euler=(math.pi/2-.22,0,0); TXT.append((t2,tm)); tm+=.12
        for j in range(N[i]):
            g=Geo(); d=(r.uniform(1.75,2.0),r.uniform(1.4,1.6),.88); parcel(g,(0,0,.44),d,None,i+j,(i*3+j*2) if j%2 else i*4+j); g.box((0,-d[1]/2-.004,.44),(.01,.004,.01),card); o=g.obj('p',(x+r.uniform(-.1,.1),r.uniform(-.08,.08),.885*j),(0,0,r.uniform(-.13,.13))); IT.append((o,tm,o.location.copy(),8.5)); tm+=.155 if N[i]>3 else .17
        tm+=.10
    def F(t):
        for o,a in TXT: o.hide_render=t<a
        for o,a,l,h in IT:
            k=cl(t,a,a+.24); z=h*(1-k*k) if k<1 else .10*math.sin(math.pi*cl(t,a+.24,a+.36)); o.location=l+Vector((0,0,z)); o.hide_render=t<a
        aim(cam,(mix(-4.1,-2.5,t/4.4),-27.5,mix(12.4,11.6,t/4.4)),(-.6,.2,2.75),(0,-.6,2.6),.16)
elif MV=='route':
    import ink; WW=24.; HH=13.5
    m=image_mat('paper',ink.blank(),.75); g=Geo(); g.add([(-WW/2,-HH/2,0),(WW/2,-HH/2,0),(WW/2,HH/2,0),(-WW/2,HH/2,0)],[(0,1,2,3)],m.m,uv=[[(0,0),(1,0),(1,1),(0,1)]]); g.box((0,0,-.3),(80,60,.5),plain('pp',(.80,.80,.80),.75)); g.obj('paper')
    world((.94,.97,1.),.66); area((-12,8,20),(0,0,0),7,4300,(1,.98,.95)); area((14,-10,18),(0,0,0),10,900)
    I=ink.ITEMS; s=lambda k:((I[k][0]-.5)*WW,(.5-I[k][1])*HH)
    g=Geo(); parcel(g,(0,0,.8),(2.3,1.8,1.6),None,0,1); g.obj('pc',(*s('box'),0),(0,0,.3)); en=loco(); en.body.location=(*s('train'),0); en.body.rotation_euler=(0,0,-.42); en.body.scale=(.62,)*3
    inst(HS('pink'),(*s('house'),0),(0,0,.35),.48); inst(peg('c',(.03,.13,.20),(.78,.32,.03),2.9,(.8,.7,.5)),(s('peg')[0],s('peg')[1]-1.1,.55),(-math.pi/2,0,-.25),.95)
    def pen(col,n):
        g=Geo(); W_=paint('penw',(.80,.80,.78),.35,0,.03,.4); C=paint(n,col,.35,0,.05,.4); g.lathe([(.001,0),(.07,.04),(.12,.28),(.2,.34),(.24,.75),(.36,.85),(.36,1.4)],C,None,24); g.lathe([(.37,1.4),(.40,1.6),(.40,4.9),(.36,5.1)],W_,None,30); g.lathe([(.41,4.6),(.41,5.0),(.37,5.25),(.001,5.3)],C,None,30); g.lathe([(.405,2.2),(.405,3.7)],C,None,30,cap=False); return g.obj(n)
    pb,pr=pen((.03,.06,.55),'penb'),pen((.62,.03,.03),'penr'); cam=camera((0,-.01,40),(0,0,0),60,(0,0,.4),.10)
    cam.data.lens=36*40/WW
    old_p=[]
    def lean(t,t0,A):  # each marker leans away from the drawing, and turns between arrows
        a=A[0]
        for i in range(1,4): c=t0+i*1.12-.12; a+=(A[i]-A[i-1])*ei(cl(t,c-.30,c+.30))
        return a
    def F(t):
        im,tips=ink.frame(t); p=f'{OUT}/_ink{round(t*FPS)}.png'; im.save(p,compress_level=1); old=m.img.image; m.img.image=bpy.data.images.load(p); bpy.data.images.remove(old); old_p and os.path.exists(old_p[0]) and os.remove(old_p[0]); old_p[:]=[p]
        for o,tip,a in((pb,tips[0],lean(t,.25,(1.9,.1,-2.0,-3.1))),(pr,tips[1],-.9)): x,y,z=tip; o.location=((x-.5)*WW,(.5-y)*HH,z); o.rotation_euler=(0,.72,a)
elif MV=='board':
    main,K=layout(front=-14.,clear=[lambda P:(P[:,1]<-2.2)&(P[:,1]>-6.6)],right=30,fr_trees=[('bush',-8,-8.2,1.3)])
    g=Geo(); st=brick('stone',(.33,.32,.31),(.50,.48,.45),(.20,.19,.18),1.,.72,.34,.9,.9); sl=brick('slabs',(.50,.48,.45),(.60,.57,.52),(.28,.27,.25),1.,1.6,1.2,.85,.4); g.box((-10,-4.6,.18),(34,4.3,.62),st); g.box((-10,-4.6,.52),(34.2,4.5,.10),sl); g.box((-10,-2.42,.575),(34.2,.12,.012),paint('card',(.86,.85,.80),.6,0,.03)); g.obj('plat')
    col=[(.62,.09,.05),(.04,.30,.29),(.74,.47,.05),(.08,.11,.32),(.46,.45,.42),(.34,.10,.24)]
    for i,x in enumerate((-15.4,-14.3,-13.4,-5.7,-4.9,-3.7)): inst(figure(col[i],(.05,.05,.09),(.10,.09,.08) if i in(1,4) else None,i),(x,-5.2+.3*(i%3),.57),(0,0,.5*(-1)**i),1.12)
    import ink; cm=image_mat('chart',ink.chart(),.6); g=Geo(); w,h=4.3,3.0; g.box((0,0,1.0+h/2+.42),(w+.12,.09,h+.12),paint('card',(.86,.85,.80),.6,0,.03),bev=.02); g.add([(-w/2,-.052,1.42),(w/2,-.052,1.42),(w/2,-.052,1.42+h),(-w/2,-.052,1.42+h)],[(0,1,2,3)],cm.m,uv=[[(0,0),(1,0),(1,1),(0,1)]]); wd=paint('easel',(.52,.34,.18),.6,0,.12); [g.box((q,.14,2.2),(.12,.12,2.6),wd) for q in(-1.3,1.3)]; [g.cyl((q,.14,3.3),(q,.85,1.0),.05,wd,8) for q in(-1.3,1.3)]; g.box((0,-.02,1.33),(w*.8,.3,.12),wd); bd=g.obj('bd')
    fl=wagon('flat',(.10,.30,.30),4); bd.parent=fl.body; tr=Train([loco(),wagon('van',(.05,.20,.22),2),fl,wagon('open',(.42,.10,.07),5)]); backdrop(cx=-3,cz=9,r=19,teal=(.0,.17,.23)); world((.55,.75,.85),.24); lights(cx=-9)
    cam=camera((-9.5,-22,4.6),(-9.5,0,2.6),66,None,.24); U=(-9.5+46)+3.35+2.35*3
    def F(t):
        p=cl(t,0,2.7); u=U-15.5*(1-p)**2.2; tr.put(main,u); f=ei(cl(t,2.0,3.0)); x=mix(-10.0,-9.5,ei(t/4.8)); aim(cam,(x-.8,mix(-23,-20.8,ei(cl(t,1.8,4.8))),4.7),(x+.1,0,2.75),(x,mix(-5.1,-.05,f),2),mix(.42,.34,f))
elif MV=='wide':
    main,K=layout(front=-7.,left=-26.,right=70.,lit=True,cross=12.,mir=24.); main=Path([(70,0),(-26,0)]); tr=Train([loco(),wagon('open',seed=1),wagon('van',(.05,.20,.22),2),wagon('open',(.42,.10,.07),5)]); dr,em,cr,mp=backdrop(cx=15,cz=2,r=34,teal=(.0,.22,.32)); wb=world((.45,.65,.9),.1); a,b=lights(cx=18); a.data.size=14; cam=camera((18,-52,9),(18,4,6.2),44,(16,2,3),.35); lm=[bpy.data.materials['gl_lit%d'%i].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for i in range(4)]
    hm=plain('hand',(.02,.03,.04),.5); HA=[]  # the clock on the tower really runs, from ten to seven
    for l_,w_ in((.50,.12),(.76,.08)): g=Geo(); g.box((0,0,l_/2-.05),(w_,.04,l_+.1),hm); HA.append(g.obj('hands',(4.2,6.80-.03*len(HA),11.05)))
    def F(t):
        d=ei(cl(t,.5,4.2)); hr=10+9*d; HA[0].rotation_euler=(0,math.radians(hr*30),0); HA[1].rotation_euler=(0,math.radians(hr*360),0)
        a.data.energy=mix(2600,25000,d**1.5); a.data.color=(mix(.45,1,d),mix(.62,.92,d),mix(1,.80,d)); b.data.energy=mix(5000,9000,d); wb.inputs[1].default_value=mix(.035,.24,d); em.inputs[1].default_value=mix(.35,1.,d); cr.color_ramp.elements[1].color=(mix(.0,.03,d),mix(.10,.24,d),mix(.24,.30,d),1)
        for i,q in enumerate(lm): q.default_value=mix(3.2,.02,cl(t,1.5+.5*i,1.9+.5*i))
        tr.put(main,(46-10)+t*4.4); aim(cam,(mix(19.5,16.5,ei(t/5)),-52,9),(mix(19.5,16.5,ei(t/5)),4,6.6),(16,2,3),.30)
setup(W,W*9//16,SPP,False,vt='Khronos PBR Neutral' if MV in('stacks','route') else 'AgX',exp={'stacks':-.1,'route':-.05,'town':.2,'passby':.25,'board':.2,'turn':.25}.get(MV,0))
n=round(DUR[MV]*FPS); fr=[int(x) for x in A.split(',')] if ':' not in A else range(*[int(q) if q else z for q,z in zip(A.split(':'),(0,n))])
for f in fr:
    p=f'{OUT}/{f:04d}.png'
    if ':' in A and os.path.exists(p): continue
    t=time.time(); F(f/FPS); bpy.context.view_layer.update(); shoot(p); print('T',MV,f,round(time.time()-t,1),flush=True)
