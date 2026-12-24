"""wall: three columns of tiny feature lines slide past each other. A light finds one line, the rest go dark and it grows into the headline."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lit import *
DUR=116/30; LH=58; SIZE=30; STOP=1.55; SPEED=330; COLX=(-600,0,600); PICK='IT REMEMBERS'
A='''SPLIT THE BILL FROM A PHOTO|READ ME THE LAST PAGE|BOOK THE SAME TABLE AGAIN|QUIET UNTIL THE FILM ENDS|WHO SENT THE RED JACKET LINK|TURN THIS INTO A LIST|WHICH TRAIN GETS ME THERE FIRST|SAVE EVERY RECEIPT IN MAY|START THE KETTLE AT SEVEN|SWAP THE TWO MEETINGS|WHAT IS THIS PLANT|SEND MUM THE GOOD PHOTOS|HOW LONG IS THE QUEUE|FIND THE LEASE|SLOWER, PLEASE|CALL ME A CAR FOR FOUR|TRANSLATE THE MENU|DIM THE HALL|TRACK MY RUN|REPLY WITH A MAYBE'''.split('|')
B='''MOVE MY DENTIST TO FRIDAY|SHARE THE SPARE KEY CODE|PLAY SOMETHING FOR RAIN|WHERE DID I PARK|SUM UP THE GROUP CHAT|CHECK IF THE SHOP IS OPEN|PACK FOR THREE COLD DAYS|MAKE THIS SOUND KINDER|ORDER THE USUAL|WAKE ME BEFORE THE STORM|SHOW ME LAST SPRING|FILL IN THE BORING FORM|MUTE THE BLUE ONE|NAME THAT SONG|TIDY MY SCREENSHOTS|WARN ME IF IT SLIPS|PAY THE WINDOW CLEANER|HOLD MY PLACE|FIX THE TYPO I JUST SENT|COMPARE THESE TWO'''.split('|')
C='''SET A TIMER FOR EACH PAN|KEEP THIS BETWEEN US|DRAFT IT IN MY WORDS|TELL THEM I AM LATE|COUNT THE CHAIRS|PUT IT ON THE BIG SCREEN|FIND A QUIETER ROUTE|WHAT DID WE AGREE|PRINT THE TICKETS|RENEW THE PARKING PERMIT|EXPLAIN THIS CHART|ADD OAT MILK|SKIP TO THE RECIPE|LOCK THE BACK DOOR|HOW DO I SAY THANK YOU|FIND A GIFT UNDER THIRTY|START WHERE I STOPPED|OPEN THE BLINDS|MAKE ROOM ON MY PHONE|ASK AGAIN TOMORROW'''.split('|')
P=[[words([s],size=SIZE,track=.045) for s in col] for col in(A,B,C)]; big=words([PICK],size=300,track=.02); sm=words([PICK],size=SIZE,track=.045)
BW=big.computeTightBounds().width(); SMW=sm.computeTightBounds().width(); N=len(A)
def scroll(t): x=min(t,STOP)/STOP; return SPEED*STOP*(.55*(1-(1-x)**2)+.0)
def render(t):
    off=scroll(t)-scroll(STOP); g=io(1.72,2.3,t,3.2); drop=ss(1.62,1.95,t)
    sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(skia.ColorBLACK); p=skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)
    for k in range(3):
        d=(-1 if k==1 else 1)*(1 if k!=2 else .72)
        for i in range(-11,12):
            if k==1 and i==0: continue
            y=H/2+i*LH-d*off*-1+(1 if i>0 else -1)*drop*60
            j=(i+(10 if k==1 else 7+k*3))%N
            c.save(); c.translate(W/2+COLX[k],y); c.drawPath(P[k][j],p); c.restore()
        # rows that scroll in from outside the frame
        for i in list(range(-24,-11))+list(range(12,25)):
            y=H/2+i*LH+d*off
            if -LH<y<H+LH: c.save(); c.translate(W/2+COLX[k],y); c.drawPath(P[k][(i+(10 if k==1 else 7+k*3))%N],p); c.restore()
    M=sf.toarray()[:,:,0].astype(np.float32)/255
    e=io(0,STOP,t,1.7); lx=lerp(150,W/2,e); ly=lerp(200,H/2,e)+90*math.sin(e*math.pi)
    rx=lerp(430,330,e); pool=np.exp(-((X-lx)/rx)**2-((Y-ly)/(rx*.62))**2)
    v=M*(.13+1.05*pool)*(1-drop)*ss(0,.12,t)
    if g<=0:
        sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(skia.ColorBLACK); c.translate(W/2,H/2-off); c.drawPath(sm,p)
        S=sf.toarray()[:,:,0].astype(np.float32)/255; v=v+S*(.13+1.05*pool+.35*ss(1.3,1.6,t))*ss(0,.12,t)
    b=cv2.GaussianBlur(cv2.resize(v,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
    # a faint haze shows where the light is
    hz=.030*pool*(1-drop)
    a=np.dstack([v+b*.62+hz*.85,v+b*.66+hz*.95,v+b*.80+hz*1.25])
    if g>0:
        s0=SMW/BW; s1=1560/BW; u=clamp((t-2.3)/(DUR-2.3)); s=math.exp(lerp(math.log(s0),math.log(s1),g))*lerp(1,.9,u**.9 if t>2.3 else 0)
        w=BW*s; l=lerp(-.40,.40,io(2.0,3.65,t,1.5)); fd=1-ss(DUR-.14,DUR,t)
        L=lit(big,s,W/2,H/2,W/2+l*w,H/2+12,max(200,w*.22),max(60,300*s*1.0),lerp(.6,1,g),edge=.9*math.sin(math.pi*g)**2,base=.15,rays=1,fade=fd,rimk=clamp(s*300/170))
        S=raster(big,s,W/2,H/2)[...,None]*1.3; k=ss(.02,.8,g); a=a+S*(1-k)+L*k
    return tone(a)
if __name__=='__main__': run(render,DUR,sys.argv)
