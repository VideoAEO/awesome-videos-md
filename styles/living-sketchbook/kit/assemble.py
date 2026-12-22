# Living Sketchbook: encode the loops, posters and key frames, then join the hero (our own order) with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <output dir> [hero]    frames = <dir>/<move>/%04d.png from anim.py render
import subprocess,os,sys,shutil,tempfile,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=[os.path.abspath(p) for p in sys.argv[1:4]]; os.makedirs(OUT,exist_ok=True)
POST=dict(draw=3.9,bloom=1.0,burn=2.1,erase=2.3,dusk=.55,join=3.2,book=3.6)
ORDER=['erase','draw','bloom','dusk','burn','join','book','end']
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.png -vf scale=960:540:flags=lanczos -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.png -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/{m}.jpg')
if 'hero' not in sys.argv:
    with ThreadPoolExecutor(2) as ex: list(ex.map(loop,POST))
    for i,(m,t) in enumerate([('draw',1.8),('draw',3.95),('bloom',4.3),('dusk',4.7),('join',3.3),('book',4.3)],1):
        sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.png -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/kf-{i:02d}.jpg')
H=tempfile.mkdtemp(prefix='lsk-'); n=0; S={}
for m in ORDER:
    S[m]=n/30
    fs=sorted(os.listdir(f'{FR}/{m}')); prev=f'{H}/{n-1:05d}.png'
    for i,f in enumerate(fs):
        if m in ('draw','dusk','burn') and i<10:      # a new sheet of paper slides in over the last picture
            e=1-(1-(i+1)/10)**3; new=cv2.imread(f'{FR}/{m}/{f}'); old=cv2.imread(prev); M=cv2.getRotationMatrix2D((640,360),-7*(1-e),1+.02*(1-e)); M[:,2]+=((1-e)*1420,(1-e)*160)
            a=cv2.warpAffine(np.full((720,1280),255,np.uint8),M,(1280,720),flags=cv2.INTER_LINEAR); im=cv2.warpAffine(new,M,(1280,720)); shd=cv2.GaussianBlur(np.roll(a[::4,::4],-5,1),(0,0),7); shd=cv2.resize(shd,(1280,720))[...,None]/255*.45
            if i<9: a=a[...,None]/255; im=(old*(1-shd)*(1-a)+im*a).clip(0,255).astype(np.uint8)
            cv2.imwrite(f'{H}/{n:05d}.png',im,[16,1])
        else: os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.png')
        n+=1
T=n/30; s=lambda m,t:S[m]+t; cue=[]          # (sound, time, dB, seconds)
for m in ('draw','dusk','burn'): cue.append(('fold',s(m,-.12),-9,1.))
cue+=[('brush',s('erase',1.45),-9,1.1),('brush',s('erase',2.3),-11,.9)]
cue+=[('pencil',s('draw',.34),-6,1.25),('pencil',s('draw',1.5),-6,.5),('pencil',s('draw',2.05),-10,1.1),('whoosh',s('draw',1.88),-19,1.4)]
cue+=[('brush',s('bloom',.3),-9,1.1),('brush',s('bloom',1.05),-12,.9),('whoosh',s('bloom',.35),-22,1.4)]
cue+=[('rip',s('dusk',.14),-8,.5),('rustle',s('dusk',.62),-6,.7)]
cue+=[('pencil',s('burn',.02),-8,.95),('ignite',s('burn',1.28),-10,1.1),('crackle',s('burn',1.55),-6,1.6)]
for t in (.22,.5,.78,1.06): cue.append(('rustle',s('join',t),-7,.6))
for t,d in ((1.86,.26),(2.2,.34),(2.62,.26),(2.95,.34)): cue.append(('pencil',s('join',t),-5,d))
cue+=[('whoosh',s('join',3.7),-14,1.4)]
for t in (.05,.5,1.0): cue.append(('fold',s('book',t),-8-3*(t>.4),1.))
cue+=[('ignite',s('book',.9),-14,1.1),('pencil',s('end',.15),-6,1.2),('pencil',s('end',1.32),-7,.45)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=out:st={T-2}:d=2,volume=-3dB[m]']
for i,(f,t,g,d) in enumerate(cue,1): fl.append(f'[{i}:a]atrim=0:{d},afade=t=out:st={max(0,d-.06):.2f}:d=0.06,adelay={int(t*1000)}|{int(t*1000)},volume={g}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-17:TP=-2.5:LRA=11,alimiter=limit=0.62:level=false[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 {H}/mix.wav')
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.png -i {H}/mix.wav -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {OUT}/hero.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.png -q:v 3 {OUT}/hero.jpg')
shutil.rmtree(H); print('hero',round(T,2),{k:round(v,2) for k,v in S.items()},len(cue),'cues')
