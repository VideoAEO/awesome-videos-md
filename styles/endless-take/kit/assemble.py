"""One loop per move, posters, key frames, card files and the joined film with music and effects.
python3 assemble.py <frame prefix> <sounds dir> <out dir>      frames are <prefix>0000.png upwards at 24 fps"""
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]; FPS=24; END=856; T=(END+1)/FPS
MOVES=dict(mesh=(3.3,8.0,4.6),dive=(8.0,12.2,11.7),twin=(14.4,19.0,18.0),looks=(19.6,25.2,22.6),burst=(26.0,29.0,26.95),close=(29.9,34.6,34.0))   # start, end, poster (film seconds)
KF=[2.4,4.5,13.6,18.3,26.35,28.8]; REF=[4.6,11.1,15.1,21.5,26.9,31.75]; CARD=13.6; HOVER=20.2
A,C,E=f'{OUT}/analysis',f'{OUT}/card',f'{OUT}/examples'; R=f'{OUT}/reference/frames'
for d in(A,C,E+'/keyframes',R): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
n=lambda t:min(int(round(t*FPS)),END); png=lambda t:f'{FR}{n(t):04d}.png'
def still(t,out,w): sh(f'ffmpeg -v error -y -i {png(t)} -vf scale={w}:-2:flags=lanczos -q:v 3 {out}')
def loop(m):
    a,b,p=MOVES[m]; sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {n(a)} -i {FR}%04d.png -frames:v {n(b)-n(a)} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(p,f'{A}/{m}.jpg',960)
cue=[('whoosh',3.75,-17),('whoosh',6.55,-19),('dive',7.95,-13),('whoosh',14.55,-15),('typing',15.18,-14,2.1),('click',17.25,-11),('whoosh',18.75,-18),('typing',19.81,-14,1.38),('click',21.17,-11),('whoosh',21.0,-16),
     ('typing',22.25,-14,1.3),('click',23.54,-11),('whoosh',23.35,-16),('typing',24.78,-14,1.3),('click',26.07,-11),('burst',26.46,-9),('click',30.35,-9),('whoosh',31.05,-16)]
def film():
    inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue); fl=[f'[0:a]atrim=0:{T},afade=t=out:st={T-2.2}:d=2.2[m]']
    for i,c in enumerate(cue,1):
        tr=f'atrim=0:{c[3]},afade=t=out:st={c[3]-.05}:d=0.05,' if len(c)>3 else ''; fl.append(f'[{i}:a]{tr}aformat=channel_layouts=stereo,volume={c[2]+6}dB,adelay={int(c[1]*1000)}|{int(c[1]*1000)}[s{i}]')
    fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5:LRA=14,volume=-1.3dB[a]')
    sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 {OUT}/mix.wav')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {FR}%04d.png -i {OUT}/mix.wav -frames:v {END+1} -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
    sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4'); sh(f'cp {C}/video.mp4 {E}/preview.mp4')
    for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {HOVER} -t 4.6 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
    sh(f'ffmpeg -v error -y -ss {HOVER+1} -t 3 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(loop,MOVES))
    for i,t in enumerate(KF,1): still(t,f'{A}/kf-{i:02d}.jpg',960); still(t,f'{E}/keyframes/{i:02d}.jpg',1280)
    for i,t in enumerate(REF,1): still(t,f'{R}/{i:02d}.jpg',1280)
    still(1.2,f'{A}/hero.jpg',1280); still(CARD,f'{C}/card-hd.jpg',1280); still(CARD,f'{C}/card.jpg',480); still(CARD,f'{E}/preview.jpg',1280); film(); print('hero',round(T,2))
