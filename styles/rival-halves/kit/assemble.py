# Rival Halves: loops, posters, key frames, card files and the joined silent film.  python3 assemble.py <frames dir> <out dir>
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(pair=2.6,stamp=4.4,toss=2.5,seat=2.5,world=1.9,numbers=4.4)
ORDER=['pair','stamp','toss','seat','world','numbers','face']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart -an';V='scale={}:flags=lanczos:out_color_matrix=bt709:out_range=tv';TAG='-colorspace bt709 -color_primaries bt709 -color_trc bt709'
still=lambda m,t,w,o:f'ffmpeg -v error -y -i {FR}/{m}/{int(t*24):04d}.jpg -vf scale={w}:flags=lanczos -q:v 3 {o}'
J=[]
for m,t in POST.items(): J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/{m}/%04d.jpg -vf {V.format("960:540")} -crf 22 {TAG} {X} {A}/{m}.mp4',still(m,t,'960:540',f'{A}/{m}.jpg')]
for i,(m,t) in enumerate([('stamp',4.4),('toss',1.12),('seat',2.5),('world',3.1),('numbers',2.0),('face',.9)],1): J.append(still(m,t,'960:540',f'{A}/kf-{i:02d}.jpg'))
H='/tmp/rh-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:                       # hard cuts only, as the style cuts
    S[m]=round(n/24,3)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg');n+=1
seq=f'ffmpeg -v error -y -framerate 24 -i {H}/%05d.jpg'
J+=[f'{seq} -vf {V.format("1920:1080")} -crf 21 {TAG} {X} {A}/hero.mp4',f'{seq} -vf {V.format("1280:720")} -crf 22 {TAG} {X} {C}/video.mp4',
    still('face',.9,'1920:1080',f'{A}/hero.jpg'),still('face',.9,'1280:720',f'{C}/card-hd.jpg'),still('face',.9,'480:270',f'{C}/card.jpg')]
hv=f'ffmpeg -v error -y -framerate 24 -start_number {round(S["face"]*24)} -i {H}/%05d.jpg -framerate 24 -i {FR}/stamp/%04d.jpg -filter_complex "[0][1]concat=n=2,'
J+=[hv+f'{V.format(z)}" -crf 23 {TAG} {X} {C}/{f}.mp4' for z,f in (('960:540','hover-hd'),('480:270','hover'))]
J+=[hv+f'fps=10,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" {C}/preview.gif']   # starts on the two faces
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/24,S)
