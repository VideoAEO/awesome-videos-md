"""Joins the shots, the drawn pieces and the music (24 fps).
python compose.py frames            make film/f/0000.png ... from exr/ and film/ribbon/
python compose.py out <folder>      hero film, one loop per move, posters, key frames and card files"""
import os,sys,subprocess,cv2,numpy as np; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from concurrent.futures import ProcessPoolExecutor as E, ThreadPoolExecutor as TP
from post import load,finish
import importlib.util as iu; sp=iu.spec_from_file_location('drawn',H_+'/type.py'); D=iu.module_from_spec(sp); sp.loader.exec_module(D)
FPS=24; OV=8      # the dial and the wheel overlap for 8 frames
EDIT=[('ribbon',154),('lamp',110),('outline',115),('vent',26),('wheel',30),('tail',34),('unveil',115),('dial',36-OV),('side',77),('chase',65),('front',70),('close',120),('mark',65)]
ST={}; N=0
for k,n in EDIT: ST[k]=N; N+=n
LEN=dict(EDIT); sec=lambda k,t=0.:ST[k]/FPS+t
def one(n):
    o=f'film/f/{n:04d}.png'
    if os.path.exists(o): return
    k=[q for q in ST if ST[q]<=n][-1]; i=n-ST[k]
    if k=='ribbon': im=cv2.imread(f'film/ribbon/ribbon{i:04d}.png'); cv2.imwrite(o,im,[1,2]) if 0 else cv2.imwrite(o,im); return
    if k=='dial': im=D.dial(i/FPS)
    elif k=='mark': im=D.mark(i/FPS)
    else:
        im=load(f'exr/{k}{i:04d}.exr')
        if k=='side' and i<OV: a=D.ss((i+1)/(OV+1)); im=im*a+D.dial((i+36-OV)/FPS)*(1-a)
        if k=='close': im=D.sky(im,i/FPS)
    cv2.imwrite(o,finish(im.astype(np.float32),n)[...,::-1])
png=lambda t:f'film/f/{min(int(round(t*FPS)),N-1):04d}.png'
def sh(c): subprocess.run(c,shell=True,check=True)
MOVES=dict(ribbon=(.5,6.42,4.7),lamp=(sec('lamp',.2),sec('outline'),sec('lamp',3.4)),unveil=(sec('unveil',.2),sec('dial'),sec('unveil',4.2)),outline=(sec('outline'),sec('vent'),sec('outline',2.0)),match=(sec('dial'),sec('chase'),sec('dial',.95)),close=(sec('close'),sec('mark',1.9),sec('close',4.4)))
KF=[4.7,sec('lamp',1.15),sec('unveil',4.3),sec('wheel',1.05),sec('chase',2.2),sec('close',4.6)]; CARD=sec('front',2.6); HOVER=sec('side',1.6)
def out(O):
    A,C,X=f'{O}/analysis',f'{O}/card',f'{O}/examples'; [os.makedirs(d,exist_ok=True) for d in(A,C,X+'/keyframes')]
    still=lambda t,o,w:sh(f'ffmpeg -v error -y -i {png(t)} -vf scale={w}:-2:flags=lanczos -q:v 3 {o}')
    def loop(m): a,b,p=MOVES[m]; s=int(round(a*FPS)); sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {s} -i film/f/%04d.png -frames:v {int(round(b*FPS))-s} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(p,f'{A}/{m}.jpg',960)
    with TP(3) as ex: list(ex.map(loop,MOVES))
    for i,t in enumerate(KF,1): still(t,f'{A}/kf-{i:02d}.jpg',960); still(t,f'{X}/keyframes/{i:02d}.jpg',1280)
    Rf,Sd=f'{O}/reference/frames',f'{O}/sounds'; [os.makedirs(d,exist_ok=True) for d in(Rf,Sd)]
    for i,t in enumerate((2.6,sec('lamp',1.15),sec('unveil',1.6),sec('outline',2.0),sec('dial',.95),sec('close',1.7)),1): still(t,f'{Rf}/{i:02d}.jpg',1280)
    sh(f'ffmpeg -v error -y -i music/outworld.mp3 -t 70 -af afade=t=out:st=68:d=2 -c:a libvorbis -q:a 5 {Sd}/music.ogg')
    # the track has three deep hits 17.2 s apart: red bloom, wheel, closing mark. One hidden join brings the third one forward.
    T=N/FPS; HIT=(17.2,34.4,51.5); o=HIT[1]-sec('side',.14); j=sec('close',.2); m2=HIT[2]-sec('mark',.04); d=.9
    sh(f'ffmpeg -v error -y -i music/outworld.mp3 -filter_complex "[0:a]asplit[x][y];[x]atrim={o}:{o+j+d/2},asetpts=PTS-STARTPTS[a];[y]atrim={m2+j-d/2}:{m2+T},asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d={d}:c1=qsin:c2=qsin,afade=t=in:d=0.5,afade=t=out:st={T-1.5}:d=1.5,volume=-2.9dB[z]" -map "[z]" -ar 48000 {O}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i film/f/%04d.png -i {O}/mix.wav -frames:v {N} -t {T} -vf scale=out_range=tv -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    still(4.7,f'{A}/hero.jpg',1280); sh(f'cp {A}/hero.mp4 {C}/video.mp4; cp {A}/hero.mp4 {X}/preview.mp4'); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{X}/preview.jpg',1280)
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 5 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -ss {sec("front",.2)} -t 2.6 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {X}/preview.gif')
if __name__=='__main__':
    print({k:round(v/FPS,2) for k,v in ST.items()},'total',round(N/FPS,2))
    if sys.argv[1]=='frames':
        os.makedirs('film/f',exist_ok=True)
        with E(4) as ex: list(ex.map(one,range(N),chunksize=8))
    elif sys.argv[1]=='out': out(sys.argv[2])
