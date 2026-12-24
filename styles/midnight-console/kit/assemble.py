"""Join the moves, encode a loop per move, mix music and effects.   python assemble.py <frames dir> <sounds dir> <out dir>"""
import sys,os,glob,subprocess as sp
F,S,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True); FPS=30
ORDER=['boot','xray','flight','heat','edges','close']
POSTER={'boot':45,'xray':40,'flight':70,'heat':42,'edges':145,'close':50}
n={m:len(glob.glob(f'{F}/{m}/*.png')) for m in ORDER}; st={}; t=0
for m in ORDER: st[m]=t; t+=n[m]/FPS
GAP=.80                                       # black before the reveal
reveal=st['edges']+GAP; cl=st['close']+GAP; total=t+GAP
print({k:round(v,2) for k,v in st.items()},'total',round(total,2))
def run(*a): sp.run(['ffmpeg','-v','error','-y',*a],check=True)
for m in ORDER:
    run('-framerate','30','-i',f'{F}/{m}/%04d.png','-vf','scale=960:540:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','23','-preset','slow','-movflags','+faststart',f'{O}/{m}.mp4')
    run('-i',f'{F}/{m}/{POSTER[m]:04d}.png','-vf','scale=960:-1:flags=lanczos','-q:v','3',f'{O}/{m}.jpg')
with open(f'{O}/list.txt','w') as f:
    for m in ORDER:
        if m=='edges':
            for _ in range(round(GAP*FPS)): f.write(f"file '{O}/black.png'\nduration {1/FPS}\n")
        for p in sorted(glob.glob(f'{F}/{m}/*.png')): f.write(f"file '{os.path.abspath(p)}'\nduration {1/FPS}\n")
run('-f','lavfi','-i','color=black:s=1280x720','-frames:v','1','-pix_fmt','rgb24',f'{O}/black.png')
run('-f','concat','-safe','0','-i',f'{O}/list.txt','-r','30','-vf','format=yuv420p','-c:v','libx264','-crf','16','-preset','medium',f'{O}/silent.mp4')
# sound: (file, start, length, gain dB)
E=[('typing',.75,1.1,5),('typing',2.66,.55,5),('typing',st['heat']+1.75,.5,2),('typing',reveal+3.9,.7,6),('typing',reveal+5.63,.8,6),('typing',cl+.4,1.1,5),('typing',cl+2.15,.95,5),('typing',cl+6.13,1.3,-4),
   ('rise',st['edges']-1.25,1.25,5),('boom',reveal,3,0),('boom',cl+5.33+.25,3,-6)]
black=cl+5.33
inp=['-i',f'{O}/silent.mp4','-i',f'{S}/music.ogg']; fc=[f"[1:a]atrim=0:{total},afade=t=in:d=0.6,volume='if(between(t,{st['edges']},{reveal}),0,if(between(t,{st['edges']-1.1},{reveal}),0.3,1))':eval=frame,afade=t=out:st={black-.05}:d=0.9[m]"]; mix='[m]'
for k,(f,a,l,g) in enumerate(E):
    inp+=['-i',f'{S}/{f}.ogg']; fc.append(f'[{k+2}:a]atrim=0:{l},afade=t=out:st={max(0,l-(.08 if f!="boom" else .5))}:d={.08 if f!="boom" else .5},volume={g}dB,adelay={int(max(0,a)*1000)}:all=1[e{k}]'); mix+=f'[e{k}]'
fc.append(f'{mix}amix=inputs={len(E)+1}:normalize=0,apad,atrim=0:{total}[a]')
run(*inp,'-filter_complex',';'.join(fc),'-map','[a]','-ar','48000',f'{O}/mix.wav')
run('-i',f'{O}/silent.mp4','-i',f'{O}/mix.wav','-af','loudnorm=I=-16:TP=-2:LRA=14','-ar','48000','-c:v','libx264','-crf','21','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{O}/hero.mp4')
