"""The crowd: characters pour in from above, bounce off the hanging sign and pile up. Writes pile.js (30 fps)."""
import pymunk, random, json, math
random.seed(11); B=60/130; T0=4*B; N=int(12*B*30)+2
sp=pymunk.Space(); sp.gravity=(0,2300); sp.iterations=30
for a,b in(((-400,716),(1680,716)),((-14,-900),(-14,740)),((1294,-900),(1294,740))):
    s=pymunk.Segment(sp.static_body,a,b,14); s.friction=.9; s.elasticity=.25; sp.add(s)
p=pymunk.Poly(sp.static_body,[(436,190),(844,190),(844,326),(436,326)]); p.friction=.9; p.elasticity=.3; sp.add(p)
kinds=['pear','mug','flower','toast','leaf','mushroom','acorn','egg']; cols=['blue','coral','sun','green','plum']
ch=[]
LANE=[130,1150,330,960,640,220,1060,410,870]                              # where each one drops in, across the frame
for i in range(27):
    r=random.choice([58,66,74,84]); m=r*r/1500
    b=pymunk.Body(m,pymunk.moment_for_circle(m,0,r)); b.position=(LANE[i%9]+random.uniform(-40,40),-110); b.velocity=(random.uniform(-160,160),random.uniform(500,800)); b.angular_velocity=random.uniform(-4,4)
    s=pymunk.Circle(b,r*.90); s.friction=.8; s.elasticity=.32; kd=kinds[i%8]; co=cols[(i*3+i//5)%5]; ch.append([b,s,r,kd,co,T0+.05+.05*i])
fr=[]; added=set()
for f in range(N):
    for q in range(8):
        t=(f+q/8)/30
        for i,c in enumerate(ch):
            if t>=c[5] and i not in added: sp.add(c[0],c[1]); added.add(i)
            if i in added:                                       # a soft pull that brings them upright
                c[0].torque=-c[0].angle*c[0].moment*26-c[0].angular_velocity*c[0].moment*3
        sp.step(1/240)
    fr.append([[round(c[0].position.x,1),round(c[0].position.y,1),round(c[0].angle,3)] if i in added else 0 for i,c in enumerate(ch)])
open('pile.js','w').write('const PILE='+json.dumps({'t0':T0,'c':[[c[2],c[3],c[4]] for c in ch],'f':fr})+';')
