# Loops, posters, key frames, card files and the joined film. python3 assemble.py <films dir> <music.ogg> <out dir>
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
F,MU,O=sys.argv[1:4];A,C=O+'/analysis',O+'/card';os.makedirs(A,exist_ok=True);os.makedirs(C,exist_ok=True)
sh=lambda c:subprocess.run(c,shell=True,check=True)
ORDER=['grow','flood','fill','drop','lid','beam','end'];dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
S={};t=0
for m in ORDER:S[m]=t;t+=dur(f'{F}/{m}.mp4')
open('/tmp/bc-list','w').write(''.join(f"file '{os.path.abspath(F)}/{m}.mp4'\n" for m in ORDER))
X='-c:v libx264 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart'
MUS=f'-af "volume=0.5dB,alimiter=limit=0.8:level=0,afade=t=in:d=0.3,afade=t=out:st={t-1.8}:d=1.8" -c:a aac -b:a 160k -t {t}'
sh(f'ffmpeg -v error -y -f concat -safe 0 -i /tmp/bc-list -ss 1.0 -i {MU} -map 0:v -map 1:a {X} -crf 21 {MUS} {A}/hero.mp4')
J=[];still=lambda m,s,w,o:f'ffmpeg -v error -y -ss {s} -i {F}/{m}.mp4 -frames:v 1 -vf "scale={w}:-2:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:out_color_matrix=bt601:out_range=pc" -pix_fmt yuvj420p -q:v 2 {o}'
for m,s in dict(grow=3.4,flood=3.7,fill=2.2,drop=4.0,lid=2.2,beam=2.95).items():
    J+=[f'ffmpeg -v error -y -i {F}/{m}.mp4 -vf scale=960:540:flags=lanczos+accurate_rnd+full_chroma_int {X} -crf 22 -an {A}/{m}.mp4',still(m,s,960,f'{A}/{m}.jpg')]
for i,(m,s) in enumerate([('grow',1.9),('drop',1.3),('flood',4.05),('fill',2.6),('beam',6.6),('end',3.6)],1):J.append(still(m,s,1280,f'{A}/kf-{i:02d}.jpg'))
J+=[still('drop',4.0,1920,f'{A}/hero.jpg'),still('drop',4.0,1280,f'{C}/card-hd.jpg'),still('drop',4.0,480,f'{C}/card.jpg'),f'ffmpeg -v error -y -i {A}/hero.mp4 -vf scale=1280:720:flags=lanczos+accurate_rnd+full_chroma_int {X} -crf 22 -c:a copy {C}/video.mp4']
# hover clip and gif start on his face
sel=f'-ss {S["drop"]+.3} -t 8.6 -i {A}/hero.mp4 -an'
J+=[f'ffmpeg -v error -y {sel} -vf scale={w}:-2:flags=lanczos+accurate_rnd+full_chroma_int {X} -crf 23 {C}/{n}.mp4' for w,n in((960,'hover-hd'),(480,'hover'))]
J.append(f'ffmpeg -v error -y {sel} -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none" {C}/preview.gif')
with ThreadPoolExecutor(3) as x:list(x.map(sh,J))
print('hero',round(t,2),{k:round(v,2) for k,v in S.items()})
