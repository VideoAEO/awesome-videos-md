from mt import *; import ink; from PIL import Image,ImageDraw
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',28)))
Q=110; W,H=1430,880                                # page 13 x 8 units
CX,TOP,BOT,HW=715,250,790,165; LID=34; UH=(BOT-TOP-LID)/8      # the candle drawing: a wax lid, then 8 coins tall
base=Image.new('RGB',(W*2,H*2),(243,244,235)); d=ImageDraw.Draw(base)
def rr(b,r,**k): d.rounded_rectangle([v*2 for v in b],r*2,**k)
rr((CX-HW,TOP-8,CX+HW,BOT),34,fill=(94,176,196),outline=(28,60,72),width=9); rr((CX-HW,TOP-8,CX+HW,TOP+34),16,fill=(247,232,200),outline=(28,60,72),width=9)
d.line([CX*2,(TOP-8)*2,CX*2+3,(TOP-42)*2],fill=(40,30,26),width=9); d.ellipse([(CX-13)*2,(TOP-94)*2,(CX+13)*2,(TOP-40)*2],fill=(250,176,52),outline=(28,60,72),width=7)
base=base.resize((W,H),Image.LANCZOS)
B=ink.Ink(); L=ink; V=2150
y=[BOT-UH*4,BOT-UH*6,BOT-UH*7]                      # shop 4 coins, jar + wax 2, time 1, profit 1
t=B.add(L.text('$24',95,150,150,.03),L.BLACK,13,.62,V*1.5); t=B.add(L.line((88,182),(330,176),bow=4),L.BLACK,11,t,V*1.6)
for j,v in enumerate(y): t=B.add(L.line(*[(CX-HW+4,v),(CX+HW-4,v-3)][::1 if j%2==0 else -1]),L.BLACK,10,t,V*1.7)
for i in range(9):
    a=CX-HW+14+i*36; o=a+110-(CX+HW-10); h=[(a,BOT-14),(min(a+110,CX+HW-10),y[0]+16+max(0,o)*1.8)]
    t=B.add(L.line(*(h if i%2==0 else h[::-1]),bow=2),L.BLACK,9,t,V*2.6)      # up, down, up: the pen never jumps back
LB=[('PROFIT',945,268,(CX+HW+8,TOP+LID+UH*.5),(935,250)),('JAR + WAX',960,472,(CX+HW+8,TOP+LID+UH*3),(950,448)),('TIME',300,372,(CX-HW-8,TOP+LID+UH*1.5),(485,352)),('THE SHOP',150,655,(CX-HW-8,BOT-UH*2),(492,635))]
for s,x,yy,a,b in LB:
    t=B.add(L.line(a,b),L.BLACK,8,t,V*2); t=B.add(L.text(s,x,yy,86,.02,seed=5),L.BLACK,10.5,t,V*1.75)
TB=t+.12; t=TB+.36
for s,x,yy in(('$12',240,755),('$3',385,470),('$6',960,572),('$3',1262,268)): t=B.add(L.text(s,x,yy,100,.02),L.RED,11.5,t,V*1.5)
t=B.add(L.arc(1318,236,84,64,-150,225),L.RED,9,t,V*1.6); END=t
pg=paper('page',W/Q,H/Q,base,curl=.05,seed=4); bk,rd=pen('bk'),pen('rd','#C8142C')
OX,OY=960,548; SCL=100/Q; RT=math.radians(-1.2)
def pos(x,y): u,v=(x-W/2)*SCL,(y-H/2)*SCL; return OX+u*math.cos(RT)+v*math.sin(-RT)*-1*-1*0+v*math.sin(RT)*-1,OY+v*math.cos(RT)-u*math.sin(RT)*1
def stay(o,t,t0,t1,frm,to,turn):
    q=B.tip(min(max(t,t0+.0001),t1-.0001)) or None
    if q is None: q=(*B.S[0][0][0],0)
    x,y=pos(q[0],q[1]); h=.03+q[2]*.5; k=1
    if t<t0: k=ease((t-t0+.42)/.42); x,y,h=frm[0]+(x-frm[0])*k,frm[1]+(y-frm[1])*k,h+(1-k)*1.2
    if t>t1: k=io((t-t1)/.45); x,y,h=x+(to[0]-x)*k,y+(to[1]-y)*k,h+k*1.2
    hold(o,x,y,h,56,turn+4*math.sin(x/190))
t0=B.S[0][4]; tr=[a for a in B.S if a[2]==L.RED][0][4]
def pose(t):
    place(pg,t,.02,(960,1500),(OX,OY),.45,4,-1.2,.4)
    stay(bk,t,t0,TB-.13,(1500,1500),(2300,1500),-50); stay(rd,t,tr,END,(2300,900),(2300,1500),-48)
memo={}
def tex(t,dry=False):
    if dry: return sum(min(1,max(0,(t-a[4])/(a[5]-a[4]))) for a in B.S)
    pic('page',B.draw(base,t))
def ib(t):
    q=B.tip(t); q2=B.tip(t-.06) or q
    if q is None: return [0,0,0,0]
    a,b=pos(*q[:2]),pos(*q2[:2]); return [min(a[0],b[0])-46,min(a[1],b[1])-46,max(a[0],b[0])+46,max(a[1],b[1])+46]
DUR=round(END+.95,2)
if __name__=='__main__': print('PROG dur',DUR,'black ends',round(TB,2)); run('marker',DUR,pose,[pg,bk,rd],tex,ib)
