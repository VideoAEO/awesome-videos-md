# Mustard Placard: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor as TP
FR,OUT=sys.argv[1:3]
POST=dict(note=3.0,chapter=3.2,board=4.0,steps=2.62,cost=3.9,stamps=4.1); ORDER=['note','chapter','stamps','cost','steps','board','close']
A,C=f'{OUT}/analysis',f'{OUT}/card'
for d in (A,C): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    J.append(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    for n in (m,f'kf-{i:02d}'): J.append(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{n}.jpg')
H='/tmp/mp-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:
    S[m]=round(n/30,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
J.append(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
with TP(3) as p: list(p.map(sh,J))
sh(f'cp {FR}/note/0090.jpg {A}/hero.jpg')
cf=f'{FR}/note/{int(3.0*30):04d}.jpg'; J=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4']
for w,h,f in((1280,720,'card-hd'),(480,270,'card')): J.append(f'ffmpeg -v error -y -i {cf} -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{f}.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): J.append(f'ffmpeg -v error -y -t 3.7 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
J.append(f'ffmpeg -v error -y -t 11.8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
with TP(3) as p: list(p.map(sh,J))
print('hero',round(n/30,2),S)
