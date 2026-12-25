# Pastel Domino: loops, posters, key frames, card files and the joined film with music.
# python3 assemble.py <frames dir> <out dir> <music.ogg>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT,MUS=[os.path.abspath(x) for x in sys.argv[1:4]]
POST=dict(talk=3.2,rows=4.3,pick=2.6,chart=3.8,note=3.7,stack=3.5)
ORDER=['talk','rows','pick','chart','note','stack','close']
A=f'{OUT}/analysis';C=f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,m in enumerate(['talk','pick','rows','chart','note','stack'],1): shutil.copy(f'{A}/{m}.jpg',f'{A}/kf-{i:02d}.jpg')
H='/tmp/pd-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:
    S[m]=round(n/30,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg');n+=1
T=n/30
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i {MUS} -t {T} -filter_complex "[1:a]afade=t=in:d=0.4,afade=t=out:st={T-1.8}:d=1.8,loudnorm=I=-20:TP=-3:LRA=7[a]" -map 0:v -map "[a]" -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=f'{FR}/talk/0098.jpg'
for w,h,f in((1280,720,'card-hd'),(480,270,'card')): sh(f'ffmpeg -v error -y -i {cf} -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{f}.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -t 3.6 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),S)
