"""Renders every scene with mosaic.py, then makes the loops, posters, key frames and the joined silent film.
   MILL=<Blender frames> python3 assemble.py <outdir>     ONLY="tags drop" renders just those scenes again"""
import subprocess as sp, sys, os
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));os.environ['PYTHONHASHSEED']='0';sys.path.insert(0,HERE)
from mosaic import ORDER,FPS,spans
O=sys.argv[1];FR=O+'/frames';os.makedirs(FR,exist_ok=True);S=spans();N=4
def rend(a): sp.run([sys.executable,HERE+'/mosaic.py',a[0],f'{FR}/{a[0]}'],check=True,env=dict(os.environ,PART=f'{a[1]}/{N}'))
todo=os.environ['ONLY'].split() if 'ONLY' in os.environ else ORDER
with ThreadPoolExecutor(N) as ex: list(ex.map(rend,[(n,q) for n in todo for q in range(N)]))
if os.environ.get('RENDER_ONLY'): sys.exit()
ff=lambda *a: sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
allf=[f'{os.path.abspath(FR)}/{n}/{i:04d}.jpg' for n in ORDER for i in range(S[n][1]-S[n][0])]
def seq(fs,name):
    with open(name,'w') as f: f.writelines(f"file '{x}'\nduration {1/FPS:.6f}\n" for x in fs)
    return ['-f','concat','-safe',0,'-i',name]
at=lambda n,t:S[n][0]+round(t*FPS)
# loops: name -> scene, first second, seconds long, poster second (all counted from the start of the scene)
LOOPS=dict(weave=('pattern',0,3.4,1.6),window=('pattern',2.95,2.5,1.15),chunk=('film',3.75,3.0,.62),tags=('tags',0,2.7,1.6),pixels=('wires',1.6,4.0,2.25),drop=('drop',1.75,4.0,1.6))
for n,(sc,a,d,p) in LOOPS.items():
    k=at(sc,a);fs=allf[k:k+round(d*FPS)]
    ff(*seq(fs,O+'/l.txt'),'-vf',f'fps={FPS},scale=960:540:flags=lanczos,format=yuv420p','-c:v','libx264','-crf',23,'-preset','slow','-movflags','+faststart',f'{O}/{n}.mp4')
    ff('-i',fs[round(p*FPS)],'-vf','scale=960:540:flags=lanczos','-q:v',3,f'{O}/{n}.jpg')
KF=[('pattern',1.3),('film',3.0),('film',5.05),('film',7.7),('arrow',2.7),('tags',1.3),('wires',.75),('wires',3.1),('title',2.6)]
for i,(n,t) in enumerate(KF,1): ff('-i',allf[at(n,t)],'-vf','scale=1280:720:flags=lanczos','-q:v',3,f'{O}/kf-{i:02d}.jpg')
D=len(allf)/FPS
ff(*seq(allf,O+'/list.txt'),'-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-crf',21,'-preset','slow','-t',D,'-movflags','+faststart',O+'/hero.mp4')
ff('-i',allf[at('pattern',1.6)],'-q:v',3,O+'/hero.jpg')
print('film',D,'s',S)
