# Bead Swarm: joins the filmed frames into the film, one loop per move, posters, key frames and card files.
# python3 assemble.py <frames dir> <music.ogg> <out dir>
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
F,MUS,OUT=sys.argv[1:4]
MOVES=dict(gather=(3.5,5.0,4.55),ask=(5.0,11.0,9.5),think=(11.0,16.0,14.0),real=(16.0,20.5,16.85),run=(20.5,24.0,21.2),wall=(24.0,31.0,29.6))  # start, end, poster, in seconds
KF=[2.9,9.5,14.0,15.8,20.0,26.4]; CARD=15.8; HOVER=(14.0,20.4)
A,C=f'{OUT}/analysis',f'{OUT}/card'
for d in (A,C): os.makedirs(d,exist_ok=True)
# music: the quiet opening is lifted, a short dip, then the drop lands untouched on 16.0 s
MIX="volume='pow(10,(3.7+if(lt(t,15.6),13-0.72*t,if(lt(t,15.95),1.8*(15.95-t)/0.35,0)))/20)':eval=frame,afade=t=in:d=0.4,afade=t=out:st=33.6:d=2.4"
sh=lambda c:subprocess.run(c,shell=True,check=True)
pic=lambda t,w,h,o:sh(f'ffmpeg -v error -y -i {F}/{round(t*24):04d}.jpg -vf scale={w}:{h}:flags=lanczos -q:v 3 {o}')
clip=lambda a,b,w,h,crf,o:sh(f'ffmpeg -v error -y -framerate 24 -start_number {round(a*24)} -i {F}/%04d.jpg -frames:v {round((b-a)*24)} -vf scale={w}:{h}:flags=lanczos:out_range=tv -c:v libx264 -crf {crf} -preset slow -pix_fmt yuv420p -movflags +faststart -an {o}')
J=[]
for m,(a,b,p) in MOVES.items(): J+=[(clip,a,b,960,540,21,f'{A}/{m}.mp4'),(pic,p,960,540,f'{A}/{m}.jpg')]
J+=[(pic,t,960,540,f'{A}/kf-{i:02d}.jpg') for i,t in enumerate(KF,1)]
J+=[(pic,2.9,1280,720,f'{A}/hero.jpg'),(pic,CARD,1280,720,f'{C}/card-hd.jpg'),(pic,CARD,480,270,f'{C}/card.jpg'),(clip,*HOVER,960,540,25,f'{C}/hover-hd.mp4'),(clip,*HOVER,480,270,25,f'{C}/hover.mp4')]
T=len([f for f in os.listdir(F) if f.endswith('.jpg')])/24
J.append((sh,f'ffmpeg -v error -y -framerate 24 -i {F}/%04d.jpg -i {MUS} -af "{MIX}" -ar 48000 -vf scale=out_range=tv -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -t {T} -movflags +faststart {A}/hero.mp4'))
with ThreadPoolExecutor(3) as e: [f.result() for f in [e.submit(j[0],*j[1:]) for j in J]]
sh(f'cp {A}/hero.mp4 {C}/video.mp4'); print('film',round(T,2))
