# Silver Macro: a loop per move, posters, key frames, card files and the joined film with music.
# python3 assemble.py <frames dir> <music.ogg> <out dir>      frames = <dir>/<scene>/%04d.jpg from film.py
import subprocess,os,sys,shutil
FR,MUS,OUT=os.path.abspath(sys.argv[1]),sys.argv[2],sys.argv[3]
LEN=dict(stat=75,core=138,word=87,sweep=175,lockup=125,close=150); ORDER=list(LEN)      # every join is a cut on the beat (12.5 frames at 144 BPM)
POST=dict(sweep=165,lockup=70,stat=45,core=16,word=60,close=90)
A,C=OUT+'/analysis',OUT+'/card'; [os.makedirs(x,exist_ok=True) for x in(A,C)]
def sh(*c): subprocess.run(['ffmpeg','-v','error','-y',*map(str,c)],check=True)
X=['-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart']
for m in ORDER:
    sh('-framerate',30,'-i',f'{FR}/{m}/%04d.jpg','-frames:v',LEN[m],'-vf','scale=960:540:flags=lanczos:out_range=tv',*X,'-crf',23,'-preset','slow','-an',f'{A}/{m}.mp4')
    sh('-i',f'{FR}/{m}/{POST[m]:04d}.jpg','-vf','scale=960:540:flags=lanczos','-q:v',3,f'{A}/{m}.jpg')
for i,(m,k) in enumerate([('sweep',30),('sweep',165),('lockup',70),('stat',45),('core',110),('close',90)],1): sh('-i',f'{FR}/{m}/{k:04d}.jpg','-vf','scale=960:540:flags=lanczos','-q:v',3,f'{A}/kf-{i:02d}.jpg')
H='/tmp/sm-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0
for m in ORDER:
    for k in range(LEN[m]):      # the film opens on the number, and rings clear into the first macro
        d='open' if m=='stat' else 'join' if m=='sweep' and k<6 else m
        os.symlink(f'{FR}/{d}/{k:04d}.jpg',f'{H}/{n:05d}.jpg'); n+=1
T=n/30
sh('-framerate',30,'-i',f'{H}/%05d.jpg','-i',MUS,'-vf','scale=out_range=tv','-af',f'atrim=0:{T},afade=t=in:d=0.05,afade=t=out:st={T-1.2}:d=1.2,loudnorm=I=-15:TP=-1.5:LRA=11','-ar',48000,*X,'-crf',25,'-maxrate','6M','-bufsize','9M','-preset','slow','-c:a','aac','-b:a','160k','-t',T,f'{A}/hero.mp4')
sh('-i',f'{FR}/lockup/0070.jpg','-q:v',4,f'{A}/hero.jpg')
sh('-i',f'{A}/hero.mp4','-vf','scale=1280:720:flags=lanczos',*X,'-crf',27,'-maxrate','2500k','-bufsize','5M','-preset','slow','-c:a','copy',f'{C}/video.mp4')
sh('-i',f'{FR}/word/0060.jpg','-vf','scale=1280:720:flags=lanczos','-q:v',3,f'{C}/card-hd.jpg'); sh('-i',f'{FR}/word/0060.jpg','-vf','scale=480:270:flags=lanczos','-q:v',3,f'{C}/card.jpg')
for w,f in((960,'hover-hd'),(480,'hover')): sh('-ss',7.1,'-t',5.2,'-i',f'{A}/hero.mp4','-vf',f'scale={w}:-2:flags=lanczos',*X,'-crf',25,'-an',f'{C}/{f}.mp4')
print('hero',T,'s')
