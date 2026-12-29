"""Turns a clean page picture into printed, scanned newspaper. python3 p/ink.py in.png out.jpg grey|white [seed]"""
import sys,numpy as np,cv2
src,dst,kind=sys.argv[1:4]; R=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
g=cv2.imread(src,0); h,w=g.shape
def field(s,a):  # soft noise, feature size s px
    n=R.standard_normal((h//s+3,w//s+3)).astype(np.float32); n=cv2.resize(n,((w//s+3)*s,(h//s+3)*s),interpolation=cv2.INTER_CUBIC)[:h,:w]; return n*a
f=cv2.GaussianBlur(g,(0,0),2.6).astype(np.float32)
f+=field(5,15); f+=field(60,7); f+=field(700,6)          # ink spread, uneven press
f=np.clip((f-136)*(4.2 if kind=='white' else 3.4)+128,0,255)
f=cv2.GaussianBlur(f,(0,0),1.1)
if kind=='grey': lo,hi=24,204
else: lo,hi=14,247
o=lo+(hi-lo)*f/255
a=(f/255)
if kind=='grey': o+=(field(900,5)+field(130,3.2)+field(12,3)+field(3,5))*(.35+.65*a)
else: o+=field(3,1.6)*a
# specks and hairs of the scan
for _ in range(int(h*w/90000)):
    x,y,r=int(R.integers(w)),int(R.integers(h)),float(R.exponential(2.2))+.8; cv2.circle(o,(x,y),int(min(r,7)),float(R.choice([lo+20,hi-70] if kind=='grey' else [lo+30,hi-60])),-1,cv2.LINE_AA)
cv2.imwrite(dst,np.clip(o,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
