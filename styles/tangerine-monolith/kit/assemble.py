"""Join the finished frames, mix the sound, and cut the loops, stills and card files.
python assemble.py <finished frames dir> <sounds dir> <out dir>"""
import subprocess,os,sys,shutil,re
from config import ORDER,LEN,FPS,HIT,NAME
SRC,SND,OUT=sys.argv[1:4]; A,C,E,R,J=(f'{OUT}/{d}' for d in('analysis','card','examples','frames','joined'))
for d in(A,C,E+'/keyframes',R,J): os.makedirs(d,exist_ok=True)
from comp import WALK,HOP
POKE=WALK+.22+HOP*(len(NAME[0])-1)+.30      # when the pixel animal pokes the number in the name
START={}; n=0
for s in ORDER:
    START[s]=n
    for f in range(LEN[s]): shutil.copyfile(f'{SRC}/{s}/{f:04d}.jpg',f'{J}/{n:04d}.jpg'); n+=1
T=n/FPS; sec=lambda s,t:START[s]/FPS+t
def sh(c): subprocess.run(c,shell=True,check=True)
jp=lambda s,f:f'{J}/{START[s]+min(f,LEN[s]-1):04d}.jpg'
def still(p,o,w): sh(f'ffmpeg -v error -y -i {p} -vf scale={w}:-2:flags=lanczos -q:v 2 {o}')
# loops: name -> shot, first frame, frames, poster frame
MOVES=dict(arrive=('arrive',0,95,40),lookup=('lookup',0,70,64),nudge=('nudge',0,66,33),lean=('lean',0,64,60),topple=('topple',0,62,28),name=('topple',62,LEN['topple']-62,172))
for m,(s,a,k,p) in MOVES.items():
    sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {START[s]+a} -i {J}/%04d.jpg -frames:v {k} -vf scale=960:-2:flags=lanczos:out_range=tv -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); still(jp(s,p),f'{A}/{m}.jpg',960)
KF=[('arrive',44),('lookup',64),('nudge',33),('lean',60),('topple',27),('topple',215)]; RF=[('arrive',12),('lookup',34),('nudge',58),('topple',24),('topple',38),('topple',176)]
for i,k in enumerate(KF,1): still(jp(*k),f'{A}/kf-{i:02d}.jpg',960); still(jp(*k),f'{E}/keyframes/{i:02d}.jpg',1280)
for i,k in enumerate(RF,1): still(jp(*k),f'{R}/{i:02d}.jpg',1280)
# sound: music, a gap for the fall, music again on the line
D=lambda t:int(round(t*1000)); tap=[sec('nudge',t) for t in (.42,.80,1.26)]; hit=sec('topple',HIT); line=sec('topple',2.60); M=float(os.environ.get('MUSIC_IN','0'))
f=[f"[0]atrim={11.5-M}:{22.92-M},asetpts=N/SR/TB,volume=0.42,adelay={D(.3)}:all=1[m1]",f"[0]atrim={22.93-M}:{22.93-M+T-line+.1},asetpts=N/SR/TB,volume=0.42,adelay={D(line-.02)}:all=1,afade=t=out:st={T-1.3}:d=1.3[m2]"]
for i,(t,v) in enumerate(zip(tap,(.55,.62,.85))): f.append(f"[1]volume={v},aformat=channel_layouts=stereo,adelay={D(t-.01)}:all=1[t{i}]")
f+=[f"[2]volume=.28,aformat=channel_layouts=stereo,adelay={D(sec('topple',.98))}:all=1[d0]",f"[2]volume=.2,aformat=channel_layouts=stereo,adelay={D(sec('topple',1.36))}:all=1[d1]",f"[2]volume=.16,aformat=channel_layouts=stereo,adelay={D(sec('topple',POKE+.30))}:all=1[d2]",f"[3]volume=1.05,adelay={D(hit-.03)}:all=1[th]",
    f"[m1][m2][t0][t1][t2][d0][d1][d2][th]amix=9:normalize=0:duration=longest,aresample=async=1:first_pts=0,apad,atrim=0:{T}[x]"]
sh(f'ffmpeg -v error -y -i {SND}/music.ogg -i {SND}/tap.ogg -i {SND}/drop.ogg -i {SND}/thud.ogg -filter_complex "{";".join(f).replace("[1]volume","[1:a]volume")}" -map "[x]" -ar 48000 -ac 2 {OUT}/raw.wav')
m=subprocess.run(f'ffmpeg -hide_banner -i {OUT}/raw.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr; gain=-13.6-float(re.findall(r'I:\s+(-[\d.]+) LUFS',m)[-1])   # one fixed gain, so the quiet stays quiet
sh(f'ffmpeg -v error -y -i {OUT}/raw.wav -af "volume={gain}dB,alimiter=limit=0.7:level=disabled" -ar 48000 {OUT}/mix.wav')
sh(f'ffmpeg -v error -y -framerate {FPS} -i {J}/%04d.jpg -i {OUT}/mix.wav -frames:v {n} -vf scale=out_range=tv -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
for d in(f'{C}/video.mp4',f'{E}/preview.mp4'): shutil.copyfile(f'{A}/hero.mp4',d)
still(jp('arrive',0),f'{A}/hero.jpg',1280); still(jp('lookup',64),f'{E}/preview.jpg',1280)
for w,g in((1280,'card-hd'),(480,'card')): still(jp('lookup',64),f'{C}/{g}.jpg',w)
a,b=sec('nudge',.2),sec('topple',2.4)
for w,g in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {a} -t {b-a} -i {A}/hero.mp4 -an -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart {C}/{g}.mp4')
sh(f'ffmpeg -v error -y -ss {sec("lean",1.2)} -t 5 -i {A}/hero.mp4 -vf "fps=10,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
print('film',T,START)
