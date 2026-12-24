"""One loop per move, posters, key frames, card files and the joined film with music and the splash.
python3 assemble.py <film frames dir> <sounds dir> <out dir>      frames are 0000.png upwards at 30 fps"""
import subprocess,os,sys,glob
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]; FPS=30; N=len(glob.glob(FR+'/*.png')); T=N/FPS
MOVES=dict(dive=(1.0,5.0,4.4),turn=(5.04,7.66,5.2),dial=(12.49,15.08,14.21),water=(15.11,17.27,16.01),cells=(9.86,12.46,11.48),close=(17.3,21.9,19.6))   # start, end, poster (film seconds)
KF=[.6,4.6,14.21,16.01,11.58,19.7]; REF=[2.2,2.95,6.2,15.56,10.13,10.98]; CARD=4.7; HOVER=2.0
A,C,E,R=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples',f'{OUT}/reference/frames'
for d in(A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
n=lambda t:min(int(round(t*FPS)),N-1); png=lambda t:f'{FR}/{n(t):04d}.png'
def still(t,out,w): sh(f'ffmpeg -v error -y -i {png(t)} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    a,b,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {n(a)} -i {FR}/%04d.png -frames:v {n(b)-n(a)} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(p,f'{A}/{m}.jpg',960)
SPLASH=15.10
def film():
    d=int(SPLASH*1000); fl=f"[0:a]atrim=0:{T},afade=t=in:d=0.5,afade=t=out:st={T-1.9}:d=1.9[m];[1:a]aformat=channel_layouts=stereo,adelay={d}|{d}[s];[m]volume='if(between(t,{SPLASH},{SPLASH+.9}),0.62,1)':eval=frame[n];[n][s]amix=inputs=2:normalize=0,apad,atrim=0:{T}[p];[p]"
    r=subprocess.run(f'ffmpeg -hide_banner -y -i {SND}/music.ogg -i {SND}/splash.ogg -filter_complex "{fl}ebur128=peak=true[a]" -map "[a]" -f null -',shell=True,capture_output=True,text=True).stderr; L=float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0]); g=-14.2-L; print('mix',L,'gain',round(g,2))
    sh(f'ffmpeg -v error -y -i {SND}/music.ogg -i {SND}/splash.ogg -filter_complex "{fl}volume={g}dB,alimiter=limit=0.74:level=false[a]" -map "[a]" -ar 48000 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {FR}/%04d.png -i {OUT}/mix.wav -frames:v {N} -vf scale=out_range=tv -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart {C}/video.mp4'); sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 5.6 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -ss 3.0 -t 4.4 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    for i,t in enumerate(KF,1): still(t,f'{A}/kf-{i:02d}.jpg',960); still(t,f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,t in enumerate(REF,1): still(t,f'{R}/{i:02d}.jpg',1280)
    still(0.5,f'{A}/hero.jpg',1280); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{E}/preview.jpg',1280); film(); print('hero',round(T,2))
