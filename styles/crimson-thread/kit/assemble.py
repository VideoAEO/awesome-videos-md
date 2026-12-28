# Crimson Thread: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py (16 drawings a second, played at 24 fps)
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(turn=4.7,**{'pass':3.4},lens=2.3,down=3.4,dusk=4.0,quilt=6.0)
ORDER=['turn','pass','lens','down','dusk','quilt']
A=f'{OUT}/analysis';C=f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*16):04d}.jpg'
X='-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an'
def loop(a):
    m,t=a
    sh(f'ffmpeg -v error -y -framerate 16 -i {FR}/{m}/%04d.jpg -vf fps=24,scale=960:540:flags=lanczos:out_range=tv {X} -crf 23 -preset slow {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(2) as p:list(p.map(loop,POST.items()))
for i,(m,t) in enumerate([('turn',2.6),('pass',2.0),('lens',2.3),('down',3.4),('dusk',2.3),('quilt',1.2)],1):
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H=os.path.abspath('join');shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:
    S[m]=n/16
    for x in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{H}/{n:05d}.jpg');n+=1
sh(f'ffmpeg -v error -y -framerate 16 -i {H}/%05d.jpg -vf fps=24,scale=out_range=tv {X} -crf 22 -preset medium {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos {X} -crf 24 -preset medium {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=f('turn',4.9)
for w,h,k in((1280,720,'card-hd'),(480,270,'card')): sh(f'ffmpeg -v error -y -i {cf} -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{k}.jpg')
# hover clip and GitHub GIF open on Bruna's face
for w,h,k in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss 2.5 -t 3.5 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos {X} -crf 25 -preset slow {C}/{k}.mp4')
sh(f'ffmpeg -v error -y -ss 2.5 -t 8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
print('hero',round(n/16,2),{k:round(v,2) for k,v in S.items()})
