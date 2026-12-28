# python3 cap.py <move> <seconds> <outdir> [frame,list | a:b]   1920x1080 JPEG frames, 60 fps
import sys,os,base64
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
N=round(d*60); s=sys.argv[4] if len(sys.argv)>4 else f'0:{N}'
only=range(*[int(x) for x in s.split(':')]) if ':' in s else [int(x) for x in s.split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',m,e))
    g.goto('file://'+os.path.abspath(f'{m}.html')); g.evaluate('READY()')
    for i in only:
        u=g.evaluate(f"render({i/60});CV.toDataURL('image/jpeg',.95)")
        open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    b.close()
