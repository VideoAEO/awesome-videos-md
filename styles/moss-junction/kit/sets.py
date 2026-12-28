from lib import *
from lib import _M
def gz(x,y,seed=0): return .16*np.sin(x*.31+1.3)*np.cos(y*.27+seed)+.10*np.sin(x*.77+y*.6)+.05*np.sin(x*1.9-y*1.3)
def groundmat(name,kind):
    if name in _M: return _M[name]
    m=NT(name); a=m.noise(.16,4); b=m.noise(1.7,6,rough=.7); c=m.noise(9,3)
    if kind=='grass': base=m.ramp(a,[(.36,(.15,.21,.045)),(.50,(.23,.29,.07)),(.60,(.30,.29,.11)),(.70,(.24,.18,.11))]); sp=[(.30,(.45,.5,.4)),(.66,(1.15,1.12,1.05))]
    elif kind=='earth': base=m.ramp(a,[(.36,(.30,.15,.08)),(.55,(.38,.21,.12)),(.68,(.26,.22,.10))]); sp=[(.30,(.5,.45,.42)),(.66,(1.2,1.15,1.1))]
    else: base=m.ramp(a,[(.36,(.21,.21,.21)),(.62,(.32,.31,.295))]); sp=[(.30,(.6,.6,.6)),(.66,(1.1,1.1,1.1))]
    x=m.mix(1.,base,m.ramp(b,sp),'MULTIPLY'); m.l(m.mix(.5,x,m.ramp(c,[(.35,(.55,.55,.5)),(.6,(1.1,1.1,1.1))]),'MULTIPLY'),m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value=.95; m.b.inputs['Specular IOR Level'].default_value=.15
    ad=m.n('Math',operation='ADD'); m.l(b,ad.inputs[0]); m.l(c,ad.inputs[1]); m.bump(ad.outputs[0],.8,.09); _M[name]=m.m; return m.m
def ground(x0,x1,y0,y1,m,step=.5,flat=(),zf=gz):
    xs=np.linspace(x0,x1,int((x1-x0)/step)+1); ys=np.linspace(y0,y1,int((y1-y0)/step)+1); X,Y=np.meshgrid(xs,ys); Z=zf(X,Y); k=np.clip((abs(Y)-1.7)/2.2,0,1); Z=Z*k*np.clip((Y-y0)/2.5,0,1)-.03; n=len(xs); V=np.c_[X.ravel(),Y.ravel(),Z.ravel()]; g=Geo(); g.add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],m,smooth=True); return g.obj('ground')
CX0,CX1=9.,15.
def water():
    m=NT('water'); m.b.inputs['Base Color'].default_value=(.006,.055,.05,1); m.b.inputs['Roughness'].default_value=.08; m.b.inputs['Coat Weight'].default_value=.5; m.bump(m.noise(1.5,3),.5,.12); return m.m
def scatter(r,n,x0,x1,y0,y1,avoid): 
    P=np.c_[r.uniform(x0,x1,n),r.uniform(y0,y1,n)]; k=np.ones(n,bool)
    for f in avoid: k&=~f(P)
    P=P[k]; return np.c_[P,gz(P[:,0],P[:,1])*np.clip((abs(P[:,1])-1.7)/2.2,0,1)-.03]
