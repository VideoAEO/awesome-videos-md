# Clay Paper: a loop per move, key frames, and the joined film. Voice-led style: no music, no effects.
# python3 assemble.py <frames dir> <out dir> [voice.wav]     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]; VOICE=sys.argv[3] if len(sys.argv)>3 else None
POST=dict(stat=2.4,chips=3.6,title=2.5,composer=3.0,flow=3.8,sort=3.8)
ORDER=['stat','title','composer','flow','sort','chips','close']
os.makedirs(f'{OUT}/analysis',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,[m for m in POST if os.path.isdir(f'{FR}/{m}')]))
H='/tmp/cp-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}; OV=6
ORDER=[m for m in ORDER if os.path.isdir(f'{FR}/{m}')]
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]
    if j:            # soft focus dissolve between scenes, about 0.2 s
        n-=OV; S[m]=n/30
        for k in range(OV):
            p=(k+1)/(OV+1); A=cv2.GaussianBlur(cv2.imread(F[ORDER[j-1]][k-OV]),(0,0),6*p); B=cv2.imread(fs[k]); B=cv2.GaussianBlur(B,(0,0),6*(1-p)) if p<.95 else B
            p_=f'{H}/{n:05d}.jpg'
            if os.path.lexists(p_): os.unlink(p_)
            cv2.imwrite(p_,cv2.addWeighted(A,1-p,B,p,0),[1,95]); n+=1
        fs=fs[OV:]
    else: S[m]=0
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
A=f'{OUT}/analysis'
if VOICE:   # the voice alone, levelled for YouTube
    sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i {VOICE} -vf scale=out_range=tv -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
else:
    sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
print('film',round(n/30,2),'s; scene starts',{k:round(v,2) for k,v in S.items()})
