"""Olive Terrain example film. python3 film.py still <t> <t>... | python3 film.py part <i> <n>"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; from ot import *
FPS=30
LIME,RUST,TEAL,NAVY,RED=(164,190,44),(176,112,70),(30,84,112),(40,42,98),(206,44,58)
PORT=(6.2,-.8); SOL=(-15.6,20.6); KES=(40,0)
# ---------- flags and icons, all made up
def f_tor(d,s): d.rectangle([0,0,s,s],fill=(248,248,240)); d.polygon([(0,s*.62),(s*.34,s*.30),(s*.52,s*.50),(s*.68,s*.36),(s,s*.66),(s,s),(0,s)],fill=(120,150,24)); d.ellipse([s*.60,s*.17,s*.74,s*.31],fill=(226,160,40))
def f_sol(d,s): d.rectangle([0,0,s,s],fill=(24,84,116)); d.rectangle([0,s*.42,s,s*.58],fill=(255,255,255)); d.ellipse([s*.30,s*.30,s*.70,s*.70],fill=(255,255,255)); d.ellipse([s*.38,s*.38,s*.62,s*.62],fill=(232,176,52))
def f_kes(d,s): d.rectangle([0,0,s,s],fill=(168,62,38)); d.polygon([(0,0),(s,0),(0,s)],fill=(250,236,208)); d.ellipse([s*.24,s*.24,s*.48,s*.48],fill=(168,62,38))
def i_team(d,s):
    d.rectangle([0,0,s,s],fill=NAVY)
    for x,y,k in((.30,.40,.8),(.70,.40,.8),(.50,.44,1.)):
        r=.095*k; d.ellipse([s*(x-r-.02),s*(y-r-.02),s*(x+r+.02),s*(y+r+.02)],fill=NAVY); d.rounded_rectangle([s*(x-r*1.75-.02),s*(y+r*1.25-.02),s*(x+r*1.75+.02),s*(y+.36*k)],radius=s*r*1.3,fill=NAVY); d.ellipse([s*(x-r),s*(y-r),s*(x+r),s*(y+r)],fill=(255,255,255)); d.rounded_rectangle([s*(x-r*1.75),s*(y+r*1.25),s*(x+r*1.75),s*(y+.32*k)],radius=s*r*1.3,fill=(255,255,255))
def i_desk(d,s): # a small office block
    d.rectangle([0,0,s,s],fill=(236,178,40)); d.rectangle([s*.32,s*.24,s*.62,s*.78],fill=(34,34,30)); d.rectangle([s*.62,s*.44,s*.76,s*.78],fill=(34,34,30))
    for y in range(4):
        for x in(0,1): d.rectangle([s*(.375+.115*x),s*(.30+.105*y),s*(.435+.115*x),s*(.355+.105*y)],fill=(236,178,40))
def i_plane(d,s):
    d.rectangle([0,0,s,s],fill=(255,255,255)); q=lambda L:[(s*(.5+a*.36),s*(.5+b*.36)) for a,b in L]
    d.polygon(q([(0,-1),(.12,-.78),(.14,-.3),(.95,.22),(.95,.40),(.14,.14),(.10,.62),(.36,.82),(.36,.95),(0,.84),(-.36,.95),(-.36,.82),(-.10,.62),(-.14,.14),(-.95,.40),(-.95,.22),(-.14,-.3),(-.12,-.78)]),fill=TEAL)
def i_mark(d,s): # Nearhall mark: an arch
    d.rectangle([0,0,s,s],fill=NAVY); d.rounded_rectangle([s*.28,s*.26,s*.72,s*1.1],radius=s*.22,fill=(255,255,255)); d.rounded_rectangle([s*.41,s*.44,s*.59,s*1.1],radius=s*.09,fill=NAVY); d.rectangle([0,s*.76,s,s],fill=NAVY)
D={}
def pin(n):
    if n not in D: D[n]=disc({'tor':f_tor,'sol':f_sol,'kes':f_kes,'team':i_team,'desk':i_desk,'plane':i_plane,'mark':i_mark}[n],ring={'tor':(70,88,16),'sol':(255,255,255),'kes':(90,34,22),'desk':(34,34,30),'plane':TEAL}.get(n,(255,255,255)))
    return D[n]
def pop(im,c,n,at,w,t,t0,turn=0.,a=1.):
    k=back(seg(t,t0,t0+.36)); 
    if k>0: decal(im,c,pin(n),at,w*k,turn,a)
def names(im,c,tor=1.,kes=1.,sol=1.,small=1.,ost=1.,gre=1.):
    decal(im,c,label('TORVAY',34,.20,band=(110,132,22),ba=.5),(-.3,4.3),11.2,-36,tor)
    decal(im,c,label('KESTRIA',44,.42,band=(92,54,34),ba=.62),(25.5,2),20.5,64,kes)
    decal(im,c,label('SOLEN',-16,.22),(-21.3,26.2),8.6,-36,sol)
    decal(im,c,label('MIRE ISLES',0,.16,ba=0),(-25,-4),10,18,.85*small); decal(im,c,label('OSTRANE',0,.2),(16,40),12,24,.7*small*ost); decal(im,c,label('GRENNOCK',18,.22),(-19,-35.4),19,-6,.7*small*gre)
def beacon(im,c,t,p=PORT,r=46,a=1.): light(im,c,p[0],p[1],r*(1+.14*np.sin(t*5.2)),(236,40,48),a,(255,236,226))
FC={}
def face(i,crop,cx,cy):
    im=cv2.imread(HERE+f'data/face_{min(int(i),311):04d}.jpg'); w=min(crop,607); h=w*16/9; x=clamp(cx-w/2,0,1920-w); y=clamp(cy-h/2,0,1080-h)
    M=np.float32([[1080/w,0,-x*1080/w],[0,1920/h,-y*1920/h]]); return cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_LANCZOS4).astype(np.float32)
# ---------- scenes. t is seconds from the start of the scene
def s_face1(t):
    if t<1.55: im=face(42+t*30,600,945,540)
    else: im=face(42+t*30,470,925,420)
    caps(im,t,[(0,1.55,'Your company needs\na second office.'),(1.55,9,'So where do\nyou put it?')]); return im
def s_turn(t):
    k=ease(seg(t,.15,4.0)); c=Cam(lerp((4.6,4.6),(5.6,2.4),k),mix(.66,1.5,k)-.012*t,mix(46,30,k),mix(96,8,k)-1.3*t,mix(.0,.04,k)); im=ground(c); names(im,c,1,1,1,0)
    # the shared working day: two lines race across the map
    x=np.linspace(-38,52,120); a=1-seg(t,4.5,5.0)
    for y0,d0 in((9.8,1.75),(-10.4,2.0)):
        e=seg(t,d0,d0+1.5); s=seg(t,d0+1.35,d0+2.9); h=int(ease(e)*119); b=int(ease(s)*119)
        if h>b+1: line(im,c,x[b:h+1],y0-.0042*(x[b:h+1]-3)**2+.05*x[b:h+1],7,(255,255,250),1,glow=16)
    finish(im); caps(im,t,[(0,1.7,'Growing teams keep\npicking Torvay.'),(1.7,9,'It shares a working day\nwith both big markets.')]); return im
def old(c,blur=0):
    c.hit(); im=tex('old').sample(c.mx,c.my,c.foot); y,x=np.mgrid[0:c.h,0:c.w].astype(np.float32); r=np.hypot((x-c.w/2)/c.w,(y-c.h*.44)/c.h)
    # shallow focus and a little colour split at the edges, like a macro photo of paper
    for q,s in((.34,3),(.52,7)):
        b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(c.w//2,c.h//2),interpolation=cv2.INTER_AREA),(0,0),s/2),(c.w,c.h)); a=np.clip((r-q)/.16,0,1)[...,None]; im=im*(1-a)+b*a
    for ch,k in((0,1.0035),(2,.9965)): M=np.float32([[k,0,(1-k)*c.w/2],[0,k,(1-k)*c.h*.44]]); im[...,ch]=cv2.warpAffine(im[...,ch],M,(c.w,c.h),borderMode=cv2.BORDER_REPLICATE)
    return im,r
def s_burst(t):
    c=Cam(lerp((5.4,.6),(6.0,-.4),t/3),mix(.60,.52,out(t/3)),14,-14+t*3.2,.06); im,r=old(c); dk=mix(1,.60,ease(seg(t,0,.5)))
    im*=dk; im*=1-.45*np.clip((r-.25)/.4,0,1)[...,None]
    X,Y,_,_=c.proj(*PORT); X,Y=float(X),float(Y); inn=1500*(1-ease(seg(t,.15,.95))); outr=1500*(1-inout(seg(t,1.35,2.05))); m=np.zeros((c.h,c.w),np.uint8)
    if outr>inn+1 or t<1.35:
        for i in range(30):
            a=(i+.38*np.sin(i*2.4))/30*np.pi*2+.04; p=[(int((X+np.cos(a)*q)*16),int((Y+np.sin(a)*q)*16)) for q in(min(inn,1500),max(outr,1) if t>=1.35 else 1500)]; cv2.line(m,p[0],p[1],255,3,cv2.LINE_AA,4)
    ml=m.astype(np.float32)/255; g=cv2.resize(cv2.GaussianBlur(cv2.resize(ml,(270,480),interpolation=cv2.INTER_AREA),(0,0),4),(c.w,c.h)); im+=(np.array([196,236,255],np.float32)-im)*np.clip(ml*.80+g*.45,0,1)[...,None]
    y,x=np.mgrid[0:c.h,0:c.w].astype(np.float32); d=np.hypot(x-X,y-Y); k=seg(t,.7,1.1)+1.2*np.exp(-((t-2.05)/.16)**2); ha=np.exp(-(d/230)**1.1)*.62*min(k,1.5)+np.clip((13+14*np.exp(-((t-2.08)/.18)**2)-d)/3+.5,0,1)*seg(t,.85,1.0); im+=(np.array([236,250,255],np.float32)-im)*np.clip(ha,0,1)[...,None]
    caps(im,t,[(0,1.5,"It's not a new idea."),(1.5,9,'Traders worked it out\nin the 1880s.')]); return im
LHP={}
def cut(): # lighthouse as a black and white halftone cut-out
    if 'l' not in LHP:
        a=cv2.imread(HERE+'data/lh.png',-1).astype(np.float32); a=a[:1130]; g=a[...,1]/255; al=a[...,3]/255; h,w=g.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.default_rng(3)
        th=np.radians(38); u,v=(xx*np.cos(th)+yy*np.sin(th))/4.6,(-xx*np.sin(th)+yy*np.cos(th))/4.6; ht=(np.sin(u*np.pi)*np.sin(v*np.pi)+1)/2
        g=np.clip((g-.42)*1.75+.5,0,1); n=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),1.2)*.9; q=np.clip((g+(ht-.5)*.55+n*.12-.5)*4+.5,0,1); q=.86*q+.14*g
        fade=np.clip((h-60-yy+cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),14)*900)/14,0,1); o=np.zeros((h,w,4),np.float32); o[...,:3]=(q[...,None]*np.array([226,238,240])+(1-q[...,None])*np.array([20,20,22])); o[...,3]=al*fade; LHP['l']=o
        s=520; im=Image.new('RGBA',(s*2,s*2),(24,24,26,0)); d=ImageDraw.Draw(im); C=s
        d.ellipse([10,10,s*2-10,s*2-10],fill=(24,24,26,255)); d.ellipse([34,34,s*2-34,s*2-34],fill=(236,232,220,255))
        for i in range(72): a=i*np.pi/36; r0,r1=s-60,s-(110 if i%6 else 150); d.line([C+np.cos(a)*r0,C+np.sin(a)*r0,C+np.cos(a)*r1,C+np.sin(a)*r1],fill=(24,24,26,255),width=6 if i%6 else 12)
        for L,off in((230,45),(340,0)):
            for i in range(4):
                a=np.radians(i*90+off); p=lambda rr,q:(C+np.cos(a+q)*rr,C+np.sin(a+q)*rr); d.polygon([p(L,0),p(62,np.pi/4),(C,C)],fill=(24,24,26,255)); d.polygon([p(L,0),p(62,-np.pi/4),(C,C)],fill=(120,118,112,255)); 
        LHP['c']=rgba(im.resize((s,s),Image.LANCZOS))
    return LHP['l'],LHP['c']
def paste(im,p,x,y,w,a=1.,rot=0.):
    h0,w0=p.shape[:2]; k=w/w0; M=cv2.getRotationMatrix2D((w0/2,h0/2),rot,k); M[0,2]+=x-w0/2; M[1,2]+=y-h0/2; q=p.copy(); q[...,:3]*=q[...,3:]
    if k<.6: q=cv2.GaussianBlur(q,(0,0),.35/k)
    o=cv2.warpAffine(q,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR); im*=1-o[...,3:]*a; im+=o[...,:3]*a
def s_harbour(t):
    c=Cam(lerp((6.6,2.6),(5.4,2.0),t/2.6),.44,10,-40-t*2.4,0); im,r=old(c); im*=1-.30*np.clip((r-.30)/.4,0,1)[...,None]; L,C=cut()
    # soft shadow, then the cut-out, drifting a touch slower than the chart
    sh=L.copy(); sh[...,:3]=26; sh[...,3]=cv2.GaussianBlur(sh[...,3],(0,0),16)*.42; x,y=700-t*9,960+t*5; paste(im,sh,x+26,y+30,900); paste(im,L,x,y,900)
    # brass compass on a swinging dotted lead
    k=back(seg(t,.35,.75)); X,Y=250+t*13,560+t*10; px_,py_=300,870
    if k>0:
        ph=np.sin(t*2.2)*46; tt=np.linspace(0,1,15)*out(seg(t,.55,1.0)); qx=(1-tt)**2*X+2*(1-tt)*tt*(X+ph)+tt**2*px_; qy=(1-tt)**2*(Y+120)+2*(1-tt)*tt*(Y+230)+tt**2*py_
        for a,b in zip(qx,qy): cv2.circle(im,(int(a*16),int(b*16)),4*16,(24,24,26),-1,cv2.LINE_AA,4)
        if t>.95: cv2.circle(im,(int(px_*16),int(py_*16)),12*16,(24,24,26),-1,cv2.LINE_AA,4)
        s2=C.copy(); s2[...,:3]=26; s2[...,3]=cv2.GaussianBlur(s2[...,3],(0,0),12)*.4; paste(im,s2,X+18,Y+24,252*k); paste(im,C,X,Y,252*k,1,-8*np.sin(t*1.7))
    caps(im,t,[(0,1.3,'One safe harbour,'),(1.3,9,'halfway to everywhere.')]); return im
RT=np.linspace(0,1,160); RX=(1-RT)**2*SOL[0]+2*(1-RT)*RT*(-1)+RT**2*PORT[0]; RY=(1-RT)**2*SOL[1]+2*(1-RT)*RT*(17)+RT**2*PORT[1]
def s_fly(t):
    k=ease(seg(t,.35,4.0)); j=int(k*159); c=Cam(lerp((-18.5,21.5),(3.2,.4),k),mix(.86,.84,k)+.16*np.sin(k*np.pi),mix(44,36,k),mix(-22,18,k)+1.3*t,mix(.02,.05,k)); im=ground(c); names(im,c,1,1,1,1)
    pop(im,c,'sol',(-18.2,20.4),2.6,t,.1,0)
    if j>1: line(im,c,RX[:j+1],RY[:j+1],6,(255,252,240),1,glow=9,dash=(.46,.30))
    a=np.degrees(np.arctan2(RY[min(j+2,159)]-RY[max(j-2,0)],RX[min(j+2,159)]-RX[max(j-2,0)]))-90
    p=back(seg(t,.3,.6)); decal(im,c,pin('plane'),(RX[j],RY[j]),2.5*p*(1-seg(t,4.1,4.3)),a)
    if t>4.0: beacon(im,c,t,a=seg(t,4.0,4.2))
    finish(im); caps(im,t,[(0,1.7,'Say home is Solen.'),(1.7,3.4,'Your new office is'),(3.4,9,'one short flight away.')]); return im
TG={}
def s_pins(t):
    k=ease(seg(t,2.25,4.85)); c=Cam(lerp((4.0,-1.5),(20.5,.8),k),mix(.46,1.36,k)+.012*t,mix(40,26,k),mix(-20,52,k)+1.3*t,mix(.02,.06,k)); im=ground(c)
    cn=ease(seg(t,2.35,4.3)); cone(im,c,PORT,-17,27,mix(1,36,cn),(48,48,112),.72*seg(t,2.35,2.6),mix(2,7,cn)); names(im,c,1-seg(t,.0,.3)*(1-seg(k,.35,.8)),1,1,1)
    beacon(im,c,t,r=mix(64,44,k))
    # name bar, wiped out of the light, letters flicker on; then the new name covers the old
    w=out(seg(t,.12,.5)); s=seg(t,.2,.62); o=(PORT[0]-.42,PORT[1]+.10); n1=int(w*20); 
    decal(im,c,tag('PORT ELLERY',RED,round(s,2),round(w,2),4),o,3.9,-8,(1-seg(t,1.72,1.82)) if w>0 else 0,(1,.5))
    w2=out(seg(t,1.35,1.75)); s2=seg(t,1.45,1.9)
    if w2>0: decal(im,c,tag('YOUR SECOND OFFICE',NAVY,round(s2,2),round(w2,2),6),(o[0]+.02,o[1]),6.0,-8,1,(1,.5))
    pop(im,c,'desk',(PORT[0]-1.5,PORT[1]+1.5),1.6,t,.6,-8); pop(im,c,'team',(PORT[0]-1.3,PORT[1]-1.35),1.6,t,1.6,-8); pop(im,c,'tor',(PORT[0]-3.4,PORT[1]+3.3),1.8,t,1.1,-8,1-seg(k,.1,.3)); pop(im,c,'kes',(20.5,8.5),4.4,t,3.75,54)
    finish(im); caps(im,t,[(0,1.35,'Rent six desks\nin Port Ellery,'),(1.35,2.9,'send a small team,'),(2.9,9,'and all of Kestria\nis in reach.')]); return im
_r=np.random.default_rng(11); _id=np.load(HERE+'data/world_id.npy',mmap_mode='r'); LT=[]
while len(LT)<74:
    x,y=_r.uniform(-34,58),_r.uniform(-34,36); i=_id[int((75-y)/150*len(_id)),int((x+75)/150*len(_id))]; 
    if i in(1,2,3) and np.hypot(x-PORT[0],y-PORT[1])<44 and all(np.hypot(x-a,y-b)>2.6 for a,b,_ in LT): LT.append((x,y,i))
LT.sort(key=lambda p:np.hypot(p[0]-PORT[0],p[1]-PORT[1]))
def s_globe(t):
    k=ease(seg(t,-.55,2.7)); c=Cam(lerp((-4,-66),(9,.5),k),mix(1.75,2.35,k)-.22*ease(seg(t,2.9,5.4)),0,mix(-16,6,k)+ease(seg(t,2.7,5.4))*8,mix(-.30,.03,k)); im=ground(c); names(im,c,1,1,1,1,1-seg(t,1.8,2.4),0)
    e=ease(seg(t,1.9,4.2)); R_=44*e
    if e>0:
        d=np.hypot(c.mx-PORT[0],c.my-PORT[1]); m=np.clip((R_-d)/np.maximum(c.foot,1e-4)+.5,0,1)*c.ok; h=((c.mx*.8+c.my*.6)%1.15<.30)*np.clip(1.2-c.foot*6,0,1); im+=(np.array([70,150,130],np.float32)-im)*(m*(.10+.20*h))[...,None]
        a=np.linspace(0,2*np.pi,200); line(im,c,PORT[0]+R_*np.cos(a),PORT[1]+R_*np.sin(a),5,(255,238,214),1,glow=7,dash=(1.5,.95),off=0)
        for x,y,i in LT:
            r=np.hypot(x-PORT[0],y-PORT[1]); q=clamp((R_-r)/5); light(im,c,x,y,15*back(q) if q>0 else 0.1,(150,255,120),q)
        beacon(im,c,t,r=24)
    finish(im,.42); caps(im,t,[(0,1.9,'Now zoom out.'),(1.9,3.7,'Every light is a customer'),(3.7,9,'your new team can call\nbefore lunch.')]); return im
def s_face2(t):
    im=face(163+t*30,520,935,470) if t<1.25 else face(208+(t-1.25)*30,607,945,540)
    caps(im,t,[(0,1.25,"Don't pick\nthe biggest place."),(1.25,9,'Pick the best placed.')]); return im
def s_end(t):
    k=out(seg(t,-.4,3.0)); c=Cam((-3.6,-10.2),mix(.86,.72,k),24,mix(-8,0,k),.0); im=ground(c); names(im,c,1,1,1,0); beacon(im,c,t,r=34)
    p=back(seg(t,.35,.75)); decal(im,c,pin('mark'),(-3.6,-11.2),3.2*p,0); decal(im,c,label('NEARHALL',22,.16),(-3.6,-14.6),12.4,0,seg(t,.6,.9)); w=out(seg(t,1.0,1.4)); decal(im,c,tag('FIND YOUR SECOND OFFICE',NAVY,round(seg(t,1.1,1.6),2),round(w,2),9),(1.6,-17.0),10.4,0,1 if w>0 else 0,(1,.5)); finish(im); return im
SC=[('face1',s_face1,3.0),('fly',s_fly,4.8),('pins',s_pins,5.4),('turn',s_turn,5.0),('burst',s_burst,3.0),('harbour',s_harbour,2.6),('globe',s_globe,5.6),('face2',s_face2,2.4),('end',s_end,3.2)]
def frame(n):
    for nm,f,d in SC:
        m=round(d*FPS)
        if n<m: return np.clip(f(n/FPS),0,255).astype(np.uint8)
        n-=m
TOT=sum(round(d*FPS) for _,_,d in SC)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            nm,t=a.split('@'); f=dict((x[0],x[1]) for x in SC)[nm]; cv2.imwrite(HERE+f'z/st-{nm}-{t}.jpg',np.clip(f(float(t)),0,255).astype(np.uint8))
    elif sys.argv[1]=='part':
        i,n=int(sys.argv[2]),int(sys.argv[3]); only=sys.argv[4].split(',') if len(sys.argv)>4 else None; L=[]; a=0
        for nm,_,d in SC:
            m=round(d*FPS); L+=[x for x in range(a,a+m) if not only or nm in only]; a+=m
        for x in L[i::n]: cv2.imwrite(HERE+f'fr/{x:05d}.jpg',frame(x),[cv2.IMWRITE_JPEG_QUALITY,97])
    else: print(TOT,TOT/FPS)
