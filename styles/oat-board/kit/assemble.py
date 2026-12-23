# Oat Board: loops, posters, key frames, card files and the joined film with a light music bed and pops.
# python3 assemble.py <frames dir> <sounds dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil,wave
import numpy as np
FR,SD,OUT=sys.argv[1:4]
POST=dict(checks=3.0,**{'board-list':3.0},fill=3.8,table=3.6,chapter=2.6,meter=3.2)
ORDER=['chapter','checks','board-list','fill','table','meter','close']
# sound cues per move (seconds into the move): tick = soft pop on each element, whoosh = the chapter push and swoosh
CUES={'chapter':[('whoosh',.5,.55),('whoosh',1.72,.25),('tick',1.15,.5)],'checks':[('tick',x,.55) for x in (.25,.85,1.35,1.85,2.35)],
 'board-list':[('tick',x,.55) for x in (.15,.85,1.25,1.65,2.05,2.6)],'fill':[('tick',.05,.55),('whoosh',1.2,.18),('whoosh',1.9,.18),('whoosh',2.7,.18),('tick',3.2,.45)],
 'table':[('tick',0,.6),('tick',.55,.45),('tick',3.05,.6)],'meter':[('whoosh',.25,.2),('tick',2.35,.65)],'close':[('tick',.25,.6),('tick',1.5,.4)]}
os.makedirs(f'{OUT}/analysis',exist_ok=True);os.makedirs(f'{OUT}/card',exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
A=f'{OUT}/analysis';C=f'{OUT}/card'
for m,t in POST.items():
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
for i,(m,t) in enumerate([('checks',3.0),('board-list',3.0),('fill',3.8),('table',3.6),('chapter',2.6),('meter',3.2)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H='/tmp/ob-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:          # hard cuts, as the style does between the face and the board
    S[m]=n/30
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}',f'{H}/{n:05d}.jpg'); n+=1
T=n/30
def rd(p):   # decode any audio file (ogg, wav, mp3) to 48 kHz stereo float
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','2','-ar','48000','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.int16).reshape(-1,2).astype(np.float32)/32768
R=48000; mus=rd(f'{SD}/music.ogg'); L=int(T*R); mix=mus[:L].copy()*0.16
fade=int(.8*R); mix[-fade:]*=np.linspace(1,0,fade)[:,None]; mix[:int(.15*R)]*=np.linspace(0,1,int(.15*R))[:,None]
sfx={k:rd(f'{SD}/{k}.ogg') for k in ('tick','whoosh')}
for m,cs in CUES.items():
    for k,t,g in cs:
        a=int((S[m]+t)*R); s=sfx[k][:max(0,L-a)]*g*(3.0 if k=='tick' else 2.6); mix[a:a+len(s)]+=s
bed=mus[:L]*0.16;sf=mix-bed
for m,cs in CUES.items():
    for k,t,g in cs[:1]:
        a=int((S[m]+t)*R);e=lambda v:20*np.log10(np.sqrt((v[a:a+int(.1*R)]**2).mean())+1e-9);print('cue',m,k,round(e(sf)-e(bed),1),'dB over bed')
mix=np.clip(mix,-1,1); w=wave.open('/tmp/ob-hero.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/ob-hero.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -af acompressor=threshold=0.08:ratio=4:attack=1:release=60,volume=13dB,alimiter=limit=0.89:level=false -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -c:a copy -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -q:v 3 {A}/hero.jpg')
# card picture and hover clip come from a presenter scene (a face style should show the presenter at a glance)
st=S['checks']; cf=f'{FR}/checks/{int(3.0*30):04d}.jpg'
sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w_,h_,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss {st} -t 3.5 -i {A}/hero.mp4 -vf scale={w_}:{h_}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in S.items()})