def crossing(x,front,back):
    g=Geo(); tar=paint('tarmac',(.075,.075,.078),.9,0,.2); wd=paint('deck',(.33,.21,.115),.8,0,.2); wh=paint('wframe',(.78,.77,.72),.5); rd=paint('gatered',(.55,.03,.025),.45); bk=paint('black',(.026,.026,.028),.42); lamp=plain('lampred',(.9,.03,.02),.25,.5)
    for y0,y1 in((front,-1.75),(1.75,back)): g.box((x,(y0+y1)/2,-.08),(3.9,y1-y0,.24),tar); [g.box((x,y,.045),(.13,1.0,.01),wh) for y in np.arange(y0+.8,y1-.4,2.)]
    for q in(-1.45,1.45): g.box((x,q,.24),(3.9,.72,.22),tar,Matrix.Identity(4))
    [g.box((x,q,.37),(3.9,.26,.1),wd,bev=.02) for q in(-.42,-.14,.14,.42)]; [g.box((x,q,.37),(3.9,.24,.1),wd,bev=.02) for q in(-1.0,1.0)]
    for s_,y in((-1,-2.5),(1,2.5)):
        px=x+s_*2.5; g.box((px,y,.75),(.36,.36,1.5),wh,bev=.03); g.box((px+s_*.55,y,1.2),(.7,.3,.34),bk,bev=.03); n=9; L=4.7/n
        for i in range(n): g.box((px-s_*(i+.5)*L,y,1.22),(L,.12,.2),rd if i%2 else wh)
        sx=px+s_*1.25; g.cyl((sx,y,0),(sx,y,2.9),.07,wh,10); [g.box((sx,y-.05,2.75),(1.25,.05,.17),wh,Matrix.Identity(4) if False else Matrix.Translation((sx,y,2.75))@Matrix.Rotation(a,4,'Y')@Matrix.Translation((-sx,-y,-2.75))) for a in(.6,-.6)]; g.box((sx,y-.06,2.05),(1.0,.12,.42),bk,bev=.04); [g.ball((sx+q,y-.14,2.05),.13,lamp,seg=12) for q in(-.27,.27)]
    return g.obj('crossing')
