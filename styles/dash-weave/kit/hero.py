# Hero objects: python hero.py till|printer <size w> <samples> <outdir> [frames]
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from obj import *
which,W,samp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True)
N=78; frames=range(N) if len(sys.argv)<6 else [int(x) for x in sys.argv[5].split(',')]
eo=lambda x:1-(1-max(0,min(1,x)))**3
for f in frames:
    fp=f'{out}/{f:03d}.png'
    if os.path.exists(fp): continue
    t=f/30; reset(); R=empty()
    if which=='till':
        open_=1.15*(1+0*t)*eo((t-.62)/.45); till(R,open_); yaw=math.radians(-82+96*eo(t/1.15)+7*t); cz=.05; sc=6.9
    else:
        # the paper feeds in short steps, one line at a time
        steps=14; q=max(0,min(1,(t-.25)/1.35))*steps; o=.35+ (math.floor(q)+eo((q%1)/.6))/steps*2.6 if q<steps else 2.95
        printer(R,o,os.path.join(os.path.dirname(os.path.abspath(__file__)),'receipt.png')); yaw=math.radians(74-100*eo(t/1.15)-9*t); cz=.95; sc=5.9
    R.rotation_euler=(0,0,yaw); R.location=(0,0,-cz)
    lights(.95); area((-7,-1,1),(0,0,0),1,5,160); cam((0,-13,5.2),(0,0,0),lens=85)
    bpy.context.scene.camera.data.sensor_width=36; bpy.context.scene.camera.data.lens=36*14/sc
    s=bpy.context.scene; s.render.resolution_x=W; s.render.resolution_y=int(W*.92); s.cycles.samples=samp; s.render.use_motion_blur=False
    s.render.filepath=fp; bpy.ops.render.render(write_still=True)
