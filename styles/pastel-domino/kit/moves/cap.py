# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 30 fps
import sys,os
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(round(d*30))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5)
    g.on('pageerror',lambda e:print('ERR',m,e)); g.on('console',lambda c:print(m,c.text) if c.type=='error' else 0)
    g.goto('file://'+os.path.abspath(f'{m}.html'))
    g.evaluate("Promise.all([document.fonts.load('700 20px Fr'),document.fonts.load('600 20px Ins'),document.fonts.load('600 20px Cav'),document.fonts.ready]).then(()=>1)")
    g.wait_for_function("window.GO===1")
    for i in only:
        g.evaluate(f'render({i/30});Promise.resolve(READY()).then(()=>1)'); g.screenshot(path=f'{o}/{i:04d}.jpg',type='jpeg',quality=95)
    b.close()
