"""Canary Reel: a loop and poster per move, key frames, card files and the joined silent film.
python3 assemble.py <frames dir> <out dir>      frames = <dir>/<move>/%04d.jpg from cap.py, 25 fps"""
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3];A=f'{OUT}/analysis';C=f'{OUT}/card'
POST=dict(behind=50,punch=60,pinned=80,list=74,burn=84,crown=30)          # clearest frame of each move
ORDER=['behind','punch','pinned','list','burn','crown','close']
KF=[('behind',58),('list',74),('pinned',80),('burn',84),('punch',62),('crown',34)]
for d in(A,C): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def move(m):
    sh(f'ffmpeg -v error -y -framerate 25 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{POST[m]:04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(3) as p: list(p.map(move,POST))
for i,(m,f) in enumerate(KF,1): sh(f'ffmpeg -v error -y -i {FR}/{m}/{f:04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H=f'{OUT}/_join'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:                                                            # hard cuts, as the style does
    S[m]=n/25
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg'); n+=1
sh(f'ffmpeg -v error -y -framerate 25 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4')
sh(f'cp {H}/00000.jpg {A}/hero.jpg'); cf=f'{FR}/behind/0058.jpg'
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -t 5.9 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
sh(f'ffmpeg -v error -y -t 5.9 -i {A}/hero.mp4 -vf "fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif')
shutil.rmtree(H); print('film',n/25,{k:round(v,2) for k,v in S.items()})
