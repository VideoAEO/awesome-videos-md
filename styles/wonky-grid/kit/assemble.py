# Wonky Grid: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py, 25 fps
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(chart=4.0,stickers=1.8,sketch=2.4,lettering=1.0,labels=3.6)
ORDER=['typed','chart','stickers','labels','sketch','slice','lettering','close']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[];k=0
for m,t in POST.items():
    J+=[f'ffmpeg -v error -y -framerate 25 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4',
        f'ffmpeg -v error -y -i {FR}/{m}/{int(t*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
T='/tmp/wg-typed';shutil.rmtree(T,ignore_errors=True);os.makedirs(T);i=0   # the captions loop shows both kinds: beside the face, then the walls of text
for m in ('typed','slice'):
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{T}/{i:04d}.jpg');i+=1
J+=[f'ffmpeg -v error -y -framerate 25 -i {T}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/typed.mp4',f'ffmpeg -v error -y -i {T}/0069.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/typed.jpg']
for i,(m,t) in enumerate([('chart',4.8),('stickers',2.2),('stickers',3.4),('sketch',2.8),('lettering',2.8),('slice',2.8)],1): J+=[f'ffmpeg -v error -y -i {FR}/{m}/{int(t*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg']
H='/tmp/wg-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:                       # hard cuts only, as the style cuts
    S[m]=round(n/25,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg');n+=1
sh(f'ffmpeg -v error -y -framerate 25 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
cf=f'{FR}/chart/0121.jpg'            # card picture: the face beside the finished chart
J+=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -preset medium -an -movflags +faststart {C}/video.mp4',f'ffmpeg -v error -y -i {FR}/chart/0121.jpg -q:v 3 {A}/hero.jpg',
    f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
J+=[f'ffmpeg -v error -y -ss {S["chart"]+1.2} -t 6.4 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 24 -preset slow -an -movflags +faststart {C}/{f}.mp4' for w,h,f in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -ss {S["chart"]} -t 9.6 -i {A}/hero.mp4 -vf "fps=10,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif']
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/25,S)
