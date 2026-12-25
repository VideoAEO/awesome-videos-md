"""Turn a thin handwriting font into pen strokes, so words can write themselves.
python3 trace_font.py <font.ttf> <out.js>   (needs pillow, numpy, scikit-image)"""
import sys,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from skimage.morphology import skeletonize
from scipy.ndimage import gaussian_filter1d,binary_closing
EM=400;PAD=160;CH='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789?!.,+-\'&%:/>='
F=ImageFont.truetype(sys.argv[1],EM)
N8=[(-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1)]
def glyph(c):
    adv=F.getlength(c);im=Image.new('L',(int(adv)+2*PAD,EM*2),0);ImageDraw.Draw(im).text((PAD,EM*1.4),c,font=F,fill=255,anchor='ls')
    sk=skeletonize(np.array(im)>110);P={(x,y) for y,x in zip(*np.nonzero(sk))}
    nb=lambda p:[(p[0]+a,p[1]+b) for a,b in N8 if (p[0]+a,p[1]+b) in P]
    # remove corner pixels so the line is one pixel wide everywhere
    J={p for p in P if len(nb(p))>2}
    # group junction pixels
    grp={};gid=0
    for p in J:
        if p in grp: continue
        st=[p];grp[p]=gid
        while st:
            q=st.pop()
            for r in nb(q):
                if r in J and r not in grp: grp[r]=gid;st.append(r)
        gid+=1
    cen=[np.mean([p for p in grp if grp[p]==i],0) for i in range(gid)]
    R=P-J;seen=set();seg=[]
    def walk(p):
        path=[p];seen.add(p)
        while 1:
            n=[q for q in nb(path[-1]) if q in R and q not in seen]
            if not n: break
            n.sort(key=lambda q:abs(q[0]-path[-1][0])+abs(q[1]-path[-1][1]));path.append(n[0]);seen.add(n[0])
        return path
    ends=[p for p in R if len([q for q in nb(p) if q in R])<=1]
    for p in sorted(ends)+sorted(R):
        if p in seen: continue
        path=walk(p)
        def jn(q):
            g=[grp[r] for r in nb(q) if r in J];return g[0] if g else None
        a,b=jn(path[0]),jn(path[-1])
        if len(path)<=2 and a is not None: b=next((grp[r] for r in nb(path[-1]) if r in J and grp[r]!=a),b if b!=a else None)
        pts=[np.array(q,float) for q in path]
        if a is not None: pts=[cen[a]]+pts
        if b is not None: pts=pts+[cen[b]]
        loop=a is None and b is None and len(path)>12 and math.dist(path[0],path[-1])<4
        if loop: pts.append(pts[0])
        ln=sum(np.linalg.norm(pts[i+1]-pts[i]) for i in range(len(pts)-1))
        if ln<20 and (a is None)!=(b is None): continue      # spur
        seg.append([a,b,pts])
    # join segments that carry straight on through a junction
    def dirn(pts,at0):
        q=pts if at0 else pts[::-1];k=min(len(q)-1,22);v=q[k]-q[0];return v/(np.linalg.norm(v)+1e-9)
    ch=True
    while ch:
        ch=False;best=None
        for g in range(gid):
            E=[(i,e) for i,s in enumerate(seg) for e in(0,1) if s[e]==g]
            for x in range(len(E)):
                for y in range(x+1,len(E)):
                    (i,e),(j,f)=E[x],E[y]
                    if i==j: continue
                    d=float(dirn(seg[i][2],e==0)@dirn(seg[j][2],f==0))
                    lim=-.35 if len(E)>2 else 2
                    if d<lim and (best is None or d<best[0]): best=(d,i,e,j,f)
        if best:
            _,i,e,j,f=best;A,B=seg[i],seg[j]
            pa=A[2] if e==1 else A[2][::-1];pb=B[2] if f==0 else B[2][::-1]
            new=[A[0] if e==1 else A[1],B[1] if f==0 else B[0],pa+pb[1:]]
            seg=[s for k,s in enumerate(seg) if k not in(i,j)]+[new];ch=True
    out=[]
    for a,b,pts in seg:
        p=np.array(pts)
        if len(p)>8:
            closed=np.linalg.norm(p[0]-p[-1])<3
            q=gaussian_filter1d(p,5,axis=0,mode='wrap' if closed else 'nearest')
            if not closed:q[0],q[-1]=p[0],p[-1]
            p=q
        # direction: down for upright strokes, left to right for flat ones; round letters start top right
        d=p[-1]-p[0]
        if np.linalg.norm(d)<3: k=int(np.argmax(p[:,0]-p[:,1]));p=np.r_[p[k:],p[:k+1]];p=p if p[min(12,len(p)-1)][0]<p[0][0] else p[::-1]
        elif (abs(d[1])>abs(d[0])*.6 and d[1]<0) or (abs(d[1])<=abs(d[0])*.6 and d[0]<0): p=p[::-1]
        s=max(1,len(p)//max(6,int(len(p)/9)));p=np.r_[p[::s],p[-1:]]
        p=(p-[PAD,EM*1.4])/EM;out.append(p)
    out.sort(key=lambda p:p[:,0].min()+.25*p[0][1]+(.6 if len(p)<3 else 0))
    return dict(a=round(adv/EM,4),s=[[[round(float(x),4),round(float(y),4)] for x,y in p] for p in out])
G={c:glyph(c) for c in CH}
open(sys.argv[2],'w').write('// pen strokes traced from Shadows Into Light (OFL), units = em, baseline at y 0\nconst GLYPHS='+json.dumps(G,separators=(',',':'))+';\n')
print(len(G),{c:len(g['s']) for c,g in G.items()})
