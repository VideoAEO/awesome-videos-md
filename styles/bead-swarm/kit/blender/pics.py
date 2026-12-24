# finished pictures for the burst and the canvas. python pics.py out w h spp ids...
import sys; sys.path.insert(0,'.'); from lib import *; import lib
def cyc(c,r=.6):
    m=mat('cyc',c,r,spec=.2); P=[(-3+0,0)]; 
    V=[];F=[];pr=[(-8,0)]+[(3+1.2*math.sin(a),1.2-1.2*math.cos(a)) for a in[i*math.pi/16 for i in range(9)]]+[(4.2,8)]
    for y,z in pr: V+=[(-14,y,z),(14,y,z)]
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)]; me=bpy.data.meshes.new('c'); me.from_pydata(V,[],F); add(bpy.data.objects.new('c',me),m)
def soft(k=1,c='#FFF2E2'): light('AREA',(-3,-2.5,4),260*k,c,2.5,(0,0,.4)); light('AREA',(4,-2,2.5),60*k,'#DCEBFF',3,(0,0,.5)); 
def arch(x,y,w,h,d,m,z=0):
    n=14; pts=[(-w/2,0),(-w/2,h)]+[(-w/2*math.cos(a),h+w/2*math.sin(a)) for a in[i*math.pi/n for i in range(1,n)]]+[(w/2,h),(w/2,0)]; k=len(pts)
    V=[(x+a,y,z+b) for a,b in pts]+[(x+a,y+d,z+b) for a,b in pts]; F=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)]; me=bpy.data.meshes.new('a'); me.from_pydata(V,[],F); return add(bpy.data.objects.new('a',me),m,sm=False)
def bokeh(y,n,cols,sx=9,z0=0,z1=4,r=(.03,.09),seed=3,e=8):
    R=random.Random(seed); ms=[mat('bk%d'%i,'#000000',em=e,emc=c) for i,c in enumerate(cols)]
    for i in range(n): ball(R.uniform(*r),(R.uniform(-sx,sx),y+R.uniform(-1,1),R.uniform(z0,z1)),R.choice(ms),12)
def noise(x,y): 
    from mathutils import noise as N
    return N.noise(Vector((x,y,0)))
