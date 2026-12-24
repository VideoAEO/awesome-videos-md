# 0-1.35 line is drawn, 1.35-2.35 it turns into a solid, 2.2-3.7 the rest arrives, 4.5-5.3 closes, 5.1-6.3 sweep to real, 7.9-9.2 iris opens and we go in
T_TURN=(1.30,2.25)
def spread(t): return 1-io(4.35,5.25,t)
def cam_at(t):
    k=lerpkeys([(0,3.55,0,.62,3.6,90,0,46),(1.15,3.55,0,.62,3.4,90,0,46),(2.4,3.2,0,.0,6.4,52,16,46),(4.2,.55,0,.35,11.4,38,20,46),(5.4,.0,0,.05,7.4,42,17,50),(6.9,.2,0,0,5.7,31,11,54),(8.1,.5,0,0,4.9,8,4,58),(9.3,.0,0,0,.95,0,0,46)],t)
    x,y,z,d,az,el,ln=k; az,el=math.radians(-az),math.radians(el); tg=Vector((x,y,z)); loc=tg+Vector((d*math.cos(el)*math.cos(az),d*math.cos(el)*math.sin(az),d*math.sin(el))); foc=(loc-Vector((lerpkeys([(5,.9),(6.6,1.2),(8.0,.45),(9.3,-.5)],t)[0],0,0))).length
    return loc,tg,ln,lerpkeys([(0,0),(2.4,0),(4.2,.05),(6.6,-.03),(9.3,0)],t)[0],max(foc,.2)
_st=[1.]
def per(t):
    u=ss(*T_TURN,t)**.9; st=round(u,4)
    if MODE=='data' and _st[0]!=st:
        _st[0]=st; old=first.data; first.data=element(ELEM[0],max(2*pi*u,.03) if u<1 else 2*pi,max(int(128*u),2) if u<1 else 128); first.data.polygons.foreach_set('use_smooth',np.ones(len(first.data.polygons),bool)); first.data.set_sharp_from_angle(angle=.5); bpy.data.meshes.remove(old)
    k=spread(t); tw=.35*max(t-4.6,0)
    for i,(o,c,x) in enumerate(parts):
        px=c+(x-c)*k; sg=1 if x>0 else -1; q=1 if i==0 else ease(2.0+.07*i,3.2+.07*i,t); px+=sg*6.5*(1-q); o.hide_render=q<=0; o.matrix_local=Tr(px,0,0)@Rx((0 if i<5 else (1-q)*2.2+(k*.5)*(1 if i%2 else -1)+(tw*.25 if i in(6,) else 0)))@X
    q=ease(2.5,3.7,t); c,x=-.02,-.10; irisE.matrix_local=Tr(c+(x-c)*k-.0,(0),3.2*(1-q))@X; [setattr(o,'hide_render',q<=0) for o in [l[0] for l in leaves]+[irr]]
    iris(.30+.30*math.sin(max(t-3,0)*2.2)*(t<4.6)*ss(3,3.4,t)*(1-ss(4.2,4.6,t))-.18*ss(5.5,6.5,t)+1.05*io(7.7,8.9,t))
    if back: back.matrix_local=Tr(-1.05,0,0)@X; back.hide_render=False; lite.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2+16*ss(7.6,8.9,t)
    if t<T_TURN[0]: first.hide_render=True
    if NOG:
        for i in range(5): parts[i][0].hide_render=True
