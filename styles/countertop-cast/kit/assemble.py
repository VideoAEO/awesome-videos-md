# Countertop Cast: subtitles, loops, posters, key frames, card files and the joined film.
# python3 assemble.py <frames dir> <out dir> [width height]     frames = <dir>/<shot>_<width>/%04d.png from film.py, 24 a second
import subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FR,OUT=sys.argv[1:3]; HERE=os.path.dirname(os.path.abspath(__file__)); W,H=(int(x) for x in (sys.argv[3:5] or (1280,720))); FPS=24; GAIN=-.5
ORDER=['open','talk','klass','train','pan','ring','end']
SUBS={'talk':[(.32,2.45,'One pan? I can do that on my own.'),(3.55,5.85,'One hand on grease. One hand on water.')],'klass':[(.08,1.5,'So. Who has two hands?')]}
POST=dict(open=88,talk=24,klass=66,train=10,pan=62,ring=80); KF=[('talk',40),('talk',110),('klass',45),('train',34),('pan',64),('ring',60)]
A,C,T=f'{OUT}/analysis',f'{OUT}/card','/tmp/ccjoin'
for x in (A,C,T): os.makedirs(x,exist_ok=True)
F=ImageFont.truetype(HERE+'/fonts/Baloo2-SemiBold.ttf',round(min(W,H)*.0583))
def sub(txt):                                   # white line with a soft shadow, drawn once, never moves
    s=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(s); w=d.textlength(txt,font=F); x,y=round((W-w)/2),round(H*.8806)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x,y+2),txt,font=F,fill=(20,12,6,255),stroke_width=5,stroke_fill=(20,12,6,170)); sh=sh.filter(ImageFilter.GaussianBlur(5))
    sh.alpha_composite(sh); d.text((x,y),txt,font=F,fill=(255,255,255,255)); sh.alpha_composite(s); return sh
sh=lambda c:subprocess.run(c,shell=True,check=True)
n=0; at={}
for f in os.listdir(T): os.remove(f'{T}/{f}')
for s in ORDER:
    at[s]=n; S=[(a,b,sub(t)) for a,b,t in SUBS.get(s,[])]
    for i,p in enumerate(sorted(x for x in os.listdir(f'{FR}/{s}_{W}') if x[4:]=='.png')):
        im=Image.open(f'{FR}/{s}_{W}/{p}').convert('RGB'); t=i/FPS
        for a,b,o in S:
            if a<=t<b: im.paste(o,(0,0),o)
        im.save(f'{T}/{n:05d}.jpg',quality=96,subsampling=0); n+=1
at['z']=n; L=n/FPS; L_=ORDER+['z']; X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart'; TV='out_range=tv:out_color_matrix=bt709'; CL='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv'
fr=lambda s,i:f'{T}/{at[s]+i:05d}.jpg'
for s,k in POST.items():
    m=at[L_[L_.index(s)+1]]-at[s]
    sh(f'ffmpeg -v error -y -framerate 24 -start_number {at[s]} -i {T}/%05d.jpg -frames:v {m} -vf scale=960:540:flags=lanczos:{TV} -crf 23 {X} {CL} -an {A}/{s}.mp4')
    sh(f'ffmpeg -v error -y -i {fr(s,k)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/{s}.jpg')
for i,(s,k) in enumerate(KF,1): sh(f'ffmpeg -v error -y -i {fr(s,k)} -vf scale=960:540:flags=lanczos -q:v 3 {A}/kf-{i:02d}.jpg')
# the first two bars (4 s at 120 beats a minute) play twice, so the tune opens up exactly when everybody grabs on
D=at['ring']/FPS-20
AF=f"[1:a]atrim=0:4,asetpts=N/SR/TB[p];[2:a]asetpts=N/SR/TB[q];[p][q]concat=n=2:v=0:a=1,adelay={D*1000:.0f}:all=1,atrim=0:{L:.3f},volume={GAIN}dB,afade=t=out:st={L-1.4:.2f}:d=1.4,aresample=48000[a]"
sh(f'ffmpeg -v error -y -framerate 24 -i {T}/%05d.jpg -i {HERE}/music.ogg -i {HERE}/music.ogg -filter_complex "[0:v]scale={TV}[v];{AF}" -map "[v]" -map "[a]" -t {L:.3f} -crf 22 {X} {CL} -c:a aac -b:a 160k {A}/hero.mp4')
sh(f'cp {A}/hero.mp4 {C}/video.mp4; cp {fr("open",0)} {A}/hero.jpg')
# card picture, hover clip and GIF all open on Nub's face
sh(f'ffmpeg -v error -y -i {fr("talk",24)} -q:v 2 {C}/card-hd.jpg'); sh(f'ffmpeg -v error -y -i {fr("talk",24)} -vf scale=480:270:flags=lanczos -q:v 3 {C}/card.jpg')
for w,h,k in ((960,540,'hover-hd'),(480,270,'hover')): sh(f'ffmpeg -v error -y -framerate 24 -start_number {at["talk"]} -i {T}/%05d.jpg -frames:v 144 -vf scale={w}:{h}:flags=lanczos:{TV} -crf 24 {X} {CL} -an {C}/{k}.mp4')
sh(f'ffmpeg -v error -y -ss {at["talk"]/FPS:.3f} -t 7 -i {A}/hero.mp4 -vf "fps=12,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" {C}/preview.gif')
print('hero %.2f s'%L,{k:round(v/FPS,2) for k,v in at.items()})
