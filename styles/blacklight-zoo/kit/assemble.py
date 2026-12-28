# Blacklight Zoo: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py, 60 fps
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(wake=226,title=190,rollcall=350,lure=290,alarm=178,bloom=290)
ORDER=[('wake',0),('title',0),('rollcall',0),('lure',0),('alarm',52),('bloom',0),('close',0)]   # the film skips the calm start of the alarm
KF=[('wake',226),('rollcall',140),('lure',300),('title',200),('alarm',112),('rollcall',360)]
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
X='-pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an'
V=lambda w,h:f'-vf scale={w}:{h}:flags=lanczos:out_range=tv:out_color_matrix=bt709'
H=os.path.abspath('join');shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m,a in ORDER:
    S[m]=round(n/60,2)
    for f in sorted(os.listdir(f'{FR}/{m}'))[a:]: os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg');n+=1
J=[f'ffmpeg -v error -y -framerate 60 -i {H}/%05d.jpg {V(1920,1080)} -c:v libx264 -crf 20 -preset medium -x264-params aq-mode=3 {X} {A}/hero.mp4']
for m,t in POST.items(): J+=[f'ffmpeg -v error -y -framerate 60 -i {FR}/{m}/%04d.jpg {V(960,540)} -c:v libx264 -crf 22 -preset slow -x264-params aq-mode=3 {X} {A}/{m}.mp4',f'ffmpeg -v error -y -i {FR}/{m}/{t:04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
for i,(m,t) in enumerate(KF,1): J+=[f'ffmpeg -v error -y -i {FR}/{m}/{t:04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg']
hv=int((S['alarm']+.9)*60)
J+=[f'ffmpeg -v error -y -framerate 60 -i {H}/%05d.jpg {V(1280,720)} -c:v libx264 -crf 22 -preset medium -x264-params aq-mode=3 {X} {C}/video.mp4',f'cp {FR}/wake/0226.jpg {A}/hero.jpg',
 f'ffmpeg -v error -y -i {FR}/wake/0226.jpg -vf scale=1280:720:flags=lanczos -q:v 2 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {FR}/wake/0226.jpg -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): J+=[f'ffmpeg -v error -y -framerate 60 -start_number 102 -i {FR}/wake/%04d.jpg -framerate 60 -start_number 52 -i {FR}/alarm/%04d.jpg -filter_complex "[0]trim=0:2.6[a];[1]trim=0:3.2[b];[a][b]concat=n=2,fps=30,scale={w}:{h}:flags=lanczos:out_range=tv:out_color_matrix=bt709" -c:v libx264 -crf 24 -preset slow {X} {C}/{f}.mp4']
J+=[f'ffmpeg -v error -y -framerate 60 -start_number 102 -i {FR}/wake/%04d.jpg -framerate 60 -start_number 52 -i {FR}/alarm/%04d.jpg -framerate 60 -start_number 120 -i {FR}/lure/%04d.jpg -filter_complex "[0]trim=0:2.8[a];[2]trim=0:2.8[c];[1]trim=0:3.4[b];[a][c][b]concat=n=3,fps=12,scale=560:-1:flags=lanczos,split[p][q];[p]palettegen=max_colors=200[r];[q][r]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif']
with ThreadPoolExecutor(4) as x: list(x.map(sh,J))
print('hero',n/60,S)
