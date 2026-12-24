import sys,os,math,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy; from mathutils import Vector; import model as M; from stage import *
WARM=(1,.86,.70); CREAM=(1,.93,.84); FPS=30
def inlay(on):
    for o in bpy.data.objects:
        if o.name.startswith('inlay'): o.hide_render=not on
def first(t):    # 3.6 s: the object comes out of the dark as one wide light rolls over it
    u=t/3.6; e=ease(u); cam(mix((-1.5,-16.5,8.4),(-.6,-16.0,9.4),e),(mix(-.1,.1,e),mix(-.2,0,e),.2),50)
    K.put((mix(17,3.5,e),mix(13,9,e),mix(2.2,12,e)),(0,1,.5),(13,13),mix(1.2,5.0,ease(u*1.1)),CREAM); R.put((-15,6,2.5),(0,0,.5),(3,16),mix(2.5,3.2,e),WARM); T.put((0,16,mix(3,9,e)),(0,0,0),(16,5),mix(2.6,2.2,e),WARM); F.put((0,0,1),(0,0,0),(1,1),0)
    B.put((mix(-.75,.55,e),mix(-.05,-.30,e)),(mix(1.0,1.25,e),mix(.6,.55,e)),mix((.37,.225,.13),(.12,.072,.042),e),(.012,.006,.003))
def collar(t):   # 2.6 s: macro on the dial while a hard-edged light runs round the steps
    u=t/2.6; a=math.radians(mix(-112,-92,ease(u))); c=Vector((*M.DIAL,M.TOP+.62)); p=c+Vector((math.cos(a)*6.0,math.sin(a)*6.0,1.55)); q=c+Vector((math.cos(a+.10)*1.75,math.sin(a+.10)*1.75,-.12))
    cam(p,q,72,-7,(p-(c+Vector((math.cos(a)*1.9,math.sin(a)*1.9,0)))).length,.55)
    g=ease(t/.45); b=math.radians(mix(-165,-40,u*.85+.15*ease(u))); K.put(c+Vector((math.cos(b)*9,math.sin(b)*9,3.4)),c,(4.2,7),9*g,CREAM); R.put(c+Vector((math.cos(b+1.5)*10,math.sin(b+1.5)*10,1.2)),c,(1.2,7),4*g,WARM); T.put(c+Vector((2,9,4)),c,(9,2),1.6*g,WARM); F.put(c+Vector((-3,-3,9)),c,(8,8),.35*g,WARM)
    B.put((.9,-.3),(.8,.6),(.10,.055,.028),(.006,.003,.002),0,g)
def edge(t):     # 1.9 s: a bright slab of light slides down the side, past the keys
    u=t/1.9; x=-M.W/2; cam((x-9.5,mix(-6.2,-5.4,u),1.5),(x,mix(-.75,-.35,u),.02),62,mix(-13,-11,u),None,1.1)
    y=mix(9,-7.5,ease(u)*.6+u*.4); K.put((x-7,y,.1),(x,y,0),(2.6,7.5),7,CREAM,90); R.put((x-1,1,8),(x+2,0,0),(5,14),1.5,WARM); T.put((x-3,-1,-7),(x,0,0),(1.5,14),1.4,WARM); F.put((0,0,1),(0,0,0),(1,1),0)
    B.put((mix(-.9,.7,u),.35),(1.0,.7),(.36,.22,.128),(.015,.008,.004))
def rack(t):     # 2.2 s: out of focus to sharp on the turned disc, light fans turning as we orbit
    u=t/2.2; e=out(u/.55,3); a=math.radians(mix(-140,-104,u*.5+.5*ease(u))); c=Vector((-1.05,-2.75,M.TOP)); p=c+Vector((math.cos(a)*5.6,math.sin(a)*5.6,10.4)); d=(p-Vector((*M.DISC,M.TOP))).length
    cam(p,c,60,mix(22,12,u),mix(d*.42,d,e),.16); q=Vector((*M.DISC,M.TOP)); s=math.radians(mix(-25,70,.4*u+.6*ease(u)))
    for box,k,w,pw,col in((K,0,1.7,15,CREAM),(R,118,1.3,11,WARM),(F,236,1.5,13,CREAM)):      # three narrow lights, one bright fan each
        h=s+math.radians(k); box.put(q+Vector((math.cos(h)*7,math.sin(h)*7,9)),q,(w,9),pw,col)
    T.put((0,14,7),(0,0,0),(18,8),2.0,WARM)
    B.put((mix(1.0,-.4,u),.35),(1.1,.9),(.62,.40,.21),(.05,.028,.014))
