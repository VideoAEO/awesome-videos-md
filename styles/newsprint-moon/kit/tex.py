"""Finishes the pictures: old-photo colour, halftone dots, page scans, advert print. python3 p/tex.py half|cut|pages|ad|photos"""
import sys,os,json,cv2,numpy as np
R=np.random.default_rng(7); W=sys.argv[1]
def noise(h,w,s): n=R.standard_normal((h//s+3,w//s+3)).astype(np.float32); return cv2.resize(n,((w//s+3)*s,(h//s+3)*s),interpolation=cv2.INTER_CUBIC)[:h,:w]
def halftone(g,P,ang=45):  # round ink dots on a turned grid; g 0..1 dark=0
    h,w=g.shape; y,x=np.mgrid[0:h,0:w].astype(np.float32); a=np.deg2rad(ang); u=(x*np.cos(a)+y*np.sin(a))/P; v=(-x*np.sin(a)+y*np.cos(a))/P
    t=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5; g=cv2.GaussianBlur(g,(0,0),P*.32); return np.clip((g-(1-t)*.98+.0)*9+.5,0,1)
if W=='half':
    g=cv2.imread('r/drill.jpg',0).astype(np.float32)/255; h,w=g.shape; ch=int(h*.70); y0=int(h*.12); tw=int(ch*880/690); x=int(w*.52-tw/2); g=cv2.resize(g[y0:y0+ch,x:x+tw],(1760*2//2,1380),interpolation=cv2.INTER_AREA)
    g=cv2.createCLAHE(2.2,(6,6)).apply((g*255).astype(np.uint8)).astype(np.float32)/255; g=np.clip((g-.06)*1.12,0,1)*.93+.04
    cv2.imwrite('tex/half.png',(halftone(g,14)*255).astype(np.uint8))
if W=='cut':
    c=cv2.imread('r/drillcut.png',-1).astype(np.float32)/255; g=(c[...,:3]@np.float32([.11,.59,.30])); g=np.clip((g/np.maximum(c[...,3],.01)-.05)*1.25,0,1); t=halftone(g,11,45)
    dk=np.float32([0x2F,0x40,0x17]); lt=np.float32([0xB6,0xDD,0xEB])[None,None]; o=dk*0.72+(lt-dk*.72)*t[...,None]; ys,xs=np.where(c[...,3]>.3); print(xs.min(),xs.max(),ys.min(),ys.max())
    m=8; s=np.s_[max(0,ys.min()-m):ys.max()+m,max(0,xs.min()-m):xs.max()+m]; cv2.imwrite('tex/drillcut.png',np.dstack([o,c[...,3]*255])[s].astype(np.uint8))
if W=='pages':
    for n,k in(('A','grey'),('B','white')):
        os.system(f'python3 p/ink.py p/{n}.png /tmp/{n}.png {k} {3 if n=="A" else 5}'); i=cv2.imread(f'/tmp/{n}.png',0); i=i[0:4500*2,620*2:2160*2]; cv2.imwrite(f'film/tex/{n}.jpg',i,[1,90]); print(n,i.shape)
    open('film/tex/pos.js','w').write('const PAGE_WORDS='+open('p/pos.json').read())
if W=='ad':
    i=cv2.imread('p/AD.png').astype(np.float32); h,w=i.shape[:2]; i=cv2.GaussianBlur(i,(0,0),1.0); f=1+.045*noise(h,w,3)+.03*noise(h,w,40); p=np.float32([182,221,235]); i=p+(i-p)*np.clip(.93+.10*noise(h,w,4)*.6,.6,1)[...,None]; cv2.imwrite('film/tex/ad.jpg',np.clip(i*(.97+.03*f)[...,None],0,255),[1,92])
if W=='photos':
    for n in sys.argv[2:]:
        src={'wall':'wall2'}.get(n,n); i=cv2.imread(f'r/{src}.jpg').astype(np.float32)/255; h,w=i.shape[:2]; i=cv2.GaussianBlur(i,(0,0),.9)
        night=n in('night','half','dusk'); b=cv2.GaussianBlur(cv2.resize(i,(w//8,h//8)),(0,0),6); b=cv2.resize(b,(w,h)); i=1-(1-i)*(1-b*(.22 if night else .10))   # soft lens glow
        L=i.mean(2,keepdims=True); i=L+(i-L)*(1.0 if night else .92)
        if not night: i=i**.95; i=i*np.float32([.80,.955,1.03])+np.float32([.045,.045,.06])     # faded, warm print
        else: i=i*np.float32([.93,.97,1.02])+np.float32([.030,.018,.02])
        gr=noise(h,w,2)*.012+noise(h,w,1+2)*.012; i=i+gr[...,None]; cv2.imwrite(f'film/tex/{n}.jpg',np.clip(i*255,0,255),[1,93])
