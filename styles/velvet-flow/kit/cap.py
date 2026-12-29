# python3 cap.py <out dir> <scene>[:frame,frame,...] ...     1080x1920 JPEG frames, 25 fps
import sys,os,base64
from playwright.sync_api import sync_playwright
out=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--no-sandbox'])
    g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'file://{H}/index.html'); g.evaluate('INIT()')
    if os.environ.get('NOFACE'): g.evaluate('SHOWFACE=false;CARD=['+os.environ['NOFACE']+']')   # NOFACE="middle y,zoom": chart only, for a card picture
    for a in sys.argv[2:]:
        m,_,l=a.partition(':'); os.makedirs(f'{out}/{m}',exist_ok=True)
        for i in ([int(x) for x in l.split(',')] if l else range(g.evaluate(f'count("{m}")'))):
            open(f'{out}/{m}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f'(draw("{m}",{i}),cv.toDataURL("image/jpeg",.95))').split(',')[1]))
    b.close()
