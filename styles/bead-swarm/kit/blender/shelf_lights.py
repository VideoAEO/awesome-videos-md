# room light + one lamp at a time: light adds up, so six stills make the whole switch-on
import os,bpy,cv2,numpy as np
def exr(p):
    i=bpy.data.images.load(os.path.abspath(p)); a=np.empty(len(i.pixels),np.float32); i.pixels.foreach_get(a); return a.reshape(i.size[1],i.size[0],-1)[::-1,:,2::-1]
I=[exr(f'../f/shelf/s{i}.exr') for i in range(6)]; os.makedirs('../f/shelfc',exist_ok=True)
def sw(u): # quick flicker, then settles
    return 0 if u<0 else (.75 if u<.045 else .2 if u<.09 else 1.18-.18*min(1,(u-.09)/.35))
for f in range(60):
    u=f/24; x=I[0]*.9*(1-.25*min(1,u/2)); 
    for i in range(5): x=x+I[i+1]*sw(u-.25-i*.25)*.8
    x=np.maximum(x,0); l=x.max(2,keepdims=True); m=1-np.exp(-l*1.0); y=x/np.maximum(l,1e-6)*m; y=y+(1-y)*np.clip((l-1.4)/9,0,.45); y=np.where(y<.0031308,y*12.92,1.055*y**(1/2.4)-.055)
    cv2.imwrite(f'../f/shelfc/{f:04d}.jpg',np.clip(y*255+.5,0,255).astype(np.uint8),[1,95])
