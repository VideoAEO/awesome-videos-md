import sys; sys.path.insert(0,'kit/blender')
from lib import *
LIME=(.60,.68,.01)
def mats():
    return dict(
    red=brick('red',(.30,.095,.05),(.19,.055,.035),(.36,.31,.25)), buff=brick('buff',(.42,.27,.14),(.33,.20,.10),(.40,.36,.30)), grey=brick('grey',(.17,.15,.14),(.12,.105,.10),(.27,.25,.23)),
    cream=rough('cream',(.62,.55,.42),.9,1.3,.72,70,.35), stone=rough('stone',(.50,.45,.36),.9,2.5,.6,60,.4), pave=slabs('pave',(.40,.36,.31),(.33,.30,.265),(.13,.12,.11)), kerb=rough('kerb',(.36,.35,.33),.9,3,.65), road=rough('road',(.075,.075,.08),.92,1.2,.65,170,.8),
    lime=paint('lime',LIME,.35,.72), white=paint('white',(.72,.70,.65),.4,.75), black=M('black',(.012,.012,.013),.35).m, dark=paint('dark',(.03,.04,.05),.4,.7), wood=paint('wood',(.16,.085,.04),.6,.5), shut=paint('shut',(.33,.35,.36),.42,.6), card=rough('card',(.42,.27,.14),.85,4,.85,120,.15), tape=M('tape',(.55,.42,.22),.3).m, slate=rough('slate',(.075,.08,.095),.7,3,.6), glass=glass(), brass=M('brass',(.6,.42,.12),.3,1).m, num=M('num',(.85,.84,.8),.4).m)
def shop(m,x=0,y=0):
    """the narrow warehouse, front on y, from x to x+5.6"""
    X=lambda a:x+a
    door=(X(1.35),X(2.85),0.16,3.0); shut=(X(3.45),X(5.1),.95,2.85); hatch=(X(1.45),X(2.75),4.35,6.35); win=(X(3.6),X(4.95),4.45,6.2)
    wall(X(0),X(5.6),0,7.7,y,[door,shut,hatch,win],m['red']); box(X(0),y+.35,0,X(5.6),y+9,7.3,m['dark'])
    box(X(0)-.03,y-.09,7.7,X(5.6)+.03,y+.42,7.86,m['stone'],.02); box(X(0),y-.05,3.55,X(5.6),y+.1,3.73,m['stone'],.015); box(X(0),y-.04,0,X(5.6),y+.05,.42,m['stone'],.015)
    # door: panelled pair with a transom light
    a,b,c,d=door; yy=y+.12
    box(a-.16,y-.05,.42,a,y+.2,3.0,m['stone'],.015); box(b,y-.05,.42,b+.16,y+.2,3.0,m['stone'],.015); box(a-.22,y-.08,3.0,b+.22,y+.2,3.32,m['stone'],.02); box(a-.1,y-.45,0,b+.1,y+.3,.16,m['stone'],.02)
    box(a,yy,c,b,yy+.05,2.5,m['lime']); mid=(a+b)/2
    for p,q in((a,mid),(mid,b)):
        for r,s in((p+.012,p+.13),(q-.13,q-.012)): box(r,yy-.035,c+.02,s,yy+.02,2.49,m['lime'],.006)
        for r,s in((c+.02,c+.26),(1.18,1.32),(2.35,2.49)): box(p+.012,yy-.032,r,q-.012,yy+.02,s,m['lime'],.006)
        for r,s in((c+.34,1.10),(1.40,2.27)): box(p+.19,yy-.018,r,q-.19,yy+.02,s,m['lime'],.014)
    box(a,yy-.05,2.5,b,yy+.06,2.6,m['lime'],.01); box(a,yy+.02,2.6,b,yy+.04,3.0,m['glass']); box(mid+.10,yy-.05,1.21,mid+.42,yy-.03,1.29,m['brass'],.008); 
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.04,location=(mid-.09,yy-.09,1.25)); bpy.context.object.data.materials.append(m['brass']); bpy.context.object.data.shade_smooth()
    text('14',(mid,yy+.0,2.8),.30,m['num'])
    # closed shutter
    a,b,c,d=shut; n=22
    for i in range(n): z=c+(d-c)*i/n; box(a,y+.12,z+.006,b,y+.17,z+(d-c)/n,m['shut'],.012)
    box(a-.1,y-.1,c-.14,b+.1,y+.2,c,m['stone'],.015); box(a-.06,y-.12,d,b+.06,y+.14,d+.26,m['shut'],.02)
    # loading hatch and hoist
    a,b,c,d=hatch; k=9
    for i in range(k): box(a+(b-a)*i/k+.006,y+.1,c,a+(b-a)*(i+1)/k-.006,y+.15,d,m['wood'],.008)
    for z in(c+.3,d-.4): box(a+.03,y+.07,z,b-.03,y+.1,z+.12,m['black'],.006)
    box(a-.12,y-.06,c-.16,b+.12,y+.2,c,m['stone'],.015); box(a-.16,y-.04,d,b+.16,y+.2,d+.26,m['stone'],.015)
    mx=(a+b)/2; box(mx-.07,y-1.15,6.82,mx+.07,y+.2,7.0,m['black'],.01); cyl((mx,y-1.0,6.82),(mx,y-1.0,6.55),.012,m['black']); cyl((mx-.03,y-1.0,6.48),(mx+.03,y-1.0,6.48),.09,m['black']); cyl((mx,y-1.0,6.45),(mx,y-1.0,5.9),.009,m['black'])
    window(*win[:2],*win[2:],y,m['white'],m['glass'],2,4,m['stone'])
    # pipe, lamp, meter box, plate
    cyl((X(5.42),y-.07,.1),(X(5.42),y-.07,7.6),.05,m['black'])
    for z in(1.4,3.2,5.0,6.8): box(X(5.34),y-.13,z,X(5.5),y,z+.06,m['black'])
    cyl((X(1.02),y,3.15),(X(1.02),y-.34,3.24),.016,m['black']); cyl((X(1.02),y-.36,3.02),(X(1.02),y-.36,3.24),.15,m['black'],.03)
    box(X(.45),y-.03,1.35,X(.95),y,1.75,m['brass'],.006)
