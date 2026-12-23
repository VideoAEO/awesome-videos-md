# Callout Walkthrough: loops, posters, key frames, card files and the joined hero with the style's CC0 sounds.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py (1920x1080)
import subprocess,os,sys,shutil,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]; SND=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sounds')
POST=dict(hook=4.3,cards=3.3,opener=2.0,callout=3.6,facecard=1.6,counter=4.2,close=1.5)
ORDER=['hook','opener-hero','callout','facecard','cards','counter','close']
A=f'{OUT}/analysis';C=f'{OUT}/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,POST))
for i,(m,t) in enumerate([('hook',2.2),('cards',3.3),('opener',2.2),('callout',3.8),('facecard',2.0),('counter',4.2)],1):
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
H='/tmp/cw-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; ST={}
F={m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
def glitch(img,k):  # RGB split: scale up a little, shift red and blue apart, soften
    h,w=img.shape[:2]; s=1+.02*k; M=cv2.getRotationMatrix2D((w/2,h/2),0,s); im=cv2.warpAffine(img,M,(w,h))
    b,g,r=cv2.split(im); d=int(10+8*k); r=np.roll(r,d,1); b=np.roll(b,-d,1); im=cv2.merge([b,g,r]); return cv2.GaussianBlur(im,(0,0),1.2+k)
for m in ORDER:
    ST[m]=n/30; fs=F[m]
    for j,f in enumerate(fs):
        p=f'{H}/{n:05d}.jpg'
        k=None
        if m=='callout' and j>=len(fs)-2: k=len(fs)-j      # 2,1 -> last two frames of callout
        if m=='facecard' and j<2: k=2-j                     # first two frames of facecard
        if k: cv2.imwrite(p,glitch(cv2.imread(f),k),[1,95])
        else: os.symlink(f,p)
        n+=1
T=n/30
# sound cues (hero seconds): (file, time, gain dB)
o=ST; cues=[]
cues+= [('click',o['hook']+x,-14) for x in (.3,1.2,2.0,2.85)]+[('pill',o['hook']+x,-12) for x in (1.0,1.85,2.7,3.95)]+[('highlight',o['hook']+3.9,-16)]
cues+= [('card',o['opener-hero'],-10),('click',o['opener-hero']+.85,-14)]
cues+= [('pill',o['callout']+x,-13) for x in (.3,1.25)]+[('highlight',o['callout']+1.15,-12),('click',o['callout']+2.15,-15)]
cues+= [('card',o['facecard'],-11),('pill',o['facecard']+.15,-13),('click',o['facecard']+.75,-12),('pill',o['facecard']+2.9,-13)]
cues+= [('card',o['cards'],-11)]+[('tick',o['cards']+.45+i*.33+.2,-16) for i in range(6)]+[('highlight',o['cards']+3.0,-14)]
cues+= [('card',o['counter'],-11)]+[('tick',o['counter']+.55+i*.38+.1,-15) for i in range(9)]
cues+= [('pill',o['close']+.55,-12)]
ins=' '.join(f'-i {SND}/{c}.ogg' for c,_,_ in cues)
fl=';'.join(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(t*1000)}:all=1[s{i}]' for i,(c,t,g) in enumerate(cues))
mixin=''.join(f'[s{i}]' for i in range(len(cues)))
sh(f'ffmpeg -v error -y -i {SND}/music.ogg {ins} -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-1.6:.2f}:d=1.6,volume=-7dB[m];{fl};[m]{mixin}amix=inputs={len(cues)+1}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[out]" -map "[out]" -ar 48000 -c:a pcm_s16le /tmp/cw-mix.wav')
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i /tmp/cw-mix.wav -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {A}/hero.mp4')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart {C}/video.mp4')
sh(f'ffmpeg -v error -y -i {H}/00000.jpg -vf scale=1920:1080 -q:v 3 {A}/hero.jpg')
# card: the presenter must show (face style): hook frame with all three options marked
cf=F['hook'][128]; sh(f'ffmpeg -v error -y -i {cf} -vf scale=1280:720:flags=lanczos -q:v 3 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {cf} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -ss 0.9 -t 3.4 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -an -movflags +faststart {C}/{f}.mp4')
print('hero',round(T,2),{k:round(v,2) for k,v in ST.items()})
