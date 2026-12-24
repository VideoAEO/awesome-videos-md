# stills or a frame range: python3 shot.py outdir t1,t2,...   |  python3 shot.py outdir range a b
import sys,os
from playwright.sync_api import sync_playwright
CH=os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','C:/Program Files/Google/Chrome/Application/chrome.exe') if os.path.exists(c)),None)
out=sys.argv[1];os.makedirs(out,exist_ok=True)
fr=range(int(sys.argv[3]),int(sys.argv[4])) if sys.argv[2]=='range' else [round(float(x)*30) for x in sys.argv[2].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    pg=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5 if sys.argv[2]=='range' else 1)
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file://'+os.path.abspath('scene.html'));pg.evaluate('document.fonts.load("500 20px DM Sans")')
    for i in fr:
        pg.evaluate(f'render({i/30})');pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=95)
    b.close()
