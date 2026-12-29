"""simple old hand tools from flat outlines, in the x-z plane, centred, about 0.35 m tall"""
from lib import *
_m={}
def mat(k):
    if k not in _m or _m[k].name not in bpy.data.materials:
        _m[k]={'steel':lambda:rough('steel',(.40,.41,.42),.32,9,.7,140,.06,1),'handle':lambda:rough('handle',(.40,.20,.07),.42,6,.65,60,.06),'redp':lambda:paint('redp',(.42,.03,.02),.35,.8),'blk':lambda:M('blk',(.015,.015,.017),.4).m,'alu':lambda:rough('alu',(.52,.53,.54),.34,7,.75,160,.05,1),'paintline':lambda:M('paintline',(.80,.74,.58),.7).m,'greenp':lambda:paint('greenp',(.03,.14,.08),.4,.8)}[k]()
    return _m[k]
def arc(cx,cz,r,a0,a1,n=16): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rrect(x0,z0,x1,z1,r=.01): return arc(x1-r,z1-r,r,0,90,6)+arc(x0+r,z1-r,r,90,180,6)+arc(x0+r,z0+r,r,180,270,6)+arc(x1-r,z0+r,r,270,360,6)
# every tool: list of (outline, thickness, material, y offset, bevel), holes as lists
P={
'hammer':[([(-.016,-.19),(.016,-.19),(.019,-.10),(.013,0),(.012,.12),(-.012,.12),(-.013,0),(-.019,-.10)],.024,'handle',0,.008),
          (rrect(-.018,.105,.018,.165,.006),.032,'steel',0,.004),
          ([(.018,.112),(.055,.112),(.058,.108),(.078,.108),(.078,.162),(.058,.162),(.055,.158),(.018,.158)],.034,'steel',0,.008),
          ([(-.018,.158),(-.05,.155),(-.085,.135),(-.108,.10),(-.112,.103),(-.098,.145),(-.07,.168),(-.018,.166)],.026,'steel',0,.004)],
'saw':[([(-.052,.10),(-.024,-.34),(-.014,-.35),(.030,-.35)]+[q for i in range(43) for q in((.030+.036*i/43,-.35+.45*i/43),(.037+.036*i/43,-.35+.45*(i+.35)/43))]+[(.066,.10)],.0025,'steel',0,0),
       ([(-.075,.09),(-.06,.075),(.05,.07),(.085,.10),(.075,.13),(.082,.17),(.10,.205),(.08,.225),(.05,.215),(-.02,.225),(-.055,.235),(-.075,.215),(-.05,.19),(-.055,.14)],.022,'handle',0,.007,arc(.008,.150,.030,0,360,24)[:-1])],
'spanner':[([(-.014,-.13),(.014,-.13),(.011,.10),(-.011,.10)],.010,'steel',0,.003),
           (arc(0,.135,.040,68,-248,26)+[(-.012,.135),(-.006,.120),(.006,.120),(.012,.135)],.013,'steel',0,.003),
           (arc(0,-.155,.032,112,428,26)[::-1]+[],.012,'steel',0,.003)],
'driver':[(rrect(-.016,.04,.016,.15,.012),.030,'redp',0,.011),(rrect(-.004,-.15,.004,.045,.002),.008,'steel',0,.003)],
'level':[(rrect(-.03,-.24,.03,.24,.004),.022,'handle',0,.003),(rrect(-.018,-.035,.018,.035,.01),.025,'steel',0,.002),(rrect(-.010,-.022,.010,.022,.008),.027,'greenp',0,.004)],
}
def curve2d(pts,th,mt,bev,hole=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(0,th/2-bev); c.bevel_depth=bev; c.bevel_resolution=3; c.offset=-bev
    sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,(x,z) in zip(sp.points,pts): p.co=(x,z,0,1)
    sp.use_cyclic_u=True
    if hole:
        h=c.splines.new('POLY'); h.points.add(len(hole)-1); h.use_cyclic_u=True
        for p,(x,z) in zip(h.points,hole): p.co=(x,z,0,1)
    c.materials.append(mt); o=bpy.data.objects.new('c',c); o.rotation_euler=(math.pi/2,0,0); bpy.context.collection.objects.link(o); return o
def ell(c,r,mt,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=1,location=c,rotation=rot); o=bpy.context.object; o.scale=r; o.data.materials.append(mt); o.data.shade_smooth(); return o
def drill(cord=True):
    """a 1960s metal-bodied pistol drill, pointing +x, about .27 long"""
    a=mat('alu'); O=[]
    O.append(cyl((-.085,0,.05),(.055,0,.05),.036,a,.036,48)); O.append(ell((-.085,0,.05),(.030,.036,.036),a)); O.append(cyl((.055,0,.05),(.085,0,.05),.036,a,.019,48))
    O.append(cyl((.03,0,.05),(.036,0,.05),.0375,mat('blk'),None,48)); O.append(cyl((-.055,0,.05),(-.051,0,.05),.0372,mat('blk'),None,48))
    for i in range(5): O.append(box(-.045+i*.012,-.0375,.040,-.039+i*.012,-.034,.062,mat('blk')))
    O.append(cyl((.085,0,.05),(.090,0,.05),.012,mat('steel'),None,24)); O.append(cyl((.090,0,.05),(.120,0,.05),.018,mat('steel'),.017,32)); O.append(cyl((.120,0,.05),(.136,0,.05),.016,mat('steel'),.007,32)); O.append(cyl((.13,0,.05),(.205,0,.05),.0035,mat('steel')))
    for i in range(10): t=i*math.pi/5; O.append(cyl((.092,.018*math.cos(t),.05+.018*math.sin(t)),(.104,.018*math.cos(t),.05+.018*math.sin(t)),.0022,mat('blk'),None,6))
    g=curve2d([(-.085,.03),(-.035,.025),(-.042,-.02),(-.055,-.085),(-.058,-.105),(-.105,-.105),(-.108,-.085),(-.097,-.02)],.036,a,.012); O.append(g)
    O.append(curve2d([(-.040,.005),(-.028,.0),(-.030,-.018),(-.047,-.028)],.014,mat('redp'),.004))
    if cord:
        c=bpy.data.curves.new('cord','CURVE'); c.dimensions='3D'; c.bevel_depth=.0042; sp=c.splines.new('BEZIER'); pts=[(-.082,0,-.10),(-.085,.0,-.16),(-.15,.0,-.20),(-.19,0,-.10)] if cord is True else cord; sp.bezier_points.add(len(pts)-1)
        for b,p in zip(sp.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
        c.materials.append(mat('blk')); o=bpy.data.objects.new('cord',c); bpy.context.collection.objects.link(o); O.append(o)
    return O
def group(O,loc,k=1,rot=(0,0,0)):
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e)
    for o in O: o.parent=e
    e.location=loc; e.scale=(k,k,k); e.rotation_euler=rot; return e
def hang(n,loc,k=1,tilt=0):
    if n=='drill': return group(drill(False),loc,k,(0,math.radians(tilt),0))
    O=[]
    for p,t,mm,y,b,*hl in P[n]: o=curve2d(p,t,mat(mm),b,hl[0] if hl else None); o.location.y=y; O.append(o)
    return group(O,loc,k,(0,math.radians(tilt),0))
def stand(n,loc,k=1): return hang(n,loc,k,-8)
SIL={'drill':[(-.115,.05),(-.105,.085),(-.085,.092),(.06,.092),(.09,.075),(.125,.074),(.142,.056),(.21,.056),(.21,.043),(.142,.043),(.125,.026),(.09,.025),(.055,.010),(-.022,.008),(-.03,-.03),(-.05,-.088),(-.052,-.112),(-.112,-.112),(-.114,-.085),(-.103,-.02)],
'hammer':[(-.022,-.197),(.022,-.197),(.025,-.10),(.019,.10),(.085,.10),(.085,.170),(-.018,.173),(-.075,.175),(-.105,.15),(-.12,.10),(-.105,.095),(-.08,.13),(-.05,.147),(-.019,.148),(-.019,0),(-.025,-.10)],
'saw':[(-.060,.075),(-.032,-.348),(-.018,-.360),(.044,-.360),(.080,.07),(.095,.10),(.083,.13),(.09,.17),(.11,.207),(.082,.233),(.05,.223),(-.02,.233),(-.055,.243),(-.085,.217),(-.058,.19),(-.063,.14),(-.085,.09)],
'spanner':arc(0,.135,.047,-105,285,30)[1:-1]+arc(0,-.155,.038,98,442,30)[1:-1],
'driver':[(-.022,.157),(.022,.157),(.022,.035),(.009,.03),(.009,-.157),(-.009,-.157),(-.009,.03),(-.022,.035)],
'level':rrect(-.037,-.247,.037,.247,.008)}
def outline(n,loc,k=1,tilt=0,w=.0035):
    c=bpy.data.curves.new('o','CURVE'); c.dimensions='3D'; c.bevel_depth=w; sp=c.splines.new('POLY'); p=SIL[n]; sp.points.add(len(p)-1)
    for q,(x,z) in zip(sp.points,p): q.co=(x,z,0,1)
    sp.use_cyclic_u=True; c.materials.append(mat('paintline')); o=bpy.data.objects.new('o',c); o.rotation_euler=(math.pi/2,0,0); o.scale=(1,1,.12); bpy.context.collection.objects.link(o); return group([o],loc,k,(0,math.radians(tilt),0))
