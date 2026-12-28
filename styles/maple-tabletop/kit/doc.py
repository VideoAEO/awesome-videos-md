from mt import *; import ink; from PIL import Image,ImageDraw,ImageFont
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',28)))
Q=250; W,H=int(7.4*Q),int(9.6*Q)
def F(s,w=400,o=12):
    f=ImageFont.truetype(D+'/serif.ttf',s); f.set_variation_by_axes([w,o]); return f
BODY=["Ask a shopper what a candle costs to make and most will","guess the wax. The wax is the cheap part. In our survey of","forty small makers, wax and a jar came to about six dollars","for a candle that sells at twenty-four."]
B2=["The bigger number sits on the other side of the counter.","For every candle it sells, a shop keeps about half of the","price on the shelf, and it keeps it whether the candle took","ten minutes to pour or an hour. That half pays for the","window, the lights and the person who wraps it."]
B3=["What is left has to cover the maker's own time. Most of the","makers we spoke to had never written that number down. The","ones who had were surprised by it, and nine of them raised","their prices within the month."]
im=Image.new('RGB',(W,H),(243,244,235)); d=ImageDraw.Draw(im); X=int(.95*Q); K=(38,36,34)
d.text((X,150),'THE POURING ROOM',font=F(52,700),fill=(150,40,40)); d.text((W-X,150),'Issue 14',font=F(46),fill=(110,106,100),anchor='ra'); d.line([X,232,W-X,232],fill=K,width=4)
d.text((X,300),'Who keeps the money',font=F(118,700,40),fill=K); d.text((X,430),'when a candle sells?',font=F(118,700,40),fill=K); d.text((X,600),'A survey of forty small candle makers',font=F(56),fill=(90,86,82))
y=745; LY={}
for blk,hd in((BODY,None),(B2,'The shelf is the expensive part'),(B3,'Then there is the clock')):
    if hd: d.text((X,y),hd,font=F(66,700),fill=K); y+=104
    for l in blk: d.text((X,y),l,font=F(51),fill=K); LY[l]=y; y+=82
    y+=52
f=F(51); a=X+d.textlength("For every candle it sells, ",font=f); l1,l2=B2[1],B2[2]; e1=X+d.textlength(l1,font=f); e2=X+d.textlength("price on the shelf,",font=f)
I=ink.Ink(); h1,h2=LY[l1]+35,LY[l2]+35
T1=1.62; I.add([np.array([[a-8,h1],[e1+10,h1]])],ink.YEL,64,T1,(e1-a)/1.15); I.add([np.array([[X-10,h2],[e2+6,h2]])],ink.YEL,64,T1+1.15+.34,(e2-X)/.8); END=I.end
WORDS=" ".join(BODY+B3+B2).split()
def plain(seed):                                 # the loose pages underneath, set in the same type
    p=Image.new('RGB',(W,H),(240,241,232)); q=ImageDraw.Draw(p); r=np.random.default_rng(seed); yy=200; n=int(r.integers(0,30)); q.text((X,yy),['Forty makers, one table','How we asked'][seed%2],font=F(84,700,30),fill=K); yy+=170
    while yy<H-260:
        l=''
        while q.textlength(l,font=F(51))<W-2*X-150: l+=WORDS[n%len(WORDS)]+' '; n+=1
        if r.random()<.14: l=l[:len(l)//2]
        q.text((X,yy),l,font=F(51),fill=K); yy+=82+(60 if len(l)<34 else 0)
    return p
s1=paper('s1',7.4,9.6,plain(1),curl=.03,seed=5); s2=paper('s2',7.4,9.6,plain(2),curl=.03,seed=6); pg=paper('page',7.4,9.6,im,curl=.06,seed=9); hl=pen('hl','hl')
C0=(960,560); A=math.radians(1.4)
def pos(x,y): u,v=(x-W/2)*100/Q,(y-H/2)*100/Q; return C0[0]+u*math.cos(A)+v*math.sin(A),C0[1]+v*math.cos(A)-u*math.sin(A)
TX=pos(W/2+40,(h1+h2)/2+20); Z1=30/2.05
def pose(t):
    place(s1,t,-.02,(700,-900),(800,600),.42,-20,-9,.5); place(s2,t,.18,(1500,1900),(1130,590),.42,24,8,.5); s2.location.z+=.06; place(pg,t,.42,(1010,1900),C0,.46,-9,1.4,.6); pg.location.z+=.13
    k=io((t-1.0)/.46); k=1-(1-k)**1.4; c=S.camera; z=30+(Z1-30)*k; tx,ty=P(*TX)[:2]; m=(1/z-1/30)/(1/Z1-1/30) if z!=30 else 0; c.location=(tx*m,ty*m,z)
    q=I.tip(min(max(t,T1),END-.001)) or (a,h1,0); x,yy=pos(q[0],q[1]+6); h=.19+q[2]*.35
    if t<T1: g=ease((t-T1+.34)/.34); x,yy,h=1500+(x-1500)*g,1500+(yy-1500)*g,h+(1-g)*.8
    if t>END: g=io((t-END-.08)/.4); x,yy,h=x+(1550-x)*g,yy+(1350-yy)*g,h+g*.9
    hold(hl,x,yy,h,48,-66)
def tex(t,dry=False):
    if dry: return sum(min(1,max(0,(t-s[4])/(s[5]-s[4]))) for s in I.S)
    pic('page',I.draw(im,t,mult=True))
def ib(t):
    q=I.tip(t)
    if q is None: return [0,0,0,0]
    x,yy=pos(q[0],q[1]); c=S.camera.location; k=30/Z1; tx,ty=TX; x,yy=960+(x-tx)*k,540+(yy-ty)*k; return [x-90,yy-60,x+60,yy+60]
if __name__=='__main__': print('PROG dur',END+1); run('doc',round(END+1.0,2),pose,[s1,s2,pg,hl],tex,ib)
