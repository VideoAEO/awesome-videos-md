# Lecture Caps: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor as TP
FR,OUT=os.path.abspath(sys.argv[1]),sys.argv[2]
POST=dict(words=1.4,slats=.72,title=2.6,tint=2.4,rule=2.9,hold=2.3); ORDER=["words","slats","title","tint","rule","hold","close"]
KF=[('words',1.4),('words',4.4),('hold',2.3),('title',2.6),('tint',1.2),('rule',2.9),('close',2.7)]
for d in('analysis','card'): os.makedirs(f'{OUT}/{d}',exist_ok=True)
A=f'{OUT}/analysis';C=f'{OUT}/card'
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for m,t in POST.items():
    J.append(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    J.append(f'ffmpeg -v error -y -i {FR}/{m}/{round(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
for i,(m,t) in enumerate(KF,1): J.append(f'ffmpeg -v error -y -i {FR}/{m}/{round(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H='/tmp/lc-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:
    S[m]=round(n/30,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
with TP(4) as p: list(p.map(sh,J))
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
sh(f'cp {H}/00000.jpg {A}/hero.jpg')
J=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4',
 f'ffmpeg -v error -y -t 9.9 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif']
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): J.append(f'ffmpeg -v error -y -ss 0.6 -t 4.2 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
with TP(4) as p: list(p.map(sh,J))
open(f'{OUT}/len.txt','w').write(str(round(n/30))); print('film',round(n/30,2),S)
