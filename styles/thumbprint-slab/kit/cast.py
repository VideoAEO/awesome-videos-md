"""The cast: Moss the sloth, the teal Dozers (adenosine), the orange Jitters (caffeine). All flat clay relief."""
from clay import *
CAMEL,CREAM,BARK,NOSE='#BC8A58','#F2DDB8','#6E4630','#33262A'; MUST='#EFB321'; WHITE,INK='#F6F3EC','#131318'
TEAL,TEALD='#35B7A8','#23958A'; ORNG,ORNGD='#FF8420','#E0620C'; NAVY='#2F4A9E'; ROSE='#DE8BA4'; SKY='#7F98CB'; RED='#E63A2E'; LIP='#E9788C'
def lp(a,b,t): return a+(b-a)*t
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def kf(k,K,e=ease):
    """value at drawing k from [(drawing, value), ...]; values may be tuples"""
    if k<=K[0][0]: return K[0][1]
    for (a,u),(b,v) in zip(K,K[1:]):
        if k<=b:
            t=e((k-a)/(b-a)); return tuple(lp(p,q,t) for p,q in zip(u,v)) if isinstance(u,tuple) else lp(u,v,t)
    return K[-1][1]
def eye(P,x,y,r,z,look=(0,0),lid=0.,col=CAMEL,pr=.46,tilt=0.,sd=1,sq=1.,shine=True):
    M=P@T(x,y,z,0,1,sq); put(piece(('ell',r,r),r*.55,r,sd,.008,.01),mat(WHITE,.35,.45),M,sd)
    top=z+r*.50
    if lid<.8:
        px,py=look[0]*r*(1-pr)*.85,look[1]*r*(1-pr)*.85; put(piece(('ell',r*pr,r*pr),r*.2,r*pr,sd+1,.0,.0),mat(INK,.95,.0),P@T(x+px,y+py*sq,top-r*.10*(abs(look[0])+abs(look[1]))),sd+1)
        if shine and lid<.6: put(piece(('ell',r*pr*.27,r*pr*.27),r*.1,r*pr*.27,sd+1,0,0),mat(WHITE,.3,0),P@T(x+px-r*pr*.36,y+py*sq+r*pr*.36,top+r*.12-r*.10*(abs(look[0])+abs(look[1]))),sd+1)
    if lid>.03:
        R=r*1.1; lv=1-2*min(lid,.985); a0=math.asin(max(-1,min(1,lv))); A=np.linspace(a0,math.pi-a0,34); pts=tuple((round(R*math.cos(a),4),round(R*math.sin(a),4)) for a in A)
        if lid>=.96: A=np.linspace(0,2*np.pi,40,endpoint=False); pts=tuple((round(R*math.cos(a),4),round(R*math.sin(a),4)) for a in A)
        put(piece(('poly',pts,False),r*.72,r*.75,sd+2,.012,.004),mat(col),P@T(x,y,z,tilt,1,sq),sd+2)
        if lid>=.96: put(piece(('coil',tuple((R*.8*u,-R*.02-R*.34*(1-u*u)) for u in(-1,-.5,0,.5,1)),r*.045,r*.045),r*.06,r*.05,1,0,0,None,round(r*.7,3)),mat(INK,.1,0),P@T(x,y,z+r*.70,tilt,1,sq),sd)
def teeth(P,xs,y,w,h,z,up=1,sd=5):
    for i,x in enumerate(xs): put(piece(('poly',((-w/2,0),(-w*.46,-h*.8),(-w*.2,-h),(w*.2,-h),(w*.46,-h*.8),(w/2,0)),True),.16,.12,sd+i%3,.01,.008),mat(WHITE,.35,.4),P@T(x,y,z,0 if up>0 else math.pi),sd+i)
