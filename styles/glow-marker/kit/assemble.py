# Glow Marker: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py, 25 fps
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(write=4.2,punch=3.2,loop=4.0,thread=4.0,shelf=4.0,lists=4.1)
ORDER=['write','punch','loop','thread','shelf','lists','close']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    J+=[f'ffmpeg -v error -y -framerate 25 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4',
        f'ffmpeg -v error -y -i {FR}/{m}/{int(t*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg',f'ffmpeg -v error -y -i {FR}/{m}/{int(t*25)-3:04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg']
H='/tmp/gm-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:                       # hard cuts only, as the style cuts
    S[m]=round(n/25,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg');n+=1
sh(f'ffmpeg -v error -y -framerate 25 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
cf=f'{FR}/write/0108.jpg'
J+=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -preset medium -an -movflags +faststart {C}/video.mp4',f'ffmpeg -v error -y -i {cf} -q:v 3 {A}/hero.jpg',
    f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
J+=[f'ffmpeg -v error -y -ss 0.6 -t 3.8 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 24 -preset slow -an -movflags +faststart {C}/{f}.mp4' for w,h,f in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -t 8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif']
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/25,S)
