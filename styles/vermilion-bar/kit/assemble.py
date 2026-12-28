# Vermilion Bar: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor as TP
FR,OUT=map(os.path.abspath,sys.argv[1:3])
POST=dict(stack=1.1,open=2.0,split=4.6,tip=2.2,email=7.6,page=6.8); ORDER=["stack","open","split","tip","email","page","close"]
os.makedirs(f'{OUT}/analysis',exist_ok=True);os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    J.append(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    for n in (m,f'kf-{i:02d}'): J.append(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{n}.jpg')
import tempfile
H=tempfile.mkdtemp(); n=0; S={}
for m in ORDER:          # hard cuts, as the style cuts between its panels
    S[m]=round(n/30,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
A=f'{OUT}/analysis';C=f'{OUT}/card'
J.append(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
with TP(3) as p: list(p.map(sh,J))
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4')
sh(f'cp {H}/00033.jpg {A}/hero.jpg')   # eyes open, both bars up
sh(f'{sys.executable} {os.path.dirname(os.path.abspath(__file__))}/card.py {A}/hero.mp4 {C}')   # floating-screens card, no face
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {S["stack"]} -t 4.5 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
# the GitHub preview GIF opens on the presenter
sh(f'ffmpeg -v error -y -t 9.9 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
print('hero',round(n/30,2),S)