def boxes(m,x,y):
    random.seed(4)
    for (bx,by,bz,w,d,h,r) in((0,0,0,.62,.45,.42,.06),(.03,.02,.42,.56,.42,.36,-.08),(.68,.05,0,.5,.42,.5,-.12),(.05,0,.78,.42,.36,.26,.15)):
        z=.0; o=box(x+bx,y+by,z+bz,x+bx+w,y+by+d,z+bz+h,m['card'],.006,(0,0,r)); t=box(x+bx+w/2-.03,y+by-.002,z+bz-.001,x+bx+w/2+.03,y+by+d+.002,z+bz+h+.002,m['tape'],0,(0,0,r))
def neighbours(m):
    ops=[(-5.2,-4.1,1.0,2.7),(-3.4,-2.3,1.0,2.7),(-1.6,-.6,.16,2.6),(-5.2,-4.1,4.4,6.1),(-3.4,-2.3,4.4,6.1),(-1.6,-.6,4.4,6.1)]
    wall(-6,0,0,8.6,-.05,ops,m['cream']); box(-6,.35,0,0,9,8.4,m['dark'])
    for o in ops: 
        if o[2]>.5: window(*o,-.05,m['white'],m['glass'],2,4,m['stone'])
        else: box(o[0],.08,o[2],o[1],.13,o[3],m['dark']); 
    box(-6.1,-.3,8.6,0.02,.4,8.8,m['white'],.02)
    ops=[(6.3,8.9,.1,2.7),(9.7,11.2,1.0,2.5),(6.6,7.8,3.9,5.3),(9.3,10.5,3.9,5.3)]
    wall(5.6,12.6,0,6.2,.0,ops,m['buff']); box(5.6,.35,0,12.6,9,6.0,m['dark']); box(5.6,-.07,6.2,12.65,.42,6.34,m['stone'],.02)
    n=14
    for i in range(n): box(6.3,.12,.1+2.6*i/n+.006,8.9,.16,.1+2.6*(i+1)/n,m['dark'],.01)
    for o in ops[1:]: window(*o,0,m['white'],m['glass'],2,2,m['stone'])
    box(12.8,-.1,0,22,9,9,m['grey']); box(-16,-.1,0,-6.15,9,7.4,m['grey'])
    for x in(-15,-13,-11,-9): window(x,x+1.1,1,2.6,-.1-.1,m['white'],m['glass']); window(x,x+1.1,4.2,5.8,-.2,m['white'],m['glass'])
    for x in(13.6,15.6,17.6): window(x,x+1.2,1,2.7,-.2,m['white'],m['glass']); window(x,x+1.2,4.4,6.2,-.2,m['white'],m['glass'])
