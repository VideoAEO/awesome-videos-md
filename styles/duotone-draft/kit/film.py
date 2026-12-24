"""Joins the drawings and the lifelike frames into the film.  python film.py out.mp4 [f0 f1 step] | sheet: python film.py sheet.jpg f f f ..."""
import sys,os,functools; R=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[R,R+'/k']; from ink import hexc,read; import numpy as np, cv2, skia, math, subprocess
from noise import fbm; import numba as nb, mist
from mathutils import Vector
R=os.path.dirname(os.path.abspath(__file__)); W,H=1280,720; FPS=24; YY,XX=np.mgrid[0:H,0:W].astype(np.float32); ut=np.float32
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ease(a,b,x): t=np.clip((x-a)/(b-a),0,1); return 1-(1-t)**4
from importlib import util
def path(n):
    G={**core(),'Vector':Vector,'math':math,'np':np}; exec(open(f'{R}/k/{n}_path.py').read().split('\nif MODE')[0],G); PATH[n]=G; return G['cam_at']
PATH={}
def core():
    s=open(R+'/k/core.py').read(); i=s.index('def lerpkeys'); j=s.index('def camera('); g={'np':np,'math':math,'Vector':Vector,'pi':math.pi}; exec(s[i:j],g)
    g['ss']=lambda a,b,x:float(globals()['ss'](a,b,x)); g['ease']=lambda a,b,x:float(globals()['ease'](a,b,x)); g['io']=lambda a,b,x:(lambda t:8*t**4 if t<.5 else 1-8*(1-t)**4)(min(max((x-a)/(b-a),0.),1.)); return g
CAM={n:path(n) for n in('lens','valley','board','wheel','loop')}
def proj(cam,p):
    l,t,ln,ro=cam[:4]; f=(Vector(t)-Vector(l)).normalized(); r=f.cross(Vector((0,0,1))); r=r.normalized() if r.length>1e-5 else Vector((1,0,0)); u=r.cross(f); c,s=math.cos(ro),math.sin(ro); r,u=r*c+u*s,u*c-r*s; q=Vector(p)-Vector(l); z=q.dot(f); k=ln/36*W/z; return W/2+q.dot(r)*k,H/2-q.dot(u)*k
# ---- pictures
@functools.lru_cache(6)
def png(p): 
    a=cv2.imread(p,-1)
    if a is None: raise FileNotFoundError(p)
    return a
def drawn(k,f):
    a=png(f'{R}/fr/D{k}/{f:04d}.png').astype(ut)/255; return a[...,[2,1,0,3]] if a.shape[2]==4 else np.dstack([a[...,::-1],np.ones((H,W),ut)])
def real(k,f):
    a=cv2.resize(png(f'{R}/fr/{k}/{f:04d}.png').astype(ut)/255,(W,H),interpolation=cv2.INTER_LANCZOS4)[...,::-1]; return np.clip(a+(a-cv2.GaussianBlur(a,(0,0),1.1))*.35,0,1)
def depth(k,f): return cv2.resize(np.load(f'{R}/fr/D{k}/{f:04d}.npy').astype(ut),(W,H),interpolation=cv2.INTER_LINEAR)
_n=cv2.resize(cv2.GaussianBlur(np.random.default_rng(5).random((90,160)).astype(ut),(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC); _n=(_n-_n.min())/(np.ptp(_n))
def sweep(p,ang=-28,w=.20,dep=None,kd=0.):
    """0..1 mask: a soft slanted front crosses the picture as p goes 0..1."""
    a=math.radians(ang); v=(XX/W-.5)*math.cos(a)-(YY/H-.5)*math.sin(a)*H/W; h=(.5*abs(math.cos(a))+.5*abs(math.sin(a))*H/W); v=(v+h)/(2*h); v=v*.90+_n*.10
    if dep is not None: v=v*(1-kd)+dep*kd
    return ss(0,1,(p*(1+w)-v)/w)[...,None]
def grid(col,line,step=64,off=(0,0),k=.5):
    im=np.ones((H,W,3),ut)*hexc(col); l=np.minimum(np.abs((XX+off[0])%step-step/2),np.abs((YY+off[1])%step-step/2)); a=np.clip(1.0-l,0,1)[...,None]*k; return im*(1-a)+hexc(line)*a
# ---- words
TF={w:skia.Typeface.MakeFromFile(f'{R}/fonts/AS-{w}.ttf') for w in(500,600,700)}
def canvas(): s=skia.Surface(W,H); s.getCanvas().clear(0); return s
def lay(im,s,shadow=0):
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType).astype(ut)/255
    if shadow: b=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),(W,H))[...,None]; im=im*(1-np.clip(b*shadow,0,.6))
    return im*(1-a[...,3:])+a[...,:3]
