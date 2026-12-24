"""Renders every scene with steel.py, then makes the loops, posters, key frames and the joined film with music.
   python3 assemble.py <music file> <outdir>"""
import subprocess as sp, sys, os
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from steel import SC,B,FPS
MUS,O=sys.argv[1:3];FR=O+'/frames';os.makedirs(FR,exist_ok=True)
ORDER=['stretch','macro','schematic','dial','warp','roll','wall','end']
START=float(os.environ.get('MUSIC_FROM','0'))
def rend(n): sp.run([sys.executable,HERE+'/steel.py',n,f'{FR}/{n}'],check=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(rend,os.environ.get('ONLY','').split() or ORDER))
ff=lambda *a: sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
# loops: (scene, first s, last s, poster s)
LOOPS=dict(stretch=(0,3.0,1.42),macro=(0,2.25,1.4),schematic=(.75,3.75,1.75),dial=(0,3.375,2.5),warp=(0,3.0,2.0),roll=(0,3.75,1.75))
for n,(a,b,p) in LOOPS.items():
    ff('-framerate',FPS,'-start_number',round(a*FPS),'-i',f'{FR}/{n}/%04d.jpg','-frames:v',round((b-a)*FPS),'-vf','scale=960:540:flags=lanczos,format=yuv420p','-c:v','libx264','-crf',23,'-preset','slow','-movflags','+faststart',f'{O}/{n}.mp4')
    ff('-i',f'{FR}/{n}/{round(p*FPS):04d}.jpg','-vf','scale=960:540:flags=lanczos','-q:v',3,f'{O}/{n}.jpg')
for i,(n,t) in enumerate([('stretch',2.75),('macro',1.5),('schematic',2.0),('dial',2.6),('warp',1.9),('roll',3.5),('dial',.5),('wall',2.0),('end',3.6)],1):
    ff('-i',f'{FR}/{n}/{round(t*FPS):04d}.jpg','-vf','scale=1280:720:flags=lanczos','-q:v',3,f'{O}/kf-{i:02d}.jpg')
with open(O+'/list.txt','w') as f:
    for n in ORDER:
        for i in range(round(SC[n][1]*B*FPS)): f.write(f"file '{os.path.abspath(FR)}/{n}/{i:04d}.jpg'\nduration {1/FPS:.6f}\n")
D=sum(SC[n][1] for n in ORDER)*B
ff('-f','concat','-safe',0,'-i',O+'/list.txt','-ss',START,'-t',D,'-i',MUS,'-vf',f'fps={FPS},format=yuv420p','-af',f'afade=t=in:d=0.02,afade=t=out:st={D-1.6}:d=1.6,loudnorm=I=-15.8:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-crf',22,'-preset','slow','-c:a','aac','-b:a','192k','-t',D,'-movflags','+faststart',O+'/hero.mp4')
ff('-i',f'{FR}/stretch/0007.jpg','-vf','scale=1920:1080','-q:v',3,O+'/hero.jpg')
print('film',D,'s')