def P01(): cyc('#E5694B'); soft(); a=mat('a','#F2A38B',.7); lathe([(0,0),(.55,0),(.55,.35),(0,.35)],a,sm=False); lamp(0,(0,0,.35),1,'#F6EFE4','#FBE9CF',2.2); lathe([(.42,0),(0,.9)],mat('b','#C9412B',.6),(1.25,.5,0)); ball(.26,(-1.05,-.1,.26),mat('d','#F7C9A8',.5)); arch(-1.3,1.1,1.0,1.3,.2,a); cam((.3,-5.2,1.15),(0,0,.72),62)
def P02(): cyc('#1F7F86'); soft(); m=mat('a','#2FA3A6',.7); [arch(x,.8+.35*i,1.5+i*.9,1.0+i*.45,.25,mat('q%d'%i,c,.7)) for i,(x,c) in enumerate([(0,'#F4D7A1'),(0,'#E88E5A'),(0,'#B94A4A')])]; lamp(2,(0,0,0),1.25,'#F4EFE6','#FFE9C9',2.5); cam((-.6,-5.6,.95),(0,.2,.8),60)
def P03(): world('#0B1626',.6); box((8,1.2,.12),(0,0,-.06),mat('w','#5A3A24',.45,wood=True),.02); bokeh(9,120,['#FFC36B','#FF8A4A','#9AC7FF','#FFE3B0','#E2574B'],e=6); box((.1,.1,5),(-1.2,.7,2),mat('f','#1A1D22')); box((9,.1,.1),(0,.7,1.75),mat('f2','#1A1D22')); lamp(1,(.35,0,0),1,'#23443F','#FFF1DC',3); [box((.5,.34,.06),(-.75,-.1,.03+.065*i),mat('bk%s'%i,c,.7),.01,(0,0,.12*i)) for i,c in enumerate(['#9D3B2F','#D8B36A','#2E4E5E'])]; cam((-.3,-3.7,.75),(0,0,.5),50,1.2,(.35,0,.5))
def P04(): world('#101C3A',.5); terrain(26,180,lambda x,y:.5*noise(x*.35,y*.35)+.05*noise(x*2,y*2)-.05,mat('sn','#E9F1FF',.7,bump=.2,bs=60)); light('SUN',(0,0,5),1.1,'#8FB2FF',.05,(3,3,0)); lamp(3,(0,0,.02),1.2,'#B5372B','#FFDDB0',5,power=3); R=random.Random(1); w=mat('fl','#FFFFFF',em=.6); [ball(R.uniform(.008,.022),(R.uniform(-3,3),R.uniform(-3.4,5),R.uniform(0,3)),w,8) for _ in range(240)]; cam((.7,-4.6,.95),(.2,0,.68),45,2,(0,0,.6))
def P05(): world('#F2B27A',.75); terrain(60,220,lambda x,y:1.1*abs(noise(x*.16+y*.05,y*.12))+.012*math.sin(x*14+y*5+3*noise(x,y))-.2,mat('sa','#DB8A4C',.85)); light('SUN',(0,0,9),4.2,'#FFD9A6',.02,(8,3,3.2)); ball(2.1,(-5,22,4.6),mat('su','#FFE2B4',em=2.2)); [lamp(5,(x,y,z),1.3,'#F4ECDD','#F7E7CB') for x,y,z in((0,0,.05),(-2.6,4,.3),(2.9,6.5,.35))]; cam((.2,-5.4,1.2),(.1,0,1.0),42)
def P06():
    world('#000000',0); terrain(40,240,lambda x,y:.35*noise(x*.4,y*.4)+.10*noise(x*1.6,y*1.6)-sum(.35*math.exp(-(((x-a)**2+(y-b)**2)/r)**2) for a,b,r in((-2.4,2.5,1.2),(2.6,4,2.),(1.6,-1.2,.25),(-1.4,-1.0,.15))),mat('mo','#8C8C90',.95,bump=.5,bs=18)); light('SUN',(0,0,9),3.2,'#FFFFFF',.005,(6,4,4.5)); ball(2.2,(5.2,26,7.2),mat('ea','#2F6FC4',.6,vary=.6,bs=1.6)); R=random.Random(4); w=mat('st','#FFFFFF',em=3); [ball(R.uniform(.02,.05),(R.uniform(-26,26),30,R.uniform(1,18)),w,6) for _ in range(260)]; lamp(1,(0,0,.0),1.3,'#D7D7DA','#FFF3DF',4,power=2); cam((-.5,-5,1.0),(.25,0,.95),40)
def P07():
    world('#1A120C',.4); w=mat('w','#6B4326',.5,wood=True); box((7,.1,4),(0,.75,1),w); [box((7,.8,.07),(0,.35,z),w,.01) for z in(-.04,1.32)]; R=random.Random(7); x=-3
    cs=['#8C2F2A','#2F4A52','#C79B4B','#E8DCC3','#54663F','#2B2D3A','#B4633A']
    for z in(0,1.36):
        x=-3
        while x<3:
            t=R.uniform(.06,.15); h=R.uniform(.62,.95)
            if not(z==0 and -.1<x<.95): box((t,.5,h),(x+t/2,.4,z+h/2),mat('b','#fff' if 0 else R.choice(cs),.65),.008,(0,R.uniform(-.02,.02),0))
            x+=t+.006
    lamp(2,(.45,.2,0),1.05,'#C89B54','#FFDDA8',3,metal=1); light('AREA',(-2,-3,2.5),30,'#FFD9B0',2,(0,0,.6)); cam((-.35,-3.1,.8),(.12,.2,.62),45,1.8,(.45,.1,.5))
