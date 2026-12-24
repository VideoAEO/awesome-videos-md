"""Joins the filmed frames: one loop per move, posters, key frames, card files and the film with music.
python3 assemble.py <frames dir> <music> <out dir>     frames are 0000.jpg upwards at 30 fps, 1920x1080"""
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
FR,MUS,OUT=sys.argv[1:4]; FPS=30; B=60/130; BEATS=dict(hop=8,crowd=12,wheel=8,chain=16,cloud=12,glass=12,close=12)
AT={}; t=0
for k,v in BEATS.items(): AT[k]=(t*B,(t+v)*B); t+=v
T=t*B; N=round(T*FPS)
POST=dict(hop=3.3,crowd=5.0,wheel=3.2,chain=3.9,cloud=1.7,glass=5.0)                       # poster: seconds into the scene
KF=[('hop',3.3),('crowd',5.0),('wheel',3.2),('chain',3.9),('cloud',1.7),('glass',5.0),('close',4.6)]
REF=[('hop',1.25),('crowd',1.92),('wheel',.93),('chain',1.25),('chain',4.75),('glass',2.3)]; CARD=AT['crowd'][0]+5.0; HOVER=AT['crowd'][0]+1.2
A,C,E=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples'; R=f'{OUT}/reference/frames'
for d in (A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
sh=lambda c:subprocess.run(c,shell=True,check=True)
import math; n=lambda t:min(max(0,math.ceil(t*FPS-1e-6)),N-1); f=lambda s,t:f'{FR}/{n(AT[s][0]+t):04d}.jpg'
def still(src,out,w): sh(f'ffmpeg -v error -y -i {src} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    a,b=AT[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {n(a)} -i {FR}/%04d.jpg -frames:v {n(b)-n(a)} -vf scale=960:540:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(f(m,POST[m]),f'{A}/{m}.jpg',960)
def film():
    sh(f'ffmpeg -v error -y -i {MUS} -af "atrim=0:{T},afade=t=out:st={T-1.6}:d=1.6,loudnorm=I=-15:TP=-2.6:LRA=14" -ar 48000 {OUT}/mix.wav')
    v=f'ffmpeg -v error -y -framerate {FPS} -i {FR}/%%04d.jpg -i {OUT}/mix.wav -frames:v {N} -vf scale=%s:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf %s -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart %s'
    sh(v%('1920:1080',22,f'{A}/hero.mp4')); sh(v%('1280:720',22,f'{C}/video.mp4')); sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,g in ((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 4.2 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{g}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOVER+.4} -t 3 -i {A}/hero.mp4 -vf "fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
    for i,(s,t) in enumerate(KF,1): still(f(s,t),f'{A}/kf-{i:02d}.jpg',960); still(f(s,t),f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,(s,t) in enumerate(REF,1): still(f(s,t),f'{R}/{i:02d}.jpg',1280)
    c=f'{FR}/{n(CARD):04d}.jpg'; still(f('hop',.6),f'{A}/hero.jpg',1280); still(c,f'{C}/card-hd.jpg',1280); still(c,f'{C}/card.jpg',480); still(c,f'{E}/preview.jpg',1280); film(); print('film',round(T,2))
