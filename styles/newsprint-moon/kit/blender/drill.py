import sys; sys.path.insert(0,'/home/user/w/b')
from lib import *
import tools as T
w,h,spp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
s=reset(w,h,spp,exposure=.2)
def area(loc,look,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=.10
top=rough('top',(.42,.36,.30),.45,3,.6,50,.1); card=M('card',(.80,.78,.7),.85).m; ink=M('ink',(.02,.02,.02),.6).m; back=rough('back',(.10,.10,.10),.9,2,.7)
box(-1,-1,-.05,1,.6,0,top); box(-2,.55,-.1,2,.6,2,back)
for i in range(5): box(-.62+i*.27,.38,0,-.38+i*.27,.53,.30+.08*((i*7)%3),card if i%2 else T.mat('alu'),.004)
e=T.group(T.drill([(-.082,0,-.10),(-.084,0,-.112),(-.12,.03,-.108),(-.22,.12,-.108),(-.42,.05,-.108)]),(.0,0,.1075),1,(0,0,math.radians(18)))
box(.045,-.20,.0,.185,-.115,.0015,card,0,(0,0,.16)); text('No. 14',(.115,-.152,.0016),.030,ink,(0,0,.16),.0003); [box(.06,-.188+j*.012,.0015,.17,-.187+j*.012,.0018,ink,0,(0,0,.16)) for j in range(2)]
area((-.5,-.7,.8),(0,0,.06),.25,13); area((.8,.1,.5),(0,0,.1),.3,5); 
camera((.12,-.72,.30),(.015,.0,.075),62,5.6)
render(out)