def mouth(P,kind,s=1.,z=0.,sd=40,inside=INK):
    Q=P@T(0,0,z,0,s,s,s)
    if kind=='flat': put(piece(('coil',((-.62,.05),(-.3,-.05),(0,-.03),(.3,-.05),(.62,.05)),.075,.075),.14,.08,1,.01,.01),mat(BARK),Q,sd)
    elif kind=='smile': put(piece(('coil',((-.75,.16),(-.4,-.08),(0,-.16),(.4,-.08),(.75,.16)),.08,.08),.15,.08,1,.01,.01),mat(BARK),Q,sd)
    elif kind=='sad': put(piece(('coil',((-.6,-.12),(-.3,.06),(0,.1),(.3,.06),(.6,-.12)),.08,.08),.15,.08,1,.01,.01),mat(BARK),Q,sd)
    elif kind in('o','snore','oo'):
        a={'o':(.34,.4),'snore':(.5,.34),'oo':(.2,.22)}[kind]; put(piece(('ell',*a),.17,.05,1,0,0),mat(inside,.0,.4),Q,sd); A=np.linspace(0,6.283,12,endpoint=False)
        put(piece(('ring',tuple((a[0]*math.cos(t),a[1]*math.sin(t)) for t in A),.1),.24,.1,2,.02,.01),mat(LIP,.7),Q,sd+1)
        if kind=='snore': teeth(Q,(-.13,.13),a[1]-.04,.25,.24,.1)
    elif kind=='grit':   # clenched, wired grin
        pts=((-1.15,.2),(-.6,.3),(0,.26),(.6,.3),(1.15,.2),(1.02,-.3),(.5,-.46),(0,-.42),(-.5,-.46),(-1.02,-.3)); put(piece(('poly',pts),.1,.1,1,0,0),mat(INK,0,.3),Q,sd)
        teeth(Q,(-.78,-.39,0,.39,.78),.26,.37,.33,.08); teeth(Q,(-.78,-.39,0,.39,.78),-.41,.37,.33,.08,-1)
        put(piece(('ring',pts,.105),.3,.11,3,.02,.01),mat(LIP,.7),Q,sd+1)
    elif kind=='wide':   # big open mouth
        pts=((-1.2,.45),(-.6,.62),(0,.58),(.6,.62),(1.2,.45),(1.1,-.55),(.55,-.95),(0,-1.0),(-.55,-.95),(-1.1,-.55)); put(piece(('poly',pts),.1 if inside==INK else .2,.05,1,0,0),mat(inside,0,.5),Q,sd)
        if inside==INK: put(piece(('ell',.62,.36),.22,.36,2,.02,.02),mat('#D9485A',.5),Q@T(0,-.68,.04),sd)
        teeth(Q,(-.62,-.21,.21,.62),.56,.4,.42,.1); teeth(Q,(-.42,0,.42),-.93,.38,.3,.1,-1); put(piece(('ring',pts,.13),.34,.13,3,.025,.012),mat(LIP,.7),Q,sd+1)
