# Petal Scope: a loop per scene, posters, key frames, card files and the joined film with the style's CC0 music.
# python3 assemble.py <frames dir> <music.ogg> <out dir>     frames = <dir>/<scene>/%04d.jpg from cap.py
import subprocess, os, sys, shutil
FR, MUS, OUT = sys.argv[1:4]; FR = os.path.abspath(FR)
FILM = ['eyepiece', 'mirrorline', 'foldslide', 'beatswap', 'pollenring', 'foldmark', 'endcard']   # the fast run starts at 9.4 s, so its swaps land on half beats of the music
POST = dict(eyepiece=2.3, mirrorline=.95, foldslide=1.02, beatswap=2.0, pollenring=2.6, foldmark=2.05)   # clearest frame of each loop
KF = [('eyepiece', .6), ('mirrorline', 2.4), ('foldslide', 2.4), ('beatswap', 1.7), ('pollenring', 2.8), ('foldmark', 2.05)]
CARD = ('mirrorline', 2.4)
A, C, H = f'{OUT}/analysis', f'{OUT}/card', f'{OUT}/join'
for d in (A, C): os.makedirs(d, exist_ok=True)
def sh(c): subprocess.run(c, shell=True, check=True)
def pic(m, t, w, h, o): sh(f'ffmpeg -v error -y -i {FR}/{m}/{int(t*30):04d}.jpg -vf scale={w}:{h}:flags=lanczos -q:v 3 {o}')
for m, t in POST.items():
    sh(f'ffmpeg -v error -y -framerate 30 -i {FR}/{m}/%04d.jpg -vf scale=960:540:flags=lanczos:out_range=tv -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart -an {A}/{m}.mp4'); pic(m, t, 960, 540, f'{A}/{m}.jpg')
for i, (m, t) in enumerate(KF, 1): pic(m, t, 960, 540, f'{A}/kf-{i:02d}.jpg')
shutil.rmtree(H, ignore_errors=True); os.makedirs(H); n = 0; S = {}
for m in FILM:
    S[m] = n / 30
    for f in sorted(os.listdir(f'{FR}/{m}')): os.symlink(f'{FR}/{m}/{f}', f'{H}/{n:05d}.jpg'); n += 1
T = n / 30
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i {MUS} -af "atrim=0:{T},afade=t=in:d=0.25,afade=t=out:st={T-1.8}:d=1.8,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -vf scale=out_range=tv -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -t {T} -movflags +faststart {A}/hero.mp4')
pic('eyepiece', .5, 1280, 720, f'{A}/hero.jpg'); shutil.copy(f'{A}/hero.mp4', f'{C}/video.mp4')
pic(*CARD, 1280, 720, f'{C}/card-hd.jpg'); pic(*CARD, 480, 270, f'{C}/card.jpg')
for w, h, f in ((960, 540, 'hover-hd'), (480, 270, 'hover')): sh(f'ffmpeg -v error -y -ss {S["mirrorline"]} -t 5 -i {A}/hero.mp4 -vf scale={w}:{h}:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
shutil.rmtree(H); print('film', round(T, 2), {k: round(v, 2) for k, v in S.items()})
