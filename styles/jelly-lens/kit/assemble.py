"""Joins the filmed scenes with the music, then cuts the loops, posters, key frames and card files.
python assemble.py <filmed scenes dir> <music file> <out dir>"""
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
SRC,MUS,OUT=sys.argv[1:4]; FPS=30; SIZE=os.environ.get('SIZE','1280:720')
LEN=dict(open=105,drop=105,lens=180,looks=198,words2=60,seasons=156,words3=45,wall=96,burst=24,close=102); ORDER=list(LEN)
A,C,E,R=(f'{OUT}/{d}' for d in('analysis','card','examples','reference/frames')); J=f'{OUT}/joined'; START={}; n=0
for d in(A,C,E+'/keyframes',R,J): os.makedirs(d,exist_ok=True)
for s in ORDER:
    START[s]=n
    for f in range(LEN[s]): shutil.copyfile(f'{SRC}/{s}/{f:04d}.jpg',f'{J}/{n:04d}.jpg'); n+=1
T=n/FPS
# loop name: scene, first frame, frames, poster frame (from the scene start)
MOVES=dict(words=('open',45,60,45),drop=('drop',0,105,62),lens=('lens',20,130,106),looks=('looks',0,198,129),seasons=('seasons',0,156,120),wall=('wall',0,96,30))
KF=[('open',92),('drop',98),('lens',72),('lens',106),('seasons',112),('wall',30)]; REF=[('open',50),('drop',55),('lens',45),('looks',58),('looks',129),('seasons',24)]
def sh(c): subprocess.run(c,shell=True,check=True)
jp=lambda s,f:f'{J}/{START[s]+f:04d}.jpg'
def still(p,out,w): sh(f'ffmpeg -v error -y -i {p} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    s,a,k,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {START[s]+a} -i {J}/%04d.jpg -frames:v {k} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(jp(s,a+p if m=='words' else p),f'{A}/{m}.jpg',960)
def film():
    sh(f'ffmpeg -v error -y -stream_loop -1 -t {T} -i {MUS} -af "afade=t=out:st={T-1.6}:d=1.6,loudnorm=I=-14:TP=-2.5:LRA=11" -ar 48000 -ac 2 {OUT}/mix.wav')
    base=f'ffmpeg -v error -y -framerate {FPS} -i {J}/%04d.jpg'
    sh(f'{base} -i {OUT}/mix.wav -frames:v {n} -vf scale={SIZE}:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    for d in(f'{C}/video.mp4',f'{E}/preview.mp4'): shutil.copyfile(f'{A}/hero.mp4',d)
    h=START['lens']+45
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {h} -i {J}/%04d.jpg -frames:v 150 -vf scale={w}:-2:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {h-15} -i {J}/%04d.jpg -t 6 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    for i,k in enumerate(KF,1): still(jp(*k),f'{A}/kf-{i:02d}.jpg',960); still(jp(*k),f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,k in enumerate(REF,1): still(jp(*k),f'{R}/{i:02d}.jpg',1280)
    c=('lens',106); still(jp(*c),f'{A}/hero.jpg',1280); still(jp(*c),f'{E}/preview.jpg',1280)
    for w,f in((1280,'card-hd'),(480,'card')): still(jp(*c),f'{C}/{f}.jpg',w)
    film(); print('film',round(T,2),'s',START)
