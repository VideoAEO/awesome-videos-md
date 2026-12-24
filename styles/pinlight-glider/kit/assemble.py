"""Join the frames with the music and cut a loop per move.   python3 assemble.py <frames dir> <music.ogg> <out dir>
The music lifts at 7.9 s, exactly where the first word of the BEAT scene lands."""
import sys,os,re,subprocess as sp
F,M,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True); B=.5264; FPS=30
ORDER=[('open',5),('relay',10),('beat',8),('daylight',8),('tiles',10),('pills',8),('floor',12),('close',7)]
def run(*a): return sp.Popen(['ffmpeg','-v','error','-y',*a])
def ok(*p): [x.wait()==0 or sys.exit('ffmpeg failed') for x in p]
n=len([f for f in os.listdir(F) if f.endswith('.jpg')]); T=n/FPS; src=['-framerate','30','-i',f'{F}/%05d.jpg']
r=sp.run(['ffmpeg','-i',M,'-t',str(T),'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
gain=-15.6-float(re.search(r'"input_i" : "([-\d.]+)"',r).group(1)); print('gain',gain,'length',T)
ok(run(*src,'-i',M,'-t',str(T),'-af',f'volume={gain}dB,alimiter=limit=0.72:level=0,afade=t=in:d=0.5,afade=t=out:st={T-1.6}:d=1.6','-vf','format=yuv420p','-c:v','libx264','-crf','25','-preset','medium','-x264-params','aq-mode=3','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{O}/hero.mp4'))
P=[];t=0
for m,b in ORDER:
    a,z=round(t*B*FPS),round((t+b)*B*FPS); t+=b
    P.append(run('-framerate','30','-start_number',str(a),'-i',f'{F}/%05d.jpg','-frames:v',str(z-a),'-vf','scale=960:540:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','23','-preset','slow','-movflags','+faststart',f'{O}/{m}.mp4'))
ok(*P)
