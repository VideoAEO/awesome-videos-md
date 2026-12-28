"""Joins the rendered frames with the sky, the title and the music.
python assemble.py scene <name> out.mp4 | hero <outdir> | still <name> <frame> out.jpg"""
import sys,os,math,subprocess,json
import numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/work'; sys.path.insert(0,H)
import shot
FPS=30; BEAT=60/148          # one music beat; the scenes are written on this grid
ORDER=[('bench',10),('beads',6),('packs',10),('bars',10),('pair',10),('lawn',8),('dance',13)]   # beats per scene
TWOS={'bench','pair','dance'}; SKY={'beads','packs','bars','pair','lawn'}
HERO=False                   # the film starts the dance on count 4 and holds its last pose; the loop runs counts 0 to 8
cl=lambda x:max(0,min(1,x)); ss=lambda x:cl(x)**2*(3-2*cl(x))
def ob(u): u=cl(u)-1; return 1+2.7*u**3+1.7*u*u
def frames(name): c=0; return next(round((sum(b for _,b in ORDER[:i])+n)*BEAT*FPS)-round(sum(b for _,b in ORDER[:i])*BEAT*FPS) for i,(k,n) in enumerate(ORDER) if k==name)
def src(name,i):
    if name=='dance': i=int(((min(i/FPS/BEAT,11.2)+4)%8 if HERO else i/FPS/BEAT%8)*BEAT*FPS+1e-6)
    return i//2*2 if name in TWOS else i
def sky(name,i):
    t=i/FPS; q=dict(t=t,x=-18*t,y=0,z=1,hy=0,sp=1)
    if name=='beads': q.update(y=-ss((t-1.7)/.7)*260)
    if name=='packs': w=ss((t-.2)/3.4); q.update(x=-120*w-10*t,y=-150*w,hy=-60*w)
    if name=='bars': w=ss((t-.2)/2.8); q.update(x=-260*w-8*t,y=230*w,hy=60*w)
    if name=='pair': q.update(x=60-10*t)
    if name=='lawn': w=ss((t-1.76)/.55); q.update(x=-8*t,y=140*w,hy=-250+150*w,sp=.95)
    return q
def title(i,n):
    t=i/FPS+(0 if HERO else 9); return dict(a=[ob((t-.02)/.30),ob((t-.22)/.30)],o=[cl(t/.08+.25),cl((t-.20)/.08)],b=ss((t-.42)/.22))
def layers(name,idx):
    d=f'{W}/lay/{name}'; os.makedirs(d,exist_ok=True); n=frames(name)
    J=[('sky',sky(name,i),f'{d}/{i:04d}.jpg') for i in idx] if name in SKY else [('title',title(i,n),f'{d}/{i:04d}.png') for i in idx] if name=='dance' else []
    J=[j for j in J if not os.path.exists(j[2])]
    if J: shot.run(J)
def comp(name,i):
    f=Image.open(f'{W}/r/{name}/{src(name,i):04d}.png'); f.load()
    if name=='bench': return f.convert('RGB')
    if name in SKY: b=Image.open(f'{W}/lay/{name}/{i:04d}.jpg').convert('RGB')
    else: b=Image.new('RGB',(1280,720),'#27B2F6'); t=Image.open(f'{W}/lay/dance/{i:04d}.png').convert('RGBA'); b.paste(t,(0,0),t)
    f=f.convert('RGBA')
    if name=='dance':            # Pim stands on the right, the title on the left
        a=np.array(f); r=np.clip(np.arange(1280)/260,0,1); r=r*r*(3-2*r); a[...,3]=(a[...,3]*r).astype('u1'); f=Image.fromarray(a); b.paste(f,(334,0),f); return b
    b.paste(f,(0,0),f); return b
def enc(path,size,crf,audio=None,dur=None):
    a=['-ss',str(audio[1]),'-i',audio[0]] if audio else []
    c=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-']+a+['-vf',f'scale={size[0]}:{size[1]}:flags=lanczos','-c:v','libx264','-crf',str(crf),'-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart']
    c+=['-af',f'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=out:st={dur-.9}:d=0.9','-ar','48000','-c:a','aac','-b:a','160k','-shortest'] if audio else ['-an']
    return subprocess.Popen(c+[path],stdin=subprocess.PIPE)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still': layers(sys.argv[2],[int(sys.argv[3])]); comp(sys.argv[2],int(sys.argv[3])).save(sys.argv[4],quality=93)
    if m=='scene':
        k=sys.argv[2]; n=round(8*BEAT*FPS) if k=='dance' else 67 if k=='beads' else frames(k); off=0; layers(k,range(n)); p=enc(sys.argv[3],(960,540),23)
        for i in range(n): p.stdin.write(comp(k,i).tobytes())
        p.stdin.close(); p.wait()
    if m=='hero':
        HERO=True; import shutil; shutil.rmtree(f'{W}/lay/dance',ignore_errors=True)
        o=sys.argv[2]; N=sum(frames(k) for k,_ in ORDER); p=enc(f'{o}/hero.mp4',(1280,720),20,(sys.argv[3],float(sys.argv[4])),N/FPS)
        for k,_ in ORDER:
            layers(k,range(frames(k)))
            for i in range(frames(k)): p.stdin.write(comp(k,i).tobytes())
        p.stdin.close(); p.wait(); print(N,N/FPS)