_cv=np.exp(-((XX/760)**2+((H-YY)/330)**2))[...,None]
def corner(im,t,t0,t1,k=.62):
    '''Quietly darken the corner under a sentence while it is on screen.'''
    a=float(ss(0,.5,t-t0)*(1-ss(0,.4,t-t1))); return im*(1-_cv*k*a) if a>0 else im
def words(c,lines,t,t0,t1,x,y,size=58,col=(16,16,20),align='c',wt=600):
    """Words fade in one after another, a touch from below; they leave the same way, quicker."""
    if t<t0 or t>t1+.5: return
    F=skia.Font(TF[wt],size); F.setSubpixel(True); F.setEdging(skia.Font.Edging.kAntiAlias); n=0; sp=F.measureText(' ')
    for i,l in enumerate(lines):
        w=F.measureText(l); px=x-(w/2 if align=='c' else 0)
        for q in l.split(' '):
            a=float(ss(0,.34,t-t0-n*.085))*(1-float(ss(0,.22,t-t1-n*.03))); g=1-a
            if a>0: c.drawString(q,px,y+i*size*1.16+(1-float(ease(0,.5,t-t0-n*.085)))*size*.16,F,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*a))))
            px+=F.measureText(q)+sp; n+=1
# ---- scenes: each takes its own clock in seconds and gives RGB
def fr(t): return int(round(t*FPS))
_pc={}
def profile():
    if 'p' not in _pc:
        s=open(R+'/k/lens.py').read().split('\n'); g={'np':np,'math':math,'pi':math.pi}; i=next(j for j,l in enumerate(s) if l.startswith('def elem_prof')); j=next(j for j,l in enumerate(s) if l.startswith('ELEM')); src=[]
        for l in s[i:]:
            if src and l and not l[0].isspace(): break
            src.append(l)
        exec('\n'.join(src)+'\n'+s[j].split('#')[0],g); _pc['p']=np.array(g['elem_prof'](*g['ELEM'][0][:4])); _pc['x']=g['ELEM'][0][5]
    return _pc['p'],_pc['x']
AX=lambda x,r:(x,0,r)
def sc_lens(t):
    f=fr(t); page=grid('#FCFDFC','#0A5C44',64,(t*9,t*4),.16); im=page
    if t<6.36: a=drawn('ld',min(f,153)); im=a[...,:3]+(1-a[...,3:])*page
    if t<1.9:
        P,x0=profile(); pts=[proj(CAM['lens'](t),AX(x0+p[1],p[0])) for p in P]; seg=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(pts),axis=0).T))]; k=float(ss(.15,1.22,t))*seg[-1]; s=canvas(); c=s.getCanvas(); a=1-float(ss(1.3,1.55,t)); pa=skia.Path(); pa.moveTo(*pts[0]); e=pts[0]
        for q,l0,l1 in zip(range(len(pts)-1),seg[:-1],seg[1:]):
            u=min(max((k-l0)/(l1-l0+1e-6),0),1); e=(pts[q][0]+(pts[q+1][0]-pts[q][0])*u,pts[q][1]+(pts[q+1][1]-pts[q][1])*u)
            if u>0: pa.lineTo(*e)
            if u<1: break
        c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeJoin=skia.Paint.kRound_Join,Color=skia.Color(10,92,68,int(255*a))))
        ax=[proj(CAM['lens'](t),AX(x0+q,0)) for q in(-1.25,1.25)]; c.drawLine(*ax[0],*ax[1],skia.Paint(AntiAlias=True,StrokeWidth=1.5,Style=skia.Paint.kStroke_Style,PathEffect=skia.DashPathEffect.Make([10,7],0),Color=skia.Color(240,96,158,int(230*a*float(ss(0,.3,t))))))
        c.drawRect(skia.Rect.MakeXYWH(e[0]-7,e[1]-7,14,14),skia.Paint(AntiAlias=True,Color=skia.Color(10,92,68,int(255*a)))); hx,hy=e[0]+6,e[1]+6; ar=skia.Path(); ar.addPoly([skia.Point(hx+dx*1.5,hy+dy*1.5) for dx,dy in((0,0),(0,17),(4.4,13.2),(7.4,19.6),(10.2,18.3),(7.3,12),(12.6,12))],True); c.drawPath(ar,skia.Paint(AntiAlias=True,Color=skia.Color(255,92,150,int(255*a)))); c.drawPath(ar,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2,Color=skia.Color(255,255,255,int(255*a)))); im=lay(im,s)
    if t>5.05:
        r=real('lr',min(max(f,120),224)); m=sweep(ss(5.05,6.3,t)*.5+np.clip((t-5.05)/1.25,0,1)*.5) if t<6.36 else 1.; im=im*(1-m)+r*m
    im=im+(1-im)*float(ss(8.45,8.95,t)); s=canvas(); words(s.getCanvas(),['Start with','one line.'],t,.25,1.75,120,330,58,align='l'); im=lay(im,s)
    im=corner(im,t,6.1,7.75); s=canvas(); words(s.getCanvas(),['See it real','before you build it.'],t,6.25,7.75,CAP['lens'][0],CAP['lens'][1],56,(255,255,255),CAP['lens'][2]); return lay(im,s,.9)
