"""One loop per move, posters, key frames, card files and the joined film with music.
python3 assemble.py <film frames> <music.ogg> <out dir>"""
import subprocess,os,sys,json,re
from concurrent.futures import ThreadPoolExecutor
FF,MUS,OUT=sys.argv[1:4]; FPS=30; END=900; T=END/FPS
MOVES=dict(swirl=(70,196,160),looks=(196,360,258),path=(360,468,440),drum=(468,546,500),material=(522,657,612),centre=(657,814,705))   # first frame, last, poster
KF=[50,163,285,445,502,633]; REF=[92,144,219,391,517,755]; CARD=163; HOVER=88
A,C,E=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples'; R=f'{OUT}/reference/frames'
for d in(A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
png=lambda f:f'{FF}/{f:04d}.png'; X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart -an'
def still(f,out,w): sh(f'ffmpeg -v error -y -i {png(f)} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m): a,b,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {a} -i {FF}/%04d.png -frames:v {b-a} -vf scale=960:540:flags=lanczos:out_range=tv -crf 23 {X} {A}/{m}.mp4'); still(p,f'{A}/{m}.jpg',960)
def film():
    af=f'atrim=0:{T},afade=t=in:d=0.05,afade=t=out:st={T-2.6}:d=2.6,loudnorm=I=-16:TP=-1.5:LRA=14'      # measure once, then one even gain
    j=json.loads(re.search(r'\{[^{}]*\}\s*$',subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',MUS,'-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr).group(0))
    af+=f":linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
    sh(f'ffmpeg -v error -y -i {MUS} -af "{af}" -ar 48000 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {FF}/%04d.png -i {OUT}/mix.wav -frames:v {END} -vf scale=out_range=tv -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4'); sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,n in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER/FPS} -t 6.0 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -crf 25 {X} {C}/{n}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOVER/FPS} -t 5.6 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    for i,f in enumerate(KF,1): still(f,f'{A}/kf-{i:02d}.jpg',960); still(f,f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,f in enumerate(REF,1): still(f,f'{R}/{i:02d}.jpg',1280)
    still(163,f'{A}/hero.jpg',1280); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{E}/preview.jpg',1280); film(); print('done',T)
