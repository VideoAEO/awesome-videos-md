"""Small shapes for the board, and the twisted glass loop."""
from core import *
def loop_mesh(R=1.,a=.36,b=.105,turns=2,n=220,m=40,wob=.24):
    """A closed ring whose flat, rounded band twists as it goes round."""
    v=[];uv=[]
    for i in range(n):
        t=2*pi*i/n; c=np.array([R*(1+.10*math.cos(2*t))*math.cos(t),R*(1-.06*math.cos(2*t))*math.sin(t),wob*math.sin(2*t+.5)]); e=1e-3; f_=lambda t:np.array([R*(1+.10*math.cos(2*t))*math.cos(t),R*(1-.06*math.cos(2*t))*math.sin(t),wob*math.sin(2*t+.5)]); T=f_(t+e)-f_(t-e); T/=np.linalg.norm(T); N=np.array([0,0,1.]); N=N-T*(N@T); N/=np.linalg.norm(N); B=np.cross(T,N); tw=turns/2*t+.35
        for j in range(m):
            p=2*pi*j/m; x=a*np.sign(math.cos(p))*abs(math.cos(p))**.8; y=b*np.sign(math.sin(p))*abs(math.sin(p))**.8; X=x*math.cos(tw)-y*math.sin(tw); Y=x*math.sin(tw)+y*math.cos(tw); v.append(c+B*X+N*Y); uv.append((i/n,j/m))
    f=[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)]; me=mesh(v,f,'loop',uv); L=me.uv_layers.active.data
    for q in me.polygons:                                   # close the wrap, so no line or colour jumps at the join
        i,j=divmod(q.index,m)
        for l in q.loop_indices:
            a,b=divmod(me.loops[l].vertex_index,m); L[l].uv=((1. if a<i else a/n),(1. if b<j else b/m))
    return me
def gear(r,n,h,m,hole=.3):
    p=[]
    for i in range(n):
        for u,q in((-.30,1.),(-.17,1.18),(.17,1.18),(.30,1.)): a=2*pi*(i+u)/n; p.append((r*q*math.cos(a),r*q*math.sin(a)))
    k=len(p); v=[(x,y,z) for z in(0,h) for x,y in p]+[(r*hole*x/math.hypot(x,y),r*hole*y/math.hypot(x,y),z) for z in(0,h) for x,y in p]; f=[]
    for i in range(k): j=(i+1)%k; f+=[(i,j,k+j,k+i),(k+i,k+j,3*k+j,3*k+i),(2*k+j,2*k+i,3*k+i,3*k+j)]
    return mesh(v,f,'gear')
def shell(m=None,turns=2.6,n=150,s=18):
    P=[];r=[]
    for i in range(n): u=i/(n-1); a=2*pi*turns*u; q=.16*math.exp(.70*2.05*turns*u/2.0*.92); P.append((q*math.cos(a),q*math.sin(a),.10+q*.30)); r.append(q*.44*(1+.055*math.cos(i*.95)))
    return tube(P,1.,s,prof=None) if False else tube(P,np.array(r)/1.,s)
def text(body,size,loc,m,font,align='LEFT',space=1.05,parent=None,name='txt'):
    c=bpy.data.curves.new(name,'FONT'); c.body=body; c.size=size; c.align_x=align; c.space_line=space; c.font=bpy.data.fonts.load(font,check_existing=True); c.extrude=.0; c.fill_mode='FRONT'; c.resolution_u=8; o=link(bpy.data.objects.new(name,c)); o.location=loc; c.materials.append(m); o.pass_index=900; o.parent=parent; return o
