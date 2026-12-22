# Night Relay: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(name=2.6,hub=3.2,chapter=2.0,ask=3.05,cards=3.0,toggle=2.7)
ORDER=['hub','name','ask','cards','chapter','toggle','close']
HARD={'chapter','toggle'}            # hard cuts into and out of the light chapter card, as the style does
for d in ('analysis','card'): os.makedirs(f'{OUT}/{d}',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('hub',3.0),('name',2.5),('ask',3.0),('cards',3.0),('chapter',2.2),('toggle',2.9)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/nr-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}; OV=6
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]
    if j and m not in HARD:      # the old scene pushes in and softens while the next one fades up
        n-=OV; S[m]=n/30
        for k in range(OV):
            p=(k+1)/(OV+1); A=cv2.imread(F[ORDER[j-1]][k-OV]); h,w=A.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,1+.06*p)
            A=cv2.GaussianBlur(cv2.warpAffine(A,M,(w,h)),(0,0),7*p); f=f'{H}/{n:05d}.jpg'
            if os.path.lexists(f): os.remove(f)
            cv2.imwrite(f,cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[OV:]
    else: S[m]=n/30
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
cue=[('whoosh',s('hub',.25),-11),('sparkle',s('hub',2.62),-9),('whoosh',s('name',.42),-9),('sparkle',s('name',1.1),-8),
     ('whoosh',s('ask',.05),-11),('press',s('ask',2.72),-6),('whoosh',s('cards',.55),-13),('whoosh',s('chapter',0),-10),
     ('toggle',s('toggle',1.15),-7),('toggle',s('toggle',1.33),-7),('toggle',s('toggle',1.51),-7),('whoosh',s('close',.15),-9),('sparkle',s('close',.5),-6)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},volume=-15dB,afade=t=in:d=0.4,afade=t=out:st={T-1.8}:d=1.8[m]']
for i,(f,t,g) in enumerate(cue,1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/nr-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/nr-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=F['name'][78]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['name']+.3
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
