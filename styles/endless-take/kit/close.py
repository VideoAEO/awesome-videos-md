"""Last scenes: bricks become the tiles of an app window, the tiles become city lights, the logo. python tools/close.py first last step out"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from words import *; import planet as pl, math
FPS=24; W,H=1280,720; rg=np.random.default_rng(11)
T_IN,T_SET,T_CLICK,T_OUT=26.95,27.75,30.35,31.15      # film seconds
INK=(22,26,34); MUT=(120,128,142); COL=[(226,237,246),(178,211,240),(255,205,120),(247,140,62),(222,60,40)]
WX,WY,WW,WH=190,92,900,536; GX,GY,CW,CH=WX+232,WY+150,33,30; NC,NR=14,10
u=np.arange(NC)[None]; v=np.arange(NR)[:,None]
risk=np.exp(-((u-8.3)/2.6)**2-((v-3.6)/1.5)**2)*1.25+np.exp(-((u-10.2)/1.8)**2-((v-7.4)/.9)**2)*1.0+.14*np.sin(u*1.3+v*2.1)+.1; LV=np.digitize(risk,[.16,.38,.68,.95])
def rr(d,x,y,w,h,r,c,**k): d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),r*S,fill=c,**k)
def tx(d,x,y,s,sz,c=INK,w='Medium',a='lm'): d.text((x*S,y*S),s,font=font(sz*S,w),fill=c,anchor=a)
def mark(d,x,y,r,c,k=S):
    # our logo: three wind lines bending round a point
    for i,(q,sp) in enumerate(((1.,200),(.66,215),(.32,235))): R=r*q; d.arc(((x-R)*k,(y-R)*k,(x+R)*k,(y+R)*k),-150+i*38,-150+i*38+sp,fill=c,width=int(max(r*.17*k,1)))
@lru_cache(None)
def window(done):
    L=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); rr(d,WX,WY+18,WW,WH,20,(40,60,90,60)); L=L.filter(ImageFilter.GaussianBlur(26*S)); d=ImageDraw.Draw(L)
    rr(d,WX,WY,WW,WH,20,(255,255,255,255)); rr(d,WX,WY,196,WH,20,(245,247,250,255)); d.rectangle(((WX+170)*S,WY*S,(WX+196)*S,(WY+WH)*S),fill=(245,247,250,255))
    mark(d,WX+36,WY+40,11,INK); tx(d,WX+56,WY+40,'Solvane',17,w='SemiBold')
    for i,s in enumerate(('Tonight','Turbines','Crew','History')):
        if i==0: rr(d,WX+16,WY+82,164,36,10,(228,234,243,255))
        tx(d,WX+32,WY+100+i*42,s,15,INK if i==0 else MUT)
    tx(d,WX+232,WY+44,'Ice risk tonight',24,w='SemiBold'); tx(d,WX+232,WY+76,'Fjord ridge, 10 turbines',15,MUT,'Regular')
    for c in range(0,NC,2): tx(d,GX+c*CW+CW/2,GY-18,f'{(17+c)%24:02d}',12,MUT,'Regular','mm')
    for r in range(NR): tx(d,GX-12,GY+r*CH+CH/2,f'T{r+1}',12,MUT,'Regular','rm')
    x=GX+NC*CW+24; tx(d,WX+232,WY+484,'Low',12,MUT,'Regular'); [rr(d,WX+266+i*26,WY+476,22,16,5,(*c,255)) for i,c in enumerate(COL)]; tx(d,WX+402,WY+484,'High',12,MUT,'Regular')
    return L
@lru_cache(None)
def card(done):
    L=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); x,y=WX+716,WY+132; rr(d,x,y,160,318,16,(247,249,252,255)); tx(d,x+16,y+28,'Plan',17,w='SemiBold')
    for i,(a,b) in enumerate((('T4','heat 01:00'),('T5','heat 01:30'),('T8','pause 03:00'))): rr(d,x+12,y+52+i*58,136,48,10,(255,255,255,255)); rr(d,x+20,y+64+i*58,30,24,7,(*COL[4-i%2],255)); tx(d,x+35,y+76+i*58,a,13,(255,255,255),'SemiBold','mm'); tx(d,x+58,y+76+i*58,b,13,INK)
    if done: rr(d,x+12,y+256,136,44,22,(24,150,92,255)); tx(d,x+80,y+278,'Crew told',15,(255,255,255),'SemiBold','mm')
    else: rr(d,x+12,y+256,136,44,22,(*INK,255)); tx(d,x+80,y+278,'Send plan',15,(255,255,255),'SemiBold','mm')
    return L
BTN=(WX+716+80,WY+132+278)
@lru_cache(None)
def small(L_id,done): return (window if L_id=='w' else card)(done)
CUR=[(0,0),(0,17),(4.2,13.2),(7,19.6),(9.8,18.4),(7.1,12.2),(12.4,12.2)]
cells=[(r,c) for r in range(NR) for c in range(NC)]; N=len(cells)
ang=rg.uniform(0,6.283,N); rad=rg.uniform(.25,1.,N)**.6; dl=rg.uniform(0,.28,N); spin=rg.uniform(-5,5,N); zz=rg.uniform(.25,1.0,N); BR=[(204,40,36),(244,190,30),(250,250,250)]
bc=rg.integers(0,2,N); lx=rg.uniform(250,1015,N); hgt=rg.random(N)
def limb(x): return 904-math.sqrt(486**2-(x-632)**2)     # where the planet edge sits in the last shot
def view(t):
    """camera on the window: a slow push toward the button, then a pull-out"""
    p=ss(28.3,30.2,t); z=1.0+.02*(t-27.7)+.20*p; cx=640+(BTN[0]-640)*.42*p; cy=360+(BTN[1]-360)*.30*p
    o=eio((t-T_OUT)/1.0); z*=1-.45*o; return z,cx*(1-o)+640*o,cy*(1-o)+360*o
def draw(bg,t):
    """bg: uint8 rgb. Adds window, tiles and cursor."""
    out=ss(T_OUT,T_OUT+.45,t); z,cx,cy=view(t); wa=ss(27.35,27.85,t)*(1-out); done=t>T_CLICK
    M=np.float32([[z/S,0,W/2-cx*z],[0,z/S,H/2-cy*z]]); L=Image.new('RGBA',(W,H))
    im=bg
    def put(im,lay,a,dy=0,sc=1.):
        if a<=.003: return im
        m=M.copy(); m[1,2]+=dy; q=cv2.warpAffine(np.asarray(lay),m,(W,H),flags=cv2.INTER_AREA if z<1.4 else cv2.INTER_LINEAR); al=q[...,3:].astype(np.float32)/255*a; return (im*(1-al)+q[...,:3]*al+.5).astype(np.uint8)
    im=put(im,window(0),wa,(1-ss(27.35,28.0,t))*26); im=put(im,card(done),ss(28.0,28.45,t)*(1-out),(1-eo((t-28.0)/.6))*22)
    if t>=T_CLICK-.0 and t<T_CLICK+.5 and False: pass
    lay=np.zeros((H*2,W*2,4),np.uint8); lay[...,:3]=255; glow=None
    for i in np.argsort(zz*0+ (hgt if t>T_OUT else 1-zz)):
        r,c=cells[i]; gx=((GX+c*CW+CW/2)-cx)*z+W/2; gy=((GY+r*CH+CH/2)-cy)*z+H/2; e=eio((t-T_IN-dl[i])/(T_SET-T_IN+.25)); u0=np.clip((t-T_IN+.25)/.9,0,1); far=280+1100*rad[i]*u0*zz[i]*1.1
        sx=640+math.cos(ang[i])*far; sy=330+math.sin(ang[i])*far*.62; x=sx*(1-e)+gx*e; y=sy*(1-e)+gy*e-math.sin(e*math.pi)*40; w=(26+110*zz[i]*zz[i]*u0)*(1-e)+(CW-4)*z*e; h=(26+110*zz[i]*zz[i]*u0)*(1-e)+(CH-4)*z*e; th=spin[i]*(1-e)
        ap=ss(T_IN+.0+dl[i]*.2,T_IN+.18+dl[i]*.2,t); k=ss(.55,1,e); col=np.array(BR[bc[i]])*(1-k)+np.array(COL[LV[r,c]])*k
        if t>T_OUT:
            q=eio((t-T_OUT-.35*hgt[i])/1.15); fx=lx[i]; fy=limb(fx)+10+hgt[i]**1.3*(H-limb(fx)); x=x*(1-q)+fx*q; y=y*(1-q)+fy*q-math.sin(q*math.pi)*90*(hgt[i]-.3); s=1-q; w=w*s+2.6*q; h=h*s+2.6*q; col=col*(1-q)+np.array((255,176,84))*q; ap*=1-.45*ss(T_OUT+1.45,T_OUT+2.4,t)
        if ap<=0 or w<.5: continue
        rad_=min(w,h)*(.18+.32*(ss(0,.7,(t-T_OUT)/1.2) if t>T_OUT else 0)); cs,sn=math.cos(th),math.sin(th); hw,hh=w/2-rad_,h/2-rad_; pts=[]
        for a0,(ex,ey) in zip((0,1,2,3),((1,1),(-1,1),(-1,-1),(1,-1))):
            for g in range(5): A=(a0+g/4)*math.pi/2; px=ex*hw+rad_*math.cos(A); py=ey*hh+rad_*math.sin(A); pts.append((x+px*cs-py*sn,y+px*sn+py*cs))
        P=(np.array(pts)*2*16).round().astype(np.int32)
        if e<.9 and w>20:
            Q=P.copy(); Q[:,1]+=int(w*.09*32); cv2.fillPoly(lay,[Q],(*(col*.72).tolist(),255*ap),cv2.LINE_AA,4)
        cv2.fillPoly(lay,[P],(*col.tolist(),255*ap),cv2.LINE_AA,4)
        if e<.9 and w>20: c_=((int(x*32),int((y-w*.03)*32))); cv2.circle(lay,(c_[0],c_[1]+int(w*.05*32)),int(w*.29*32),(*(col*.80).tolist(),255*ap),-1,cv2.LINE_AA,4); cv2.circle(lay,c_,int(w*.29*32),(*np.minimum(col*1.0+16,255).tolist(),255*ap),-1,cv2.LINE_AA,4)
    a=cv2.resize(lay[...,3].astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None]/255; pm=cv2.resize(lay[...,:3].astype(np.float32)*(lay[...,3:]/255.),(W,H),interpolation=cv2.INTER_AREA); f=im*(1-a)+pm
    if t>T_OUT+.4: f=f+cv2.GaussianBlur(pm*a,(0,0),5)*1.3*float(ss(T_OUT+.4,T_OUT+1.2,t))
    im=np.clip(f+.5,0,255).astype(np.uint8)
    # cursor
    ca=ss(28.9,29.1,t)*(1-ss(T_CLICK+.35,T_CLICK+.6,t))
    if ca>0:
        m=eio((t-29.0)/1.1); wx,wy=(WX+560,WY+590); X=wx*(1-m)+(BTN[0]+44)*m+math.sin(m*3.14)*30; Y=wy*(1-m)+(BTN[1]+8)*m; X=(X-cx)*z+W/2;Y=(Y-cy)*z+H/2; pr=1-.14*math.exp(-((t-T_CLICK)/.07)**2); k=1.7*pr; L=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); P=[((X+a_*k)*S,(Y+b_*k)*S) for a_,b_ in CUR]; d.line(P+[P[0]],fill='white',width=int(4.5*S),joint='curve'); d.polygon(P,fill=(12,14,18,255)); L=L.resize((W,H),Image.LANCZOS); al=np.asarray(L).copy(); al[...,3]=(al[...,3]*ca).astype(np.uint8); im=over(im,al)
    return im
ROT=float(os.environ.get('ROT',0.0))
def night(t):
    q=t-31.4; cam=np.array([0,-1.86-.03*q,1.02]); R=pl.look(cam,(0,0,1.13+.0*q),roll=0); f=900; sun=np.array([.0+.02,.93,.355+.016*q]); sun/=np.linalg.norm(sun)
    im=pl.stars(cam,R,f); pl.shade(im,cam,R,f,sun,pl.rotz(ROT+.02*q),AA=3); return pl.sunflare(im,cam,R,f,sun,1.0*ss(32.0,33.4,t))
def logo(im,t):
    a=ss(32.35,33.0,t); 
    if a<=0: return im
    L=Image.new('RGBA',(W*S,H*S),(255,255,255,0)); d=ImageDraw.Draw(L); w=d.textlength('Solvane',font=font(62*S,'SemiBold'))/S; x0=640-(w+66)/2; y=232-(1-eo((t-32.35)/.9))*-14; mark(d,x0+24,y,23,(255,255,255,255)); tx(d,x0+66,y,'Solvane',62,(255,255,255),'SemiBold'); al=np.asarray(L.resize((W,H),Image.LANCZOS)).copy(); al[...,3]=(al[...,3]*a).astype(np.uint8); im=over(im,al)
    return caption(im,'Meet tomorrow’s weather tonight.',float(ss(32.9,33.5,t)),24,640,312,anchor='ms')
def frame(t,burst=None):
    bg=np.full((H,W,3),(246,248,251),np.uint8)
    if burst is not None: bg=burst
    if t>T_OUT:
        n=pl.tone(night(t)); k=ss(T_OUT+.1,T_OUT+.7,t); bg=(bg*(1-k)+n*255*k+.5).astype(np.uint8)
    im=draw(bg,t)
    im=logo(im,t); 
    if t>35: im=(im*(1-ss(35.0,35.6,t))).astype(np.uint8)
    return im
if __name__=='__main__':
    a,b,s=map(int,sys.argv[1:4])
    for f in range(a,b+1,s): cv2.imwrite(f'{sys.argv[4]}{f:04d}.png',frame(f/FPS)[...,::-1])
