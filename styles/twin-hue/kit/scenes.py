"""Twin Hue scenes. python scenes.py <scene> full|<comma list of seconds> [scale%] [step/offset]"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys, math; sys.path.insert(0,__file__.rsplit("/",1)[0])
import bpy, product as P, rig as R
from rig import lerp,seg,ease,eio,eo
OUT=ROOT+"/out"
LEN=dict(A=3.0,B=3.2,C=3.4,D=2.72,E=3.4,F=3.4,G=4.0)
TC=P.TC; ZT=P.ZT
def rad(a): return math.radians(a)
def polar(c,r,az,el): return (c[0]+r*math.cos(rad(el))*math.cos(rad(az)),c[1]+r*math.cos(rad(el))*math.sin(rad(az)),c[2]+r*math.sin(rad(el)))
def bg(name,t):
    """backdrop colour per scene (sRGB 0-255), shared with comp.py"""
    if name=="A": return lerp((30,18,34),(58,38,62),ease(t/3))
    if name=="B": return lerp(lerp((58,38,62),(92,68,98),ease(t/1.0)),(246,226,245),ease(seg(t,.95,1.95)))
    if name=="C": return lerp((246,226,245),(234,233,238),ease(seg(t,.05,.3)))
    if name=="D": return lerp((104,122,164),(196,215,251),ease(seg(t,.25,1.15)))
    if name=="E": return (196,215,251)
    if name=="F": return (236,235,240)
    if name=="G": return (240,239,243)
def lin(c): return tuple((v/255)**2.2 for v in c)
def build(name,samples=48):
    P.reset(); st=R.Stage(samples=samples); S=R.softbox
    if name=='A': st.sc.render.film_transparent=False; st.backdrop=lambda t: bg(name,t)      # dark on dark: no mask needed
    if name=="A":
        a,l=P.product("lilac"); k=S("k",1.1,5,.5); r=S("r",.5,5,.5); top=S("t",5,1.2,.5); st.track(k,r,top); c=(TC[0],TC[1],.30)
        def fn(t):
            az=lerp(-122,-96,eo(t/3,1.7)); tgt=polar(c,P.TR,az+9,0); st.look(polar(tgt,2.6,az-16,lerp(3.5,13,eo(t/2.6,2))),(tgt[0],tgt[1],lerp(.20,.30,eo(t/2,2))),105,roll=lerp(-3,2,ease(t/3)),f=2.4,focus=polar(c,P.TR,az+4,0))
            s=lerp(-175,-40,ease(t/3)); R.aim(k,polar(c,5,s,26),c); R.aim(r,polar(c,5,s+62,12),c); R.aim(top,(0,3.5,3.2),c)
            u=ease(t/.9); k.color=(1,.90,.98,13*u); r.color=(1,.84,.96,9*u); top.color=(1,.88,1,4.5*u); st.ambient((.8,.55,.8),.05)
    if name=="B":
        a,l=P.product("lilac"); k=S("k",2.2,6,.5); r=S("r",1,6,.5); w=S("w",7,7,.5); st.track(a,k,r,w)
        def fn(t):
            z=seg(t,2.98,3.22)**2; a.rotation_euler=(rad(28*z),rad(-105*z),rad(24*z)); a.location=(0,0,.35*z)      # winds up into the flip
            q=eio(seg(t,.98,1.34),3); d=t/3.2; c=(lerp(-.02,.0,q),lerp(.36,.0,q),.2)
            az=lerp(-104,-62,q)+7*d; el=lerp(70,57,q)-3*d; R_=lerp(3.9,12.8,q)*(1+.05*seg(t,1.3,3.2))
            st.look(polar(c,R_,az,el),(c[0]+lerp(0,.0,q),c[1],c[2]),85,roll=lerp(-14,24,q)+4*d,f=lerp(5,8,q),focus=(c[0],c[1],.35))
            v=ease(seg(t,1.0,1.9)); s=lerp(-6.5,4.5,ease(seg(t,1.45,3.1)))
            R.aim(k,(-4.2,1.5,2.6),(0,.3,0)); k.color=(1,.85,1,lerp(6,4.5,v)*ease(.35+t)); R.aim(r,(4.6,-1.6,1.4),(0,0,0)); r.color=(1,.85,1,lerp(5,6,v))
            R.aim(w,(s,-2.0-.2*s,6.5),(0,0,0)); w.color=(1,.95,1,6.5*ease(seg(t,1.35,1.9))); st.ambient((1,.80,.98),lerp(.05,.42,v))
    if name=="C":
        a,l=P.product("lilac","a"); b,l2=P.product("cobalt","b"); k=S("k",5,5,.5); r=S("r",1.4,8,.5); w=S("w",1.6,8,.5); st.track(a,b,k,r,w); a.rotation_mode='XYZ'
        def fn(t):
            q=eo(seg(t,0,.34),2.6); g=eio(seg(t,.42,1.35),3); d=t/3.4
            a.rotation_euler=(rad(-45*(1-q)),rad(100*(1-q)),rad(-50*(1-q))); a.location=(0,0,.43+1.5*(1-q)); h=eo(seg(t,.04,.42),2.4)
            b.location=(lerp(0,.62,g),lerp(0,-.30,g),-.20-5*(1-h)); b.rotation_euler=(0,0,rad(lerp(0,-34,g)))
            st.look(polar((.12,.10,.12),lerp(11.5,7.3,q)*(1-.05*d),lerp(-62,-38,q)-16*ease(d),lerp(54,27,q)+3*d),(.18,.0,.16),85,roll=lerp(24,-7,q)+3*d,f=5.6,focus=(0,-.2,.7))
            s=lerp(-4.5,5,ease(seg(t,.3,3.2))); R.aim(k,(-3,4.5,5),(0,0,0)); k.color=(1,.97,1,5); R.aim(r,(6,-1,1.6),(0,0,0)); r.color=(1,.97,1,8); R.aim(w,(s,-4,3.6),(0,0,.2)); w.color=(1,1,1,9); st.ambient((.93,.92,1),.40)
    if name=="D":
        a,l=P.product("cobalt"); k=S("k",2.4,7,.5); r=S("r",1.1,7,.5); w=S("w",3,8,.5); st.track(k,r,w)
        def fn(t):
            d=t/2.6; u=ease(seg(t,.2,1.1)); st.look(polar((.0,.42,.1),7.6-.5*d,lerp(-36,-66,eo(d,1.6)),lerp(30,40,d)),(-.1,.10,.12),80,roll=lerp(38,27,d),f=4,focus=(0,.1,.35))
            R.aim(k,(-4,3.5,3.2),(0,0,0)); k.color=(.86,.93,1,lerp(1.6,6,u)); R.aim(r,(4.5,-3,1.2),(0,0,0)); r.color=(.86,.93,1,lerp(3,7,u)); s=lerp(-7,5.5,ease(seg(t,.35,2.5))); R.aim(w,(s,-2.6,5.2),(0,0,0)); w.color=(.95,.98,1,8*ease(seg(t,.3,.8))); st.ambient((.72,.84,1),lerp(.08,.27,u))
    if name=="E":
        a,l=P.product("cobalt"); k=S("k",2.4,6,.5); r=S("r",1.2,7,.5); w=S("w",1.5,1.1,.3); st.track(k,r,w,l); L0=(TC[0]+P.BIG[0],TC[1]+P.BIG[1],ZT)
        def fn(t):
            q=eio(seg(t,.95,2.05),2.6); s0=t/3.4
            p0=polar((.35,-.15,.38),3.5-.25*s0,-50-14*eo(t/1.6,1.4),19+3*s0); p1=(L0[0]-.10+.12*s0,L0[1]-.42+.15*s0,L0[2]+lerp(1.55,1.18,seg(t,1.5,3.4)))
            tg=lerp((.20,-.10,.32),(L0[0],L0[1],L0[2]-.12),eio(seg(t,.8,1.75),2.2)); st.look(lerp(p0,p1,q),tg,75,roll=lerp(9,-10,ease(s0)),f=lerp(4,5.6,q),focus=tg)
            R.aim(k,(-4,3.5,3),(0,0,0)); k.color=(.86,.93,1,lerp(6,1.6,q)); R.aim(r,(4,-3.6,1.3),(0,0,0)); r.color=(.9,.95,1,lerp(7,2,q)); z=seg(t,1.5,3.2)
            R.aim(w,(L0[0]+lerp(-1.4,1.0,z),L0[1]+lerp(1.7,1.1,z),ZT+2.0),(L0[0],L0[1],ZT-.1),.4); w.color=(.80,.92,1,8*ease(seg(t,1.3,1.9))); l.color=(1,.93,.80,34*ease(seg(t,2.62,3.2))**2); st.ambient((.72,.84,1),lerp(.32,.05,q))
    if name=="F":
        a,l=P.product("lilac","a"); b,l2=P.product("cobalt","b"); k=S("k",5,5,.5); r=S("r",1.3,8,.5); w=S("w",.9,3,.5); st.track(a,b,k,r,w); an=rad(-86); T=(TC[0]+.672*math.cos(an),TC[1]+.672*math.sin(an),ZT)
        def fn(t):
            q=eio(seg(t,1.0,2.15),2.8); d=eo(t/1.6,1.6); ao=lerp(-1.5,0,d); a.location=(0,ao,0); b.location=(-2.42,lerp(1.5,-.35,d),0)
            p0=polar((-1.0,-.1,0),11.5,-80+8*t/2,62); T2=(T[0]+.10,T[1]+.03+ao,T[2]); p1=polar(T2,1.75-.12*t/3.4,-118+10*seg(t,2,3.4),50); st.look(lerp(p0,p1,q),lerp((-1.12,.02,.1),T2,eio(seg(t,.9,1.9),2.4)),80,roll=lerp(-17,14,ease(t/2.6)),f=lerp(8,5,q),focus=lerp((-1.1,0,.3),T2,q))
            o=1-ease(seg(t,2.55,3.3)); R.aim(k,(-4,4.5,5),(-1,0,0)); k.color=(1,.96,1,lerp(5.5,2.2,q)*o); R.aim(r,(5.5,-2,2),(0,0,0)); r.color=(1,.97,1,lerp(8,2.4,q)*o)
            z=seg(t,1.7,3.1); R.aim(w,(lerp(-1.6,2.2,z),T[1]+2.2,ZT+2.3),T); w.color=(1,.96,1,11*ease(seg(t,1.6,2.0))*(1-ease(seg(t,2.95,3.35)))); st.ambient((.95,.9,1),lerp(.42,.12,q)*o)
    if name=="G":
        a,l=P.product("lilac","a"); b,l2=P.product("cobalt","b"); k=S("k",7,5,.5); r=S("r",1.4,7,.5); w=S("w",1.6,7,.5); st.track(k,r,w); st.sc.cycles.samples=samples+14; st.hide=[]
        a.rotation_euler=(rad(90),0,rad(-20)); a.location=(.78,.55,P.H/2); b.scale=(.74,)*3; b.rotation_euler=(rad(90),0,rad(16)); b.location=(2.22,-.55,P.H*.37)
        me=bpy.data.meshes.new("fl"); me.from_pydata([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[],[(0,1,2,3)]); fl=bpy.data.objects.new("fl",me); st.sc.collection.objects.link(fl); fl.is_shadow_catcher=True; fl.visible_glossy=False; st.hide=[fl]
        def fn(t):
            d=eo(t/4,1.7); u=ease(seg(t,.05,.75)); st.look(polar((0,0,1.15),11.6-.4*d,-87+5*d,9),(.10,0,1.42),62,f=8,focus=(1.6,-.2,1))
            R.aim(k,(-3.5,-4,6),(1.8,0,1.4)); k.color=(1,.99,1,5.2*u); R.aim(r,(-4.5,-2.5,2.2),(1.7,0,1)); r.color=(1,.98,1,6*u); s=lerp(-2,8,ease(seg(t,.7,3.8))); R.aim(w,(s,-6,3.4),(1.8,0,.9)); w.color=(1,1,1,12*u); st.ambient((.95,.95,1),lerp(.08,.42,u))
    return st,fn
BLUR=set("BCEF")
if __name__=="__main__":
    n=sys.argv[1]; scale=int(sys.argv[3]) if len(sys.argv)>3 else 100; N=round(LEN[n]*R.FPS)
    st,fn=build(n, 12); 
    if sys.argv[2]=="full":
        a,b=map(int,(sys.argv[4] if len(sys.argv)>4 else "1/0").split("/")); st.bake(fn,range(-1,N+2),n in BLUR); fs=range(b,N,a)
        if n=="E":                                                       # the fast swing over the lettering needs more samples
            st.sc.cycles.samples=40; st.render([f for f in fs if 22<=f<=54],f"{OUT}/{n}",scale); st.sc.cycles.samples=12
        st.render(fs,f"{OUT}/{n}",scale)
        if n!="A": st.mask(fs,f"{OUT}/{n}m",scale,getattr(st,"hide",()))
    else:
        fs=[round(float(x)*R.FPS) for x in sys.argv[2].split(",")]; st.bake(fn,range(-1,N+2),n in BLUR); print('backdrop error',getattr(st,'err',0)); st.render(fs,f"{OUT}/s{n}",scale); n!="A" and st.mask(fs,f"{OUT}/s{n}m",scale,getattr(st,"hide",()))
