# Stark Gallery effects, synthesised from scratch in numpy (CC0, no pack files). python3 makesounds.py <outdir>
import numpy as np,sys,os,subprocess
R=48000; o=sys.argv[1]; os.makedirs(o,exist_ok=True); rng=np.random.default_rng(3)
def env(n,a,d): t=np.arange(n)/R; return np.minimum(1,t/a)*np.exp(-t/d)
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def save(n,x):
    x=x/np.abs(x).max()*.9; p=f'/tmp/{n}.wav'
    import wave; w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(f'ffmpeg -v error -y -i {p} -c:a libvorbis -q:a 6 {o}/{n}.ogg',shell=True,check=True)
# key: one soft laptop key tap (two tiny clicks: press + release)
n=int(R*.09); k=bp(rng.standard_normal(n),1800,7000)*env(n,.0005,.006); k[int(R*.035):]+=bp(rng.standard_normal(n-int(R*.035)),2500,8000)*env(n-int(R*.035),.0005,.004)*.45; save('key',k)
# click: the send button press, a firmer low click
n=int(R*.12); t=np.arange(n)/R; c=bp(rng.standard_normal(n),600,4500)*env(n,.0004,.01)+np.sin(2*np.pi*190*t)*env(n,.001,.02)*.6; save('click',c)
# whoosh: an airy band-passed swell for the hard cuts, 0.5 s
n=int(R*.5); t=np.arange(n)/R; s=np.sin(np.pi*np.minimum(1,t/.5))**2; w=np.zeros(n)
for lo,hi,g in [(300,1200,1),(900,3000,.5)]: w+=bp(rng.standard_normal(n),lo,hi)*g
save('whoosh',w*s*np.exp(-np.maximum(0,t-.28)*6))
# pop: a tile landing, a short pitched blip that drops a little
n=int(R*.14); t=np.arange(n)/R; f=880*np.exp(-t*9)+520; save('pop',np.sin(2*np.pi*np.cumsum(f)/R)*env(n,.002,.035))
# tick: a bright high tick for the end logo
n=int(R*.1); t=np.arange(n)/R; save('tick',(np.sin(2*np.pi*3400*t)+.4*np.sin(2*np.pi*5100*t))*env(n,.0008,.018))
