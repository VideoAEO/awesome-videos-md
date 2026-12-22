from sk import *
R=np.random.default_rng
INK=(30,32,52);SEP=(120,52,40);BLU=(38,58,140);RED=(188,32,48);GRN=(30,104,74);OCH=(176,112,30)
def jag(x0,x1,y,amp,seed,n=26):
    r=R(seed); xs=np.linspace(x0,x1,n); return np.c_[xs,y+np.cumsum(r.normal(0,amp*.45,n))*.6+r.normal(0,amp*.35,n)]
def under(p,yb=H+40): p=np.array(p,float); return np.vstack([p,[[p[-1,0],yb],[p[0,0],yb]]])
def twist(s,layer,path,w,c1,c2,inkc,t0=0.,step=17,tone=.18):
    """a rope or cable: body plus the twist marks. drawn from start to end"""
    P=resample(path,step); n=len(P); d=np.gradient(P,axis=0); d/=np.hypot(*d.T)[:,None]; N=np.c_[-d[:,1],d[:,0]]
    for i in range(n-3):
        a,b,c=P[i],P[i+1],P[i+3]; m=(P[i+1]+P[i+2])/2; T=d[i]*step
        q=curve([a+N[i]*w*.5,a+T*.5+N[i]*w*.56,b+N[i]*w*.5,m+T*.75,c-N[i]*w*.46,c-T*.6-N[i]*w*.55,P[i+2]-N[i]*w*.46,m-T*.75],4,closed=True)
        s.sh(layer,q,c1 if i%2 else c2,ang=math.atan2(d[i,1],d[i,0])-.9,tone=tone+(.4 if i%2 else 0),ink=inkc,hatch=math.atan2(d[i,1],d[i,0])-.95,lw=1.5,t=t0+.8*i/n)

