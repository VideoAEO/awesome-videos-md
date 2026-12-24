"""Flat drawings (panel lines, lamps, black areas) that the car's paint shader projects from the side, front, back and top."""
import numpy as np, cv2, sys, os
O=sys.argv[1]; os.makedirs(O,exist_ok=True); SS=2
class Plate:
    def __init__(s,u0,u1,v0,v1,px): s.b=(u0,v1); s.k=px*SS; s.im=np.zeros((int((v1-v0)*s.k),int((u1-u0)*s.k),3),np.uint8); s.ch=[s.im[:,:,i].copy() for i in range(3)]
    def p(s,pts): return np.round((np.array(pts,float)-[s.b[0],s.b[1]])*[s.k,-s.k]*16).astype(np.int32)
    def line(s,c,pts,w,closed=False): cv2.polylines(s.ch[c],[s.p(pts)],closed,255,max(1,int(round(w*s.k))),cv2.LINE_AA,4)
    def fill(s,c,pts): cv2.fillPoly(s.ch[c],[s.p(pts)],255,cv2.LINE_AA,4)
    def save(s,n): a=np.dstack(s.ch); a=cv2.resize(a,None,fx=1/SS,fy=1/SS,interpolation=cv2.INTER_AREA); cv2.imwrite(f'{O}/{n}.png',a[:,:,::-1]); print(n,a.shape)
def bez(P,n=80):
    from scipy.interpolate import make_interp_spline as M
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; return M(t,P,k=min(3,len(P)-1))(np.linspace(0,t[-1],n))
circ=lambda x,z,r,a0=0,a1=360,n=160:[(x+r*np.cos(a),z+r*np.sin(a)) for a in np.radians(np.linspace(a0,a1,n))]
# R groove, G black trim, B light
s=Plate(-3.05,2.65,0,1.2,1400)
s.line(0,circ(-1.50,.345,.395),.0045)                                           # rear wheel cover
s.line(0,bez([(-.52,.235),(-.60,.36),(-.50,.52),(-.28,.66)]),.0045); s.line(0,bez([(.70,.235),(.78,.40),(.66,.56),(.52,.68)]),.0045)   # door cuts
sk=bez([(1.10,.205),(.5,.235),(-.3,.225),(-1.0,.215),(-1.16,.19)]); s.fill(1,list(sk)+[(-1.16,0),(1.10,0)]); s.fill(1,list(bez([(-1.86,.20),(-2.2,.27),(-2.6,.40),(-2.95,.47)]))+[(-2.95,0),(-1.86,0)])
s.line(2,bez([(.36,.345),(-.10,.335),(-.44,.36)]),.0055)                         # thin light on the flank
s.save('side')
f=Plate(-1.1,1.1,0,1.0,2600)
for m in(1,-1):
    A=bez([(m*.50,.405),(m*.62,.418),(m*.745,.44),(m*.835,.50),(m*.868,.585)]); f.line(1,A,.030); f.line(2,A,.0115)
    for k in range(3): f.line(1,[(m*(.655+.045*k),.350),(m*(.672+.045*k),.392)],.024); f.line(2,[(m*(.655+.045*k),.352),(m*(.672+.045*k),.390)],.0085)
f.fill(1,[(-1.1,.152),(1.1,.152),(1.1,0),(-1.1,0)]); f.save('front')
r=Plate(-1.1,1.1,0,1.2,2600)
L=bez([(-.80,.56),(-.74,.592),(-.5,.602),(0,.606),(.5,.602),(.74,.592),(.80,.56)],200); r.line(1,L,.030); r.line(2,L,.0125); r.save('rear')
t=Plate(-3.05,2.65,-1.1,1.1,1400)
for m in(1,-1):
    t.line(0,bez([(2.30,m*.34),(1.7,m*.44),(1.1,m*.50),(.5,m*.555)]),.004); 
    t.line(0,bez([(-.62,m*.50),(-1.2,m*.45),(-1.9,m*.34),(-2.5,m*.25)]),.004)
    for k in range(9): x=-1.02-.105*k; t.line(1,[(x,m*(.475-.022*k)),(x-.10,m*(.60-.018*k))],.030)
t.line(0,bez([(2.22,-.34),(2.27,0),(2.22,.34)]),.004); t.save('top')
# canopy glass: side view of pillars
c=Plate(-3.05,2.65,0,1.2,1400)
W=np.vstack([bez([(1.06,.655),(.72,.80),(.32,.925),(-.02,.985)]),bez([(-.02,.985),(-.36,.985),(-.72,.935),(-1.02,.84)]),bez([(-1.02,.84),(-.9,.745),(-.62,.715),(-.2,.70),(.4,.676),(1.06,.655)])]); c.fill(1,W); c.line(0,W,.005,True)
c.line(0,bez([(-.30,.70),(-.36,.86),(-.30,.985)]),.004); c.save('glass'); np.save(f'{O}/glass.npy',W)
