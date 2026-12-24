# 0-0.6 out of the white cloud; loop crosses the line 1.0-2.9; settles by 3.6; 4.1-5.0 sweep to the drawing; hold to 6
LINES=['Turn a rough idea into','something you can hold.']; LS,LX,LY=.62,0.,.12; NS_,NX,NY=1.12,12.15,-.42
def cam_at(t):
    x,y,d,az,el,ro=lerpkeys([(0,-.2,.0,9.8,-90,86,.05),(1.7,.1,-.02,9.2,-94,80,.02),(3.7,11.45,.0,10.2,-90,84,0),(6.2,11.50,.0,10.2,-90,90-.01,0)],t); az,el=math.radians(az),math.radians(el); tg=Vector((x,y,.2)); return tg+Vector((d*math.cos(el)*math.cos(az),d*math.cos(el)*math.sin(az),d*math.sin(el))),tg,34,ro,d-.7
def loop_at(t):
    x,y,z,a,b,c,k=lerpkeys([(0,-8.6,2.6,2.2,.5,.3,-1.4,1.5),(1.0,-4.4,1.7,2.0,.45,.25,-.7,1.5),(2.2,1.6,.35,1.75,.25,.05,.35,1.5),(3.7,9.85,.05,1.15,.10,.08,1.15,1.42),(6.2,9.85,.05,1.15,.0,.0,1.45,1.42)],t); return (x,y,z),(a,b,c),k
