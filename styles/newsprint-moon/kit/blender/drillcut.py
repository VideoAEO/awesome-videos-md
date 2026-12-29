import sys; sys.path.insert(0,'/home/user/w/b')
from lib import *
import tools as T
w,h,spp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
s=reset(w,h,spp,exposure=.2)
def area(loc,look,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=.10
top=rough('top',(.42,.36,.30),.45,3,.6,50,.1); card=M('card',(.80,.78,.7),.85).m; ink=M('ink',(.02,.02,.02),.6).m; back=rough('back',(.10,.10,.10),.9,2,.7)


e=T.group(T.drill([(-.082,0,-.10),(-.086,0,-.13),(-.15,0,-.15),(-.21,0,-.10),(-.19,0,-.02)]),(.0,0,.1075),1,(0,0,math.radians(18)))

area((-.5,-.7,.8),(0,0,.06),.25,13); area((.8,.1,.5),(0,0,.1),.3,5); 
camera((.12,-.72,.20),(.0,.0,.085),62,22)
[o.hide_set(False) for o in []]; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; render(out)