CAP={'lens':(80,560,'l'),'wheel':(80,560,'l'),'valley':(80,560,'l')}
def sc_board(t):
    f=fr(t); im=None
    if t<3.12: a=drawn('bd',min(f,76)); im=a[...,:3]+(1-a[...,3:])*hexc('#FDFCF7')
    if t>1.95: r=real('br',min(max(f,46),119)); m=sweep(np.clip((t-1.95)/1.15,0,1),152) if t<3.12 else 1.; im=r if im is None else im*(1-m)+r*m
    return im+(1-im)*(1-float(ss(0,.5,t)))
W_H=720; fall=PATH['wheel']['fall']
def sc_wheel(t):
    f=fr(t); blue=t>5.5; page=grid('#FFF1EF','#6A1230',64,(-t*8,t*5-W_H*fall(t)),.16) if not blue else grid('#FFF8F1','#8F3410',64,(-t*8,t*5-W_H*fall(t)),.16)
    dr=t<3.64 or t>7.36; im=None
    if dr:
        a=drawn('td',min(max(f,0),244)); al=a[...,3:]; k=fall(t)
        if k>0:                                 # the page slides up and the next place rises from below
            y0=int(round(H*(1-k))); v=np.ones((H,W,3),ut); v[y0:]=sc_val(max(t+T0-V0,0))[:H-y0]; m=ss(y0-40,y0+170*(1-k)**.5+1,YY)[...,None]*float(ss(0,.03,k)); page=page*(1-m)+v*m; q=1-float(ss(.86,1,k)); a=a.copy(); a[...,:3]*=q; al=al*q
        im=a[...,:3]+(1-al)*page
    if 2.4<t<8.62:
        r=real('tr',min(max(f,57),207)); d=None; q=1.
        if t<3.64: q=sweep(np.clip((t-2.4)/1.2,0,1),205,dep=np.clip((depth('td',f)-6)/8,0,1),kd=.25)
        elif t>7.36: q=1-sweep(np.clip((t-7.4)/1.2,0,1),-30,dep=np.clip((depth('td',f)-4)/8,0,1),kd=.25)
        im=r if im is None else im*(1-q)+r*q
    im=corner(im,t,4.3,6.9,.72); s=canvas(); words(s.getCanvas(),['Run it before','anyone cuts metal.'],t,4.5,6.9,CAP['wheel'][0],CAP['wheel'][1],56,(255,255,255),CAP['wheel'][2]); return lay(im,s,.9)
