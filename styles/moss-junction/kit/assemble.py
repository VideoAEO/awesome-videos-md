# Moss Junction: loops, posters, key frames, card files and the joined film. python3 assemble.py <out dir> <music.mp3>   (after compose.py, reads /tmp/mj)
import subprocess as sp,os,sys,shutil
OUT,MUS=[os.path.abspath(x) for x in sys.argv[1:3]]; T='/tmp/mj'; A=OUT+'/analysis'; C=OUT+'/card'; os.makedirs(A,exist_ok=True); os.makedirs(C,exist_ok=True)
ORDER=['town','passby','turn','route','stacks','board','wide']; POST=dict(town=3.6,passby=2.0,turn=2.5,route=4.4,stacks=4.0,board=4.3); KF=dict(zip(['town','passby','turn','route','stacks','board','wide'],[3.6,2.8,1.9,5.2,4.1,4.4,4.6])); CARD=3.6; X=5
sh=lambda c:sp.run(c,shell=True,check=True); E='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart'
for m in POST:
    sh(f'ffmpeg -v error -y -framerate 25 -i {T}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -crf 23 {E} -an {A}/{m}.mp4'); sh(f'ffmpeg -v error -y -i {T}/{m}/{int(POST[m]*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
for i,(m,t) in enumerate(KF.items(),1): sh(f'ffmpeg -v error -y -i {T}/{m}/{int(t*25):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H=T+'/hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
from PIL import Image
last=None
for m in ORDER:
    S[m]=round(n/25,2)
    for j,f in enumerate(sorted(os.listdir(f'{T}/{m}'))):
        os.symlink(f'{T}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
D=n/25; print('hero',D,S)
sh(f'ffmpeg -v error -y -framerate 25 -i {H}/%05d.jpg -ss 0.45 -i {MUS} -t {D} -filter_complex "[1:a]afade=t=in:d=0.3,afade=t=out:st={D-2.2}:d=2.2,loudnorm=I=-20:TP=-3:LRA=7[a]" -map 0:v -map "[a]" -vf scale=out_range=tv,fade=t=out:st={D-.5}:d=0.5 -crf 25 {E.replace("slow","medium")} -c:a aac -b:a 160k -ar 48000 {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -crf 24 {E.replace("slow","medium")} -c:a copy {C}/video.mp4'); sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
for w,h,f in((1280,720,'card-hd'),(480,270,'card')): sh(f'ffmpeg -v error -y -i {T}/town/{int(CARD*25):04d}.jpg -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{f}.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -t 4.6 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -crf 25 {E} -an {C}/{f}.mp4')
sh(f'ffmpeg -v error -y -t 12 -i {A}/hero.mp4 -vf "fps=10,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif')