ROPE=[(452,664),(560,738),(740,800),(960,826),(1220,800),(1520,700),(1800,560),(1980,450)]
def boat():
    s=Scene(); r=R(4)
    # sky
    s.sh('sky',rect(-20,-20,W+20,660),(118,150,176),(246,196,150),(0,0,0,620),ang=.12,tone=0,out=False,inkon=False)
    for i in range(26):
        x,y=r.uniform(-100,W),r.uniform(20,520); w=r.uniform(160,460); k=y/560
        c=(int(226+26*k),int(186+14*k),int(176-14*k)) if r.random()<.6 else (int(140+70*k),int(150+20*k),int(180-10*k))
        s.sh('sky',ell(x,y,w,r.uniform(9,30),rot=-.05),c,ang=-.06,tone=0,out=False,inkon=False)
    s.sh('sky',ell(1420,470,66,66),(255,236,186),ang=.6,tone=0,ink=OCH,lw=1.6,t=.55)
    # hills
    s.sh('sky',under(curve([(-40,560),(180,500),(420,540),(640,478),(900,560),(1100,594),(1290,622)]),650),(132,128,160),(176,150,164),(0,480,0,640),ang=.25,tone=.22,ink=(70,74,110),hatch=-.7,t=.35)
    s.sh('sky',under(curve([(1310,622),(1500,560),(1700,574),(1980,500)]),650),(150,136,160),(196,164,164),(0,500,0,640),ang=.2,tone=.18,ink=(70,74,110),hatch=-.7,t=.4)
    # sea
    s.sh('sea',rect(-20,612,W+20,H+40),(96,146,154),(22,62,80),(0,612,0,1040),ang=0.02,tone=0,out=False,t=.4)
    for i in range(420):
        y=616+(r.random()**1.5)*460; k=(y-616)/460; w=(14+100*k)*r.uniform(.5,1.5); x=r.uniform(-60,W+60); g=abs(x-1420)<(70+260*k)*r.uniform(.3,1)
        c=(255,214,160) if g and r.random()<.62 else ((int(128-60*k),int(178-60*k),int(180-60*k)) if r.random()<.5 else (int(58-34*k),int(104-54*k),int(122-50*k)))
        s.sh('sea',ell(x,y,w,1.6+8*k,14),c,ang=.02,inkon=False)
    for i in range(70):
        y=624+(r.random()**1.4)*430; k=(y-616)/460; x=r.uniform(0,W); w=30+130*k
        s.ln('none',curve([(x,y),(x+w*.3,y-4-7*k),(x+w*.62,y+3),(x+w,y-3)]),(0,0,0),ink=(52,86,110),lw=1.2+.8*k,t=.5+.3*k)
    # boat
    hull=np.vstack([curve([(560,664),(700,690),(880,700),(1070,690),(1190,642)]),curve([(1190,642),(1150,730),(1090,792)]),curve([(1090,792),(860,806),(640,790),(560,664)])])
    s.sh('boat',ell(870,812,300,20),(18,46,60),ang=0,tone=0,inkon=False)
    s.sh('boat',hull,(238,226,200),(150,140,140),(0,680,0,800),ang=.03,tone=.12,tone2=.75,ink=INK,hatch=.05,lw=2.8,t=.16)
    s.sh('boat',np.vstack([curve([(560,664),(700,690),(880,700),(1070,690),(1190,642)]),curve([(1186,656),(1070,708),(880,718),(700,708),(566,682)])]),(196,60,44),ang=.03,tone=.6,ink=RED,hatch=.1,t=.2)
    s.sh('boat',curve([(590,724),(800,744),(1000,742),(1160,712),(1150,726),(1000,758),(800,760),(600,740)],closed=True),(52,88,112),ang=.03,tone=.7,ink=BLU,hatch=.1,t=.22)
    for i,x in enumerate((760,850,940)): s.sh('boat',ell(x,729-abs(850-x)*.03,11,11,20),(34,44,58),tone=.95,ink=INK,t=.26)
    s.sh('boat',np.vstack([[(720,690),(748,628),(960,628),(990,694)]]),(214,164,104),(150,100,70),(720,0,990,0),ang=0,tone=.2,tone2=.55,ink=SEP,hatch=1.5,t=.2)
    s.sh('boat',rect(780,642,830,676),(60,84,100),ang=1.4,tone=.8,ink=BLU,t=.24);s.sh('boat',rect(866,642,916,676),(60,84,100),ang=1.4,tone=.8,ink=BLU,t=.24)
    s.sh('boat',rect(862,70,878,692),(150,98,60),(96,60,44),(862,0,878,0),ang=1.57,tone=.4,ink=SEP,hatch=1.5,t=.1)
    # main sail (gaff) and jib, with seams and folds
    main=np.vstack([curve([(858,150),(700,96),(610,84)]),curve([(610,84),(560,300),(520,600)]),curve([(520,600),(690,622),(858,612)])])
    s.sh('boat',main,(232,150,44),(206,98,34),(560,100,860,620),ang=1.75,tone=.12,tone2=.5,ink=OCH,hatch=1.2,lw=2.6,t=.12)
    s.sh('boat',curve([(858,170),(800,330),(790,480),(858,604)]).tolist()+[(858,170)],(168,74,34),ang=1.6,tone=.72,ink=SEP,hatch=1.25,out=False,t=.16)
    s.sh('boat',curve([(640,100),(604,300),(566,596),(620,606),(650,330),(690,112)],closed=True),(244,172,66),ang=1.75,inkon=False)
    for k in (.25,.5,.75): s.ln('boat',curve([(610-90*k,84+516*k),(740,110+510*k),(858,150+462*k)]),(176,88,34),3,ink=SEP,lw=1.5,t=.24)
    jib=np.vstack([curve([(884,120),(1000,350),(1176,634)]),curve([(1176,634),(1040,622),(900,590)]),curve([(900,590),(930,360),(884,120)])])
    s.sh('boat',jib,(250,232,196),(214,176,150),(1100,400,890,460),ang=1.15,tone=.05,tone2=.5,ink=(96,84,110),hatch=1.1,lw=2.4,t=.14)
    s.sh('boat',curve([(886,140),(918,340),(904,584),(970,600),(984,420)],closed=True),(198,160,150),ang=1.3,tone=.5,ink=(96,84,110),hatch=1.1,out=False,t=.2)
    for k in (.36,.66): s.ln('boat',curve([(900+18*k,120+470*k),(884+292*k,120+514*k)]),(190,150,130),3,ink=(96,84,110),lw=1.4,t=.26)
    s.sh('boat',np.array([(870,72),(960,46),(944,66),(964,88),(870,92)]),(200,44,52),ang=0,tone=.55,ink=RED,t=.28)
    # reflections
    for i in range(46):
        y=r.uniform(812,1010);k=(y-812)/200; x=r.normal(760,110+50*k); s.sh('refl',ell(x,y,r.uniform(24,90),2.5+4*k,14),(214,126,52) if x<860 else (232,206,176),ang=0,inkon=False)
    # quay post in front
    s.sh('post',np.vstack([[(250,1120),(262,470)],curve([(262,470),(300,446),(360,440),(420,448),(452,472)]),[(468,1120)]]),(150,108,82),(62,48,58),(256,0,466,0),ang=1.55,tone=.3,tone2=.95,ink=SEP,hatch=1.5,lw=3.2,t=.3)
    s.sh('post',ell(357,470,95,30),(206,164,122),(150,110,90),(262,0,452,0),ang=.05,tone=.1,tone2=.4,ink=SEP,hatch=.1,lw=2.6,t=.32)
    for a in (.3,.6,.82): s.sh('post',ell(357,470,95*a,30*a),(188,144,106) if a!=.6 else (214,174,132),ang=.05,tone=0,ink=SEP,lw=1.2,t=.36)
    for i in range(16):
        x=r.uniform(270,450);y=r.uniform(520,950); s.ln('post',curve([(x,y),(x+r.normal(0,5),y+60),(x+r.normal(0,5),y+r.uniform(90,240))]),(52,38,48),3,ink=INK,lw=1.6,t=.38)
    # the line: rope round the post, then away to the right
    for i,y in enumerate((590,630,670)):
        twist(s,'line',curve([(250,y-4),(300,y+20),(360,y+28),(420,y+22),(466,y-2)]),38,(236,222,196),(206,60,60),RED,t0=0+.03*i,step=19)
    twist(s,'line',curve(ROPE,10),36,(236,222,196),(206,60,60),RED,t0=0.1,step=19)
    s.path=s.w(curve(ROPE,10)); return s

