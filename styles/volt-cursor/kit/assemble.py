"""Turns the filmed frames into the loops, the joined film, key frames, card files and repo examples.
python3 assemble.py <frames> <music file> <out folder>"""
import subprocess as sp,sys,os,shutil
F,M,O=sys.argv[1:4]; B=60/128.95; ff=['ffmpeg','-v','error','-y']

# ---- edit this block for your own film (seconds) ----
DROP=5.584            # the first cut to the canvas: the drums come in here
MOVES={'tag':(0,3.1,1.25),'slots':(7.445,10.702,3.0),'wire':(10.702,13.028,1.9),'alarm':(14.889,18.147,1.35),'fan':(18.147,22.334,2.1),'slab':(24.195,28.848,1.6)}   # start, end, poster (seconds after start)
KF=[1.25,7.2,10.5,4.9,25.7,30.9]; REF=[1.0,8.6,11.7,16.3,20.0,24.5]; HERO=25.7
# -----------------------------------------------------
LEN=len([f for f in os.listdir(F) if f.endswith('.jpg')])/30
for d in ('analysis','card','repo/examples/keyframes','repo/reference/frames'): os.makedirs(f'{O}/{d}',exist_ok=True)
fr=lambda t:f'{F}/{round(t*30):04d}.jpg'
def run(L):
    P=[sp.Popen(ff+a) for a in L]
    for p in P: assert p.wait()==0
enc=lambda crf:['-c:v','libx264','-crf',str(crf),'-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart']
CV='scale=%d:-2:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p'
seq=lambda a,z:['-framerate','30','-start_number',str(round(a*30)),'-i',f'{F}/%04d.jpg','-frames:v',str(round(z*30)-round(a*30))]
run([seq(a,z)+['-an','-vf',CV%960]+enc(23)+[f'{O}/analysis/{m}.mp4'] for m,(a,z,_) in MOVES.items()])
J=[(MOVES[m][0]+MOVES[m][2],f'{O}/analysis/{m}.jpg',960) for m in MOVES]
J+=[(t,f'{O}/analysis/kf-0{i}.jpg',960) for i,t in enumerate(KF,1)]+[(t,f'{O}/repo/examples/keyframes/0{i}.jpg',1280) for i,t in enumerate(KF,1)]+[(t,f'{O}/repo/reference/frames/0{i}.jpg',1280) for i,t in enumerate(REF,1)]
J+=[(HERO,f'{O}/analysis/hero.jpg',1280),(HERO,f'{O}/card/card-hd.jpg',1280),(HERO,f'{O}/card/card.jpg',480),(HERO,f'{O}/repo/examples/preview.jpg',1280)]
run([['-i',fr(t),'-vf',f'scale={w}:-2:flags=lanczos','-q:v','3',p] for t,p,w in J])
# music: its big entry sits on the first cut to the canvas
S=(0 if M.endswith('music.ogg') else 24.226)+5.584-DROP   # sounds/music.ogg starts 24.226 s into the track
af=f'atrim={S}:{S+LEN},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={LEN-1.2}:d=1.2'
def gain():
    r=sp.run(['ffmpeg','-hide_banner','-i',M,'-af',af+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]
    v=lambda k:float(r.split(k)[1].split()[0]); return v('I:'),v('Peak:')
I,P=gain(); G=-15-I; print('source',I,P,'gain',round(G,1)); lim=f',volume={G}dB,aresample=192000,alimiter=limit=0.79:level=false:attack=3:release=60,aresample=48000'
os.makedirs(f'{O}/repo/sounds',exist_ok=True)
run([['-i',M,'-af',af+lim,f'{O}/mix.wav']])
if not M.endswith('music.ogg'): run([['-ss','24.226','-t','75','-i',M,'-c:a','libvorbis','-q:a','5',f'{O}/repo/sounds/music.ogg']])
run([['-framerate','30','-i',f'{F}/%04d.jpg','-i',f'{O}/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p']+enc(18)+['-c:a','aac','-b:a','192k','-shortest',f'{O}/film.mp4'],
 ['-framerate','30','-i',f'{F}/%04d.jpg','-i',f'{O}/mix.wav','-vf',CV%1280]+enc(20)+['-c:a','aac','-b:a','192k','-shortest',f'{O}/analysis/hero.mp4']])
H=f'{O}/analysis/hero.mp4'
run([['-ss','7.445','-t','5.58','-i',H,'-an','-vf',f'scale={w}:-2:flags=lanczos']+enc(24)+[f'{O}/card/{n}.mp4'] for w,n in((960,'hover-hd'),(480,'hover'))]
 +[['-ss','7.445','-t','5.58','-i',H,'-an','-vf','fps=10,scale=420:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none',f'{O}/repo/examples/preview.gif']])
shutil.copyfile(H,f'{O}/card/video.mp4'); shutil.copyfile(H,f'{O}/repo/examples/preview.mp4')