def sc_val(t):
    f=fr(t); im=None; w=hexc('#FFFDFB')
    if t<4.64: a=drawn('vd',min(max(f,0),112)); im=1-np.clip((1-a[...,:3])*(1.55-.45*float(ss(.6,3.2,t))),0,1)
    if t>3.2:
        g=min(max(f,76),214); d=read(f'{R}/fr/vh/{g:04d}.exr'); r=mist.haze(real('vr',g),d,CAM['valley'](g/FPS),g/FPS).clip(0,1).astype(ut); r=np.clip((r-.5)*1.13+.51,0,1); g_=r.mean(2,keepdims=True); r=np.clip((g_+(r-g_)*1.18)*np.array([1.02,1.,.985],ut),0,1)
        if t<4.64: z=cv2.resize(np.where(d['ma']==0,120,d['z']),(W,H),interpolation=cv2.INTER_LINEAR); far=1-np.clip(np.log(z/6)/np.log(20),0,1); q=sweep(np.clip((t-3.2)/1.4,0,1),-20,w=.28,dep=far,kd=.72); im=im*(1-q)+r*q
        else: im=r
    im=im+(1-im)*float(ss(7.45,8.36,t)); im=1-corner(1-im,t,4.9,7.0,.5); s=canvas(); words(s.getCanvas(),['Try it out','where it will live.'],t,5.1,7.0,CAP['valley'][0],CAP['valley'][1],56,(16,16,20),CAP['valley'][2]); return lay(im,s)
INK=['#2A45E8','#F0609E','#0A7A5A','#F08F1C','#2A45E8']
def sc_loop(t):
    f=fr(t); im=None; tt=t
    if t>4.02:
        a=drawn('pd',min(max(f,96),150)); g=(np.clip((t-4.6)/2.6,0,1))*4; i=min(int(g),3); u=float(ss(.25,.75,g-i)); C=hexc(INK[i])*(1-u)+hexc(INK[i+1])*u; rgb=a[...,:3]+(1-a[...,3:]); base=hexc('#2A45E8'); sat=(rgb.max(2)-rgb.min(2))/(base.max()-base.min()); sat=np.clip(sat*1.35,0,1)[...,None]
        keep=np.where(sat>.06,1.,0.); im=rgb*(1-keep)+(1-sat+C*sat)*keep; a=(1-np.clip(np.abs(im-1).max(2)*4,0,1))[...,None]; pg=grid('#FFFFFF','#2A45E8',64,(0,0),.14*float(1-ss(5.6,6.4,t))); im=im*(1-a)+np.minimum(im,pg)*a
    if t<5.06:
        r=np.clip(real('pr',min(f,121))*(1.07+.08*float(ss(2.2,3.6,t))),0,1); m=1-sweep(np.clip((t-4.05)/1.0,0,1),200) if t>4.02 else 1.; im=r if im is None else im*(1-m)+r*m
    z=1+.045*float(ss(4.6,8.6,t))                # a slow push in, so the last picture never stands still
    if z>1: im=cv2.warpAffine(im.astype(ut),np.array([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]],ut),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return im+(1-im)*(1-float(ss(0,.7,t)))
B0,T0,V0,L0,END=8.95,13.55,22.45,30.75,38.4
def frame(f):
    t=f/FPS
    if t<9.15: im=sc_lens(t); 
    if t>=B0:
        b=sc_board(min(t-B0,4.95)) if t<13.95 else None
        if t<9.15: im=1-(1-b)*float(ss(B0,9.15,t)); 
        elif b is not None: im=b
    if t>=T0 and t<V0+1.2:
        c=sc_wheel(max(t-T0,0))
        if t<13.95: y=np.hypot((XX-W/2)/W,(YY-H/2)/W); q=float(ss(T0,13.92,t)); m=ss(0,1,(q*1.0-y)/.22+.0)[...,None]; pg=hexc('#FFF1EF'); im=im*(1-m)+c*m
        else: im=c
    if t>=V0+1.2 and t<L0+.45: im=sc_val(t-V0)
    if t>=L0:
        l=sc_loop(t-L0); im=l if t>=L0+.1 else im
    return (np.clip(im,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    out=sys.argv[1]
    if out.endswith('.mp4'):
        a=list(map(int,sys.argv[2:])) or [0,int(END*FPS)-1,1]; p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
        for f in range(a[0],a[1]+1,a[2]): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait()
    else:
        ims=[cv2.resize(frame(int(float(q)*FPS)) if '.' in q else frame(int(q)),(640,360),interpolation=cv2.INTER_AREA) for q in sys.argv[2:]]
        while len(ims)%3: ims.append(ims[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)])[...,::-1])