def lighthouse():
    s=Scene([(0,0),(1920,0),(1920,1080),(0,1080)],[(260,150),(1640,-30),(2140,1190),(-320,1060)]); r=R(8); N=(20,34,78)
    s.sh('sky',rect(-700,-300,W+700,H+300),(12,24,66),(52,74,124),(0,0,0,900),ang=.35,tone=0,out=False,inkon=False)
    for i in range(34):
        x,y=r.uniform(-200,W),r.uniform(60,760); s.sh('sky',ell(x,y,r.uniform(120,420),r.uniform(10,40),rot=-.2),(26,44,96) if r.random()<.6 else (64,84,130),ang=-.2,inkon=False)
    for i in range(120): x,y=r.uniform(0,W),r.uniform(0,700); s.sh('stars',ell(x,y,*(2*[r.uniform(1.2,3.2)]),10),(236,232,206),inkon=False)
    # sea + rocks
    s.sh('land',rect(-700,846,W+700,H+300),(30,52,92),(10,22,48),(0,846,0,1080),ang=0,tone=.3,ink=BLU,hatch=0.02,out=False,t=.6)
    for i in range(90): y=852+r.random()**1.4*220; s.sh('land',ell(r.uniform(0,W),y,r.uniform(20,110),2+(y-850)*.02,12),(58,84,126) if r.random()<.6 else (8,18,40),inkon=False)
    s.sh('land',under(jag(330,1600,1100,16,3,30)+np.c_[np.zeros(30),-300*np.sin(np.linspace(0,np.pi,30))**.55]),(58,58,84),(18,20,42),(420,700,1300,1080),ang=.5,tone=.35,tone2=.9,ink=INK,hatch=.9,lw=3,t=.34)
    for i in range(30):
        x=r.uniform(470,1440);y=r.uniform(880,1060);w=r.uniform(30,90); s.sh('land',np.array([(x-w,y+20),(x-w*.4,y-w*.4),(x+w*.3,y-w*.5),(x+w,y+16)]),(84,80,104) if i%2 else (34,34,60),ang=r.uniform(-.5,.8),tone=.3 if i%2 else .85,ink=INK,hatch=r.uniform(0,2),lw=2,t=.42)
    # keepers' houses
    for x0,x1,yb,yt,c in ((1090,1290,850,726,(150,140,156)),(640,800,868,770,(128,118,140))):
        s.sh('land',rect(x0,yt,x1,yb),c,(70,66,100),(x0,0,x1,0),ang=1.5,tone=.1,tone2=.5,ink=BLU,hatch=1.4,lw=2.6,t=.36)
        s.sh('land',np.array([(x0-18,yt+4),(x0+30,yt-60),(x1-30,yt-60),(x1+18,yt+4)]),(74,50,70),(34,28,54),(x0,0,x1,0),ang=.05,tone=.6,ink=BLU,hatch=.05,lw=2.6,t=.38)
        s.sh('land',rect(x1-66,yt-96,x1-40,yt-52),(90,66,84),ang=1.5,tone=.5,ink=SEP,t=.4)
        for k in (.18,.62): xx=x0+(x1-x0)*k; s.sh('lit',rect(xx,yt+30,xx+36,yt+76),(255,206,110),ang=1.5,tone=.05,ink=OCH,hatch=.5,lw=2.2,t=.42); s.ln('land',[(xx+18,yt+30),(xx+18,yt+76)],(60,40,50),4,ink=INK,t=.44)
    # tower
    def tw(y): k=(y-330)/520; return 74+58*k**1.25
    ys=np.linspace(338,858,40); L=np.c_[960-tw(ys),ys];Rr=np.c_[960+tw(ys),ys]
    s.sh('tower',np.vstack([L,Rr[::-1]]),(236,228,224),(98,96,136),(860,0,1060,0),ang=1.5,tone=.02,tone2=.72,ink=BLU,hatch=1.45,lw=3.2,t=.12)
    for a,b in ((400,492),(590,690),(786,858)):
        yy=np.linspace(a,b,10); lo=np.c_[960-tw(yy),yy];hi=np.c_[960+tw(yy),yy]
        bot=np.c_[np.linspace(960+tw(b),960-tw(b),12),b+16*np.sin(np.linspace(0,np.pi,12))];top=np.c_[np.linspace(960-tw(a),960+tw(a),12),a+13*np.sin(np.linspace(0,np.pi,12))]
        s.sh('tower',np.vstack([top,hi,bot,lo[::-1]]),(214,54,48),(84,24,54),(870,0,1060,0),ang=1.5,tone=.45,tone2=.98,ink=RED,hatch=1.5,lw=2.2,t=.18)
    for y,l in ((540,1),(740,1)): s.sh('lit',np.vstack([curve([(944,y),(946,y-22),(960,y-32),(974,y-22),(976,y)]),[(976,y+30),(944,y+30)]]),(255,212,120),ang=1.5,tone=.1,ink=OCH,lw=2.6,t=.24)
    s.sh('tower',np.array([(926,858),(926,800),(960,780),(994,800),(994,858)]),(40,40,66),ang=1.5,tone=.9,ink=INK,hatch=1.5,t=.26)
    # gallery, lamp room, dome
    s.sh('tower',np.array([(868,338),(846,306),(1074,306),(1052,338)]),(120,116,150),(50,50,88),(850,0,1070,0),ang=0,tone=.5,tone2=.95,ink=INK,hatch=.1,lw=3,t=.06)
    for x in np.linspace(852,1068,13): s.ln('tower',[(x,306),(x,262)],(180,176,196),4,ink=INK,lw=2,t=.1)
    s.sh('tower',rect(844,254,1076,263),(190,184,200),ang=0,tone=.3,ink=INK,t=.08)
    s.sh('lamp',rect(894,170,1026,306),(255,226,150),(250,170,80),(0,170,0,306),ang=1.5,tone=.04,ink=OCH,hatch=.8,lw=2.6,t=.02)
    for x in (894,927,960,993,1026): s.ln('tower',[(x,170),(x,306)],(44,44,72),6,ink=INK,lw=2.4,t=.03)
    s.ln('tower',[(894,238),(1026,238)],(44,44,72),5,ink=INK,lw=2.2,t=.04)
    s.sh('tower',np.vstack([[(878,172)],curve([(884,166),(910,112),(960,90),(1010,112),(1036,166)]),[(1042,172)]]),(188,46,48),(70,20,50),(890,0,1040,0),ang=.9,tone=.5,tone2=.98,ink=RED,hatch=1.1,lw=3,t=.02)
    s.sh('tower',ell(960,80,12,12,20),(200,190,170),tone=.3,ink=INK,t=.01); s.ln('tower',[(960,70),(960,24)],(160,156,170),5,ink=INK,lw=2.4,t=.01)
    for i in range(26):   # brick marks
        y=r.uniform(380,840);x=960+tw(y)*r.uniform(-.9,.7); s.ln('none',[(x,y),(x+r.uniform(12,30),y+1)],(0,0,0),ink=INK,lw=1.3,t=.3)
    # the line: a cable up to the gallery, then a string of bulbs away to the right
    twist(s,'line',curve(CABLE,10),15,(214,220,228),(120,130,150),(60,66,90),t0=0,step=12)
    twist(s,'line',curve(BULB_PATH,10),12,(214,220,228),(120,130,150),(60,66,90),t0=.5,step=12)
    for i,(x,y) in enumerate(bulbs()):
        s.sh('line',rect(x-7,y+2,x+7,y+20),(60,70,96),tone=.9,ink=INK,lw=1.8,t=.5+.03*i); s.sh('line',ell(x,y+38,16,20,22),(250,240,214),tone=.03,ink=OCH,hatch=.8,lw=2.4,t=.5+.03*i)
    s.path=s.w(np.vstack([curve(CABLE,10),curve(BULB_PATH,10)])); s.bulbs=s.w(bulbs()+np.array([0,38])); s.lamp=s.w([(960,238)])[0]; return s
