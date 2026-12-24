"""Pictures for the 17 x 17 pixel window. Row 0 is the top. Values are 0..1."""
import numpy as np, math
N=17
def spr(rows,dx=0,dy=0):
    a=np.zeros((N,N),np.float32); h=len(rows); w=max(map(len,rows)); y0=(N-h)//2+dy; x0=(N-w)//2+dx
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c=='#' and 0<=y+y0<N and 0<=x+x0<N: a[y+y0,x+x0]=1
    return a
BIRD=["...###....","..#####...",".##.####..","########..","..#######.","..########","..#######.","...#####..","....###...","....#.#..."]
BIRD_UP=["...###....","..#####.#.",".##.####.#","#########.","..#######.","..######..","...#####..","....###...","...#...#.."]
MOON=["...####..",".####....",".###.....","####.....","####.....","####....#","#####..##",".#######.","..#####.."]
STAR=[(2+1,11),(5,13),(10,14)]
def bird_hop(t):
    """Hops on twos; a note pops out of the beak at the top of each hop."""
    p=(t%.76)/.76; up=math.sin(math.pi*min(1,p/.55)) if p<.55 else 0
    a=spr(BIRD_UP if up>.35 else BIRD,1,2-round(3*up))
    if .25<p<.9:
        k=int((p-.25)/.16); x=3-k//2; y=7-k
        if 0<=y<N and 0<=x<N: a[y,x]=1; a[max(y-1,0),x]=1
    return a
def meter(t):
    """A round sound meter: mirrored bars that step every other frame."""
    a=np.zeros((N,N),np.float32); q=int(t*12.5)/12.5
    for i in range(N):
        e=math.exp(-((i-8)/5.6)**2); v=.5+.5*math.sin(i*1.7+q*9.1)*math.cos(i*.83-q*6.3); h=int(round(e*(.6+6.2*v*(.6+.4*math.sin(q*4+i*.3)))))
        a[8-h:8+h+1,i]=1
    return a
def moon(t):
    a=spr(MOON,-1,0)
    for i,(y,x) in enumerate(STAR): a[y,x]=1 if (t*2.2+i*.7)%2<1.3 else .15
    return a
def dial_level(k,t):
    """A ring that closes clockwise as the dial turns, with the level as a filled disc."""
    y,x=np.mgrid[0:N,0:N]-8.; r=np.hypot(x,y); ang=(np.degrees(np.arctan2(x,-y))+135)%360
    a=((r>6.6)&(r<=7.7)&(ang<=270*k+4)).astype(np.float32); a+=np.clip((k*5.2-r)+.5,0,1)*(r<5.4)
    return np.clip(a,0,1)
