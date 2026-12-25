# python3 cap.py <scene> <seconds> <outdir> [start:step]   1920x1080 JPEG frames, 24 fps; or  python3 cap.py sheet <out.jpg> scene:t,t,t scene:t
import sys,os,base64
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+here+'/index.html'); g.evaluate('READY().then(()=>1)')
    shot=lambda m,t:base64.b64decode(g.evaluate(f"(render('{m}',{t}),CV.toDataURL('image/jpeg',.95))").split(',')[1])
    if sys.argv[1]=='sheet':
        import io; from PIL import Image,ImageDraw
        I=[(m,float(t)) for a in sys.argv[3:] for m,ts in [a.split(':')] for t in ts.split(',')]
        cols=min(4,len(I)) if len(I)!=2 else 1; w=1920//cols; h=w*9//16; S=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
        for i,(m,t) in enumerate(I):
            im=Image.open(io.BytesIO(shot(m,t))).resize((w,h)); ImageDraw.Draw(im).text((4,2),f'{m} {t:.2f}',fill=(255,0,255)); S.paste(im,((i%cols)*w,i//cols*h))
        S.save(sys.argv[2],quality=90)
    else:
        m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
        s,st=map(int,sys.argv[4].split(':')) if len(sys.argv)>4 else (0,1)
        for i in range(s,round(d*24),st): open(f'{o}/{i:04d}.jpg','wb').write(shot(m,i/24))
    b.close()
