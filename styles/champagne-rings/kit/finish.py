"""Joins the rendered shots into the film: white flash, words, a touch of grain, music.
python3 finish.py <frames folder> <music.ogg> <fonts folder> <out folder>"""
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
FR,MUSIC,FONT,OUT=sys.argv[1:5]; FPS,W,H=30,1280,544
ORDER=['collar','edge','rack','first','floaty','swap','white','end']; N=dict(collar=78,edge=57,rack=66,first=108,floaty=87,swap=108,white=102,end=66)
def font(size,wt): return ImageFont.truetype(f'{FONT}/Manrope-{wt}.ttf',size*2)
def ease(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def words(items):                                  # drawn at 2x so small type stays crisp
    im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im)
    for txt,x,y,size,wt,track,anchor in items:
        f=font(size,wt); ws=[f.getlength(c)+track*2 for c in txt]; tot=sum(ws)-track*2; px=x*2-(tot/2 if anchor=='m' else 0)
        for c,w in zip(txt,ws): d.text((px,y*2),c,font=f,fill=255,anchor='ls'); px+=w
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
NAME=words([('Odrell',92,140,46,600,-.6,'l')]); LINE=words([('Pocket recorder, in two finishes',94,172,17,500,0,'l')])
CARD=words([('Odrell',640,280,64,600,-1,'m')]); CARD2=words([('Say it once.',640,318,20,500,.1,'m')])
INK=np.array([22,18,15],np.float32); GREY=np.array([112,104,97],np.float32)
def put(im,mask,col,a): m=(mask*a)[...,None]; return im*(1-m)+col*m
PAPER=(236+14*np.clip(np.linspace(0,1.6,W)[None]-np.linspace(.5,0,H)[:,None],0,1))[...,None].astype(np.float32)*np.ones(3,np.float32)
rng=np.random.default_rng(3); GR=[rng.normal(0,1.5,(H,W,1)).astype(np.float32) for _ in range(12)]
def frame(s,f):
    t=f/FPS
    if s=='end': im=np.full((H,W,3),250,np.float32); im=put(im,CARD,INK,1); return put(im,CARD2,GREY,ease((t-.25)/.4))
    im=Image.open(f'{FR}/{s}/{f:04d}.png')
    if im.mode=='RGBA': im=np.asarray(im,np.float32); a=im[...,3:]/255; im=im[...,:3]*a+PAPER*(1-a)
    else: im=np.asarray(im.convert('RGB'),np.float32)
    if s=='swap' and 1.415<=t<1.683:                 # the picture turns inside out for eight frames
        g=im.mean(2,keepdims=True)/255; im=255*(1-.42*g**.8)*np.array([1,.975,.94],np.float32)+im*.04
    if s=='white':
        im=put(im,NAME,INK,ease((t-1.3)/.45)); im=put(im,LINE,GREY,ease((t-1.55)/.45))
    else: im=im+GR[f%12]
    return im
def enc(path,crf,scale=None,audio=None,secs=None):
    c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']
    if audio: c+=['-i',audio,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-shortest','-af',f'volume=0.8,afade=t=in:d=0.25,afade=t=out:st={secs-1.9}:d=1.8,loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000']
    if scale: c+=['-vf',f'scale={scale}:flags=lanczos']
    return subprocess.Popen(c+['-c:v','libx264','-crf',str(crf),'-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',path],stdin=subprocess.PIPE)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); tot=sum(N.values()); film=enc(f'{OUT}/hero.mp4',18,None,MUSIC,tot/FPS)
    for s in ORDER:
        loop=enc(f'{OUT}/{s}.mp4',21,'960:408') if s!='end' else None
        for f in range(N[s]):
            b=np.clip(frame(s,f)+.5,0,255).astype(np.uint8).tobytes(); film.stdin.write(b)
            if loop: loop.stdin.write(b)
        if loop: loop.stdin.close(); loop.wait()
    film.stdin.close(); film.wait(); print('film',tot/FPS,'s')
