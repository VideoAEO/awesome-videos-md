# python3 assemble.py : joins frames/ into the hero, loops, posters, key frames and card files
import subprocess as sp,os,glob
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../frames';O=H+'/../out';os.makedirs(O+'/analysis',exist_ok=True);os.makedirs(O+'/card',exist_ok=True)
ORDER=['face1','split','night','open','wall','face2','rows','end']
fr=lambda n:sorted(glob.glob(f'{F}/{n}/*.jpg'))
def enc(L,out,w,crf,extra=()):
    t=out+'.txt';open(t,'w').write(''.join(f"file '{os.path.abspath(p)}'\nduration 0.0333333\n" for p in L))
    sp.run(['ffmpeg','-v','error','-y','-r','30','-f','concat','-safe','0','-i',t,'-vf',f'scale={w}:-2:flags=lanczos:out_color_matrix=bt709:out_range=tv','-r','30','-frames:v',str(len(L)),'-c:v','libx264','-crf',str(crf),'-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-an',*extra,out],check=True);os.remove(t)
def jpg(p,out,w,q=88):
    im=Image.open(p).convert('RGB');im.resize((w,round(w*16/9)),Image.LANCZOS).save(out,quality=q)
A=O+'/analysis/';hero=sum((fr(n) for n in ORDER),[])
jobs=[(hero,A+'hero.mp4',1080,22),(fr('split'),A+'split.mp4',540,23),(fr('night'),A+'night.mp4',540,23),(fr('open'),A+'open.mp4',540,23),(fr('wall'),A+'wall.mp4',540,23),(fr('rows'),A+'rows.mp4',540,23),(fr('face1')[-54:]+fr('split')[:48],A+'cut.mp4',540,23),
 (hero,O+'/card/video.mp4',720,24),(fr('face1')[:45]+fr('wall')[60:150],O+'/card/hover.mp4',270,26),(fr('face1')[:45]+fr('wall')[60:150],O+'/card/hover-hd.mp4',540,25)]
from concurrent.futures import ThreadPoolExecutor as T
with T(3) as e:list(e.map(lambda j:enc(*j),jobs))
P=lambda n,i:f'{F}/{n}/{i:04d}.jpg'
jpg(P('face1',0),A+'hero.jpg',1080)
for n,i in(('split',185),('night',150),('open',140),('wall',116),('rows',130)):jpg(P(n,i),A+n+'.jpg',540)
jpg(P('face1',60),A+'cut.jpg',540)
for k,(n,i) in enumerate([('face1',60),('open',140),('wall',180),('night',155),('split',185),('rows',130)],1):jpg(P(n,i),A+f'kf-0{k}.jpg',720)
print(len(hero)/30,'s')
