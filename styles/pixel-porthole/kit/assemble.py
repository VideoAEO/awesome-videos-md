"""Joins the shots into the film with the music, then cuts the loops, posters, key frames and card files.
python assemble.py <composited frames dir> <music file> <out dir>"""
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
from comp import LEN,FPS
SRC,MUS,OUT=sys.argv[1:4]
ORDER=['window','dial','grille','key','capsule','light','thin','trio','close']   # cuts sit on the 116 bpm beat
MUSIC_START=float(os.environ.get('MUSIC_START','0')); START={}; n=0
A,C,E,R=(f'{OUT}/{d}' for d in('analysis','card','examples','reference/frames')); J=f'{OUT}/joined'
for d in(A,C,E+'/keyframes',R,J): os.makedirs(d,exist_ok=True)
for s in ORDER:
    START[s]=n
    for f in range(LEN[s]): shutil.copyfile(f'{SRC}/{s}/{f:04d}.jpg',f'{J}/{n:04d}.jpg'); n+=1
T=n/FPS
MOVES=dict(window=('window',91,56),cuts=('dial',90,62),capsule=('capsule',104,96),light=('light',91,40),thin=('thin',78,5),trio=('trio',77,60))   # first shot, frames, poster frame
KF=[('window',60),('dial',14),('capsule',94),('thin',50),('trio',62),('close',85)]; REF=[('grille',1),('window',2),('capsule',22),('light',28),('thin',5),('trio',14)]
def sh(c): subprocess.run(c,shell=True,check=True)
jp=lambda s,f:f'{J}/{START[s]+f:04d}.jpg'
def still(p,out,w): sh(f'ffmpeg -v error -y -i {p} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    s,k,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {START[s]} -i {J}/%04d.jpg -frames:v {k} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(jp(s,p),f'{A}/{m}.jpg',960)
def film():
    sh(f'ffmpeg -v error -y -ss {MUSIC_START} -t {T} -i {MUS} -af "afade=t=in:d=0.03,afade=t=out:st={T-1.6}:d=1.6,loudnorm=I=-14:TP=-2.5:LRA=11" -ar 48000 -ac 2 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {J}/%04d.jpg -i {OUT}/mix.wav -frames:v {n} -vf scale=out_range=tv -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    for d in(f'{C}/video.mp4',f'{E}/preview.mp4'): shutil.copyfile(f'{A}/hero.mp4',d)
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -framerate {FPS} -start_number 0 -i {J}/%04d.jpg -frames:v 125 -vf scale={w}:-2:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -framerate {FPS} -start_number 25 -i {J}/%04d.jpg -frames:v 90 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    for i,k in enumerate(KF,1): still(jp(*k),f'{A}/kf-{i:02d}.jpg',960); still(jp(*k),f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,k in enumerate(REF,1): still(jp(*k),f'{R}/{i:02d}.jpg',1280)
    still(jp('window',60),f'{A}/hero.jpg',1280)
    for w,f in((1280,'card-hd'),(480,'card')): still(jp('window',60),f'{C}/{f}.jpg',w)
    still(jp('window',60),f'{E}/preview.jpg',1280); film(); print('film',round(T,2),'s',START)
