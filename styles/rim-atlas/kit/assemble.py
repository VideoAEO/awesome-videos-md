# Joins the picture, adds the music, and cuts one loop per move. python3 assemble.py <music> [loops]
import sys,subprocess,os,glob
import numpy as np
from PIL import Image
import film
OUT='../out/'; A=OUT+'analysis/'; C=OUT+'card/'
for d in(A,C): os.makedirs(d,exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg','-y','-v','error',*map(str,a)],check=True)
def small(src,dst,crf=23): ff('-i',src,'-vf','scale=960:540:flags=lanczos','-an','-c:v','libx264','-crf',crf,'-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',dst)
def loop(name,fn,dur,poster):
    keep=film.frame; film.frame=fn; film.write(OUT+name+'.mp4',[i/film.FPS for i in range(round(dur*film.FPS))],14); film.frame=keep; small(OUT+name+'.mp4',A+name+'.mp4'); Image.fromarray(film.finish(fn(poster),0)).resize((960,540),Image.LANCZOS).save(A+name+'.jpg',quality=88)
def ink(t):
    seq=['rings','chalk','crystal','wash','glass']; i=min(int(t/.7),4); return film.shot(seq[i],t-i*.7,.7,'Every',92,(-.2,.2))
def roll(t):
    # out and back, so the loop has no jump
    r=np.cos(2*np.pi*t/4)*.4; b,f=film.plate('mosaic'); F=film.warp(f,r,1.0+.02*(.5-.5*np.cos(2*np.pi*t/4))); o=film.warp(b); return o*(1-np.clip(F[...,3:],0,1))+F[...,:3]
if __name__=='__main__':
    mus=sys.argv[1]; parts=sorted(glob.glob(OUT+'part*.mp4')); open(OUT+'p.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts)); ff('-f','concat','-safe','0','-i',OUT+'p.txt','-c','copy',OUT+'film.mp4')
    ff('-i',OUT+'film.mp4','-i',mus,'-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',A+'hero.mp4')
    Image.fromarray(film.finish(film.frame(5.4),0)).save(A+'hero.jpg',quality=88)
    F=film.frame
    if len(sys.argv)>2:
        loop('match',lambda t:F(1.7+t),3.41,1.2); loop('roll',roll,4,1.0); loop('word',lambda t:F(5.11+t),3.80,1.5); loop('ink',ink,3.5,.3); loop('ramp',lambda t:F(11.16+t),film.END-11.16-.001,.8); loop('close',lambda t:F(film.END+t),6.37,3.2)
        for i,t in enumerate([1.0,3.2,5.4,8.0,film.T0+12*film.M+.1,film.END+3.2]): Image.fromarray(film.finish(F(t),0)).save(A+f'kf-0{i+1}.jpg',quality=88)
