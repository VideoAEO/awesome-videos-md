# Paper Trail: loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
FR,OUT=sys.argv[1:3]
POST=dict(clip=4.3,case=3.1,notebook=4.1,label=3.3,archive=3.2,bubble=2.7)
ORDER=['clip','case','notebook','label','archive','bubble','close']
os.makedirs(f'{OUT}/analysis',exist_ok=True);os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*30):04d}.jpg'
for m,t in POST.items():
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
for i,(m,t) in enumerate([('clip',.7),('clip',2.4),('label',1.5),('archive',2.75),('notebook',3.3),('bubble',2.7)],1):
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H=f'{OUT}/_join';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;S={}
for m in ORDER:          # hard cuts, as the style cuts
    S[m]=n/30
    for x in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{H}/{n:05d}.jpg');n+=1
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
cf=f('clip',4.3)
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg');sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,k in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss 0.4 -t 4.1 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{k}.mp4')
# GitHub preview GIF opens on the presenter
sh(f'ffmpeg -v error -y -t 8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
print('hero',round(n/30,2),{k:round(v,2) for k,v in S.items()})
