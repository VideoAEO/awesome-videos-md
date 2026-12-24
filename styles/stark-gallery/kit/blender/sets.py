# The two set pieces: a sunlit wall of posters, and the return key being pressed.  Uses the helpers at the top of ads.py.
#   python3 sets.py wall <out.png>      W=2560 H=1440
#   python3 sets.py key  <out.png>      PRESS=0..1  W=1920 H=1080
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ads.py')).read().split("if scene=='burst'")[0])
if scene=='wall':
    wall=mat('#F0DEC8',.9,bump=.16); plane(90,16,(0,0,3.2),(90,0,0),wall); plane(90,30,(0,-15,0),(0,0,0),mat('#5B5A60',.75,bump=.25)); plane(90,1.7,(0,-.85,.16),(0,0,0),mat('#D5CCC0',.8,bump=.1)); plane(90,.16,(0,-1.7,.08),(90,0,0),mat('#BDB4A8',.8))
    P=['spill','lineup','burst','nine','flat','crate','duo','drip']; w,h=3.5,4.375
    for i,k in enumerate(P):
        x=-7.6+i*3.86; z=3.15
        ob.mesh.primitive_cube_add(size=1,location=(x,-.03,z)); q=bpy.context.object; q.scale=(w+.10,.06,h+.10); q.data.materials.append(mat('#FFFFFF',.6)); plane(w,h,(x,-.064,z),(90,0,0),mat(img=f'ads/{k}.png',rough=.5))
    # an olive tree out of frame: only its shadow falls across the wall
    random.seed(9); lm=mat('#406030',.6)
    bm=bmesh.new(); vs=[bm.verts.new((.085*math.sin(math.pi*t)**.8*sg,t*.55-.27,0)) for sg,ts in ((1,[k/8 for k in range(9)]),(-1,[k/8 for k in range(7,0,-1)])) for t in ts]; bm.faces.new(vs); me=bpy.data.meshes.new('leaf'); bm.to_mesh(me); me.materials.append(lm)
    for b in range(34):          # twigs, each with pairs of leaves
        p=Vector((-7.4+random.gauss(0,1.5),-5.2+random.gauss(0,.5),9.6+random.gauss(0,.75))); d=Vector((random.uniform(-1,1),0,random.uniform(-1,.3))).normalized()
        for k in range(16):
            o=bpy.data.objects.new('l',me); sc.collection.objects.link(o); o.location=p+d*k*.13; o.rotation_euler=(R(90)+random.gauss(0,.4),math.atan2(d.x,d.z)+(.8 if k%2 else -.8)+random.gauss(0,.2),random.gauss(0,.4))
    world('#9CCBFF',.65); sun((-3.4,-4.2,4.4),4.1,.9,(1,.93,.82)); sc.cycles.max_bounces=6
    # one passer-by's bicycle-high bollards give the wall its scale
    for x in (-5.2,-1.4,2.4,6.2): o=lathe(smoothprof([(0,.0),(.10,.0,.01),(.10,.95,.08),(0,.98)]),mat('#2B2B30',.4,coat=.4),N=32); o.location=(x,-1.35,.16)
    camera((-7.7,-9.0,1.7),(.4,0,3.0),36)
elif scene=='key':
    pr=float(E('PRESS','0')); km=mat('#15161A',.42,coat=.15); world('#5A6070',.10)
    def cap(x,y,w,d,dz=0,pic=None):
        ob.mesh.primitive_cube_add(size=1,location=(x,y,.32+dz)); q=bpy.context.object; me=q.data
        for v in me.vertices:
            s=.84 if v.co.z>0 else 1; v.co=(v.co.x*(w-(.0 if v.co.z<0 else .22)),v.co.y*(d-(.0 if v.co.z<0 else .22)),v.co.z*.62)
        b=q.modifiers.new('b','BEVEL'); b.width=.085; b.segments=6; ob.object.shade_smooth(); me.materials.append(km)
        if pic: plane(w-.42,(w-.42)*520/900,(x+.02,y-.02,.32+.313+dz),(0,0,0),mat(img=pic,rough=.4))
    plane(40,40,(0,0,0),(0,0,0),mat('#08090B',.6))
    for j,off in enumerate([0,.0,.28,.55]):
        for i in range(9):
            x=-1.62-i*1.12-off if j!=1 else -1.62-i*1.12; y=(1-j)*1.12
            cap(x,y,1.04,1.04)
    cap(0,0,2.0,1.04,-.20*pr,'T-key.png'); cap(-.28,1.12,1.5,1.04); cap(1.0-.36,1.12,.30,1.04) if 0 else None; cap(.15,-1.12,1.7,1.04); cap(-.1,-2.24,1.2,1.04)
    for y in (1.12,0,-1.12,-2.24): cap(1.9,y,1.04,1.04); cap(3.02,y,1.04,1.04)
    area((-3,4.6,2.6),(0,0,.3),2.4,300,(1,.86,.72),sy=.7); area((4.5,2.5,3.2),(0,0,.3),1.5,120,(.75,.85,1)); area((0,-4,5),(0,0,.4),3,55)
    if pr>0:                     # light spills from under the cap as it goes down
        l=bpy.data.lights.new('g','AREA'); l.shape='RECTANGLE'; l.size=2.3; l.size_y=1.3; l.energy=90*pr; l.color=(1,.32,.12); o=bpy.data.objects.new('g',l); sc.collection.objects.link(o); o.location=(0,0,.10)
        ob.mesh.primitive_plane_add(size=1,location=(0,0,.02)); g=bpy.context.object; g.scale=(1.96,1.02,1); m=mat('#FF5A1F',.5); mm=m.copy(); mm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin('#FF5A1F'); mm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=7*pr; g.data.materials.append(mm)
    camera((.9,-3.9,3.7),(.0,.05,.40),52,f=2.8)
sc.render.filepath=os.path.abspath(out); ob.render.render(write_still=True)
