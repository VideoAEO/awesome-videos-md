"""Puts the drawn screen into the Blender phone: turn frames for the entrance, one big straight-on still for the close shots."""
from ui import *
import json
OUT=os.environ.get('PHONE',HERE+'/phone')
_t={}
def comp(body,al,scr,m,wake=1.,sheen=.34):
    """body: phone render; scr,m: the drawn screen and its mask."""
    b=body.astype(np.float32)*(al[...,None].astype(np.float32)/255); k=m[...,None].astype(np.float32)/255
    o=b*(1-k)+b*k*sheen+scr.astype(np.float32)*wake
    if wake>0:                                          # the lit screen spills a little light round the phone
        g=cv2.GaussianBlur(cv2.resize(scr,(W//8,H//8),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),14)
        o+=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)*(.16*wake)*(1-k)
    return o/255
def turn(f,draw,wake):
    if 'c' not in _t: _t['c']=json.load(open(OUT+'/turn/corners.json'))
    im=cv2.cvtColor(cv2.imread(f'{OUT}/turn/{f:04d}.png',-1),cv2.COLOR_BGRA2RGBA); s,m=screen(_t['c'][str(f)],draw); return comp(im[:,:,:3],im[:,:,3],s,m,wake,sheen=.07)
PX=3400/16.4                                           # still: pixels per cm
def close(vh,cz,draw,wake=1.,cx=0.):
    """vh: how many cm of phone fit the frame height; cx,cz: the middle of the view, cm."""
    if 'p' not in _t:
        p=cv2.cvtColor(cv2.imread(OUT+'/plate/plate.png',-1),cv2.COLOR_BGRA2RGBA); p[:,:,:3]=(p[:,:,:3].astype(np.uint16)*p[:,:,3:]//255).astype(np.uint8)
        _t['p']=[p]+[cv2.resize(p,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA) for k in(2,3)]; _t['q']=np.float32(json.load(open(OUT+'/plate/plate.json')))
    s=1080/vh/PX; i=0 if s>.75 else 1 if s>.42 else 2; k=(1,2,3)[i]; ox=W/2-(850+cx*PX)*s; oy=H/2-(1700-cz*PX)*s
    b=cv2.warpAffine(_t['p'][i],np.float32([[s*k,0,ox+(k-1)/2*s],[0,s*k,oy+(k-1)/2*s]]),(W,H),flags=cv2.INTER_LINEAR if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    q=_t['q']*s+np.float32([ox,oy]); sc,m=screen(q,draw); return comp(b[:,:,:3],np.full((H,W),255,np.uint8),sc,m,wake)
FAR=(17.2,0.); NEAR=(5.65,-4.875)
