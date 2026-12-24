# Graphite Plane: loops, posters, key frames, card files and the joined film with the style's CC0 music.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from moves/cap.py
import subprocess,os,sys,shutil,cv2
FR,SND,OUT=sys.argv[1:4]
POST=dict(drift=3.2,map=3.9,type=3.0,answer=3.3,plan=4.0,mark=2.8)       # clearest frame of each loop
ORDER=['drift','map','type','answer','plan','mark']                        # our own order, not the original's
OUTF=8                                                                      # each scene sinks to black over 8 frames; the next fades up on its own
for d in ('analysis','card'): os.makedirs(f'{OUT}/{d}',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
SKIP=dict(drift=15,map=12,type=12,answer=12,plan=12,mark=0)               # loops start after the fade-in, so they don't blink at the loop point
for m in POST:
    sh(f'ffmpeg -v error -y -framerate 30 -start_number {SKIP[m]} -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
for i,(m,t) in enumerate([('drift',3.0),('type',3.1),('answer',3.5),('plan',4.2),('map',4.2),('mark',2.8)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/gp-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for j,m in enumerate(ORDER):
    fs=[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))]; S[m]=n/30
    last=j==len(ORDER)-1
    for k,f in enumerate(fs):
        d=len(fs)-k
        if not last and d<=OUTF:
            a=cv2.imread(f); cv2.imwrite(f'{H}/{n:05d}.jpg',(a*((d-1)/OUTF)).astype('uint8'),[1,95])
        else: os.symlink(f,f'{H}/{n:05d}.jpg')
        n+=1
for k in range(24): os.symlink(f'{FR}/mark/{sorted(os.listdir(FR+"/mark"))[-1]}',f'{H}/{n:05d}.jpg'); n+=1   # hold the mark
T=n/30
sh(f'ffmpeg -v error -y -i {SND}/music.ogg -af "atrim=0:{T},afade=t=in:d=0.6,afade=t=out:st={T-2.2}:d=2.2,loudnorm=I=-18:TP=-1.5:LRA=11" -ar 48000 /tmp/gp-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/gp-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -ss 0.6 -i {A}/hero.mp4 -frames:v 1 -q:v 3 {A}/hero.jpg')
cf=f'{FR}/answer/{int(3.4*30):04d}.jpg'; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['type']+.5
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
