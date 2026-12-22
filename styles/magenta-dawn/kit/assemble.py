# Magenta Dawn: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(dawn=1.95,becalm=1.7,frame=1.85,tiles=1.9,switch=1.3,flip=2.9)
ORDER=['dawn','becalm','flip','frame','switch','tiles','close']
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('dawn',2.1),('becalm',4.2),('flip',4.8),('frame',4.2),('switch',2.8),('close',3.9)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/md-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}; OV=6
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]
    if j:            # the old scene pushes in and softens while the next one fades up
        n-=OV; S[m]=n/30
        for k in range(OV):
            p=(k+1)/(OV+1); A=cv2.imread(F[ORDER[j-1]][k-OV]); h,w=A.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,1+.06*p)
            A=cv2.GaussianBlur(cv2.warpAffine(A,M,(w,h)),(0,0),7*p); os.path.lexists(f'{H}/{n:05d}.jpg') and os.remove(f'{H}/{n:05d}.jpg')
            cv2.imwrite(f'{H}/{n:05d}.jpg',cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[OV:]
    else: S[m]=0
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1

T=n/30; s=lambda m,t:S[m]+t
cue=[('whoosh',s('dawn',.5),-21),('whoosh',s('dawn',2.55),-24),('whoosh',s('flip',1.6),-23),('click',s('switch',.98),-20)]   # few and soft: the music carries it
drop=S['frame']+.3; off=max(0,14.48-drop)                      # the track's drop (14.5 s in) lands with the name
inp=f'-ss {off:.3f} -i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.1,afade=t=out:st={T-1.8}:d=1.8[m]']
for i,(f,t,g) in enumerate(cue,1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15.5:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/md-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/md-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=F['dawn'][62]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss 1.1 -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()},'music offset',round(off,2))
