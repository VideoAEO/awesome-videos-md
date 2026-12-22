# Lilac Pane: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from moves/cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
os.makedirs(f'{OUT}/analysis',exist_ok=True); os.makedirs(f'{OUT}/card',exist_ok=True)
POST=dict(open=3.6,ring=3.4,prompt=3.2,typing=3.6,steps=2.8,glass=1.9)
ORDER=['open','prompt','typing','steps','glass','ring','close']
CUT={'prompt','glass'}          # these start on a hard cut (the scene before ends clean or covered)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('open',3.6),('ring',3.4),('prompt',3.2),('typing',3.6),('steps',2.8),('glass',4.9)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/lp-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}; OV=6
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]
    if j and m not in CUT:   # the old scene pushes in and softens while the next one fades up
        n-=OV; S[m]=n/30
        for k in range(OV):
            p=(k+1)/(OV+1); A=cv2.imread(F[ORDER[j-1]][k-OV]); h,w=A.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,1+.06*p)
            A=cv2.GaussianBlur(cv2.warpAffine(A,M,(w,h)),(0,0),7*p); os.path.lexists(f'{H}/{n:05d}.jpg') and os.remove(f'{H}/{n:05d}.jpg')
            cv2.imwrite(f'{H}/{n:05d}.jpg',cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[OV:]
    else: S[m]=n/30
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
cue=[('tick',s('open',.36),-24),('swish',s('open',1.86),-20),('tick',s('open',2.22),-26),('tick',s('open',2.92),-26),
 ('swish',s('prompt',.05),-21),('glint',s('prompt',.74),-19),*[('tick',s('prompt',1.75+i*.12),-25) for i in range(4)],
 ('tick',s('typing',.62),-25),('tick',s('typing',1.2),-25),('tick',s('typing',2.05),-25),('click',s('typing',2.62),-15),('swish',s('typing',2.7),-21),
 *[('tick',s('steps',.12+i*.72+.55),-23) for i in range(5)],('swish',s('steps',3.7),-21),
 ('swish',s('glass',.28),-22),('swish',s('glass',2.08),-23),('swish',s('glass',3.52),-23),*[('tick',s('glass',3.9+i*.32),-25) for i in range(3)],
 *[('tick',s('ring',.1+i*.12),-26) for i in range(3)],*[('swish',s('ring',1.02+i*.6),-25) for i in range(4)],
 ('glitch',s('close',.15),-24),('glint',s('close',1.0),-19),('tick',s('close',1.3),-26),('tick',s('close',1.9),-26),('swish',s('close',2.2),-24)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]volume=-7dB,atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1.6}:d=1.6[m]']
for i,(f,t,g) in enumerate(cue,1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g+17+dict(tick=7,click=7).get(f,0)}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15.5:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/lp-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/lp-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=F['glass'][62]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['glass']+.5
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