def hold(k,n,b=0): return (k//n)%3+b
def mug(P,col=RED,tilt=0,sd=60,steam=None):
    Q=P@T(0,0,0,tilt); put(piece(('ring',((.95,.45),(1.4,.4),(1.5,0),(1.35,-.45),(.95,-.5)),.15),.3,.15,2,.02,.02),mat(col,.25),Q,sd)
    put(piece(('poly',((-1,.85),(-.5,.93),(0,.95),(.5,.93),(1,.85),(1.0,0),(.86,-.95),(.4,-1.08),(-.4,-1.08),(-.86,-.95),(-1.0,0))),.62,.5,3,.03,.02),mat(col,.25),Q@T(0,0,.05),sd+1)
    put(piece(('ell',.98,.2),.12,.1,1,.01,.01),mat(CREAM,.2),Q@T(0,.86,.58),sd+2); put(piece(('ell',.82,.13),.06,.06,1,.0,.01),mat('#4A2A1C',.8,.3),Q@T(0,.86,.68),sd+3)
    put(piece(('poly',((0,.3),(.16,.1),(.34,.22),(.36,.0),(.12,-.3),(0,-.4),(-.12,-.3),(-.36,.0),(-.34,.22),(-.16,.1))),.14,.12,1,.01,.01),mat(CREAM),Q@T(0,-.12,.62),sd+4)
    if steam is not None:
        for i,x in enumerate((-.45,.1,.55)):
            v=(steam+i)%3; g=.14; put(piece(('coil',((0,0),(g*(1 if v!=1 else -1),.3),(-g*(1 if v!=2 else -1),.62),(g*.6,.95+.12*v)),.09,.04),.16,.09,v,.01,.01),mat(WHITE,.1),P@T(x,1.2+.06*v,.3),sd+5+i)
def paw(P,flip=1,sd=80,grip=0.):
    """long furry arm coming up from below, three cream claws"""
    Q=P@T(0,0,0,0,flip,1); put(piece(('poly',((-.5,.35),(0,.52),(.52,.35),(.66,-.4),(.72,-1.6),(.78,-3.2),(.8,-5.2),(-.75,-5.2),(-.7,-3.2),(-.62,-1.6),(-.62,-.4))),.62,.6,4,.05,.03),mat(CAMEL),Q,sd)
    for i,x in enumerate((-.36,.02,.4)):
        put(piece(('coil',((0,-.15),(.04,.35),(-.02-.08*grip,.72),(-.22-.25*grip,1.02-.2*grip)),.17,.07),.32,.17,i,.01,.01),mat(CREAM,.35),Q@T(x,.22,.42,(-x)*.35),sd+1+i)
    for i,y in enumerate((-.9,-1.5,-2.2)): put(piece(('coil',((-.34,.06),(0,-.08),(.34,.06)),.04,.04),.05,.04,i,0,0),mat(BARK),Q@T(.05,y,.6),sd+4)
def moss(P,look=(0,0),lid=.45,mo='flat',pr=.42,hair=0.,brow=0.,puff=0.,k=0,collar=True,inside=INK,lidr=None,mo_s=1.,mo_y=0.):
    """Moss, front on, about 9 wide and 8 tall. hair 0 = flat and floppy, 1 = standing on end"""
    if collar:
        put(piece(('poly',((-3.6,-3.0),(-2.0,-2.45),(0,-2.3),(2.0,-2.45),(3.6,-3.0),(5.2,-4.2),(5.6,-6.2),(-5.6,-6.2),(-5.2,-4.2))),.5,.6,11,.05,.05),mat(MUST),P@T(0,-.6),11)
    put(piece(('poly',((-4.2,.5),(-3.7,2.0),(-2.2,3.25),(0,3.65),(2.2,3.25),(3.7,2.0),(4.2,.5),(3.85,-1.4),(2.6,-2.9),(0,-3.5),(-2.6,-2.9),(-3.85,-1.4))),.85,1.3,1,.06,.05),mat(CAMEL),P,1)
    F=P@T(0,-.15,.78)
    put(piece(('poly',((-3.35,.3),(-2.9,1.5),(-1.6,2.1),(-.55,1.75),(0,1.45),(.55,1.75),(1.6,2.1),(2.9,1.5),(3.35,.3),(2.95,-1.3),(1.8,-2.4),(0,-2.85),(-1.8,-2.4),(-2.95,-1.3))),.3,.45,2,.05,.04),mat(CREAM),F@T(0,0,0,0,1+puff*.05,1),2)
    for s in(-1,1):
        put(piece(('poly',((-.75,.55),(0,.95),(.8,.65),(1.25,-.15),(1.55,-1.05),(1.35,-1.5),(.7,-1.05),(-.3,-.75),(-.85,-.2))),.2,.3,3,.03,.03),mat(BARK),F@T(s*1.42,.42,.26,0,s,1),3)
        l=lid if (s<0 or lidr is None) else lidr
        eye(F,s*1.52,.42,.80,.40,look,l,'#8E5E3C',pr,-s*.16,20+(s>0)*6)
        put(piece(('coil',((-.62,-.05),(0,.14),(.62,.02)),.15,.1),.2,.15,5,.02,.02),mat(BARK),F@T(s*1.42,1.68+brow*.45,.3,s*(-.12-brow*.12),s,1),30)
    put(piece(('poly',((-.95,.12),(-.5,.5),(0,.56),(.5,.5),(.95,.12),(.6,-.38),(0,-.52),(-.6,-.38))),.52,.5,6,.03,.02),mat(NOSE,.62),F@T(0,-.55,.26),34)
    for s in(-1,1): put(piece(('ell',.15,.1),.05,.08,1,0,0),mat('#0B0809',0,0),F@T(s*.36,-.72,.72,s*.5),35)
    if puff>0:
        for s in(-1,1): put(piece(('ell',.75,.7),.34*puff,.75,8,.03,.02),mat('#F1CFAE'),F@T(s*1.45,-1.45,.24),36)
    mouth(F@T(0,-1.72+mo_y),mo,mo_s,.28,40,inside)
    # hair: fat coils from the crown; they fall over the brow or spring up
    for i in range(9):
        u=(i-4)/4; flo=((0,0),(u*.8,.34-.2*abs(u)),(u*1.75,.12-abs(u)*.55),(u*2.25,-.2-abs(u)*1.0)); up=((0,0),(u*.55,.55),(u*1.25,1.05),(u*1.9+(-1)**i*.18,1.55-abs(u)*.55))
        pts=tuple((round(lp(a[0],b[0],hair),3),round(lp(a[1],b[1],hair),3)) for a,b in zip(flo,up)); put(piece(('coil',pts,.36,.15),.46,.34,i,.03,.03),mat(BARK if i%2 else '#7D5236'),P@T(u*1.15,2.85-abs(u)*.35,.62+.06*(4-abs(i-4))),50+i)
def dozer(P,v=0,look=(0,0),lid=.5,mo='smile',cap=True,sd=0,arms=False):
    """teal, pear-shaped, always half asleep. about 1.6 wide, 1.9 tall, sits on y=0"""
    B=[((-.8,.35),(-.62,1.05),(-.3,1.6),(.15,1.72),(.5,1.35),(.72,.8),(.82,.3),(.5,.02),(0,-.04),(-.5,.02)),((-.95,.4),(-.75,1.0),(-.2,1.32),(.4,1.3),(.85,.95),(1.0,.4),(.6,.02),(0,-.03),(-.6,.02)),((-.62,.3),(-.6,1.1),(-.4,1.85),(.05,2.05),(.42,1.8),(.6,1.1),(.66,.3),(.35,.0),(-.35,.0))][v%3]
    top=[1.62,1.28,1.95][v%3]; ey=[1.05,.86,1.3][v%3]; put(piece(('poly',B),.55,.62,20+v,.05,.03),mat(TEAL),P,sd)
    er=.27; eye(P,-.27,ey,er,.5,look,lid,TEALD,.42,.12,sd+1); eye(P,.27,ey+.03,er*.94,.5,look,lid,TEALD,.42,-.1,sd+4)
    m={'smile':((-.3,.07),(0,-.07),(.3,.07)),'sad':((-.26,-.08),(0,.06),(.26,-.08)),'flat':((-.22,0),(0,.01),(.22,0))}
    if mo in m: put(piece(('coil',m[mo],.05,.05),.12,.05,1,0,0),mat('#0F5B55'),P@T(0,ey-.47,.5),sd+7)
    else: put(piece(('ell',.17,.2 if mo=='o' else .12),.07,.1,1,0,0),mat('#123B3A',.3,.3),P@T(0,ey-.5,.5),sd+7)
    if cap:
        put(piece(('poly',((-.42,-.02),(-.2,.4),(.25,.62),(.8,.35),(.95,-.05),(.72,.12),(.42,.2),(.42,-.05))),.36,.3,5,.02,.02),mat(NAVY),P@T(0,top-.1,.38,-.05),sd+8); put(piece(('coil',((-.46,0),(0,.05),(.46,-.02)),.09,.09),.2,.09,1,.01,.01),mat(CREAM),P@T(0,top-.1,.55,-.05),sd+9); put(piece(('ell',.15,.15),.22,.15,1,.03,.02),mat(CREAM),P@T(.95,top-.2,.4),sd+10)
def jitter(P,look=(0,0),mo='grit',v=0,sd=0,legs=True,leg=(0,0),lid=0.):
    """orange coffee bean on stilts, never blinks. about 1.7 wide; feet at y=0"""
    y=1.75 if legs else .95
    if legs:
        for s in(-1,1):
            a=leg[0 if s<0 else 1]; put(piece(('coil',((0,0),(s*.16+a*.2,-.35),(s*.05+a*.35,-.62),(s*.22+a*.5,-.95)),.075,.075),.18,.08,1,.01,.01),mat(ORNGD),P@T(s*.34,1.02,.05),sd); put(piece(('ell',.2,.1),.2,.12,1,.01,.01),mat(ORNGD),P@T(s*.62+a*.5,.06,.05),sd)
    put(piece(('poly',((-.86,.05),(-.7,.62),(-.25,.93),(.3,.92),(.74,.58),(.88,0),(.72,-.6),(.28,-.92),(-.28,-.92),(-.72,-.58))),.55,.62,30,.04,.02),mat(ORNG),P@T(0,y),sd+1)
    put(piece(('coil',((.03,.92),(-.1,.72),(.06,.56),(-.02,.42)),.05,.04),.07,.05,1,0,0),mat('#9A3C05'),P@T(0,y,.48),sd+2)
    for i,(x,h) in enumerate(((-.42,.0),(0,.18),(.42,.02))): put(piece(('coil',((0,0),(.12*(1 if (v+i)%2 else -1),.28),(-.1*(1 if (v+i)%2 else -1),.42),(.05,.78+h)),.09,.045),.2,.09,i,.01,.01),mat(ORNGD),P@T(x,y+.82-abs(x)*.25,.25,-x*.7),sd+3)
    eye(P,-.33,y+.16,.36,.46,look,lid,ORNGD,.24,0,sd+4,shine=False); eye(P,.35,y+.2,.4,.46,look,lid,ORNGD,.22,0,sd+8,shine=False)
    if mo=='grit': mouth(P@T(.02,y-.38,.46),'grit',.44,0,sd+12)
    elif mo=='wide': mouth(P@T(.02,y-.34,.46),'wide',.36,0,sd+12)
    else: put(piece(('coil',((-.26,.05),(0,-.06),(.26,.05)),.05,.05),.1,.05,1,0,0),mat('#7A2E02'),P@T(0,y-.42,.5),sd+12)
def armchair(P,sd=0):
    c='#2D4FB0'; put(piece(('poly',((-1.15,.5),(-1.1,1.7),(-.6,2.25),(0,2.32),(.6,2.25),(1.1,1.7),(1.15,.5),(1.0,.1),(-1.0,.1))),.3,.35,1,.05,.03),mat('#274499'),P,sd)
    put(piece(('poly',((-1.0,.55),(0,.62),(1.0,.55),(1.05,.15),(0,.05),(-1.05,.15))),.42,.3,2,.04,.02),mat('#3E66CF'),P@T(0,0,.1),sd+1)
    for s in(-1,1):
        put(piece(('coil',((0,0),(0,.7)),.26,.3),.75,.28,3,.04,.02),mat(c),P@T(s*1.25,.3,.0),sd+2); put(piece(('coil',((0,0),(s*.06,-.25)),.12,.09),.3,.12,1,.01,.01),mat(BARK),P@T(s*1.0,.0,.0),sd+3)
