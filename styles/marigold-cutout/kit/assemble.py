# Loops, posters, key frames, card files and the joined film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<scene>/%04d.jpg from run.sh, 12 a second
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
FR,OUT=map(os.path.abspath,sys.argv[1:3]);HERE=os.path.dirname(os.path.abspath(__file__))
POST=dict(hello=2.6,search=4.55,loop=2.5,inside=4.4,sky=4.3,tags=3.0)
ORDER=['hello','title','search','loop','inside','sky','tags','close']
KF=[('hello',2.6),('title',2.7),('search',4.55),('inside',4.4),('sky',4.3),('tags',3.0)]
A,C=OUT+'/analysis',OUT+'/card';[os.makedirs(x,exist_ok=True) for x in (A,C)]
sh=lambda c:subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*12+1e-6):04d}.jpg'
S='scale=960:540:flags=lanczos';X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart'
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 12 -i {FR}/{m}/%04d.jpg -vf {S}:out_range=tv,fps=24 {X} -crf 23 -an {A}/{m}.mp4');sh(f'ffmpeg -v error -y -i {f(m,POST[m])} -vf {S} -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(3) as p:list(p.map(loop,POST))
for i,(m,t) in enumerate(KF,1):sh(f'ffmpeg -v error -y -i {f(m,t)} -vf {S} -q:v 3 {A}/kf-{i:02d}.jpg')
n=0;T={};lst=f'{OUT}/film.txt'
with open(lst,'w') as o:
    for m in ORDER:
        T[m]=round(n/12,2)
        for x in sorted(os.listdir(f'{FR}/{m}')):o.write(f"file '{FR}/{m}/{x}'\nduration {1/12:.6f}\n");n+=1
L=n/12
sh(f'ffmpeg -v error -y -f concat -safe 0 -i {lst} -i {HERE}/../sounds/music.ogg -t {L} -vf scale=out_range=tv,fps=24 -af "loudnorm=I=-19:TP=-2:LRA=11,aresample=48000,afade=t=out:st={L-.7}:d=0.7" {X} -crf 25 -c:a aac -b:a 160k {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos {X} -crf 23 -c:a copy {C}/video.mp4')
sh(f'cp {f("hello",0)} {A}/hero.jpg');cf=f('hello',2.6)
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 2 {C}/card-hd.jpg');sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,k in((960,540,'hover-hd'),(480,270,'hover')):sh(f'ffmpeg -v error -y -framerate 12 -i {FR}/hello/%04d.jpg -vf scale={w}:{h}:flags=lanczos:out_range=tv,fps=24 {X} -crf 24 -an {C}/{k}.mp4')
sh(f'ffmpeg -v error -y -ss 1.2 -t 7 -i {A}/hero.mp4 -vf "fps=12,scale=600:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none" {C}/preview.gif')
os.remove(lst);print('hero',round(L,2),T)
