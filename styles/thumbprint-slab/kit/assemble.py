"""Joins the drawings into loops, key frames, the hero film and the card files. python3 assemble.py <drawings folder> <out folder> <music.flac>"""
import glob,os,shutil,subprocess,sys
F,O,MUS=sys.argv[1:4]; A=O+'/analysis'; C=O+'/card'; os.makedirs(A,exist_ok=True); os.makedirs(C,exist_ok=True); W=O+'/_w'; shutil.rmtree(W,ignore_errors=True); os.makedirs(W)
ORDER=['sip','dive','pile','split','seats','night','crash','end']; X='-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart'.split()
def ff(*a): subprocess.run(['ffmpeg','-y','-v','error',*map(str,a)],check=True)
fr={n:sorted(glob.glob(f'{F}/{n}/*.jpg')) for n in ORDER}; print({n:len(v) for n,v in fr.items()})
def lst(name,files):
    p=f'{W}/{name}.txt'; open(p,'w').write(''.join(f"file '{os.path.abspath(f)}'\nduration {1/12:.6f}\n" for f in files)+f"file '{os.path.abspath(files[-1])}'\n"); return p
def enc(name,files,out,size,crf): ff('-f','concat','-safe',0,'-i',lst(name,files),'-frames:v',len(files)*2,'-vf',f'fps=24,scale={size}:flags=lanczos',*X,'-crf',crf,'-an',out)
LOOPS={'sip':fr['sip']+fr['dive'],'pile':fr['pile'],'split':fr['split'],'seats':fr['seats'],'night':fr['night'],'crash':fr['crash']}
POST={'sip':42,'pile':44,'split':34,'seats':58,'night':24,'crash':40}
for n,fs in LOOPS.items():
    enc(n,fs,f'{A}/{n}.mp4','960:540',23); ff('-i',fs[POST[n]],'-vf','scale=960:540:flags=lanczos','-q:v',3,f'{A}/{n}.jpg')
for i,(n,k) in enumerate((('sip',44),('pile',40),('split',38),('seats',56),('crash',38),('night',30)),1): ff('-i',fr[n][k],'-vf','scale=960:540:flags=lanczos','-q:v',3,f'{A}/kf-{i:02d}.jpg')
allf=[f for n in ORDER for f in fr[n]]; T=len(allf)/12; print('seconds',T)
enc('hero',allf,f'{W}/hero.mp4','1920:1080',22)
af=f'atrim=0:{T:.3f},afade=t=in:d=0.3,afade=t=out:st={T-1.6:.3f}:d=1.6,loudnorm=I=-24:TP=-3:LRA=11,aresample=48000'
ff('-i',f'{W}/hero.mp4','-i',MUS,'-filter:a',af,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{T:.3f}','-movflags','+faststart',f'{A}/hero.mp4')
ff('-i',fr['sip'][0],'-vf','scale=1920:1080:flags=lanczos','-q:v',3,f'{A}/hero.jpg')
# card files: Moss's face first
face=fr['sip'][36:]+fr['dive']; hov=fr['sip'][10:]+fr['dive']
ff('-i',fr['sip'][44],'-vf','scale=480:270:flags=lanczos','-q:v',3,f'{C}/card.jpg'); ff('-i',fr['sip'][44],'-vf','scale=1280:720:flags=lanczos','-q:v',3,f'{C}/card-hd.jpg')
enc('hov',hov,f'{C}/hover.mp4','480:270',25); enc('hovhd',hov,f'{C}/hover-hd.mp4','960:540',24)
ff('-i',f'{A}/hero.mp4','-vf','scale=1280:720:flags=lanczos',*X,'-crf',23,'-c:a','copy',f'{C}/video.mp4')
ff('-f','concat','-safe',0,'-i',lst('gif',fr['sip'][20:]+fr['dive']+fr['pile'][:44]),'-vf','fps=12,scale=480:270:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4',f'{C}/preview.gif')
shutil.rmtree(W)
