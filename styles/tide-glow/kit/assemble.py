# Tide Glow: loops, posters, key frames, card files and the joined film with the style's CC0 sounds.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,cv2
from concurrent.futures import ThreadPoolExecutor
FR,SND,OUT=sys.argv[1:4]
POST=dict(dawn=3.4,wave=1.5,iso=3.8,ask=5.9,meter=2.6,approve=1.4)
ORDER=['dawn','wave','iso','ask','meter','approve','close']
OV={'wave':0,'iso':8,'ask':8,'meter':8,'approve':8,'close':8}   # dawn ends on the plain page wave opens on: a straight join
os.makedirs(f'{OUT}/analysis',exist_ok=True); os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {OUT}/analysis/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('dawn',3.4),('wave',1.5),('iso',3.8),('ask',5.9),('approve',1.4),('meter',2.6)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {OUT}/analysis/kf-{i:02d}.jpg')
import tempfile; TMP=tempfile.gettempdir(); H=os.path.join(TMP,'tg-hero'); shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j,m in enumerate(ORDER):
    fs=F[m]; ov=OV.get(m,0)
    if j and ov:     # the old scene softens and lifts a little while the next one fades up
        n-=ov; S[m]=n/30
        for k in range(ov):
            p=(k+1)/(ov+1); A=cv2.imread(F[ORDER[j-1]][k-ov]); h,w=A.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,1); M[1,2]=-14*p
            A=cv2.GaussianBlur(cv2.warpAffine(A,M,(w,h),borderMode=cv2.BORDER_REPLICATE),(0,0),6*p); os.path.lexists(f'{H}/{n:05d}.jpg') and os.remove(f'{H}/{n:05d}.jpg')
            cv2.imwrite(f'{H}/{n:05d}.jpg',cv2.addWeighted(A,1-p,cv2.imread(fs[k]),p,0),[1,95]); n+=1
        fs=fs[ov:]
    else: S[m]=n/30
    for f in fs: os.symlink(f,f'{H}/{n:05d}.jpg'); n+=1
T=n/30; s=lambda m,t:S[m]+t
cue=[(f'ping',s('dawn',t),g) for t,g in ((.25,-22),(.45,-26),(.62,-24),(.8,-27),(1.0,-24),(1.15,-27),(1.3,-25),(1.45,-28),(1.6,-25),(1.75,-28),(1.9,-26),(2.05,-28),(2.2,-26),(2.35,-28))]
cue+=[('whoosh',s('dawn',2.45),-26),('whoosh',s('dawn',3.75),-20),('whoosh',s('dawn',3.95),-24),
     ('whoosh',s('wave',.3),-25),('whoosh',s('wave',2.5),-27),
     ('whoosh',s('iso',.1),-27)]+[('pop',s('iso',t+.3),-22) for t in (.55,.64,.73,.82,.91,1.0)]+[('whoosh',s('iso',2.3),-25)]+[('pop',s('iso',t+.15),-24) for t in (2.55,2.75,2.95)]
cue+=[('type',s('ask',.45),-24),('click',s('ask',2.22),-18),('whoosh',s('ask',2.36),-24),('ping',s('ask',4.15),-26)]+[('pop',s('ask',t),-26) for t in (4.8,5.15)]
cue+=[('click',s('meter',1.08),-18),('whoosh',s('meter',1.25),-26),('pop',s('meter',1.65),-23),('type',s('meter',1.7),-28)]
cue+=[('whoosh',s('approve',.45),-27),('click',s('approve',1.7),-18),('whoosh',s('approve',1.9),-25),('ping',s('approve',2.25),-21)]
cue+=[('whoosh',s('close',0),-25)]+[('pop',s('close',t),-25) for t in (.2,.3,.4)]+[('chime',s('close',.55),-18),('whoosh',s('close',2.4),-28)]
TRIM={'type':{'ask':1.5,'meter':.55}}
inp='-i '+f'{SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl=[f'[0:a]atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-1.8}:d=1.8[m]']
for i,(f,t,g) in enumerate(cue,1):
    tr=''
    if f=='type': tr=f',atrim=0:{1.5 if t<S["meter"] else .55}'
    fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}dB{tr}[s{i}]')
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-16:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 -ac 2 {TMP}/tg-hero.wav')
A=f'{OUT}/analysis';C=f'{OUT}/card'
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i {TMP}/tg-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00096.jpg -q:v 3 {A}/hero.jpg')
cf=F['iso'][114]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
hs=S['iso']+.5
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {hs:.2f} -t 3.4 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
