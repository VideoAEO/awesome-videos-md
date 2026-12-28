# python3 assemble.py <frames dir> <out dir>: loops, posters, key frames and the joined hero
import sys,os,glob,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
F,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
fr={m:sorted(glob.glob(f'{F}/{m}/*.jpg')) for m in 'talk pick part handout steps verdict slip close'.split()}
S=['ffmpeg','-v','error','-y'];E=['-c:v','libx264','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-an']
V='scale={}:out_color_matrix=bt709:out_range=tv'
POST=dict(pick=100,part=80,handout=172,steps=140,verdict=130,slip=150)
def loop(m):
    subprocess.run(S+['-framerate','30','-i',f'{F}/{m}/%04d.jpg','-vf',V.format('960:540:flags=lanczos'),'-crf','23']+E+[f'{O}/{m}.mp4'],check=True)
    Image.open(fr[m][POST[m]]).resize((960,540),3).save(f'{O}/{m}.jpg',quality=88)
KF=[('talk',30),('handout',172),('part',80),('steps',140),('verdict',130),('slip',150)]
for i,(m,n) in enumerate(KF): Image.open(fr[m][n]).resize((1280,720),3).save(f'{O}/kf-{i+1:02d}.jpg',quality=88)
N=8  # soft 0.27 s dissolve between scenes; hard cut back to the speaker
seq=[]
for m,fs in fr.items():
    fs=[(f,) for f in fs]
    if seq and m!='handout': seq=seq[:-N]+[(a[0],b[0],(i+1)/(N+1)) for i,(a,b) in enumerate(zip(seq[-N:],fs[:N]))]+fs[N:]
    else: seq+=fs
def im(s):
    a=Image.open(s[0]).convert('RGB')
    return (a if len(s)==1 else Image.blend(a,Image.open(s[1]).convert('RGB'),s[2])).tobytes()
def hero():
    p=subprocess.Popen(S+['-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf',V.format('1920:1080'),'-crf','22']+E+[f'{O}/hero.mp4'],stdin=subprocess.PIPE)
    for s in seq: p.stdin.write(im(s))
    p.stdin.close();p.wait()
with ThreadPoolExecutor(3) as x: list(x.map(lambda f:f(),[hero]+[lambda m=m:loop(m) for m in POST]))
Image.open(fr['talk'][30]).save(f'{O}/hero.jpg',quality=88)
print(len(seq)/30,'s')
