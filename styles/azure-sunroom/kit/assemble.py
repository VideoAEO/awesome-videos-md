"""Join the film frames into the loops, key frames, card files and the film with music.
python3 assemble.py <film frames dir> <music.ogg> <out dir>"""
import sys,os,subprocess
from PIL import Image
FR,MUS,OUT=sys.argv[1:4]; A=OUT+'/analysis'; C=OUT+'/card'; os.makedirs(A,exist_ok=True); os.makedirs(C,exist_ok=True)
FPS=30; N=len([f for f in os.listdir(FR) if f.endswith('.jpg')]); DUR=N/FPS
LOOPS={'ride':(0,3.7,3.0),'frame':(3.1,5.0,4.14),'tuck':(8.66,11.3,10.7),'fold':(13.0,16.4,15.1),'steps':(16.5,19.75,18.0),'send':(20.05,23.0,22.2)}   # start, end, poster
KEYS=[3.0,4.14,7.75,10.7,19.3,22.2]
f=lambda t:f'{FR}/{round(t*FPS):04d}.jpg'
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def seq(t0,t1): return ['-framerate',FPS,'-start_number',round(t0*FPS),'-i',f'{FR}/%04d.jpg','-frames:v',round((t1-t0)*FPS)]
enc=lambda crf:['-c:v','libx264','-crf',crf,'-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart']
sc=lambda w,h:['-vf',f'scale={w}:{h}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def pic(t,w,h,p,q=88): Image.open(f(t)).convert('RGB').resize((w,h),Image.LANCZOS).save(p,quality=q)
for m,(a,b,p) in LOOPS.items(): ff(*seq(a,b),*sc(960,540),*enc(23),'-an',f'{A}/{m}.mp4'); pic(p,960,540,f'{A}/{m}.jpg')
for i,t in enumerate(KEYS,1): pic(t,960,540,f'{A}/kf-{i:02d}.jpg')
mus=f'atrim=0:{DUR:.3f},afade=t=in:d=0.15,afade=t=out:st={DUR-1.8:.3f}:d=1.8,loudnorm=I=-15:TP=-2:LRA=11'
ff('-i',MUS,'-af',mus,'-ar',48000,'-t',f'{DUR:.3f}',f'{OUT}/mix.wav')
aud=['-i',f'{OUT}/mix.wav']
ff(*seq(0,DUR)[:-2],*aud,*sc(1920,1080),*enc(21),'-c:a','aac','-b:a','160k','-shortest',f'{A}/hero.mp4')
ff(*seq(0,DUR)[:-2],*aud,*sc(1280,720),*enc(23),'-c:a','aac','-b:a','128k','-shortest',f'{C}/video.mp4')
pic(0,1280,720,f'{A}/hero.jpg')
ff(*seq(.8,4.8),*sc(960,540),*enc(24),'-an',f'{C}/hover-hd.mp4'); ff(*seq(.8,4.8),*sc(480,270),*enc(26),'-an',f'{C}/hover.mp4')
pic(3.0,1280,720,f'{C}/card-hd.jpg'); pic(3.0,480,270,f'{C}/card.jpg',86); os.remove(f'{OUT}/mix.wav'); print(N,DUR)
