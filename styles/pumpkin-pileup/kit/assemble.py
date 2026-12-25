# Pumpkin Pileup: loops, posters, key frames, card files and the joined film with music.
# python3 assemble.py <frames dir> <out dir> <music file>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT,MUS=sys.argv[1:4]
POST=dict(climb=5.3,stacks=2.9,balloons=2.6,pileup=2.5,clock=1.9,slide=1.0,conduct=2.0)
KF=[('climb',.6),('climb',3.0),('stacks',2.3),('pileup',3.12),('clock',2.0),('conduct',3.2)]
ORDER=['climb','stacks','balloons','pileup','clock','slide','conduct','close']
SKIP=dict(climb=10)      # open with his face already on screen
CARD=('stacks',2.9);HOVER=(0.2,4.2)
A=f'{OUT}/analysis';C=f'{OUT}/card'
os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*30):04d}.jpg'
Q='ffmpeg -v error -y'
def loop(m):
    sh(f'{Q} -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'{Q} -i {f(m,POST[m])} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(4) as P: list(P.map(loop,POST))
for i,(m,t) in enumerate(KF,1): sh(f'{Q} -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H=f'{OUT}/_join';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0
for m in ORDER:          # hard cuts, as the style cuts
    print(m,round(n/30,2))
    for x in sorted(os.listdir(f'{FR}/{m}'))[SKIP.get(m,0):]: os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{H}/{n:05d}.jpg');n+=1
L=n/30;print('total',round(L,2))
au=f'-af loudnorm=I=-20:TP=-3:LRA=7,afade=t=in:d=0.2,afade=t=out:st={L-1.6}:d=1.6 -ar 48000 -c:a aac -b:a 160k -t {L}'
sh(f'{Q} -framerate 30 -i {H}/%05d.jpg -i "{MUS}" -map 0:v -map 1:a -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p {au} -movflags +faststart {A}/hero.mp4')
sh(f'{Q} -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'{Q} -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
CR='crop=1120:630:352:90'     # close enough to read his face
sh(f'{Q} -i {f(*CARD)} -vf {CR},scale=1280:720:flags=lanczos -q:v 2 {C}/card-hd.jpg');sh(f'{Q} -i {f(*CARD)} -vf {CR},scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,k in((960,540,'hover-hd'),(480,270,'hover')): sh(f'{Q} -ss {HOVER[0]} -t {HOVER[1]} -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{k}.mp4')
# GitHub preview GIF opens on his face at the desk
sh(f'{Q} -t 8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
