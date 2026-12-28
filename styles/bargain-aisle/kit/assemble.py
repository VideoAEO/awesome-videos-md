# Bargain Aisle: loops, posters, key frames, card files and the joined silent film.  python3 assemble.py <frames dir> <out dir>
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]
POST=dict(shelf=4.3,callout=4.0,ripple=2.9,decoy=2.8,banners=3.5,cart=2.8)
ORDER=['cart','shelf','ripple','callout','row','decoy','banners','close']
A,C=f'{OUT}/analysis',f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
J=[]
for m,t in POST.items():
    J+=[f'ffmpeg -v error -y -framerate 24 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4',
        f'ffmpeg -v error -y -i {FR}/{m}/{int(t*24):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
for i,(m,t) in enumerate([("shelf",4.3),("callout",4.0),('ripple',4.5),('decoy',2.8),('row',5.0),('cart',2.3)],1): J+=[f'ffmpeg -v error -y -i {FR}/{m}/{int(t*24):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg']
H=os.path.abspath('join');shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:
    S[m]=round(n/24,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg');n+=1
sh(f'ffmpeg -v error -y -framerate 24 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
cf=f'{FR}/shelf/0104.jpg'
J+=[f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -preset medium -an -movflags +faststart {C}/video.mp4',f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg',
    f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg',f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg']
J+=[f'ffmpeg -v error -y -ss {S["shelf"]+2.75} -t 6.7 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 24 -preset slow -an -movflags +faststart {C}/{f}.mp4' for w,h,f in((960,540,'hover-hd'),(480,270,'hover'))]
J+=[f'ffmpeg -v error -y -ss {S["shelf"]+2.75} -t 9 -i {A}/hero.mp4 -vf "fps=10,scale=520:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none" {C}/preview.gif']
with ThreadPoolExecutor(3) as x: list(x.map(sh,J))
print('hero',n/24,S)
