# Mood Swatch: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(tower=4.6,yes=1.45,tangle=4.6,panels=4.1,tips=2.7,boulder=1.0)
ORDER=['tower','yes','tangle','panels','tips','boulder','end']
KF=[('tower',2.0),('tower',3.05),('yes',1.4),('panels',2.8),('tips',4.7),('tangle',2.75)]
for d in('analysis','card'):os.makedirs(f'{OUT}/{d}',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*24):04d}.jpg'
A=f'{OUT}/analysis';C=f'{OUT}/card';V='-pix_fmt yuv420p -movflags +faststart -an'
H=os.path.abspath('join');shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:
    S[m]=round(n/24,2)
    for x in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{H}/{n:05d}.jpg');n+=1
sc=lambda w,h:f'scale={w}:{h}:flags=lanczos:out_range=tv'
J=[f'ffmpeg -v error -y -framerate 24 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium {V} {A}/hero.mp4',
 f'ffmpeg -v error -y -framerate 24 -i {H}/%05d.jpg -vf {sc(1280,720)} -c:v libx264 -crf 24 -preset medium {V} {C}/video.mp4',
 f'cp {H}/00000.jpg {A}/hero.jpg']
for m,t in POST.items():
    J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/{m}/%04d.jpg -vf {sc(960,540)} -c:v libx264 -crf 23 -preset slow {V} {A}/{m}.mp4',f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
J+=[f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg' for i,(m,t) in enumerate(KF,1)]
cf=f('tower',4.6)   # the card shows Gus's face
J+=[f'ffmpeg -v error -y -i {cf} -vf scale={w}:-1:flags=lanczos -q:v 3 {C}/{k}.jpg' for w,k in((1280,'card-hd'),(480,'card'))]
s0=int(2.62*24)     # the hover clip opens on his face and runs into the "yes" wipe
J+=[f'ffmpeg -v error -y -framerate 24 -start_number {s0} -i {H}/%05d.jpg -t 4.6 -vf {sc(w,h)} -c:v libx264 -crf 25 -preset slow {V} {C}/{k}.mp4' for w,h,k in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -framerate 24 -start_number {s0} -i {H}/%05d.jpg -t 7.5 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif']
with ThreadPoolExecutor(3) as e:list(e.map(sh,J))
print('hero',round(n/24,2),S)
