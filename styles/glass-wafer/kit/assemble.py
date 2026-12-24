"""Encode a loop per move, the joined film with music, key frames and card files.   python assemble.py <sounds dir> <out dir>"""
import subprocess,os,sys,glob,shutil
from concurrent.futures import ThreadPoolExecutor
SND,OUT=sys.argv[1:3]; FPS=30
# launch starts 8 frames in, so the still chip never looks paused
N=[('pose',158),('fuse',150),('spot',150),('shell',96),('launch',112),('inside',165),('dawn',212)]; OFF=dict(launch=8); ST={}; k=0
os.makedirs('cp/film',exist_ok=True); [os.remove(f) for f in glob.glob('cp/film/*')]
for n,c in N:
    ST[n]=k
    for i in range(c): os.symlink(os.path.abspath(f'cp/{n}/{i+OFF.get(n,0):04d}.jpg'),f'cp/film/{k:04d}.jpg'); k+=1
END=k; T=k/FPS; MV={m:(ST[m],n,p) for m,n,p in (('pose',158,82),('fuse',150,115),('spot',150,45),('shell',208,173),('inside',165,62),('dawn',212,95))}
A,C,E,R=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples',f'{OUT}/reference/frames'
for d in (A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def still(f,o,w): sh(f'ffmpeg -v error -y -i cp/film/{f:04d}.jpg -vf scale={w}:-2:flags=lanczos -q:v 3 {o}')
def loop(m): a,n,p=MV[m]; sh(f'ffmpeg -v error -y -framerate 30 -start_number {a} -i cp/film/%04d.jpg -frames:v {n} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(a+p,f'{A}/{m}.jpg',960)
KF=[ST['fuse']+14,ST['spot']+45,ST['shell']+40,ST['launch']+76,ST['inside']+66,ST['pose']+85]; REF=[ST['fuse']+72,ST['fuse']+115,ST['shell']+18,ST['launch']+48,ST['inside']+112,ST['dawn']+22]; CARD=ST['launch']+72; HOV=(ST['shell']+28)/30
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MV))
    for i,f in enumerate(KF,1): still(f,f'{A}/kf-{i:02d}.jpg',960); still(f,f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,f in enumerate(REF,1): still(f,f'{R}/{i:02d}.jpg',1280)
    still(0,f'{A}/hero.jpg',1280); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{E}/preview.jpg',1280)
    sh(f'ffmpeg -v error -y -i {SND}/music.ogg -af "atrim=0:{T},afade=t=in:d=0.25,afade=t=out:st={T-2.4}:d=2.4,loudnorm=I=-15:TP=-1.5:LRA=14" -ar 48000 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate 30 -i cp/film/%04d.jpg -i {OUT}/mix.wav -frames:v {END} -vf scale=out_range=tv -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart {C}/video.mp4'); shutil.copy(f'{C}/video.mp4',f'{E}/preview.mp4')
    for w,f in ((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOV} -t 6.4 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOV} -t 3 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif'); print('film',T)
