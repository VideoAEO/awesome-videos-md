"""Draws the circuit-board and die textures (no downloads, no AI images)."""
import numpy as np, cv2, sys
rng=np.random.default_rng(7)
S=4096
def board():
    h=np.zeros((S,S),np.uint8); m=np.zeros((S,S),np.uint8)
    dirs=[(1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)]
    for _ in range(620):                      # buses of parallel traces with 45 degree turns
        x,y=rng.integers(0,S,2); d=rng.integers(0,4); n=rng.integers(1,9); w=int(rng.choice([2,3,3,4,6])); gap=w*3+2
        pts=[(int(x),int(y))]
        for s in range(rng.integers(2,6)):
            L=int(rng.integers(60,620)) if s%2==0 else int(rng.integers(30,160))
            dx,dy=dirs[d] if s%2==0 else dirs[4+((d+s)%4)]
            pts.append((pts[-1][0]+dx*L,pts[-1][1]+dy*L))
        for k in range(n):
            off=(k*gap*(d%2==1),k*gap*(d%2==0))
            p=np.array([(a+off[0],b+off[1]) for a,b in pts],np.int32)
            cv2.polylines(h,[p],False,170,w,cv2.LINE_AA)
            for q in (p[0],p[-1]):
                cv2.circle(h,tuple(int(v) for v in q),w+4,255,-1,cv2.LINE_AA); cv2.circle(m,tuple(int(v) for v in q),w+4,255,-1,cv2.LINE_AA); cv2.circle(h,tuple(int(v) for v in q),max(1,w-1),20,-1,cv2.LINE_AA)
    for _ in range(260):                      # pad rows
        x,y=rng.integers(0,S,2); n=rng.integers(4,18); v=rng.random()<.5
        for k in range(n):
            a,b=(x+k*16,y) if v else (x,y+k*16); c,d=(9,22) if v else (22,9)
            cv2.rectangle(h,(int(a),int(b)),(int(a+c),int(b+d)),255,-1); cv2.rectangle(m,(int(a),int(b)),(int(a+c),int(b+d)),255,-1)
    for _ in range(2600):
        x,y=rng.integers(0,S,2); cv2.circle(m,(int(x),int(y)),4,200,-1,cv2.LINE_AA); cv2.circle(h,(int(x),int(y)),4,220,-1,cv2.LINE_AA)
    cv2.imwrite('../tex/board_h.png',h); cv2.imwrite('../tex/board_m.png',m)
def die():
    N=2048; im=np.zeros((N,N,3),np.float32); im[:]=(.10,.085,.05)
    gold=np.array([.78,.62,.24]); teal=np.array([.12,.42,.46]); plum=np.array([.36,.18,.36]); olive=np.array([.46,.50,.18])
    def fill(x0,y0,x1,y1,depth):
        w,h=x1-x0,y1-y0
        if depth==0 or min(w,h)<26:
            col=[gold,teal,plum,olive][rng.choice(4,p=[.34,.3,.12,.24])]*rng.uniform(.45,1.05)
            im[y0+3:y1-3,x0+3:x1-3]=col*.35
            if rng.random()<.5:
                p=int(rng.choice([4,6,8]))
                for x in range(x0+5,x1-5,p): im[y0+5:y1-5,x:x+p//2]=col
            else:
                p=int(rng.choice([5,7,10]))
                for y in range(y0+5,y1-5,p):
                    im[y:y+p//2,x0+5:x1-5]=col
                if rng.random()<.6:
                    for x in range(x0+5,x1-5,p*3): im[y0+5:y1-5,x:x+2]*=.3
            return
        if w>h*rng.uniform(.7,1.4):
            c=x0+int(w*rng.choice([.25,.33,.5,.5,.67])); fill(x0,y0,c,y1,depth-1); fill(c,y0,x1,y1,depth-1)
        else:
            c=y0+int(h*rng.choice([.25,.33,.5,.5,.67])); fill(x0,y0,x1,c,depth-1); fill(x0,c,x1,y1,depth-1)
    q=N//2-60                                   # four mirrored quarters, a spine cross between them
    fill(60,60,60+q-14,60+q-14,10)
    a=im[60:60+q-14,60:60+q-14].copy(); m=q-14
    im[60:60+m,N-60-m:N-60]=a[:,::-1]; im[N-60-m:N-60,60:60+m]=a[::-1]; im[N-60-m:N-60,N-60-m:N-60]=a[::-1,::-1]
    for k in range(60,N-60,26):
        for r in ((14,k),(N-44,k)): im[r[0]:r[0]+30,r[1]:r[1]+16]=gold; im[r[1]:r[1]+16,r[0]:r[0]+30]=gold
    cv2.imwrite('../tex/die.png',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8))
board(); die()
