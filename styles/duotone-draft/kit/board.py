"""The tile board: five small machines on a drawn page that turns into a real wall of coloured glass.
python board.py MODE outdir f0 f1 step [scale samples]"""
from core import *; from page_shapes import *
A=args(); MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); SC=float(A[5]) if len(A)>5 else 1; SA=int(A[6]) if len(A)>6 else 24
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=os.environ.get('FONT',HERE+'/../fonts/AS-600.ttf'); s=setup(MODE,SA,SC,trans=6); I=Matrix.Identity(4); exec(open(HERE+'/board_path.py').read())
# 1 wall, 2 text, 3 handles, 10-19 tiles, 20.. things (ink a), 30.. accent, 40 threads
wall=mat('wall',1,(.80,.79,.81),.85); txt=mat('text',2,(.004,.004,.005),.6); hand=mat('hand',3,(.02,.03,.10),.3,0,coat=.5)
def tilemat(n,i,c,tr=.55): return mat(n,i,c,.10,0.,1.45,tr,coat=.6)
TM=dict(blue=tilemat('blue',10,(.10,.28,.95)),pink=tilemat('pink',11,(.95,.22,.50)),green=tilemat('green',12,(.05,.62,.34)),lav=tilemat('lav',13,(.70,.62,1.0),.35),amber=tilemat('amber',14,(1.,.62,.06)),ice=tilemat('ice',15,(.78,.86,.98),.6),mint=tilemat('mint',16,(.58,.93,.76),.5),white=tilemat('white',17,(.93,.93,.96),.3))
steel=mat('steel',20,(.60,.62,.65),.20,1.); dark=mat('dark',21,(.03,.033,.037),.3,1.,coat=.4); stone=mat('stone',22,(.74,.70,.62),.7); pearl=mat('pearl',23,(.94,.86,.80),.16,0.,coat=1.); gls=mat('gls',24,(.86,1.,.95),.0,0.,1.5,1.); acc=mat('acc',30,(1.,.55,.05),.25,0.,coat=1.); cop=mat('cop',31,(.85,.42,.18),.22,1.); redm=mat('red',32,(.95,.16,.36),.25,0.,coat=1.); thr=mat('thr',40,(.60,.66,.92),.25,.6)
obj(rbox(60,40,.1,0),'wall',wall,smooth=None).location=(0,0,-.05)
if MODE=='real':
    t=wall.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.2; n.inputs['Detail'].default_value=10; tc=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(tc.outputs['Position'],n.inputs[0]); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.18; bp.inputs['Distance'].default_value=.05; t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
def tile(k,x0,y0,x1,y1,h=.10,hs=True):
    o=obj(rbox(x1-x0,y1-y0,h,.018,2),'tile',TM[k]); o.location=((x0+x1)/2,(y0+y1)/2,h/2+.002)
    if hs:
        for x in(x0,x1):
            for y in(y0,y1): q=obj(rbox(.075,.075,.05,0),'hand',hand,smooth=None); q.location=(x,y,h+.01)
    return o
for a in TILES: tile(*a)
for body,x,y in LABELS: text(body,.40,(x,y,.012),txt,FONT)
P=lambda x,y,z=.10,r=(0,0,0),k=1.: Tr(x,y,z)@Rz(r[2])@Ry(r[1])@Rx(r[0])@Matrix.Scale(k,4)
spin=[]
# optics: a stood-up row of glass discs in rings
g=[]
for i,(r,z) in enumerate(((.78,.10),(.62,.42),(.46,.72))): g+= [(lathe([(r,z),(r+.10,z),(r+.10,z+.13),(r,z+.13)],72),I,dark if i%2==0 else steel),(lathe([(r+.095,z+.05),(r+.108,z+.05),(r+.108,z+.08),(r+.095,z+.08)],72),I,redm)]
g+=[(cyl(.035,.95,12),Rz(a)@Tr(.90,0,.47),steel) for a in(.5,2.6,4.7)]; o=obj(join(g,'optics'),'optics'); o.matrix_world=P(-4.05,1.62)
for r,z in((.78,.17),(.62,.48),(.46,.79)): q=obj(lathe([(max(r*i/14,1e-3),z+.06*(1-(i/14)**2)) for i in range(15)]+[(max(r*i/14,1e-3),z-.05*(1-(i/14)**2)) for i in range(14,-1,-1)],72,closed=False),'disc',gls); q.data.flip_normals(); q.matrix_world=P(-4.05,1.62)
# rivers: a small rotor
def vane(a):
    v=[]; f=[]
    for sd in(0,1):
        for i in range(9):
            u=i/8; r=.26+.80*u; th=a+.75*u; tw=.42*(1-.5*u); [v.append((r*math.cos(th+w*tw/r),r*math.sin(th+w*tw/r),.20-w*.17+sd*.022)) for w in(-.5,-.1,.35,.8)]
    n=36
    for i in range(8):
        for j in range(3): q=i*4+j; f+=[(q,q+4,q+5,q+1),(n+q,n+q+1,n+q+5,n+q+4)]
        f+=[(i*4,n+i*4,n+i*4+4,i*4+4),(i*4+3,i*4+7,n+i*4+7,n+i*4+3)]
    f+=[(32,33,33+n,32+n),(33,34,34+n,33+n),(34,35,35+n,34+n)]; return mesh(v,f,'v')