CABLE=[(-500,960),(-100,930),(300,840),(600,660),(780,430),(850,284)]
BULB_PATH=[(1070,284),(1200,420),(1360,500),(1540,520),(1740,470),(1970,350),(2300,60)]
def bulbs(): P=resample(curve(BULB_PATH,10),84); return P[1:]

def washing():
    s=Scene([(0,0),(1920,0),(1920,1080),(0,1080)],[(60,70),(1920,-120),(1920,1210),(60,960)]); r=R(12)
    # house fronts in late sun
    s.sh('wall',rect(-700,-300,W+700,H+300),(232,170,120),(214,140,104),(0,0,W,H),ang=1.4,tone=0,out=False,inkon=False)
    for i in range(80): s.sh('wall',ell(r.uniform(0,W),r.uniform(0,900),r.uniform(40,190),r.uniform(20,90)),(240,186,136) if r.random()<.5 else (208,134,104),ang=r.uniform(0,3),inkon=False)
    s.sh('wall',rect(1180,-300,W+300,H+300),(196,130,140),(150,96,122),(1180,0,W,0),ang=1.5,tone=.16,ink=(120,80,100),hatch=1.4,lw=2.6,t=.5)
    s.sh('wall',rect(-700,930,W+700,H+300),(196,168,140),(140,112,112),(0,930,0,1080),ang=0,tone=.2,ink=SEP,hatch=0,t=.5)
    for i in range(46): x,y=r.uniform(0,W),r.uniform(945,1070); s.sh('wall',ell(x,y,r.uniform(36,80),r.uniform(6,13),16),(176,146,124) if i%2 else (214,188,158),tone=0,ink=SEP,lw=1.2,t=.6)
    def window(x,y,w,h,c,t):
        s.sh('wall',rect(x-12,y-12,x+w+12,y+h+12),(244,226,196),ang=1.5,tone=.05,ink=SEP,lw=2.2,t=t)
        s.sh('wall',rect(x,y,x+w,y+h),(66,74,96),(110,112,126),(x,y,x+w,y+h),ang=1.2,tone=.85,ink=INK,hatch=.9,t=t+.04)
        s.ln('wall',[(x+w/2,y),(x+w/2,y+h)],(244,226,196),7,ink=INK,t=t+.06); s.ln('wall',[(x,y+h*.45),(x+w,y+h*.45)],(244,226,196),7,ink=INK,t=t+.06)
        for sx in (x-w*.62-14,x+w+14):
            s.sh('wall',rect(sx,y-8,sx+w*.62,y+h+8),c,tuple(int(v*.72) for v in c),(sx,0,sx+w*.62,0),ang=0,tone=.45,ink=GRN if c[1]>c[0] else BLU,hatch=0.02,lw=2.4,t=t+.03)
            for yy in np.arange(y+4,y+h,17): s.ln('wall',[(sx+7,yy),(sx+w*.62-7,yy)],tuple(int(v*.6) for v in c),4,ink=INK,lw=1.3,t=t+.08)
        s.sh('wall',rect(x-20,y+h+10,x+w+20,y+h+28),(226,200,168),ang=0,tone=.25,ink=SEP,t=t+.05)
        for i in range(9): xx=x-8+i*(w+16)/8; s.sh('wall',ell(xx,y+h-2+r.uniform(-8,8),17,15,16),(206,60,66) if i%3 else (244,150,140),tone=.35,ink=RED,t=t+.1); 
        for i in range(9): xx=x-8+i*(w+16)/8; s.sh('wall',ell(xx+8,y+h+12,15,11,14),(70,112,72),tone=.6,ink=GRN,t=t+.1)
    window(330,90,130,190,(74,132,122),.55); window(860,70,130,190,(74,132,122),.5); window(1420,110,130,190,(92,116,160),.55)
    window(330,560,130,190,(74,132,122),.6); window(1420,600,130,190,(92,116,160),.6)
    s.sh('wall',np.vstack([[(850,940),(850,640)],curve([(850,640),(870,570),(940,540),(1010,570),(1030,640)]),[(1030,940)]]),(92,70,86),(60,48,70),(850,0,1030,0),ang=1.55,tone=.85,ink=INK,hatch=1.5,lw=3,t=.6)
    # slanting shade
    s.sh('shade',np.array([(-300,-300),(60,-300),(1160,1270),(-300,1270)]),(70,44,92,105),ang=.9,inkon=False); s.sh('shade',np.array([(1180,300),(2100,840),(2100,1300),(1180,1300)]),(56,38,92,120),ang=.5,inkon=False)
    # pots
    for x,h,c in ((180,130,(186,92,62)),(700,100,(196,104,70)),(1130,150,(176,84,64)),(1700,120,(186,92,62))):
        for i in range(34): a=r.uniform(-2.6,-.5);d=r.uniform(20,h*1.0); px,py=x+math.cos(a)*d,1000-h*.8+math.sin(a)*d; s.sh('wall',ell(px,py,r.uniform(14,30),r.uniform(6,12),14,rot=a),[(64,104,66),(92,134,76),(48,82,64)][i%3],ang=a,tone=.5,ink=GRN,hatch=a,lw=1.6,t=.64)
        s.sh('wall',np.array([(x-h*.42,1000-h*.75),(x+h*.42,1000-h*.75),(x+h*.3,1010),(x-h*.3,1010)]),c,tuple(int(v*.55) for v in c),(x-h*.4,0,x+h*.4,0),ang=1.5,tone=.3,tone2=.85,ink=SEP,hatch=1.5,lw=2.6,t=.66)
    # clothes
    ly=lambda x:np.interp(x,LP[:,0],LP[:,1])
    def cloth(x0,x1,h,c,ink_,t,sl=0,fold=5,tone=.12):
        n=22; xs=np.linspace(x0,x1,n); sag=9*np.sin(np.linspace(0,np.pi,n)); top=np.c_[xs,ly(xs)+4+sag]; rr=R(int(x0))
        bot=np.c_[xs+rr.normal(0,3)+sl,ly(xs)+h+12*np.sin(np.linspace(0,fold*np.pi,n))]
        s.sh('cloth',np.vstack([top,bot[::-1]]),c,tuple(int(v*.82) for v in c),(x0,0,x1,0),ang=1.57,tone=tone,tone2=tone+.15,ink=ink_,hatch=1.5,lw=2.8,t=t)
        for k in range(1,fold):
            f=k/fold; xx=x0+(x1-x0)*f; yt=ly(xx)+22+rr.uniform(0,h*.15); ww=(x1-x0)/fold*.32
            s.sh('cloth',curve([(xx-ww*.3,yt),(xx+ww*.5,yt+h*.4),(xx+ww+sl*.8,ly(xx)+h),(xx-ww+sl*.8,ly(xx)+h+4),(xx-ww*.5,yt+h*.45)],closed=True),tuple(int(v*.72) for v in c),ang=1.57,tone=min(.95,tone+.45),ink=ink_,hatch=1.5,out=False,t=t+.05)
        return top,bot
    def shirt(x,w,h,c,ink_,t,stripe=None):
        y=ly(x)+4; k=w/2
        body=np.vstack([[(x-k*.72,y),(x-k*.2,y+10),(x+k*.2,y+10),(x+k*.72,y)],curve([(x+k*.72,y),(x+k*1.25,y+h*.42)]),[(x+k*.92,y+h*.5),(x+k*.66,y+h*.27)],curve([(x+k*.68,y+h*.3),(x+k*.72,y+h*.7),(x+k*.66,y+h)]),curve([(x+k*.66,y+h),(x,y+h+12),(x-k*.7,y+h-2)]),curve([(x-k*.7,y+h-2),(x-k*.66,y+h*.6),(x-k*.66,y+h*.27)]),[(x-k*.92,y+h*.5),(x-k*1.25,y+h*.42)]])
        s.sh('cloth',body,c,tuple(int(v*.74) for v in c),(x-k,0,x+k,0),ang=1.5,tone=.08,tone2=.5,ink=ink_,hatch=1.4,lw=2.8,t=t)
        if stripe:
            for yy in np.arange(y+24,y+h-8,30): s.sh('cloth',curve([(x-k*.64,yy),(x,yy+7),(x+k*.66,yy),(x+k*.66,yy+13),(x,yy+20),(x-k*.64,yy+13)],4,closed=True),stripe,ang=0,tone=.7,ink=ink_,hatch=0,out=False,t=t+.05)
        for q in (-.3,.25): s.sh('cloth',curve([(x+k*q,y+h*.3),(x+k*q+10,y+h*.65),(x+k*q+4,y+h)]).tolist()+[(x+k*q-9,y+h),(x+k*q-2,y+h*.6)],tuple(int(v*.62) for v in (stripe or c)),ang=1.57,tone=.7,ink=ink_,hatch=1.5,out=False,t=t+.07)
    cloth(150,390,330,(244,238,226),(90,96,130),.2); shirt(530,190,250,(236,234,228),BLU,.24,(48,84,160))
    cloth(670,790,210,(240,186,72),OCH,.28,fold=4,tone=.2)
    # red dress
    x=930;y=ly(x)+4; s.sh('cloth',np.vstack([[(x-46,y),(x-20,y+34),(x+20,y+34),(x+46,y)],curve([(x+46,y),(x+42,y+96),(x+112,y+330)]),curve([(x+112,y+330),(x+40,y+346),(x-30,y+334),(x-112,y+342)]),curve([(x-112,y+342),(x-42,y+96),(x-46,y)])]),(212,52,54),(140,28,50),(x-90,0,x+100,0),ang=1.5,tone=.3,tone2=.7,ink=RED,hatch=1.5,lw=2.8,t=.22)
    s.sh('cloth',rect(x-44,y+88,x+44,y+104),(90,24,46),ang=0,tone=.9,ink=RED,t=.26)
    for q in (-60,-14,34,72): s.sh('cloth',curve([(x+q*.4,y+110),(x+q,y+240),(x+q*1.2+12,y+334),(x+q*1.2-10,y+336),(x+q*.85,y+230)],closed=True),(120,24,48),ang=1.57,tone=.95,ink=RED,hatch=1.5,out=False,t=.27)
    shirt(1160,170,220,(122,168,176),GRN,.3); cloth(1290,1520,300,(250,232,206),(120,90,110),.24,fold=6)
    for x in (1590,1650): s.sh('cloth',np.vstack([[(x-15,ly(x)+4),(x+15,ly(x)+4),(x+14,ly(x)+84)],curve([(x+14,ly(x)+84),(x+40,ly(x)+104),(x+30,ly(x)+124),(x-12,ly(x)+116)])]),(84,120,88),(50,82,72),(x-15,0,x+20,0),ang=1.5,tone=.5,ink=GRN,hatch=1.5,t=.32)
    cloth(1720,1880,240,(228,130,110),RED,.3,fold=4,tone=.25)
    twist(s,'line',LP,13,(230,70,64),(176,28,44),RED,t0=0,step=13,tone=.5)
    for x in (150,270,388,466,594,672,788,884,976,1100,1222,1292,1406,1518,1590,1650,1722,1878):
        y=ly(x); s.sh('line',rect(x-6,y-18,x+6,y+26),(222,186,130),(170,126,84),(x-6,0,x+6,0),ang=1.5,tone=.25,ink=SEP,lw=2,t=x/2200)
    s.path=s.w(LP); return s
