# python cap.py <face frames dir, or none> <room pictures dir> <out dir> all | <scene>[:frame,frame,...] ...     1920x1080 JPEG frames, 25 fps
# "all" films every scene. With no speaker, use "none": the two speaker scenes are left out.
import sys,os
from playwright.sync_api import sync_playwright
ALL='open words pics lines app near notice close'.split(); jobs=sys.argv[4:]
if jobs==['all']: jobs=ALL if sys.argv[1]!='none' else [m for m in ALL if m not in('open','near')]
face,room,out=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]),sys.argv[3]; H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files','--disable-web-security','--force-color-profile=srgb','--no-sandbox'])
    g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda e:print(e.text)); g.goto(f'file://{H}/page.html?face=file://{face}/&room=file://{room}/'); g.evaluate('INIT()')
    for a in jobs:
        m,_,l=a.partition(':'); os.makedirs(f'{out}/{m}',exist_ok=True)
        for i in ([int(x) for x in l.split(',')] if l else range(g.evaluate(f'count("{m}")'))):
            g.evaluate(f'draw("{m}",{i})'); g.screenshot(path=f'{out}/{m}/{i:04d}.jpg',type='jpeg',quality=95)
    b.close()
