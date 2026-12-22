# Cobalt Comet: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(words=2.8,prompt=4.3,strip=1.0,grid=1.0,launch=1.9,close=3.9)
ORDER=['words','prompt','strip','grid','launch','close']
OV={'prompt':0,'strip':6,'grid':6,'launch':6,'close':6}   # words ends on the dot that opens prompt: a straight cut
os.makedirs(f'{OUT}/analysis',exist_ok=True); os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('words',2.7),('prompt',4.3),('strip',2.0),('grid',2.0),('launch',3.6),('close',3.9)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/cc-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]; ov=OV.get(m,0)
    if j and ov:     # the old scene pushes in and blurs while the next one fades up
        n-=ov; S[m]=n/30
        for k in range(ov):
            p=(k+1)/(ov+1); A=cv2.imread(F[ORDER[j-1]][k-ov]); h,w=A.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,1+.05*p)
            A=cv2.GaussianBlur(cv2.warpAffine(A,M,(w,h)),(0,0),8*p); os.path.lexists(f'{H}/{n:05d}.jpg') and os.remove(f'{H}/{n:05d}.jpg')
            cv2.imwrite(f'{H}/{n:05d}.jpg',cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[ov:]
    else: S[m]=n/30
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
cue=[('click',s('words',2.92),-24),('whoosh',s('prompt',.46),-20),('typing',s('prompt',1.5),-20),
     ('whoosh',s('strip',1.1),-25),('whoosh',s('strip',2.25),-25),('whoosh',s('strip',3.4),-25),
     ('click',s('grid',1.2),-24),('click',s('grid',2.4),-24),
     ('click',s('launch',.42),-16),('boom',s('launch',.5),-14),('whoosh',s('launch',1.0),-20),('whoosh',s('launch',2.1),-22),
     ('whoosh',s('close',1.45),-21),('click',s('close',2.35),-20)]
lift=S['strip']; off=max(0,10.0-lift)            # the track lifts 10 s in: let it lift as the features start
inp=f'-ss {off:.3f} -i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1.6}:d=1.6[m]']
for i,(f,t,g) in enumerate(cue,1):
    tr=',atrim=0:2.8' if f=='typing' else ''
    fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB{tr}[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/cc-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/cc-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=F['strip'][60]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['strip']+.4
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()},'music offset',round(off,2))
