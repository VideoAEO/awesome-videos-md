# Terracotta Relay: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(line=2.6,ask=1.4,relay=3.2,reply=3.6,open=3.6,close=2.4)
ORDER=['line','ask','relay','reply','open','close']
OV={'open':8,'close':8}   # ask, relay and reply carry on from each other (straight cuts); line to ask is a hard cut
os.makedirs(f'{OUT}/analysis',exist_ok=True); os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('line',2.6),('ask',1.4),('relay',3.2),('reply',3.6),('open',3.6),('close',2.4)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
H='/tmp/tr-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]; ov=OV.get(m,0)
    if j and ov:     # soft cross-fade between scenes that do not carry on from each other
        n-=ov; S[m]=n/30
        for k in range(ov):
            p=(k+1)/(ov+1); A=cv2.imread(F[ORDER[j-1]][k-ov]); os.path.lexists(f'{H}/{n:05d}.jpg') and os.remove(f'{H}/{n:05d}.jpg')
            cv2.imwrite(f'{H}/{n:05d}.jpg',cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[ov:]
    else: S[m]=n/30
    if j and not ov: fs=fs[1:]   # straight cut: drop the first frame, it repeats the last one of the scene before
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
cue=[('scribble',s('line',1.75),-22),('pop',s('ask',.05),-15),('swap',s('ask',2.35),-24),
     ('swap',s('relay',.05),-21),('tick',s('relay',.55),-18),('scribble',s('relay',.6),-24),
     ('swap',s('relay',2.25),-24),('swap',s('relay',4.0),-24),('tick',s('relay',5.45),-16),
     ('swap',s('reply',.0),-23),('tick',s('reply',.8),-18),('tick',s('reply',2.5),-17),
     ('scribble',s('open',2.6),-22),('mark',s('close',.05),-18)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-1.8}:d=1.8[m]']
for i,(f,t,g) in enumerate(cue,1):
    tr=',atrim=0:0.6' if f=='scribble' else ''
    fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB{tr}[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 /tmp/tr-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/tr-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00078.jpg -q:v 3 {A}/hero.jpg')   # the first frames are empty oat: use the full first line
cf=F['relay'][96]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['ask']+.2
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 4 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
