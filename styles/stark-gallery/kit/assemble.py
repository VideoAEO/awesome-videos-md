# Stark Gallery: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
DUR=dict(prompt=5.7,think=6.5,grid=5.4,type=6.9,localize=4.2,poster=6.0)
POST=dict(prompt=3.2,think=6.1,grid=1.6,type=6.2,localize=3.6,poster=3.4)
ORDER=['prompt','type','think','grid','localize','poster']      # our own order; every join is a hard cut, as in the style
os.makedirs(f'{OUT}/analysis',exist_ok=True); os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    n=round(DUR[m]*30)
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -frames:v {n} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,ORDER))
for i,(m,t) in enumerate([('prompt',3.2),('prompt',4.98),("think",5.45),('grid',1.6),('type',6.2),('poster',3.4)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/sg-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:
    S[m]=n/30
    for k in range(round(DUR[m]*30)): os.symlink(f'{FR}/{m}/{k:04d}.jpg',f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
# sparse effects, like the original (~11 a minute plus key taps in the close-ups): taps only where the camera is close on typing
cue=[('key',s('prompt',3.32+i*.0455),-21) for i in range(18)]
cue+=[('click',s('prompt',4.9),-13),('whoosh',s("think",2.7),-22)]
cue+=[('key',s('type',3.18+i/8.5),-23) for i in range(9)]
cue+=[('whoosh',s('grid',2.05),-23),('whoosh',s('poster',0),-21),('tick',s('poster',3.72),-17),('pop',s('poster',4.15),-25)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-1.8}:d=1.8,volume=-3dB[m]']
for i,(f,t,g) in enumerate(cue,1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-14:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/sg-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/sg-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {FR}/grid/{int(4.35*30):04d}.jpg -q:v 3 {A}/hero.jpg')      # the still people see before it plays: the strip of ads
cf=f'{FR}/grid/{int(4.35*30):04d}.jpg'; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['grid']+1.2
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3.2 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