LP=curve([(-260,214),(40,320),(300,372),(700,424),(1000,436),(1400,410),(1700,356),(1980,280),(2300,170)],10)

ROAD=[(-40,900),(220,930),(520,930),(800,880),(930,800),(860,720),(680,668),(620,606),(730,556),(930,530),(1080,490),(1150,440)]
def road_poly():
    P=resample(curve(ROAD,16),10); y=P[:,1]; w=np.interp(y,[430,560,700,940],[14,26,46,92]); d=np.gradient(P,axis=0); d/=np.hypot(*d.T)[:,None]; N=np.c_[-d[:,1],d[:,0]*.62]
    return P,N,w
def hill(sky='day'):
    s=Scene(); r=R(21)
    S={'day':((132,176,206),(250,220,176)),'dusk':((74,70,130),(250,146,110)),'night':((10,18,50),(48,62,116))}[sky]
    s.sh('sky',rect(-20,-20,W+20,560),*S,(0,0,0,470),ang=.1,tone=0,out=False,inkon=False); r2=R(5)
    for i in range(30):
        x,y=r2.uniform(-100,W),r2.uniform(40,400); c={'day':(255,240,222),'dusk':(255,176,140) if y>200 else (150,104,150),'night':(34,46,92)}[sky]
        s.sh('sky',ell(x,y,r2.uniform(90,300),r2.uniform(8,26),rot=-.04),c,ang=-.04,inkon=False)
    if sky=='night':
        for i in range(150): s.sh('stars',ell(r2.uniform(0,W),r2.uniform(0,420)**1,*(2*[r2.uniform(1.2,2.9)]),10),(240,236,214),inkon=False)
        s.sh('stars',ell(760,150,38,38),(250,240,206),ang=.6,inkon=False); s.sh('stars',ell(748,142,12,9),(226,210,180),inkon=False)
    if sky=='dusk': s.sh('sky',ell(300,392,52,52),(255,226,160),inkon=False)
    # sea and far hills
    s.sh('land',rect(-20,418,W+20,600),(126,170,186),(94,146,168),(0,418,0,560),ang=0,tone=.12,ink=(60,96,130),hatch=0,out=False,t=.5)
    for i in range(60): s.sh('land',ell(r.uniform(0,900),r.uniform(424,520),r.uniform(20,80),2.4,12),(214,226,216) if i%2 else (84,132,156),inkon=False)
    s.sh('land',under(curve([(980,430),(1160,350),(1400,300),(1640,250),(1980,230)]),760),(118,146,120),(150,160,120),(1000,300,1500,700),ang=-.25,tone=.25,ink=GRN,hatch=.9,t=.4)
    s.sh('land',under(curve([(-40,452),(120,428),(330,440),(470,466),(560,500)]),600),(140,150,150),ang=.1,tone=.35,ink=(70,90,110),hatch=.8,t=.45)
    s.sh('land',np.array([(420,600),(640,500),(1100,450),(1500,700),(1500,1100),(300,1100)]),(120,152,84),ang=-.1,tone=.3,ink=GRN,hatch=.3,out=False,t=.3)
    # patchwork fields
    F=[([(-40,560),(300,520),(640,512),(560,620),(200,668),(-40,690)],(196,190,96),-.1,OCH,.2),([(640,512),(980,470),(1130,446),(960,560),(740,560),(620,600),(560,620)],(142,160,84),-.25,GRN,.35),
       ([(-40,690),(200,668),(560,620),(640,690),(840,740),(880,800),(500,890),(-40,860)],(124,146,80),.05,GRN,.45),([(-40,860),(500,890),(880,800),(820,890),(520,960),(100,975),(-40,960)],(214,186,104),.05,OCH,.15),
       ([(-40,945),(300,960),(620,930),(940,820),(1160,900),(1240,1120),(-40,1120)],(106,132,78),.1,GRN,.55),([(1130,446),(1400,400),(1980,350),(1980,560),(1500,580),(1240,560),(960,560)],(170,178,92),-.15,OCH,.2),
       ([(700,640),(960,545),(1240,560),(1360,680),(1100,780),(930,790),(850,710)],(222,176,96),.35,OCH,.2),([(1240,560),(1500,580),(1980,560),(1980,800),(1600,780),(1360,680)],(132,152,86),.2,GRN,.4),
       ([(930,790),(1100,780),(1360,680),(1600,780),(1980,800),(1980,1120),(1240,1120),(1160,900)],(150,120,112),.3,SEP,.4)]
    for i,(p,c,a,ik,tn) in enumerate(F):
        q=resample(np.vstack([p,p[:1]]),40); q=q+r.normal(0,1.5,q.shape); s.sh('land',q,c,tuple(int(v*.8) for v in c),(0,min(y for _,y in p),0,max(y for _,y in p)),ang=a,tone=tn,ink=ik,hatch=a+.05*i,lw=2.2,t=.3+.03*i)
        M=np.array(p,np.float32); cx,cy=M.mean(0)
        for k in range(26):       # furrows
            f=k/25; x0,y0=M[:,0].min(),M[:,1].min()+(M[:,1].max()-M[:,1].min())*f; xs=np.arange(x0,M[:,0].max(),22); ys=y0+(xs-cx)*math.tan(a)*.8
            ins=np.array([cv2.pointPolygonTest(M,(float(u),float(v)),True)>8 for u,v in zip(xs,ys)])
            idx=np.nonzero(ins)[0]
            if len(idx)>3: s.ln('land',np.c_[xs[idx],ys[idx]],tuple(int(v*(.74 if k%2 else 1.13)) for v in c),2+3*(cy-440)/500,ink=ik,lw=1.2,t=.42+.03*i)
    # hedges and trees along the field edges
    def tree(x,y,h,t,tall=False):
        s.sh('land',ell(x+h*.5,y+2,h*.7,h*.1),(56,72,70),ang=0,tone=0,inkon=False)
        if tall: s.sh('land',curve([(x-h*.13,y),(x-h*.17,y-h*.4),(x,y-h*1.25),(x+h*.16,y-h*.4),(x+h*.12,y)],closed=True),(84,112,70),(30,56,60),(x-h*.15,0,x+h*.16,0),ang=1.5,tone=.35,tone2=.98,ink=GRN,hatch=1.4,lw=2,t=t)
        else:
            s.sh('land',rect(x-h*.05,y-h*.3,x+h*.05,y),(96,66,56),tone=.8,ink=SEP,t=t)
            q=ell(x,y-h*.62,h*.42,h*.4,22); q+=r.normal(0,h*.035,q.shape); s.sh('land',curve(q,3,True),(128,150,70),(44,76,64),(x-h*.4,y-h,x+h*.4,y-h*.2),ang=.8,tone=.2,tone2=.95,ink=GRN,hatch=.8,lw=2,t=t+.02)
    for x,y,h in ((130,664,46),(250,650,52),(400,634,50),(1320,556,50),(1430,570,56),(1560,578,58),(1700,570,60),(1500,770,84),(1640,784,92),(1380,694,70),(250,872,86),(90,866,80)): tree(x,y,h,.6)
    for x,y,h in ((980,540,92),(1024,528,100),(1066,512,96)): tree(x,y,h,.58,True)
    # cottage
    def P(*a): return np.array(a,float)
    s.sh('land',P((1140,452),(1140,356),(1200,300),(1262,356),(1262,456)),(246,234,210),(214,190,178),(1140,0,1262,0),ang=1.5,tone=.04,ink=SEP,hatch=1.4,lw=3,t=.1)
    s.sh('land',P((1262,456),(1262,356),(1440,346),(1440,440)),(206,186,178),(158,136,150),(1262,0,1440,0),ang=.02,tone=.45,ink=SEP,hatch=1.4,lw=3,t=.12)
    s.sh('land',P((1188,296),(1206,288),(1400,282),(1456,350),(1262,364)),(196,84,62),(136,54,58),(1200,0,1450,0),ang=.95,tone=.5,ink=RED,hatch=.95,lw=3,t=.08)
    s.sh('land',P((1128,366),(1196,288),(1210,292),(1146,370)),(150,60,54),ang=-.9,tone=.7,ink=RED,t=.09)
    s.sh('land',P((1352,296),(1352,238),(1388,236),(1388,294)),(190,120,100),(120,76,80),(1352,0,1388,0),ang=1.5,tone=.4,ink=SEP,lw=2.6,t=.1)
    s.sh('land',P((1182,452),(1182,394),(1218,394),(1218,453)),(66,104,110),ang=1.5,tone=.8,ink=GRN,hatch=1.5,t=.14)
    for x,y in ((1300,378),(1380,374)): s.sh('land',P((x,y),(x+34,y-2),(x+34,y+36),(x,y+38)),(92,100,120),ang=1.5,tone=.8,ink=INK,t=.15)
    s.sh('land',P((1188,340),(1212,340),(1212,364),(1188,364)),(92,100,120),ang=1.5,tone=.8,ink=INK,t=.15)
    for i in range(24): x=1140+i*14; s.ln('land',[(x,470-.03*(x-1140)),(x,446-.03*(x-1140))],(240,232,214),4,ink=INK,lw=1.8,t=.2)
    s.ln('land',[(1236,456),(1470,448)],(240,232,214),4,ink=INK,lw=1.8,t=.2)
    # the line: the road home
    p,N,w=road_poly()
    for i in range(0,len(p)-3,3):
        a,b=p[i],p[i+3]; s.sh('line',np.array([a+N[i]*w[i]/2,b+N[i+3]*w[i+3]/2,b-N[i+3]*w[i+3]/2,a-N[i]*w[i]/2]),(244,232,206),tone=.05,ink=RED,hatch=1.,lw=0,out=False,t=.8*i/len(p))
    for sg in (1,-1):
        e=p+N*(w[:,None]/2)*sg
        for k in range(3): s.ln('line',e+N*(k-1)*w[:,None]*.05+r.normal(0,.6,e.shape),(60,50,60),3.2,ink=INK,lw=2.6-.5*k,t=0)
    for i in range(6,len(p)-4,5):
        m=p[i]; s.ln('line',[m+N[i]*w[i]*.3*r.uniform(-1,1),m+N[i]*w[i]*.1+(p[i+3]-m)*r.uniform(.5,1.1)],(180,70,66),2,ink=RED,lw=1.7,t=.8*i/len(p))
    s.path=p; return s
