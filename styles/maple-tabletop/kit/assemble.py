# Maple Tabletop: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg, 25 fps
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=os.path.abspath(sys.argv[1]),sys.argv[2]
POST=dict(desk=3.1,coins=5.4,marker=8.9,board=3.35,doc=4.75,dial=5.7); ORDER=['desk','coins','marker','board','doc','dial','close']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    J.append(f'ffmpeg -v error -y -framerate 25 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    for n in (m,f'kf-{i:02d}'): J.append(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{n}.jpg')
H='/tmp/mt-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:                       # hard cuts only, as the style cuts
    S[m]=round(n/25,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg');n+=1
sh(f'ffmpeg -v error -y -framerate 25 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
cf=f'{FR}/desk/0078.jpg'
J+=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -preset medium -an -movflags +faststart {C}/video.mp4',f'ffmpeg -v error -y -i {cf} -q:v 3 {A}/hero.jpg',
    f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
J+=[f'ffmpeg -v error -y -ss 0.3 -t 6.5 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 24 -preset slow -an -movflags +faststart {C}/{f}.mp4' for w,h,f in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -t 9.4 -i {A}/hero.mp4 -vf "fps=10,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif']
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/25,S)
