"""A camera lens that starts as one drawn line: profile, turned solid, exploded row, closed, then the real thing.
python lens.py MODE outdir f0 f1 step [scale samples]"""
from core import *
A=args(); MODE,OUT,F0,F1,ST=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); SC=float(A[5]) if len(A)>5 else 1; SA=int(A[6]) if len(A)>6 else 24
s=setup(MODE,SA,SC,trans=14); I=Matrix.Identity(4); X=Ry(pi/2)                       # shapes are turned round Z, then laid along X
# 1 glass, 2 barrel, 3 knurl, 4 brass/accent, 5 blades, 6 engraving, 7 ground glass edge, 8 light behind, 9 bolts
glass=mat('glass',1,(1,1,1),0.,0.,1.62,1.); barrel=mat('barrel',2,(.012,.013,.014),.36,0.,coat=.25); knurl=mat('knurl',3,(.020,.021,.022),.5,0.,coat=.1); acc=mat('acc',4,(.95,.30,.42),.35,.3); brass=mat('brass',4+6,(.78,.56,.30),.25,1.); leaf=mat('leaf',5,(.05,.052,.055),.34,1.); engr=mat('engr',6,(.9,.9,.9),.5); edge=mat('edge',7,(.01,.01,.01),.7); lite=mat('lite',8,(0,0,0),.5,emit=(1,1,1),k=14); bolt=mat('bolt',9,(.6,.62,.63),.25,1.)
b=glass.node_tree.nodes['Principled BSDF'].inputs
for k,v in(('Thin Film Thickness',430.),('Thin Film IOR',1.9)):
    if k in b: b[k].default_value=v
def elem_prof(r,sf,sb,th,n=26):
    """Half outline of a glass element: front curve, edge, back curve (radius, along-axis)."""
    f=[(max(r*i/n,1e-4),th/2+sf*(1-(i/n)**2)) for i in range(n+1)]; k=[(max(r*i/n,1e-4),-th/2-sb*(1-(i/n)**2)) for i in range(n+1)]; return f+k[::-1]
ELEM=[(1.18,.30,.05,.30,.98,3.55),(.98,.26,-.17,.26,.56,1.75),(.80,-.10,-.12,.32,.22,.62),(.72,.17,.16,.16,-.42,-1.52),(.86,.05,.24,.20,-.86,-2.70)]   # r, front bulge, back bulge, edge, closed x, open x
P1=elem_prof(*ELEM[0][:4]); parts=[]
def element(e,a1=2*pi,seg=128):
    me=lathe(elem_prof(*e[:4]),seg,pi,pi+a1,closed=False); me.materials.append(glass); me.materials.append(edge); me.flip_normals(); n=len(elem_prof(*e[:4])); mi=np.array([1 if (k%(n-1))==26 else 0 for k in range(seg*(n-1))]+[0]*(len(me.polygons)-seg*(n-1)),np.int32); me.polygons.foreach_set('material_index',mi); return me