def P08():
    world('#1B4A45',.55); terrain(24,160,lambda x,y:.35*noise(x*.5,y*.5)-.1,mat('gr','#143A24',.95,bump=.8,bs=30)); R=random.Random(5); cs=['#FF9A6A','#FFD08A','#F56F5E','#9DE0C4']
    for i in range(22): x,y=R.uniform(-4,4),R.uniform(-.5,8); s=R.uniform(.35,1.1); lamp(2,(x,y,.3*noise(x*.5,y*.5)-.1),s,'#EFE4CF',cs[i%4],2.4,power=1.3)
    b=mat('tr','#1D1712',.9,bump=.6,bs=8); [lathe([(R.uniform(.2,.35),-.5),(.2,7)],b,(x,y,0),24) for x,y in((-3,3),(2.8,2.6),(-1.2,7),(4,6),(1.1,8),(-4.5,6))]; light('AREA',(-4,6,6),260,'#7FD6C4',3,(0,2,0)); cam((0,-3.4,.8),(0,2,.75),35,2.2,(0,.6,.6))
def P09():
    world('#23406B',.5); f=mat('fr','#12211E',.4); box((7,.3,.35),(0,-.2,-.18),f,.02); box((7,.3,.5),(0,-.2,2.15),f,.02); [box((.12,.3,3),(x,-.2,1),f) for x in(-2.7,0,2.7)]; box((7,2,.05),(0,1,-.02),mat('fl','#7A5233',.5,wood=True)); box((7,.1,3),(0,2.1,1.2),mat('bw','#A65A3A',.8)); 
    for i,(k,x,y,s,b,c) in enumerate([(0,-2.1,.7,1.1,'#F0E6D4','#FFE3B8'),(4,-1.25,.4,.95,'#fff','#FFD19A'),(2,-.55,1.0,1.35,'#1F6B62','#FFDCA6'),(1,.6,.5,.9,'#C9412B','#FFF0D8'),(3,1.35,1.1,1.4,'#D9A441','#FFE3BE'),(5,1.95,.5,1.0,'#243447','#FFCE95')]): lamp(k,(x,y,0),s,b,c,2.6)
    box((14,8,.02),(0,-4.2,-.95),mat('pv','#1B2330',.25,bump=.15,bs=4)); cam((-1.1,-5.6,.75),(-.1,0,.88),45)
def P10():
    world('#F08F78',.55); m=mat('wa','#0F2434',.03,bump=.12,bs=2.2,spec=.9); plane(80,80,(0,20,0),m); ball(3,(2.6,40,3.4),mat('su','#FFD9A0',em=3)); [ball(1,(0,0,-9),m)]; 
    for i in range(7): ball(6+i,(-30+i*10,58,-3.5),mat('h%d'%i,'#5B3B5E',.9))
    lamp(1,(-.5,0,-.05),1.3,'#F6E4D2','#FFF0D9',3.6); lamp(1,(1.6,4,-.05),1.3,'#F6E4D2','#FFF0D9',3.6); lamp(1,(-3,7,-.05),1.3,'#F6E4D2','#FFF0D9',3.6); cam((0,-5,.75),(0,0,.72),42)
def P11(): cyc('#E9E4DB'); soft(1.1); w=mat('w','#F7F4EE',.7); [box((.8,.8,h),(x,y,h/2),w,.01) for x,y,h in((-1.35,.3,.5),(0,0,.9),(1.35,.3,.35))]; lamp(4,(-1.35,.3,.5),1,'#fff','#BFE0D2',1.2); lamp(3,(0,0,.9),1.05,'#1E2A3A','#F2C8B6',1.4); lamp(0,(1.35,.3,.35),1.05,'#7C8F4E','#F6EBD2',1.4); cam((0,-6.4,1.5),(0,0,1.02),58)
def P12():
    world('#13203A',.5); plane(20,20,(0,0,0),mat('n','#20365E',.5)); cs=['#F0654B','#F7B64C','#4FB3A5','#F3E5CC','#E58FA2','#7F9BE0']
    for i in range(10): a=i*.6283; lamp(1,(1.75*math.cos(a),1.75*math.sin(a),0),.95,cs[i%6],cs[i%6],1.6,gc='#FFE2C2')
    lamp(2,(0,0,0),1.2,'#F3E5CC','#FFE6C4',2.4); light('AREA',(-3,-3,6),120,'#DDE8FF',3,(0,0,0)); cam((0,-.01,8.2),(0,0,0),50)
