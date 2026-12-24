# Fog Capsule: joins the filmed frames into the film, one loop per move, posters, key frames and card files.
# python3 assemble.py <frames dir> <out dir>
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
F,OUT=sys.argv[1:3]
MOVES=dict(wall=(1.2,6.35,3.2),note=(8.5,13.2,10.1),swell=(13.4,17.1,16.35),night=(17.2,23.1,21.6),switch=(23.45,31.9,29.9),mark=(32.7,38.0,35.98))  # start, end, poster, in seconds
KF=[3.2,6.7,10.1,21.6,29.9,34.4]; CARD=16.32; HOVER=(14.2,20.4)
A,C=f'{OUT}/analysis',f'{OUT}/card'
for d in (A,C): os.makedirs(d,exist_ok=True)
sh=lambda c:subprocess.run(c,shell=True,check=True)
pic=lambda t,w,h,o:sh(f'ffmpeg -v error -y -i {F}/{round(t*30):04d}.jpg -vf scale={w}:{h}:flags=lanczos -q:v 3 {o}')
clip=lambda a,b,w,h,crf,o:sh(f'ffmpeg -v error -y -framerate 30 -start_number {round(a*30)} -i {F}/%04d.jpg -frames:v {round((b-a)*30)} -vf scale={w}:{h}:flags=lanczos:out_range=tv -c:v libx264 -crf {crf} -preset slow -pix_fmt yuv420p -movflags +faststart -an {o}')
J=[]
for m,(a,b,p) in MOVES.items(): J+=[(clip,a,b,960,540,23,f'{A}/{m}.mp4'),(pic,p,960,540,f'{A}/{m}.jpg')]
J+=[(pic,t,960,540,f'{A}/kf-{i:02d}.jpg') for i,t in enumerate(KF,1)]
J+=[(pic,.9,1280,720,f'{A}/hero.jpg'),(pic,CARD,1280,720,f'{C}/card-hd.jpg'),(pic,CARD,480,270,f'{C}/card.jpg'),(clip,*HOVER,960,540,25,f'{C}/hover-hd.mp4'),(clip,*HOVER,480,270,25,f'{C}/hover.mp4')]
T=len([f for f in os.listdir(F) if f.endswith('.jpg')])/30
J.append((sh,f'ffmpeg -v error -y -framerate 30 -i {F}/%04d.jpg -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4'))
with ThreadPoolExecutor(3) as e: [f.result() for f in [e.submit(j[0],*j[1:]) for j in J]]
sh(f'cp {A}/hero.mp4 {C}/video.mp4'); print('film',round(T,2))
