# Lemon Nib: loops, posters, key frames, card files and the joined film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<scene>/%04d.jpg from run.sh, 12 a second
import subprocess,os,sys,shutil
FR,OUT=sys.argv[1:3];HERE=os.path.dirname(os.path.abspath(__file__))
POST=dict(wait=4.2,count=1.0,loom=3.3,split=5.2,jolt=1.92,sketch=5.8,snake=3.6)
ORDER=['wait','count','loom','split','jolt','sketch','snake','end']
A,C=f'{OUT}/analysis',f'{OUT}/card';[os.makedirs(x,exist_ok=True) for x in (A,C)]
sh=lambda c:subprocess.run(c,shell=True,check=True)
f=lambda m,t:f'{FR}/{m}/{int(t*12+1e-6):04d}.jpg'
S='scale=960:540:flags=lanczos'
for m,t in POST.items():
    src=f'{FR}/{m}'
    if m=='sketch':                   # this loop opens on its finished picture, not on blank paper
        src=os.path.abspath(FR)+'-sketch';shutil.rmtree(src,ignore_errors=True);os.makedirs(src);fs=sorted(os.listdir(f'{FR}/{m}'));fs=fs[-8:]+fs[:-8]
        for i,x in enumerate(fs):os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{src}/{i:04d}.jpg')
    sh(f'ffmpeg -v error -y -framerate 12 -i {src}/%04d.jpg -vf {S}:out_range=tv,fps=24 -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf {S} -q:v 3 {A}/{m}.jpg')
for i,(m,t) in enumerate([('wait',.5),('count',2.5),('loom',3.4),('split',5.3),('sketch',5.8),('end',3.2)],1):
    sh(f'ffmpeg -v error -y -i {f(m,t)} -vf {S} -q:v 3 {A}/kf-{i:02d}.jpg')
H=os.path.abspath(FR)+'-hero';shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;T={}
for m in ORDER:                       # hard cuts, as the style cuts
    T[m]=round(n/12,2)
    for x in sorted(os.listdir(f'{FR}/{m}')): os.symlink(os.path.abspath(f'{FR}/{m}/{x}'),f'{H}/{n:05d}.jpg');n+=1
L=n/12;GAIN=-3.6   # music starts on the first cut (5 s) and its own ending falls just before the last frame
sh(f'ffmpeg -v error -y -framerate 12 -i {H}/%05d.jpg -itsoffset 5 -i {HERE}/../sounds/music.ogg -t {L} -vf scale=out_range=tv,fps=24 -map 0:v -map 1:a -af "volume={GAIN}dB,afade=t=out:st={L-0.5}:d=0.5,aresample=48000:async=1:first_pts=0" -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'cp {H}/00000.jpg {A}/hero.jpg')
cf=f('wait',4.2)
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 2 {C}/card-hd.jpg');sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
# hover clip and GIF both open on the character
for w,h,k in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -framerate 12 -i {FR}/jolt/%04d.jpg -vf scale={w}:{h}:flags=lanczos:out_range=tv,fps=24 -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -an -movflags +faststart {C}/{k}.mp4')
sh(f'ffmpeg -v error -y -ss 2 -t 8 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none" {C}/preview.gif')
print('hero',round(L,2),T)
