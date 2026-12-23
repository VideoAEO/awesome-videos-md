# Orchid Tutor: a loop per move, key frames, and the joined film with hard cuts.
# python3 assemble.py <frames dir> <out dir> [voice.wav] [music.ogg]     frames = <dir>/<move>/%04d.jpg from cap.py
import subprocess,os,sys,shutil
from concurrent.futures import ThreadPoolExecutor
FR,OUT=sys.argv[1:3]; VOICE=sys.argv[3] if len(sys.argv)>3 else None; MUSIC=sys.argv[4] if len(sys.argv)>4 else None
POST=dict(caption=3.3,punch=3.4,trio=3.6,prompt=4.5,deck=3.0,checks=4.2)   # poster frame per move, in seconds
ORDER=['caption','trio','prompt','punch','deck','checks','close']
SKIP=dict(trio=4,prompt=3,deck=8,checks=4,close=3)   # drop near-empty lead-in frames at the joins
A=f'{OUT}/analysis'; os.makedirs(A,exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(m):
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4')
    sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(POST[m]*30):04d}.jpg -vf scale=960:540:flags=lanczos -q:v 3 {A}/{m}.jpg')
with ThreadPoolExecutor(3) as ex: list(ex.map(loop,[m for m in POST if os.path.isdir(f'{FR}/{m}')]))
ORDER=[m for m in ORDER if os.path.isdir(f'{FR}/{m}')]
H='/tmp/ot-hero'; shutil.rmtree(H,ignore_errors=True); os.makedirs(H); n=0; S={}
for m in ORDER:            # hard cuts, as the style does
    S[m]=n/30
    for f in sorted(os.listdir(f'{FR}/{m}'))[SKIP.get(m,0):]: os.symlink(os.path.abspath(f'{FR}/{m}/{f}'),f'{H}/{n:05d}.jpg'); n+=1
V=f'-framerate 30 -i {H}/%05d.jpg'; enc='-vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -movflags +faststart'
if VOICE and MUSIC:   # voice on top, music about 18 dB under, levelled for YouTube
    sh(f'ffmpeg -v error -y {V} -i {VOICE} -stream_loop -1 -i {MUSIC} -filter_complex "[2:a]volume=-18dB[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1:LRA=11[a]" -map 0:v -map "[a]" {enc} -c:a aac -b:a 192k -shortest {A}/hero.mp4')
elif VOICE:
    sh(f'ffmpeg -v error -y {V} -i {VOICE} -af loudnorm=I=-14:TP=-1:LRA=11 {enc} -c:a aac -b:a 192k -shortest {A}/hero.mp4')
else:
    sh(f'ffmpeg -v error -y {V} {enc} -an {A}/hero.mp4')
print('film',round(n/30,2),'s; scene starts',{k:round(v,2) for k,v in S.items()})
