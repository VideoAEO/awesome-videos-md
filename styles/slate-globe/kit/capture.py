"""python3 capture.py <outdir> <first> <last> [step] : film.html frames to JPG, 30 fps"""
import sys,os,base64
from playwright.sync_api import sync_playwright
out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]) if len(sys.argv)>4 else 1; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    pg=br.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print(m.text))
    pg.goto('file://'+os.path.abspath('film.html')); pg.evaluate("Promise.all([document.fonts.load('400 20px JB'),document.fonts.load('700 20px JB'),document.fonts.load('800 20px JB'),window.ready])")
    for i in range(a,b,st):
        d=pg.evaluate(f"(render({i}/30),cv.toDataURL('image/jpeg',.96))"); open(f'{out}/{i:05d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    br.close()
