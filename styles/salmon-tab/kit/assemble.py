# Salmon Tab: whip pans, loops, posters, key frames, card files and the joined silent film.
# python3 assemble.py <frames dir> <out dir>     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image,ImageFilter
FR,OUT=sys.argv[1:3]
POST=dict(caption=2.7,sheet=4.2,table=4.2,blanks=4.0,checks=3.5,notes=4.65)
SEQ=[('caption',0),('sheet',1),('type',1),('table',0),('blanks',0),('checks',1),('notes',1),('talkb',0),('close',0)]   # 1 = whip pan out, 0 = hard cut
A=f'{OUT}/analysis';C=f'{OUT}/card'
for d in(A,C):os.makedirs(d,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
fs=lambda m:[f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}')) if f.endswith('.jpg')]
def whip(a,b,out,n=12):      # the next scene pushes in from the right, smeared sideways by its speed
    os.makedirs(out,exist_ok=True);W=Image.new('RGB',(3840,1080));W.paste(Image.open(a),(0,0));W.paste(Image.open(b),(1920,0));e=lambda x:4*x**3 if x<.5 else 1-(2-2*x)**3/2;r=[]
    for i in range(1,n+1):
        p,q=e((i-.5)/(n+.5)),e(min(1,(i+.5)/(n+.5)));v=int((q-p)*1920*.32);x=int(p*1920);pad=min(v+2,x,1920-x) if v>1 else 0
        t=W.crop((x-pad,0,x+1920+pad,1080));t=t.filter(ImageFilter.BoxBlur((v,0))).crop((pad,0,pad+1920,1080)) if v>1 else t
        t.save(f'{out}/{i:02d}.jpg',quality=94);r.append(f'{out}/{i:02d}.jpg')
    return r
ALL=[];S={};X={}
for i,(m,w) in enumerate(SEQ):
    S[m]=round(len(ALL)/30,2);ALL+=fs(m)
    if w: X[m]=whip(fs(m)[-1],fs(SEQ[i+1][0])[0],f'{FR}/_whip/{m}');ALL+=X[m]
def seq(name,L):
    H=f'{FR}/_seq/{name}';shutil.rmtree(H,ignore_errors=True);os.makedirs(H)
    for i,f in enumerate(L):os.symlink(os.path.abspath(f),f'{H}/{i:05d}.jpg')
    return f'{H}/%05d.jpg'
J=[]
for i,(m,t) in enumerate(POST.items(),1):
    L=fs(m)+(X['checks'] if m=='checks' else [])
    J.append(f'ffmpeg -v error -y -framerate 30 -i {seq(m,L)} -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    for n in(m,f'kf-{i:02d}'):J.append(f'ffmpeg -v error -y -i {fs(m)[int(t*30)]} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{n}.jpg')
J.append(f'ffmpeg -v error -y -i {fs("type")[-1]} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-07.jpg');J.append(f'ffmpeg -v error -y -i {fs("talkb")[80]} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-08.jpg')
J.append(f'ffmpeg -v error -y -framerate 30 -i {seq("hero",ALL)} -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -an -movflags +faststart {A}/hero.mp4')
with TP(3) as p:list(p.map(sh,J))
sh(f'cp {ALL[0]} {A}/hero.jpg')
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 24 -preset medium -an -movflags +faststart {C}/video.mp4')
cf=fs('sheet')[-8]
for w,h,f in((1280,720,'card-hd'),(480,270,'card')):sh(f'ffmpeg -v error -y -i {cf} -vf scale={w}:{h}:flags=lanczos -q:v 3 {C}/{f}.jpg')
for w,h,f in((960,540,'hover-hd'),(480,270,'hover')):sh(f'ffmpeg -v error -y -ss {S["sheet"]} -t 4.5 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
sh(f'ffmpeg -v error -y -t 12 -i {A}/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" {C}/preview.gif')
print('hero',round(len(ALL)/30,2),S)
