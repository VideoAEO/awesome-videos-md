"""One loop per move, posters, key frames, card files and the joined film with music.
python3 assemble.py <film frames> <3D frames> <music.ogg> <out dir>"""
import subprocess,os,sys,json,re
from concurrent.futures import ThreadPoolExecutor
FF,FR,MUS,OUT=sys.argv[1:5]; FPS=24; END=len([f for f in os.listdir(FF) if f.endswith('.png')])-1; T=(END+1)/FPS
SEQ=[('coil',2.2),('pins',2.0),('cell',2.2),('rim',1.8),('turn',5.4),('burst',3.0),('seat',3.7),('front',4.7),('push',1.3),('sea',2.4),('roll',4.0),('name',2.5)]; S={}; t=0
for n_,d in SEQ: S[n_]=t; t+=round(d*FPS)/FPS
MOVES=dict(turn=(S['turn'],S['burst'],S['turn']+3.9),macro=(S['coil']+.4,S['rim'],S['coil']+1.5),seat=(S['seat'],S['front']+2.35,S['seat']+.35),leaves=(S['push'],S['roll'],S['push']+1.5),roll=(S['roll'],S['name'],S['roll']+3.4))
KF=[S['turn']+3.9,S['burst']+2.4,S['coil']+1.5,S['seat']+.35,S['front']+2.0,S['push']+1.42]; REF=[S['turn']+1.5,S['burst']+1.0,S['cell']+1.4,S['seat']+1.7,S['push']+1.0,S['roll']+1.9]; CARD=S['burst']+2.4; HOVER=S['turn']+2.2
A,C,E=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples'; R=f'{OUT}/reference/frames'
for d in(A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
n=lambda t:min(int(round(t*FPS)),END); png=lambda t:f'{FF}/{n(t):04d}.png'
X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart -an'
def still(src,out,w): sh(f'ffmpeg -v error -y -i {src} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    a,b,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {n(a)} -i {FF}/%04d.png -frames:v {n(b)-n(a)} -vf scale=960:540:flags=lanczos:out_range=tv -crf 23 {X} {A}/{m}.mp4'); still(png(p),f'{A}/{m}.jpg',960)
def burst(): sh(f'ffmpeg -v error -y -framerate {FPS} -i {FR}/burst/%04d.png -vf scale=960:540:flags=lanczos:out_range=tv,format=yuv420p -crf 23 {X} {A}/burst.mp4'); still(f'{FR}/burst/0064.png',f'{A}/burst.jpg',960)
def film():
    af=f'atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-2.0}:d=2.0,loudnorm=I=-16:TP=-1.5:LRA=14'      # measure once, then one even gain
    j=json.loads(re.search(r'\{[^{}]*\}\s*$',subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',MUS,'-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr).group(0))
    af+=f":linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
    sh(f'ffmpeg -v error -y -i {MUS} -af "{af}" -ar 48000 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {FF}/%04d.png -i {OUT}/mix.wav -frames:v {END+1} -vf scale=out_range=tv -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart {C}/video.mp4'); sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 5.0 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -crf 24 {X} {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOVER} -t 5.4 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    burst()
    for i,t in enumerate(KF,1): still(png(t),f'{A}/kf-{i:02d}.jpg',960); still(png(t),f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,t in enumerate(REF,1): still(png(t),f'{R}/{i:02d}.jpg',1280)
    still(png(S['turn']+3.9),f'{A}/hero.jpg',1280); still(png(CARD),f'{C}/card-hd.jpg',1280); still(png(CARD),f'{C}/card.jpg',480); still(png(CARD),f'{E}/preview.jpg',1280); film(); print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
