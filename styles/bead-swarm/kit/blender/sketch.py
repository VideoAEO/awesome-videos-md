import cv2,numpy as np
rng=np.random.default_rng(4)
def ink(p,bgtol=6,up=1.):
    n=cv2.imread(p)[:,:,::-1].astype(np.float32)/255; h,w=n.shape[:2]; bg=n[4,4]; m=(np.abs(n-bg).max(2)>bgtol/255).astype(np.float32)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25))); N=n*2-1; g=0
    for c in range(3): 
        x=cv2.GaussianBlur(n[:,:,c],(0,0),1.2); g=np.maximum(g,np.hypot(cv2.Sobel(x,5,1,0),cv2.Sobel(x,5,0,1)))
    me=cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3))); e=np.clip(np.maximum(np.clip((g-.42)*2.2,0,1),cv2.GaussianBlur(me,(0,0),1.)*1.3),0,1)
    def warp(a,amp,s,sd):
        r=np.random.default_rng(sd); f=[cv2.resize(r.normal(size=(h//s+2,w//s+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*amp for _ in(0,1)]
        X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(a,X+f[0],Y+f[1],cv2.INTER_LINEAR)
    k=max(1,w/1000); L=np.maximum(warp(e,.9*k,60,1),.6*warp(e,1.7*k,90,2))
    sh=np.clip(-(N[:,:,0]*-.7+N[:,:,2]*.45+(-N[:,:,1])*.35)+.15,0,1)*m
    X,Y=np.meshgrid(np.arange(w),np.arange(h)); ln=np.clip(1.4-np.abs(((X+Y)%(9*k))-4.5*k)/k*1.0,0,1); ln2=np.clip(1.4-np.abs(((X-Y)%(11*k))-5.5*k)/k,0,1)
    H=np.maximum(ln*(sh>.12),ln2*(sh>.45))*.62; H=warp(H.astype(np.float32),1.5*k,40,5)
    gr=cv2.GaussianBlur(rng.random((h,w)).astype(np.float32),(0,0),.8); gr=np.clip((gr-.36)*6,.45,1)
    o=np.clip(np.maximum(L,H),0,1)*gr; d=cv2.GaussianBlur(o,(0,0),9*k); return o*np.clip(.3/np.maximum(d,1e-3),.3,1),m   # very dense hatching is thinned
if __name__=='__main__':
    a,_=ink('n/normals0.png',up=1); cv2.imwrite('../tex/shelf_ink.png',np.dstack([np.zeros((*a.shape,3),np.uint8)+np.array([48,38,34],np.uint8),(a*255).astype(np.uint8)]))
    I=[]
    for i in range(6):
        b,_=ink(f'n/lone{i}.png'); I.append(b); cv2.imwrite(f'../tex/ink{i}.png',np.dstack([np.zeros((*b.shape,3),np.uint8)+np.array([48,38,34],np.uint8),(b*255).astype(np.uint8)]))
    W,H=1696,1200; P=np.zeros((H,W),np.float32); big=cv2.resize(I[1],(1250,1250)); P[0:1200,-90+90:1250]=np.maximum(P[0:1200,0:1250],big[30:1230])
    for j,k in enumerate((0,3)): s=cv2.resize(I[k],(620,620)); y=-10+j*570; ys=max(y,0); P[ys:y+620,1090:1696]=np.maximum(P[ys:y+620,1090:1696],s[ys-y:,:606])
    from PIL import Image,ImageDraw,ImageFont
    im=Image.fromarray((P*255).astype(np.uint8)); d=ImageDraw.Draw(im); d.line([(250,330),(250,1010)],200,4); [d.line([(232,y),(268,y)],200,4) for y in(330,1010)]; f=ImageFont.truetype('../fonts/hand.ttf',60); d.text((120,640),'38 cm',210,f); d.text((800,250),'shade?',210,f); d.line([(860,320),(780,400)],200,4); d.text((560,1080),'light from below',190,f)
    P=np.asarray(im).astype(np.float32)/255; paper=np.array([206,224,234],np.float32)*(1+.02*cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),2)[:,:,None]); o=paper*(1-P[:,:,None]*.9)+np.array([48,40,38])*P[:,:,None]*.9; cv2.imwrite('../tex/draw.png',np.clip(o,0,255))
