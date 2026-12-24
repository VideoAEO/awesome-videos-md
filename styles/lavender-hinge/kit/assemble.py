"""Loops, posters, key frames, card files and the joined film.  python3 assemble.py <composed frames dir> <sounds dir> <out dir>"""
import sys,os,subprocess,shutil
from PIL import Image
RAW,SND,OUT=sys.argv[1:4]; FPS=30; HALF=60/103.35/2*FPS                      # cuts sit on the music's half beats
A,C,E=OUT+'/analysis',OUT+'/card',OUT+'/examples'
for d in(A,C,E+'/keyframes',OUT+'/reference/frames'): os.makedirs(d,exist_ok=True)
CUT=[round(h*HALF) for h in(0,8,17,29,38,50,62,67)]; SEQ=['word','thin','unfold','lens','dive','pair','end']; ST=dict(zip(SEQ,CUT)); X=5       # X = frames the dive and the valley overlap
VST=ST['dive']+36-X
im=lambda n,f:Image.open(f'{RAW}/{n}/{f:04d}.jpg')
T='/tmp/film'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T); src={}
def frame(k):
    n=[s for s in SEQ if ST[s]<=k][-1]; f=k-ST[n]
    if n=='dive':
        v=k-VST
        if f>=36: return 'valley',v,None
        if v>=0: return 'dive',f,(v,(v+1)/(X+1))
    return n,f,None
for k in range(CUT[-1]):
    n,f,b=frame(k); p=f'{T}/{k:04d}.jpg'
    if b: Image.blend(im(n,f),im('valley',b[0]),b[1]).save(p,quality=95,subsampling=0)
    else: os.symlink(os.path.abspath(f'{RAW}/{n}/{f:04d}.jpg'),p)
CM='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv'
def sh(c): subprocess.run(c,shell=True,check=True)
def loop(name,a,b,poster):
    sh(f'ffmpeg -v error -y -framerate {FPS} -start_number {a} -i {T}/%04d.jpg -frames:v {b-a} -vf scale=960:540:flags=lanczos:out_range=tv:out_color_matrix=bt709,format=yuv420p {CM} -c:v libx264 -crf 22 -preset slow -movflags +faststart -an {A}/{name}.mp4'); Image.open(f'{T}/{a+poster:04d}.jpg').resize((960,540),1).save(f'{A}/{name}.jpg',quality=90)
P=dict(word=62,thin=70,unfold=92,lens=46,dive=88,pair=98)
for n in SEQ[:-1]: s=5 if n=='pair' else 0; loop(n,ST[n]+s,CUT[SEQ.index(n)+1],P[n]-s)          # the line-up loop skips its empty first frames
KF=[ST['word']+62,ST['unfold']+22,ST['unfold']+92,ST['lens']+46,VST+20,ST['pair']+98]
for i,k in enumerate(KF,1): Image.open(f'{T}/{k:04d}.jpg').resize((960,540),1).save(f'{A}/kf-{i:02d}.jpg',quality=90); Image.open(f'{T}/{k:04d}.jpg').resize((1280,720),1).save(f'{E}/keyframes/{i:02d}.jpg',quality=90)
for i,k in enumerate([ST['word']+44,ST['thin']+42,ST['unfold']+60,ST['dive']+20,VST+36,ST['pair']+14],1): Image.open(f'{T}/{k:04d}.jpg').resize((1280,720),1).save(f'{OUT}/reference/frames/{i:02d}.jpg',quality=90)
D=CUT[-1]/FPS; cue=[('swish',ST['thin']+10,-14),('open',ST['unfold']+50,-5),('latch',ST['unfold']+68,-17),('swish',ST['dive']+14,-12),('swish',ST['pair']+4,-13),('latch',ST['pair']+26,-21),('open',ST['pair']+54,-7)]
inp=f'-i {SND}/music.ogg '+' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue); fl=[f'[0:a]aresample=48000,volume=-3dB,atrim=0:{D:.3f}[m]']+[f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={c[2]}dB,adelay={int(c[1]/FPS*1000)}|{int(c[1]/FPS*1000)}[s{i}]' for i,c in enumerate(cue,1)]
fl.append('[m]'+''.join(f'[s{i}]' for i in range(1,len(cue)+1))+f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{D:.3f},afade=t=out:st={D-1.3:.2f}:d=1.3,loudnorm=I=-15:TP=-1.5:LRA=11[a]'); sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 {OUT}/mix.wav')
sh(f'ffmpeg -v error -y -framerate {FPS} -i {T}/%04d.jpg -i {OUT}/mix.wav -frames:v {CUT[-1]} -vf scale=1920:1080:out_range=tv:out_color_matrix=bt709,format=yuv420p {CM} -c:v libx264 -crf 20 -preset slow -x264-params aq-mode=3 -c:a aac -b:a 160k -movflags +faststart {A}/hero.mp4')
Image.open(f'{T}/{ST["word"]+62:04d}.jpg').resize((1280,720),1).save(A+'/hero.jpg',quality=90)
sh(f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:-2:flags=lanczos -c:v libx264 -crf 23 -preset slow -c:a copy -movflags +faststart {C}/video.mp4'); shutil.copy(C+'/video.mp4',E+'/preview.mp4')
h=ST['unfold']/FPS+.6
for w,f in((960,'hover-hd'),(480,'hover')): sh(f'ffmpeg -v error -y -ss {h} -t 4.4 -i {A}/hero.mp4 -vf scale={w}:-2:flags=lanczos -c:v libx264 -crf 25 -preset slow -an -movflags +faststart {C}/{f}.mp4')
sh(f'ffmpeg -v error -y -ss {h+.4} -t 3 -i {A}/hero.mp4 -vf "fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {E}/preview.gif')
k=Image.open(f'{T}/{ST["word"]+64:04d}.jpg')
for w,q,f in((1280,90,C+'/card-hd.jpg'),(480,88,C+'/card.jpg'),(1280,90,E+'/preview.jpg')): k.resize((w,w*9//16),1).save(f,quality=q)
print('film',round(D,2),{n:round(v/FPS,2) for n,v in ST.items()})
