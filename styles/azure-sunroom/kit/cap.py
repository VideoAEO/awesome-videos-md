# python3 cap.py <outdir> <first> <last> [frame,list]   film frames at 1920x1080, 30 a second
import sys,os
from playwright.sync_api import sync_playwright
o=sys.argv[1]; os.makedirs(o,exist_ok=True); fr=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(int(sys.argv[2]),int(sys.argv[3]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.html'))
    g.evaluate("Promise.all([400,500,600].map(w=>document.fonts.load(w+' 20px F'))).then(()=>1)")
    for i in fr:
        g.evaluate(f'render({i/30});READY().then(()=>1)'); g.screenshot(path=f'{o}/{i:04d}.jpg',type='jpeg',quality=94)
    b.close()
