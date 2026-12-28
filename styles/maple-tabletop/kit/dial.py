from mt import *; import ink; from PIL import Image,ImageDraw
S=setup(float(os.environ.get('SC',1)),int(os.environ.get('SPP',28))); Q=170
CX,CY,R=960,690,480                                   # dial centre and radius in px
def dialface():
    w,h=int(R*2.12*Q/100),int(R*1.16*Q/100); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); r=R*Q/100; c=(w/2,h-.07*r)
    d.pieslice([c[0]-r,c[1]-r,c[0]+r,c[1]+r],180,360,fill=(244,245,236,255)); d.rectangle([c[0]-r,c[1]-2,c[0]+r,h-2],fill=(244,245,236,255))
    base=im.convert('RGB'); k=ink.Ink()
    for a0,a1,col in((184,236,(43,98,206)),(242,298,(246,178,38)),(304,356,(206,34,52))):
        n=9
        for i in range(n): rr=r*(.70+.022*i*1.05); k.add(ink.arc(c[0],c[1],rr,rr,a0+(i%3)*.7,a1-(i%2)*.8,60),col,27,0,9e9)
    for i in range(13): a=math.radians(180+15*i); k.add(ink.line((c[0]+r*.60*math.cos(a),c[1]+r*.60*math.sin(a)-0),(c[0]+r*.655*math.cos(a),c[1]+r*.655*math.sin(a))),ink.BLACK,9,0,9e9)
    out=k.draw(base,9).convert('RGBA'); out.putalpha(im.getchannel('A')); return out,w,h
im,w,h=dialface()
def cut(n,pil,w,h,thick=.035,seed=1): o=paper(n,w,h,pil,thick=thick,curl=.0,seed=seed); return o
r=R/100; pts=[(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for a in range(0,181,3)]+[(-r,-.07*r),(r,-.07*r)]
dl=shape('dial',pts,'#EFF0E6',.035); m=mat('dialm',img=pic('dial',im),rough=.88,spec=.25); uvl=dl.data.uv_layers.new(name='u'); W_,H_=w/Q,h/Q
for i,l in enumerate(dl.data.loops): v=dl.data.vertices[l.vertex_index].co; uvl.data[i].uv=(v.x/W_+.5,(v.y+.07*r)/H_)
dl.data.materials.append(m); dl.data.polygons[0].material_index=1
nd=shape('needle',[(-.17,-.55),(.17,-.55),(.10,2.6),(0,3.05),(-.10,2.6)],'#1B1B1F',.075); 
pin=lathe('pin',rnd([(.001,.10),(.24,.10),(.24,.17),(.10,.24),(.001,.24)],.05),[mat('pm','#D9A441',rough=.25,metal=1)])
def card(txt,w,h,bc,seed,em=.60,lw=40):
    im=Image.new('RGB',(int(w*200),int(h*200)),(242,243,234)); W,H=im.size; k=ink.Ink(); k.add(ink.line((9,10),(W-9,8),(W-10,H-10),(8,H-9),(9,8)),bc,lw,0,9e9)
    k.add(ink.text(txt,W/2,H*.70,H*em,.02,'c',seed=seed),bc,18 if h<1.5 else 27,0,9e9); return paper('k'+txt,w,h,k.draw(im,9),thick=.03,curl=.03,seed=seed)
K=[card('TOO LOW',3.4,1.2,ink.BLUE,2),card('TOO HIGH',3.6,1.2,ink.RED,3),card('ABOUT RIGHT',4.5,1.2,ink.BLACK,4)]; KP=[(290,250,-6),(1640,255,5),(960,112,-.8)]
PR=[card('$12',3.5,2.0,ink.BLACK,5,.66),card('$40',3.5,2.0,ink.BLACK,6,.66),card('$24',3.5,2.0,ink.BLACK,7,.66)]; TT=[1.55,2.75,3.95]; AN=[58,-60,2]; PP=[(946,908,-3),(972,914,2.5),(958,906,-1)]
def ang(t):
    a=0
    for i,(t0,g) in enumerate(zip(TT,AN)):
        s=t-t0-.30
        if s>0:                                       # a loose paper needle: quick swing, two small rebounds
            p=0 if i==0 else AN[i-1]; a=g+(p-g)*math.exp(-6.2*s)*(math.cos(9.5*s)+.65*math.sin(9.5*s)) if s<.95 else g
    return a
def pose(t):
    place(dl,t,-.12,(CX,1700),(CX,CY),.5,0,0,.3)
    for i,(x,y,ro) in enumerate(KP): place(K[i],t,.42+i*.2,(x+(x-960)*1.3+(0 if i<2 else 0),y-600 if i==2 else y),(x,y),.42,ro*5,ro,.4)
    place(nd,t,.98,(CX+500,1700),(CX,CY,.05),.42,-40,0,.5)
    if t>1.44: nd.rotation_euler=(0,0,math.radians(ang(t)))
    place(pin,t,1.2,(CX+700,1700),(CX,CY,.0),.36,0,0,.6)
    for i in range(3): place(PR[i],t,TT[i],(PP[i][0]+(-1 if i%2 else 1)*300,1500),(PP[i][0],PP[i][1],.04+.045*i),.38,PP[i][2]*8,PP[i][2],.5)
if __name__=='__main__': run('dial',5.9,pose,[dl,nd,pin]+K+PR)
