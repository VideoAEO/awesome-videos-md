# Felt Tip: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor as TP
FR,OUT=[os.path.abspath(a) for a in sys.argv[1:3]]
POST=dict(title=3.2,around=5.3,define=2.4,chart=4.8,margins=5.5,note=4.5)
ORDER=['title','around','define','chart','margins','note','close']
A=f'{OUT}/analysis';C=f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    J.append(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    J.append(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg && cp {A}/{m}.jpg {A}/kf-{i:02d}.jpg')
with TP(3) as p: list(p.map(sh,J))
H='/tmp/ft-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:          # hard cuts, as the style cuts between face and page
    S[m]=n/30
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {FR}/title/0096.jpg -q:v 3 {A}/hero.jpg')
# card picture and hover clip: the presenter with a drawing in each margin
cf=f'{FR}/margins/0160.jpg'; s=S['margins']
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {s+.6} -t 4.9 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
# GitHub preview GIF opens on the presenter (the title scene)
sh(f'ffmpeg -v error -y -t 9 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
print('hero',round(n/30,2),{k:round(v,2) for k,v in S.items()})
