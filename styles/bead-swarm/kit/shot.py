# stills or a frame range: python3 shot.py outdir t1,t2,...   |  python3 shot.py outdir range a b   (frames, 24 a second)
import sys,os,base64
from playwright.sync_api import sync_playwright
CH=os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','C:/Program Files/Google/Chrome/Application/chrome.exe') if os.path.exists(c)),None)
out=sys.argv[1];os.makedirs(out,exist_ok=True)
fr=range(int(sys.argv[3]),int(sys.argv[4])) if sys.argv[2]=='range' else [round(float(x)*24) for x in sys.argv[2].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    pg=b.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file://'+os.path.abspath('scene.html')); pg.evaluate("Promise.all([200,300,400,500,600].map(w=>document.fonts.load(w+' 20px HK')))")
    for i in fr:
        d=pg.evaluate(f"render({i/24}).then(()=>cv.toDataURL('image/jpeg',.95))"); open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
