# seconds inside this scene: 0-2.2 parts gather, 2.4-3.6 sweep to real, 3.6-7.4 real, 7.4-8.6 sweep back, 8.7-10 follow the water down the page
def cam_at(t):
    r=lerpkeys([(0,13.6,4,-84,-1.9,.1,40),(2.4,12.2,7,-72,-1.5,.1,40),(4.6,5.6,-7,-38,.75,.35,34),(6.4,5.0,-12,-22,.95,.15,32),(8.3,12.6,3,-90,-.2,.1,40),(8.8,12.8,0,-90,0,0,40),(10.2,12.8,0,-90,0,0,40)],t)
    d,el,az,tx,tz,ln=r; el=math.radians(el); az=math.radians(az); z=-DROP*fall(t); tg=Vector((tx,0,tz+z)); return tg+Vector((d*math.cos(el)*math.cos(az),d*math.cos(el)*math.sin(az),d*math.sin(el))),tg,ln,lerpkeys([(0,0.),(5,.045),(8.3,0),(10,0)],t)[0]
DROP=6.48                                                     # one screen height at the wheel
def fall(t): u=min(max((t-8.7)/1.4,0.),1.); return u*u*u*(u*(6*u-15)+10)
