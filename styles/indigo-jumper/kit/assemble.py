"""Join the moves into hero.mp4 (24 fps). Order is ours. python3 assemble.py [music file]"""
import subprocess as sp,sys,os
M=[('stack',5),('queue',4.75),('hatch',5),('peg',4.5),('roar',4.75),('bath',7)]
os.makedirs('a',exist_ok=True);run=lambda c:sp.run(['ffmpeg','-v','error','-y']+c,check=True)
P={'stack':3.5,'queue':1.9,'hatch':2.6,'peg':3.7,'roar':2.4,'bath':2.0}
ps=[]
for m,d in M:
    ps.append(sp.Popen(['ffmpeg','-v','error','-y','-framerate','24','-i',f'out/{m}/%04d.jpg','-vf','scale=960:540:flags=lanczos:out_range=tv:out_color_matrix=bt709','-c:v','libx264','-crf','22','-preset','slow','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-movflags','+faststart',f'a/{m}.mp4']))
    run(['-i',f'out/{m}/{int(P[m]*24):04d}.jpg','-vf','scale=960:540:flags=lanczos','-q:v','3',f'a/{m}.jpg'])
[p.wait() for p in ps]
open('list.txt','w').write(''.join(f"file 'out/{m}/{i:04d}.jpg'\nduration {1/24}\n" for m,d in M for i in range(round(d*24))))
a=sys.argv[1] if len(sys.argv)>1 else None
c=['-r','24','-f','concat','-safe','0','-i','list.txt']+(['-i',a] if a else [])
if a: c+=['-filter_complex',"[1:a]atrim=0.85:31.85,asetpts=PTS-STARTPTS,loudnorm=I=-17.5:TP=-3,volume='if(lt(t,20.95),1,if(lt(t,24),0,1))':eval=frame,afade=t=out:st=29.2:d=1.8[a]",'-map','0:v','-map','[a]','-c:a','aac','-b:a','160k','-ar','48000']
run(c+['-vf','scale=1920:1080:out_range=tv:out_color_matrix=bt709','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-r','24','-t','31','-movflags','+faststart','a/hero.mp4'])
