# python music.py <music.wav> <film seconds> <out.m4a>   the 31 s track with its middle phrase played twice (joined on the beat), so it ends as the film ends
import sys,subprocess,numpy as np
f,D,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; R=48000; A,B,X,T0=19.65,9.70,.05,.5
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(R),'-f','f32le','-'],stdout=-1).stdout,'<f4').reshape(-1,2).copy()
x=int(X*R); one=a[:int(A*R)+x].copy(); two=a[int(B*R):].copy(); w=np.linspace(0,1,x)[:,None]; one[-x:]*=1-w; two[:x]*=w
m=np.zeros((int(D*R)+R*3,2),'f4'); s=int(T0*R); m[s:s+len(one)]+=one; j=s+len(one)-x; two=two[:len(m)-j]; m[j:j+len(two)]+=two; m=m[:int(D*R)]; n=int(.5*R); m[-n:]*=np.linspace(1,0,n)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af','lowpass=f=8000,loudnorm=I=-20:TP=-3:LRA=9','-ar','48000','-c:a','aac','-b:a','160k',o],input=m.tobytes())
