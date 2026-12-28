# Lantern Cut: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py, 24 fps
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=[os.path.abspath(p) for p in sys.argv[1:3]]
POST=dict(reveal=3.3,orchard=2.3,stall=2.95,lake=3.6,word=2.9,door=3.6)
ORDER=['reveal','door','word','orchard','lake','stall','close']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
X='-pix_fmt yuv420p -movflags +faststart -an';J=[]
for m,t in POST.items():
    J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow {X} {A}/{m}.mp4',f'ffmpeg -v error -y -i {FR}/{m}/{int(t*24):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
for i,(m,t) in enumerate([('reveal',2.3),('orchard',1.9),('stall',1.5),('lake',1.2),('word',2.75),('door',2.5)],1): J+=[f'ffmpeg -v error -y -i {FR}/{m}/{int(t*24):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg']
H=os.path.abspath('join');shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:                       # hard cuts only
    S[m]=round(n/24,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg');n+=1
hero=f'ffmpeg -v error -y -framerate 24 -i {H}/%05d.jpg'
J=[f'{hero} -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium {X} {A}/hero.mp4',f'{hero} -vf scale=1280:720:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset medium {X} {C}/video.mp4']+J
cf=f'{FR}/reveal/0080.jpg'            # card picture: the big face, laughing, with the yellow leaf
J+=[f'ffmpeg -v error -y -i {FR}/reveal/0000.jpg -q:v 3 {A}/hero.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/reveal/%04d.jpg -framerate 24 -i {FR}/stall/%04d.jpg -filter_complex "[0][1]concat=n=2,trim=0:7.8,scale={w}:{h}:flags=lanczos:out_range=tv" -c:v libx264 -crf 24 -preset slow {X} {C}/{f}.mp4' for w,h,f in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/reveal/%04d.jpg -framerate 24 -i {FR}/stall/%04d.jpg -framerate 24 -i {FR}/orchard/%04d.jpg -filter_complex "[0][1][2]concat=n=3,trim=0:10.6,fps=8,scale=520:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif']
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/24,S)
