# python3 cap.py <out dir> <scene>[:frame,frame,...] ...     1080x1920 JPEG frames, 25 fps
import sys,os,base64
from playwright.sync_api import sync_playwright
out=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None); g.goto(f'file://{H}/index.html'); g.evaluate('INIT()')
    for a in sys.argv[2:]:
        m,_,l=a.partition(':'); os.makedirs(f'{out}/{m}',exist_ok=True)
        if '-' in l: x,y=l.split('-'); L=range(int(x),min(int(y),g.evaluate(f'count("{m}")')))
        else: L=[int(x) for x in l.split(',')] if l else range(g.evaluate(f'count("{m}")'))
        for i in L: open(f'{out}/{m}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f'(draw("{m}",{i}),cv.toDataURL("image/jpeg",.95))').split(',')[1]))
    b.close()