def ground(m):
    box(-60,-3.2,-.3,60,1,0,m['pave']); box(-60,-3.4,-.3,60,-3.2,.005,m['kerb'],.02); box(-60,-11,-.35,60,-3.4,-.12,m['road']); box(-60,-14,-.3,60,-11,0,m['pave'])
    box(-40,-24,0,-3,-15,9,m['cream']); box(-2.5,-24,0,40,-15,7,m['buff'])
    for i in range(-10,12): window(i*3,i*3+1.4,1,3,-15.02,m['white'],m['dark']); 
def tree(m,x,y,h=5.2,s=1,n=26000,seed=1):
    cyl((x,y,0),(x+.1,y,h*.75),.16*s,m['wood'],.10*s)
    for a in range(6): r=a*1.05; cyl((x+.08,y,h*.62),(x+1.5*s*math.cos(r),y+1.4*s*math.sin(r),h+.9*s+.3*(a%3)),.065*s,m['wood'],.015)
    R=random.Random(seed); bl=[(x+R.uniform(-1.6,1.6)*s,y+R.uniform(-1.5,1.5)*s,h+R.uniform(.2,2.9)*s,R.uniform(.6,1.1)*s,R.uniform(.6,1.1)*s,R.uniform(.45,.8)*s) for _ in range(15)]
    leaves(bl,n,LEAF,.1,seed)
def dapple():
    R=random.Random(7); leaves([(R.uniform(3.2,10.5),R.uniform(-5.6,-3.4),R.uniform(7.6,11.5),R.uniform(.5,1.1),R.uniform(.5,1.1),R.uniform(.4,.8)) for _ in range(26)],17000,LEAF,.11,5)
def scene(spp=96,w=1296,h=2304,q=1.0):
    global LEAF
    s=reset(int(w*q),int(h*q),spp,.55,'AgX - High Contrast'); m=mats(); LEAF=leafmat(); sky(44,52,.15,6.0,(1,.88,.70)); ground(m); neighbours(m); shop(m); boxes(m,3.55,-.62)
    tree(m,8.3,-2.4,4.7,1.0,24000,3); dapple(); tree(m,-7.6,-2.4,4.6,1.0,22000,9)
    cyl((-.6,-2.8,0),(-.6,-2.8,.95),.07,m['black'],.05); cyl((6.0,-2.8,0),(6.0,-2.8,.95),.07,m['black'],.05)
    box(-60,-4.0,-.122,60,-3.9,-.114,M('yl',(.55,.38,.03),.8).m); box(3.4,-3.85,-.123,3.95,-3.45,-.112,m['black'],.004)
    return s,m
if __name__=='__main__':
    q=float(sys.argv[2]); s,m=scene(int(sys.argv[3]),q=q)
    if sys.argv[1]=='wide': camera((5.5,-8.1,1.55),(2.4,0,3.0),19.5)
    if sys.argv[1]=='door': camera((1.0,-4.4,1.5),(2.3,0,1.75),24)
    render(f'out/{sys.argv[1]}{sys.argv[4] if len(sys.argv)>4 else ""}.jpg')
