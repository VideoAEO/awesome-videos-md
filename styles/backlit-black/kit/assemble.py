"""Encodes one loop per move, then joins them all into one silent film.  python3 assemble.py <frames dir> <out dir>"""
import sys,os,subprocess,shutil,tempfile
RAW,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True)
ORDER=['ring','beat','wall','glide','answer','close']
def enc(pat,out,w,h,crf):
    # aq-mode 3 keeps the soft light on black free of banding
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',pat,'-vf',f'scale={w}:{h}:flags=lanczos:out_range=tv:out_color_matrix=bt709,format=yuv420p',
      '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-crf',str(crf),
      '-x264-params','aq-mode=3:aq-strength=1.1:deblock=-1,-1','-preset','slow','-movflags','+faststart','-an',out],check=True)
tmp=tempfile.mkdtemp(); k=0
for m in ORDER:
    if not os.path.isdir(f'{RAW}/{m}'): print('skipped, no frames:',m); continue
    fs=sorted(f for f in os.listdir(f'{RAW}/{m}') if f.endswith('.jpg')); print(m,'starts at',round(k/30,2),'s')
    enc(f'{RAW}/{m}/%04d.jpg',f'{OUT}/{m}.mp4',960,540,23)
    for f in fs: shutil.copy(f'{RAW}/{m}/{f}',f'{tmp}/{k:04d}.jpg'); k+=1
enc(tmp+'/%04d.jpg',OUT+'/film.mp4',1920,1080,22); shutil.rmtree(tmp); print('film.mp4',round(k/30,2),'s')
