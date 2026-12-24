"""Joins the filmed frames: one loop per move, posters, key frames, card files and the film with music.
python3 assemble.py <frames dir> <music> <out dir> [music start in seconds]     frames are 0000.jpg upwards at 30 fps, 1920x1080"""
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
FR,MUS,OUT=sys.argv[1:4]; OFF=float(sys.argv[4]) if len(sys.argv)>4 else 0; FPS=30; T=34; N=T*FPS
LOOP=dict(sun=(0,3.45),scatter=(3.5,6.0),weave=(5.6,9.0),orb=(17.2,21.0),glass=(20.4,24.8),frame=(25,34))   # film seconds
POST=dict(sun=2.4,scatter=5.7,weave=8.0,orb=19.2,glass=24.4,frame=29.6)
KF=[2.4,5.7,6.1,8.0,19.2,24.4,29.6]; REF=[1.45,4.3,6.25,8.72,19.75,27.0]; CARD=5.95; HOVER=4.6
A,C,E=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples'; R=f'{OUT}/reference/frames'
for d in (A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
sh=lambda c:subprocess.run(c,shell=True,check=True); n=lambda t:min(round(t*FPS),N-1); f=lambda t:f'{FR}/{n(t):04d}.jpg'
COL='flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -pix_fmt yuv420p -movflags +faststart'
def still(t,out,w): sh(f'ffmpeg -v error -y -i {f(t)} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    a,b=LOOP[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {round(a*FPS)} -i {FR}/%04d.jpg -frames:v {round((b-a)*FPS)} -vf scale=960:540:{COL} -crf 23 -preset slow -an {A}/{m}.mp4'); still(POST[m],f'{A}/{m}.jpg',960)
def film():
    sh(f'ffmpeg -v error -y -ss {OFF} -i {MUS} -af "atrim=0:{T},afade=t=in:d=0.04,afade=t=out:st={T-2}:d=2,loudnorm=I=-15:TP=-2.2:LRA=14" -ar 48000 {OUT}/mix.wav')
    for w,crf,o in ((1920,22,f'{A}/hero.mp4'),(1280,22,f'{C}/video.mp4')): sh(f'ffmpeg -v error -y -framerate {FPS} -i {FR}/%04d.jpg -i {OUT}/mix.wav -frames:v {N} -vf scale={w}:-2:{COL} -crf {crf} -preset medium -c:a aac -b:a 160k {o}')
    sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,g in ((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 4.2 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{g}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOVER+.6} -t 3 -i {A}/hero.mp4 -vf "fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,LOOP))
    for i,t in enumerate(KF,1): still(t,f'{A}/kf-{i:02d}.jpg',960); still(t,f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,t in enumerate(REF,1): still(t,f'{R}/{i:02d}.jpg',1280)
    still(0.7,f'{A}/hero.jpg',1280); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{E}/preview.jpg',1280); film(); print('film',T)
