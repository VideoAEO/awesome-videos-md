# Persimmon Tear: loops, posters, key frames, card files and the joined film with quiet music.
# python3 assemble.py <frames dir> <music file> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,MUS,OUT=[os.path.abspath(x) for x in sys.argv[1:4]]
POST=dict(rings=3.7,board=2.55,steps=4.5,wipe=.97,shift=3.2,report=3.7)
KF=[('rings',3.7),('steps',4.5),('board',1.2),('shift',3.4),('report',3.7),('wipe',3.7)]
ORDER=['shift','board','rings','wipe','steps','report','close']
A=f'{OUT}/analysis';C=f'{OUT}/card';H=f'{OUT}/_hero'
for d in (A,C): os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def fr(m,t): return f'{FR}/{m}/{int(t*30):04d}.jpg'
S='scale={}:{}:flags=lanczos:out_range=tv'
X='-pix_fmt yuv420p -movflags +faststart'
jobs=[]
for m,t in POST.items():
    jobs+=[f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf {S.format(960,540)} -c:v libx264 -crf 23 -preset slow {X} -an {A}/{m}.mp4',
           f'ffmpeg -v error -y -i {fr(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg']
for i,(m,t) in enumerate(KF,1): jobs.append(f'ffmpeg -v error -y -i {fr(m,t)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
shutil.rmtree(H,ignore_errors=True);os.makedirs(H);n=0;st={}
for m in ORDER:
    st[m]=round(n/30,2)
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg');n+=1
T=n/30
jobs.append(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i "{MUS}" -t {T} -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium {X} -af "volume=-5dB,afade=t=in:d=0.15,afade=t=out:st={T-1.2}:d=1.2" -c:a aac -b:a 160k -ar 48000 {A}/hero.mp4')
jobs.append(f'ffmpeg -v error -y -i {fr(ORDER[0],0)} -q:v 3 {A}/hero.jpg')
for w,h,f in ((1280,720,'card-hd'),(480,270,'card')): jobs.append(f'ffmpeg -v error -y -i {fr("rings",3.7)} -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{f}.jpg')
for w,h,f in ((960,540,'hover-hd'),(480,270,'hover')): jobs.append(f'ffmpeg -v error -y -framerate 30 -i {FR}/rings/%04d.jpg -vf {S.format(w,h)} -c:v libx264 -crf 25 -preset slow -an {X} {C}/{f}.mp4')
with ThreadPoolExecutor(4) as p: list(p.map(sh,jobs))
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
shutil.rmtree(H)
print('hero',round(T,2),st)