ro=obj(join([(vane(2*pi*i/9),I,steel) for i in range(9)]+[(cyl(.28,.34,48,.03,inner=.13),Tr(0,0,.22),dark),(lathe([(.18,.392),(.22,.392),(.22,.40),(.18,.40)],48),I,acc)],'rotor'),'rotor'); spin.append((ro,.05,1.62,1.1)); obj(join([(lathe([(1.10,.05),(1.24,.05),(1.24,.34),(1.10,.34)],96),I,dark),(lathe([(1.14,.335),(1.19,.335),(1.19,.35),(1.14,.35)],96),I,acc)]+[(rbox(.10,.16,.20,.015),Rz(2*pi*i/14)@Tr(1.27,0,.20),cop) for i in range(14)],'duct'),'duct').matrix_world=P(.05,1.62,.05)
# bridges: three arches lying on the tile, seen from the side
def arches():
    pts=[(-1.35,-.55),(-1.35,.38),(1.35,.38),(1.35,-.55)]; out=[]
    v=[];f=[]
    xs=np.linspace(-1.35,1.35,121); 
    def bot(x):
        k=math.floor((x+1.35)/.9); c=-1.35+.45+.9*min(k,2); d=abs(x-c); return .15-.0+(-.36+math.sqrt(max(.36**2-d*d,0))) if d<.36 else -.55
    for z in(0,.26):
        for x in xs: v+=[(x,bot(x),z),(x,.38,z)]
    n=len(xs)*2
    for i in range(len(xs)-1): a=2*i; f+=[(a,a+1,a+3,a+2),(n+a,n+a+2,n+a+3,n+a+1),(a,a+2,n+a+2,n+a),(a+1,n+a+1,n+a+3,a+3)]
    f+=[(0,n,n+1,1),(2*len(xs)-2,2*len(xs)-1,n+2*len(xs)-1,n+2*len(xs)-2)]; return mesh(v,f,'arch')
b=[(arches(),I,stone),(rbox(2.86,.07,.34,.01),Tr(0,.41,.13),dark)]+[(rbox(.52,.15,.17,.05,3),Tr(-.72+.56*i,.54,.14),acc) for i in range(3)]+[(rbox(.36,.06,.18,.01),Tr(-.72+.56*i,.55,.145),dark) for i in range(3)]; o=obj(join(b,'bridge'),'bridge'); o.matrix_world=P(4.05,1.55)
# seeds: a spiral shell
o=obj(shell(),'shell',pearl); o.matrix_world=P(-2.35,-1.92,.14,(0,0,.6),.92)
# clocks: two gears that mesh
G=[]
for r,n,x,y,m_,sg in((.62,18,-.33,-.12,cop,1),(.345,10,.70,.24,steel,-1.8)): q=obj(join([(gear(r,n,.16,None,.22),I,m_),(cyl(.09,.34,24),Tr(0,0,.17),dark),(lathe([(r*.62,.16),(r*.70,.16),(r*.70,.175),(r*.62,.175)],64),I,dark)],'gear'),'gear',smooth=20); G.append((q,1.95+x,-1.85+y,.5*sg,.0 if sg>0 else .17))
# threads that tie the tiles together
for i in range(13):
    u=np.linspace(0,1,150); x=-7+14.5*u; q=(i-6)*.028; amp=np.sin(pi*u*3.4+.6); y=-.42+.95*amp+(q*(1+2.6*np.abs(np.cos(pi*u*3.4+.6))**2)); z=.045+.16*np.abs(np.sin(u*17))*0+.02*i/13+.10*np.sin(u*9+i*.12)**2; obj(tube(np.c_[x,y,z],.0085,6),'thread',thr)
camera(cam_at,F0,F1,2.2 if MODE=='real' else None)
if MODE=='real':
    world((.62,.68,.82),.60); l=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'))); l.data.energy=6.8; l.data.angle=.022; l.data.color=(1,.86,.70); d=Vector((-.85,.62,.80)); l.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    blk=mat('blk',50,(.02,.02,.02),.9)
    for i in range(9): q=obj(rbox(1.0+.5*(i%3),30,.05,0),'slat',blk,smooth=None); q.location=(-16+i*2.7,8.,9.5); q.rotation_euler=(0,0,.42); q.visible_camera=False; q.visible_glossy=False
    area((5,-6,5),(0,0,0),(5,1.2),130,(.75,.85,1.)); area((-7,-3,3),(0,0,0),(1.2,4),70,(1,.7,.8))
def per(t):
    for o,x,y,w in spin: o.matrix_world=P(x,y,.10,(0,0,w*t))
    for o,x,y,w,a in G: o.matrix_world=P(x,y,.10,(0,0,w*t+a))
run(MODE,OUT,F0,F1,ST,per)