def P13():
    world('#2A2350',.6); R=random.Random(9); m=[mat('c%d'%i,c,.6) for i,c in enumerate(['#3A3563','#4A4378','#2C284E'])]; win=mat('wi','#FFCB7D',em=3); plane(60,60,(0,10,0),m[2])
    for i in range(-9,10):
        for j in range(-3,14):
            if abs(i)<2 and abs(j-2)<2: continue
            h=R.uniform(.12,.6)*(1+.05*j); x,y=i*.42,j*.42; box((.3,.3,h),(x,y,h/2),R.choice(m))
            for q in range(5): 
                if R.random()<.7: box((.03,.01,.03),(x+R.choice((-.09,0,.09)),y-.152,R.uniform(.05,h-.04)),win)
    lamp(0,(0,.85,0),2.6,'#E9583F','#FFE0B0',2.2,power=1); cam((-.6,-4.8,1.25),(0,.8,1.25),38)
def P14(): world('#241A2A',.5); box((9,.1,5),(0,1,1.4),mat('wl','#58707A',.85)); lathe([(0,0),(.95,0),(.95,.07),(0,.07)],mat('t','#A9713F',.4,wood=True),(0,0,-.07),sm=False); lamp(3,(.05,.05,0),1.1,'#EFE3D0','#FFDFB4',2.6); lathe(smooth([(0,0),(.1,0),(.12,.05),(.12,.2),(.115,.2),(.1,.03),(0,.03)]),mat('cup','#C44F38',.3,coat=.5),(-.5,-.3,0)); box((.46,.32,.05),(.55,-.3,.025),mat('nb','#EFE9DC',.8),.01,(0,0,.4)); cam((-.5,-3.5,1.0),(0,0,.5),48,1.6,(0,0,.5))
def P15():
    world('#0A0E16',.3); m=mat('ar','#C9694A',.8,bump=.1,bs=12); plane(6,40,(0,14,0),mat('f','#6B3426',.25))
    for i in range(9): 
        y=i*1.7
        [box((.5,.35,3),(s*1.45,y,1.5),m) for s in(-1,1)]; bm=arch(0,y,2.4,1.5,.02,m) if 0 else None
        for k in range(13):
            a=math.pi*k/12; box((.5,.35,.42),(1.45*math.cos(a),y,2.2+1.45*math.sin(a)),m,rot=(0,-a,0))
        lamp(4,((-1)**i*.85,y+.3,0),1.1,'#fff','#FFC98C',2.6,power=1.6)
    cam((0,-3.2,1.05),(0,5,1.25),32)
def P16():
    cyc('#F2B632'); soft(1.1); cs=['#F2B632','#FFFFFF','#E2553D','#27424B']; R=random.Random(2)
    for i in range(-3,4):
        for j in range(3): lamp((i+j)%6 if (i+j)%6!=5 else 0,(i*.95+(j%2)*.45,j*.9-.4,0),.95,cs[(i*3+j)%4],['#FFF1D8','#F6D7C8','#DDEBE6'][(i+j)%3],.9)
    cam((0,-6.4,3.0),(0,.4,.45),50)
if __name__=='__main__':
    o,w,h,s=sys.argv[1],*map(int,sys.argv[2:5]); os.makedirs(o,exist_ok=True)
    for i in sys.argv[5:]:
        lib.sc=reset(); sc=lib.sc; globals()['P'+i](); lib.render(f'{o}/{i}.jpg',w,h,s); print('done',i,flush=True)