hold=empty('hold'); first=obj(element(ELEM[0]),'e0',parent=hold,smooth=30); parts.append((first,ELEM[0][4],ELEM[0][5]))
for i,e in enumerate(ELEM[1:]): parts.append((obj(element(e),f'e{i+1}',parent=hold,smooth=30),e[4],e[5]))
def ring(ri,ro,x0,x1,m,extra=[],bv=.02): return [(lathe([(ri,x0),(ro-bv,x0),(ro,x0+bv),(ro,x1-bv),(ro-bv,x1),(ri,x1)],160),I,m)]+extra
def ribs(n,r,x0,x1,w,h,m): return [(rbox(h,w,x1-x0,.006,1),Rz(2*pi*i/n)@Tr(r,0,(x0+x1)/2),m) for i in range(n)]
def ticks(n,r,x,big,ln,m=engr): return [(rbox(.006,.010,ln*(1.9 if i%big==0 else 1),0),Rz(2*pi*i/n)@Tr(r,0,x),m) for i in range(n)]
R=[]
R.append((ring(1.20,1.42,-.17,.17,barrel)+[(lathe([(1.20,-.17+.028*k) if k%2 else (1.225,-.17+.028*k) for k in range(13)]+[(1.23,.17),(1.23,-.17)],160),I,barrel),(lathe([(1.415,-.03),(1.428,-.03),(1.428,.02),(1.415,.02)],160),I,acc)]+[(cyl(.022,.02,10),Rz(2*pi*i/12)@Tr(1.33,0,.165),bolt) for i in range(12)],1.18,4.35))
R.append((ring(1.20,1.36,-.30,.30,barrel)+ribs(110,1.365,-.26,.16,.045,.05,knurl)+ticks(60,1.362,.23,5,.05),.66,2.62))
R.append((ring(.99,1.30,-.10,.10,barrel)+[(rbox(.10,.18,.10,.015),Rz(2*pi*i/3)@Tr(1.14,0,.08),brass) for i in range(3)]+[(cyl(.03,.03,10),Rz(2*pi*(i+.5)/9)@Tr(1.14,0,.105),bolt) for i in range(9)],.26,1.17))
R.append((ring(1.05,1.32,-.19,.19,barrel)+ribs(48,1.325,-.15,.02,.10,.05,knurl)+ticks(48,1.322,.10,4,.045)+[(lathe([(1.315,.150),(1.330,.150),(1.330,.172),(1.315,.172)],160),I,brass)],-.16,-.72))
R.append((ring(.92,1.24,-.16,.16,barrel)+ticks(36,1.242,.08,3,.06)+[(cyl(.05,.05,16),Rz(.6)@Tr(1.24,0,-.04)@Ry(pi/2),acc)],-.56,-2.12))
R.append((ring(.90,1.30,-.07,.07,brass)+[(rbox(.12,.40,.05,.01),Rz(2*pi*i/3)@Tr(1.0,0,-.08),brass) for i in range(3)]+[(cyl(.035,.03,6),Rz(2*pi*(i+.5)/6)@Tr(1.14,0,-.07),bolt) for i in range(6)],-.82,-3.45))
for i,(p,c,o) in enumerate(R): parts.append((obj(join(p,f'r{i}'),f'r{i}',parent=hold),c,o))
# iris: eleven curved leaves, each turning on its own pin
nl=11; bm=[]; n=18; Ro=.96
def leafmesh():
    v=[];f=[]; a0,a1=-.25,1.75
    for z in(-.004,.004):
        for k in range(n+1): a=a0+(a1-a0)*k/n; w=.30*math.sin(pi*min(max(k/n,.04),.97))**.5; [v.append(((.80+q*w)*math.cos(a),(.80+q*w)*math.sin(a),z)) for q in(-1,.52)]
    M=2*(n+1)
    for k in range(n): a,b_,c,d=2*k,2*k+1,2*k+3,2*k+2; f+= [(a+M,b_+M,c+M,d+M),(a,d,c,b_),(a,a+M,d+M,d),(b_,c,c+M,b_+M)]
    return mesh(v,f,'leaf')
irisE=empty('iris',hold); lm=leafmesh(); leaves=[]
for i in range(nl): o=obj(lm,f'leaf{i}',leaf,irisE); leaves.append((o,2*pi*i/nl,i))
irr=obj(join(ring(.93,1.04,-.05,.05,barrel)+ring(.80,.94,-.055,-.045,barrel)+[(cyl(.02,.03,10),Rz(2*pi*i/nl)@Tr(.97,0,.05),bolt) for i in range(nl)],'irr'),'irr',parent=irisE)
back=obj(cyl(.90,.02,64),'back',lite,hold) if MODE=='real' else None
def iris(open_):
    """0 = nearly shut, 1 = wide open."""
    for o,a,i in leaves: o.matrix_local=Rz(a)@Tr(.90,0,(i-nl/2)*.0035)@Rz(.62*(1-open_)-.02+0)@Tr(-.90,0,0)@Ry(.012)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lens_path.py')).read())
camera(cam_at,F0,F1,2.0 if MODE=='real' else None)
if MODE=='real':
    world((.005,.013,.015),1.)
    area((3.0,-3.2,3.6),(0,0,0),(3.6,1.6),190,(.80,1.,.94)); area((4.5,4.2,.6),(.6,0,0),(1.6,3.8),130,(.35,.95,.80)); area((5.5,-3.8,-1.8),(.8,0,0),(1.4,1.4),70,(1,.45,.66)); area((-2,-3.8,1.6),(0,0,0),(5,.5),120,(.8,1,.95)); area((-1.5,3.0,4.0),(0,0,0),(5,.5),170,(.6,1.,.85)); area((7.5,2.2,3.2),(1,0,0),(1.0,2.2),60,(1,1,1)); area((-3.4,-1.6,1.2),(-.8,0,0),(1.5,1.5),70,(1,.55,.72))
    l=area((.16,-.50,.50),(-.05,.1,-.1),(.3,.3),2.6,(1,.80,.62)); l=area((.16,.55,-.30),(-.05,0,0),(.3,.3),1.6,(.4,1,.8))
NOG=os.environ.get('NOGLASS')=='1'
run(MODE,OUT,F0,F1,ST,per)
