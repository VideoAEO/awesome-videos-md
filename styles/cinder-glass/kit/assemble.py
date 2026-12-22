# Cinder Glass: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(lens=2.6,crew=3.3,branch=3.2,stack=1.5,screen=3.6,ground=3.9)
ORDER=['lens','stack','crew','screen','branch','ground','close']
os.makedirs(f'{OUT}/analysis',exist_ok=True);os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('lens',2.2),('crew',3.0),('branch',3.3),('stack',3.6),('screen',2.9),('ground',3.5)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/cg-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}; OV=6
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]
    if j:            # blur dissolve: the old scene softens and fades while the next one sharpens in
        n-=OV; S[m]=n/30
        for k in range(OV):
            p=(k+1)/(OV+1); A=cv2.GaussianBlur(cv2.imread(F[ORDER[j-1]][k-OV]),(0,0),9*p); B=cv2.imread(fs[k]); B=cv2.GaussianBlur(B,(0,0),9*(1-p)) if p<.95 else B
            p_=f'{H}/{n:05d}.jpg'
            if os.path.lexists(p_): os.unlink(p_)
            cv2.imwrite(p_,cv2.addWeighted(A,1-p,B,p,0),[1,95]); n+=1
        fs=fs[OV:]
    else: S[m]=0
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
# soft airy whooshes on words and cards early on, two ticks on clicks; then the music carries it
cue=[('whoosh',s('lens',.25),-20),('whoosh',s('lens',1.2),-23),('whoosh',s('stack',.3),-22),('whoosh',s('stack',1.8),-24),('whoosh',s('crew',.4),-23),('whoosh',s('crew',1.9),-25),
     ('tick',s('screen',3.2),-18),('whoosh',s('branch',.4),-24),('tick',s('ground',3.05),-16),('whoosh',s('close',.1),-21)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.6,afade=t=out:st={T-1.8}:d=1.8[m]']
for i,(f,t,g) in enumerate(cue,1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g+18}dB[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-16:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/cg-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/cg-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00078.jpg -q:v 3 {A}/hero.jpg')
cf=F['lens'][75]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss 0.3 -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