def floaty(t):   # 2.9 s: small on black, lying on its side; light arrives from the right and passes over
    inlay(False); u=t/2.9; e=ease((t-.12)/.8); an=mix(24,-20,.55*u+.45*ease(u))
    cam((0,-60,0),(mix(3.4,2.4,u),.2,0),64); ROOT.rotation_mode='QUATERNION'
    from mathutils import Matrix
    ROOT.rotation_quaternion=(Matrix.Rotation(math.radians(an),3,'X')@Matrix.Rotation(math.radians(mix(14,4,u)),3,'Z')@Matrix.Rotation(math.radians(-82),3,'Y')@Matrix.Rotation(math.radians(90),3,'X')).to_quaternion()
    x=mix(24,-16,.5*u+.5*ease(u)); K.put((x,-16,7),(0,0,0),(8,22),12*e,CREAM); R.put((16,-5,2),(0,0,0),(4,18),4.2*e,WARM); T.put((0,-6,15),(0,0,0),(18,5),4*e,WARM); F.put((x-15,-18,-5),(0,0,0),(5,18),9*e,WARM)
    B.put((mix(1.7,1.25,e),-.1),(mix(.8,1.5,ease(u*1.2)),mix(.9,1.5,e)),(.36,.225,.133),(0,0,0),0,e)
def swap(t):     # 3.6 s: the light stutters, flips white, dies, and comes back in the second finish
    inlay(False); u=t/3.6; cam(mix((5.8,-13.0,5.2),(4.6,-13.6,6.3),out(u,2)),(.1,.55,.4),54,mix(9,6,out(u,2)))
    s=t-1.15; blue=s>=.533; on=1.
    if 0<=s<.13 or .2<=s<.265: on=.05
    if .533<=s<.683: on=0.
    if s>=.683: on=ease((s-.683)/.9)
    M.finish(M.INK if blue else M.GOLD); c=(.76,.87,1) if blue else CREAM; w=(.58,.76,1) if blue else WARM; m=(1.75 if blue else 1.)
    K.put((mix(11,5,u),6,10),(0,1,.5),(10,12),5*on*m,c); R.put((14,-3,3),(0,0,.5),(3,16),3.2*max(on,.25 if on==.05 else 0)*m,w); T.put((-5,16,8),(0,0,0),(16,6),2.6*on*m,w); F.put((-15,-4,3),(0,0,0),(4,14),1.6*on*m,w)
    p=(.075,.135,.24) if blue else (.36,.22,.128); g=1 if s<.533 else ease((s-.55)/.5)
    B.put((mix(-.7,-.5,u),.28),(1.1,.85),p,(.002,.004,.010) if blue else (.012,.006,.003),0,g)
def white(t):    # 3.4 s: hard cut to white, the pair glides in and settles
    e=out(t/3.0,4); cam((mix(-10.0,-8.0,e),-24,20),(mix(4.6,2.3,e),mix(-1.6,.1,e),0),43,mix(-22,-18,e))
    K.put((-6,10,18),(2,0,0),(22,22),5.2,(1,.97,.94)); R.put((-18,-7,3),(0,0,0),(10,24),4.2,(1,.96,.92)); T.put((10,18,8),(3,0,0),(26,10),4.2,(1,.97,.94)); F.put((mix(9,5,e),-20,-11),(2,0,0),(34,13),mix(2.2,1.7,e),(1,.96,.92))
    B.o.hide_render=True; r=bpy.context.scene.render; r.film_transparent=True; r.image_settings.color_mode='RGBA'   # finish.py lays it on white
LEN=dict(first=3.6,collar=2.6,edge=1.9,rack=2.2,floaty=2.9,swap=3.6,white=3.4)
def setup(shot,w=1280,h=544,spp=48):
    global K,R,T,F,B,ROOT
    M.FIN.clear(); s=reset(w,h,spp); ROOT=M.build(); K=Box('key',(.75,.6)); R=Box('rim',(.6,.5)); T=Box('top',(.5,.7)); F=Box('fill',(.7,.7)); B=Back()
    if shot in('collar','edge'): K=Box('hard',(.18,.35) if shot=='collar' else (.35,.10))
    if shot=='white':
        # a second unit in ink blue behind the gold one
        old=dict((m.m,m) for m in M.FIN); r2=bpy.data.objects.new('odrell2',None); link(r2); cp={}
        for o in list(ROOT.children):
            n=o.copy(); n.data=o.data.copy(); link(n); n.parent=r2
            for i,mt in enumerate(n.data.materials):
                if mt in old:
                    if mt not in cp:
                        c=mt.copy(); cp[mt]=c; c.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*[x*1.5*old[mt].mul for x in M.INK],1)
                    n.data.materials[i]=cp[mt]
        r2.location=(8.6,1.6,-1.2)
    return s
def render(shot,t,path): globals()[shot](t); bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv; mode,shot=a[1],a[2]; os.makedirs('stills',exist_ok=True)
    if mode=='still':
        s=setup(shot,int(a[3]),int(int(a[3])*544/1280),int(os.environ.get('SPP',32)))
        for t in a[4:]: t0=time.time(); render(shot,float(t),f'stills/{shot}-{float(t):.2f}.png'); print(shot,t,'%.1fs'%(time.time()-t0),flush=True)
    else:
        s=setup(shot,1280,544,int(a[3]) if len(a)>3 else 64); n=round(LEN[shot]*FPS); d=f'frames/{shot}'; os.makedirs(d,exist_ok=True)
        for f in (reversed(range(n)) if 'rev' in a else range(n)):
            p=f'{d}/{f:04d}.png'
            if not os.path.exists(p): render(shot,f/FPS,p)
        print('done',shot,n)