def layout(front=-7.,back=30.,left=-46.,right=50.,lit=False,trees=True,seed=5,clear=(),nt=5200,town=True,fr_trees=(),cross=None,mir=None):
    """cross=x: a road with a level crossing at x in place of the canal, town to the left of it. mir: mirror every x as mir-x"""
    mx=(lambda x:mir-x) if mir is not None else (lambda x:x)
    K=forest_kit(); r=R(seed); main=Path([(left,0),(right,0)]); track(main,seed=2)
    gr=groundmat('grassm','grass'); ro=groundmat('roadm','road'); 
    if cross is not None:
        zf=lambda X,Y:gz(X,Y)*np.clip((abs(X-cross)-2.3)/2,0,1); ground(left,cross,front,back,ro if town else gr,zf=zf); ground(cross,right,front,back,gr,zf=zf); crossing(cross,front,back)
    else: ground(left,CX0,front,back,gr); ground(CX1,right,front,back,ro if town else gr)
    st=brick('stone',(.33,.32,.31),(.50,.48,.45),(.20,.19,.18),1.,.72,.34,.9,.9); sill=paint('sill',(.55,.53,.49),.8); blk=plain('fascia',(.0025,.003,.0035),.9)
    if cross is None:
        g=Geo(); [g.box((q,(front+back)/2,-1.5),(.4,back-front,2.95),st) for q in(CX0+.2,CX1-.2)]; [g.box((q,(front+back)/2,.02),(.6,back-front,.14),sill) for q in(CX0+.2,CX1-.2)]
        # stone arch under the track
        xs=np.linspace(CX0-.4,CX1+.4,40); mid=(CX0+CX1)/2; hw=2.35; zt=.30
        for y,s in((-1.95,1),(1.95,-1)):
            lo=np.where(abs(xs-mid)<hw,-2.1+1.95*np.sqrt(np.clip(1-((xs-mid)/hw)**2,0,1)),-2.9); V=np.concatenate([np.c_[xs,0*xs+y,lo],np.c_[xs,0*xs+y,0*xs+zt]]); n=len(xs); F=[(i,i+1,n+i+1,n+i)[::s] for i in range(n-1)]; g.add(V,F,st,uv=[[(V[q][0],V[q][2]) for q in f] for f in F]); g.box((mid,y,zt+.05),(CX1-CX0+1.2,.34,.16),sill,bev=.02)
            for a in np.linspace(.06,math.pi-.06,17): g.box((0,0,0),(.27,.12,.42),sill,Matrix.Translation((mid+math.cos(a)*(hw+.12),y-s*.05,-2.1+math.sin(a)*2.12))@Matrix.Rotation(math.pi/2-a,4,'Y'),bev=.03)
        g.box((mid,0,.06),(CX1-CX0,3.7,.2),st); g.box(((left+right)/2,front-.1,-3.2),(right-left,.2,6.2),blk); g.obj('stonework')
        g=Geo(); g.add([(CX0,front,-1.75),(CX1,front,-1.75),(CX1,back,-1.75),(CX0,back,-1.75)],[(0,1,2,3)],water()); g.obj('water')
    else: g=Geo(); g.box(((left+right)/2,front-.1,-3.2),(right-left,.2,6.2),blk); g.obj('fascia')
    canal=(lambda P:(P[:,0]>CX0-.5)&(P[:,0]<CX1+.5)) if cross is None else (lambda P:abs(P[:,0]-cross)<2.3); rail=lambda P:abs(P[:,1])<2.0; av=[canal,rail]+list(clear)
    P=scatter(r,nt,*((left,CX0) if cross is None else (cross if town else left,right)),front+.1,min(back,22),av); tufts(P); Q=scatter(r,nt,left,right,front+.1,min(back,16),av); stones(Q,r.uniform(.03,.10,len(Q)),((.34,.32,.29),(.22,.20,.18),(.45,.40,.32)),4)
    if town:
        e=np.array([(q+r.normal(0,.12),y) for q in((CX0-.35,CX1+.35) if cross is None else (cross+2.45,)) for y in np.arange(front,20,.12) if abs(y)>2]); tufts(np.c_[e,0*e[:,0]],8,h=.42)
        for k,x,y,a in(('mill',19.8,9.5,.0),('pink',26.2,6.6,.06),('shop',32.2,6.4,-.03),('cot',38.2,6.2,.02),('cream',44,6.6,0),('cot',25.6,14.5,.3),('shop',31.6,15.2,.1),('cream',37.6,14.5,-.1),('pink',43.5,15,.05),('cot',29,22,.1),('cream',36,22,.1)): inst(HS(k,lit),(mx(x),y,0),(0,0,a))
        for i,(x,y) in enumerate([(17,3.6),(22.6,3.2),(23.6,3.5),(29,3),(35.6,3.3),(36.3,3.1)]): inst(figure([(.55,.09,.05),(.04,.26,.26),(.70,.45,.05),(.08,.10,.28),(.45,.44,.42),(.30,.10,.22)][i],(.05,.05,.08),(.1,.09,.08) if i%2 else None,i),(mx(x),y,0),(0,0,i*1.3))
    if trees:
        T=[('round',-3.5,7.2,1.05),('round',1.6,9.4,1.0),('pine',5.4,8.2,.95),('round',-9.5,9,1.1),('pine',-14,7.6,1.05),('round',-18.5,10,1.),('round',-24,7.8,1.05),('pine',-28.5,9,1.),('round',-33,8,1.),('round',6,14.5,1.1),('round',-1,15.5,1.2),('pine',-6,14.4,1.15),('round',-12,16,1.2),('pine',-20,16,1.2),('round',-27,16,1.2),('pine',-36,15,1.1),('round',-41,9,1.),('pine',2.8,20,1.2),('pine',-9,22,1.3),('round',-16,22,1.2),('pine',7,21,1.2)]
        T+=[('bush',-6.4,3.6,1.),('bush',-1.2,3.9,1.1),('bush',4.6,3.4,1.),('bush',-11.6,3.7,1.1),('bush',-16.5,3.4,1.),('bush',-21.5,4,1.),('bush',7.4,4.8,1.1),('bush',-30,4,1.),('bush',16.2,4.4,.8),('bush',-26,3.5,.9)]+list(fr_trees)
        for i,(k,x,y,s) in enumerate(T): inst(K[k][i%len(K[k])],(mx(x),y,-.05),(0,0,i*1.7),s)
    return main,K
_H={}
def HS(k,lit=False):
    if (k,lit) not in _H: _H[(k,lit)]=house(k,len(_H),lit)
    return _H[(k,lit)]
def text3d(s,size,m,font,align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.font=bpy.data.fonts.load(font,check_existing=True); c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); return o
