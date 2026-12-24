# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 30 fps
import sys,os
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(round(d*30))
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}),args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5)
    g.on('pageerror',lambda e:print('ERR',m,e)); g.on('console',lambda e:print('LOG',e.text))
    g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),f'{m}.html'))
    g.evaluate("Promise.all(['400 20px Ser','500 20px Ser','400 20px Sans','500 20px Sans','600 20px Sans'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>1)")
    g.evaluate("window.INIT&&INIT()")
    for i in only:
        g.evaluate(f'render({i/30});Promise.resolve(READY()).then(()=>1)'); g.screenshot(path=f'{o}/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
