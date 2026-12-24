"""Recolours Blender renders. python3 recolour.py feathers|petals|caps|shell|title <in.png> <out.jpg>   feathers: teal on burnt orange; petals: cobalt with amber seams; caps: rose on deep blue; shell: magenta and cream; title: gold pollen on black (in and out may be folders); any other name or plain: only saves a JPEG"""
import sys, os, cv2, numpy as np
def run(src, dst):
    im = cv2.imread(src)
    if sys.argv[1] == 'feathers':
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H=h[...,0].astype(int)*2
        blue=((H>190)&(H<290))
        b=cv2.GaussianBlur(blue.astype('uint8')*255,(0,0),1.5).astype('float32')/255
        a=h.copy(); V=h[...,2].astype('float32')/255; a[...,0]=(np.clip(222-62*V**1.1+((H+8)%360-8)*.6*(H<60),150,225)/2).astype('uint8'); a[...,1]=np.clip(h[...,1]*1.12+8,0,255).astype('uint8'); a[...,2]=(255*np.power(V,1.75)*.80).astype('uint8'); A=cv2.cvtColor(a,cv2.COLOR_HSV2BGR)   # feathers: teal
        c=h.copy(); c[...,0]=((H+142)%360)//2; c[...,1]=(h[...,1]*.88).astype('uint8'); c[...,2]=np.clip(h[...,2]*1.35,0,255).astype('uint8'); C=cv2.cvtColor(c,cv2.COLOR_HSV2BGR)   # background: warm orange
        o=(A*(1-b[...,None])+C*b[...,None]).astype('uint8')
    elif sys.argv[1] == 'petals':
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H=h[...,0].astype(int)*2; V=h[...,2]/255.
        hot=((H<60)|(H>345))
        s=np.where(hot,38-(H+15)%360*.2,(H-100)%360)            # pink to cobalt, the red seams to amber
        a=h.copy(); a[...,0]=((s%360)/2).astype('uint8'); a[...,1]=np.clip(h[...,1]*1.0,0,255).astype('uint8')
        o=cv2.cvtColor(a,cv2.COLOR_HSV2BGR)
    elif sys.argv[1] == 'shell':
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H = h[..., 0].astype(int) * 2; V = h[..., 2] / 255.
        a = h.copy(); a[..., 0] = ((H + 112 + 50 * np.clip(V - .45, 0, 1)) % 360 / 2).astype('uint8'); a[..., 1] = (h[..., 1] * (.95 - .35 * np.clip(V - .4, 0, 1))).astype('uint8')
        o = cv2.cvtColor(a, cv2.COLOR_HSV2BGR)
    elif sys.argv[1] == 'caps':
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H = h[..., 0].astype(int) * 2
        m = cv2.GaussianBlur(((H > 105) & (H < 260)).astype('uint8') * 255, (0, 0), 1.2).astype('float32')[..., None] / 255
        a = h.copy(); a[..., 0] = ((H + 172) % 360) // 2; a[..., 1] = (h[..., 1] * .86).astype('uint8')
        c = h.copy(); c[..., 0] = np.clip(H + 178, 205, 250) // 2; c[..., 1] = (h[..., 1] * .8).astype('uint8'); c[..., 2] = (h[..., 2] * .66).astype('uint8')
        o = (cv2.cvtColor(a, cv2.COLOR_HSV2BGR) * m + cv2.cvtColor(c, cv2.COLOR_HSV2BGR) * (1 - m)).astype('uint8')
    elif sys.argv[1] == 'title':
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H = h[..., 0].astype('float32') * 2; t = (H > 110) & (H < 285)
        a = h.copy(); a[..., 0] = (np.where(t, np.clip(40 - (H - 180) * .30, 8, 56), (H + 318) % 360) / 2).astype('uint8')
        o = cv2.cvtColor(a, cv2.COLOR_HSV2BGR)
    elif sys.argv[1] in ('pollen', 'anemone', 'leaf', 'ember', 'plain'): o = im
    else: sys.exit('unknown name ' + sys.argv[1])
    cv2.imwrite(dst, o, [1, 94])

A, B = sys.argv[2:4]
if os.path.isdir(A):
    os.makedirs(B, exist_ok=True)
    for f in sorted(os.listdir(A)): run(f'{A}/{f}', f'{B}/{f}')
else: run(A, B)
