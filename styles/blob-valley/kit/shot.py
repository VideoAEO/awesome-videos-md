"""python3 shot.py SCENE times|all out  [scale]   films the page by stepping its clock, as JPEG frames"""
import sys,os
from playwright.sync_api import sync_playwright
sc,ts,out=sys.argv[1:4]; k=float(sys.argv[4]) if len(sys.argv)>4 else 1; os.makedirs(out,exist_ok=True)
lo,hi=[int(v) for v in os.environ.get('RANGE','0,99999').split(',')]
part=[int(v) for v in os.environ.get('PART','0/1').split('/')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb']); pg=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=k)
    pg.on('pageerror',lambda e:print('ERR',e)); pg.goto('file://'+os.path.abspath('film.html')+('' if sc=='film' else '?s='+sc)); pg.evaluate("document.fonts.load('500 40px Inter')")
    pg.reload(); pg.evaluate('document.fonts.ready'); d=pg.evaluate('DUR')
    fr=[(i,i/30) for i in range(round(d*30))] if ts=='all' else [(i,float(v)) for i,v in enumerate(ts.split(','))]
    for i,t in fr:
        if i%part[1]!=part[0] or not lo<=i<hi: continue
        pg.evaluate(f'render({t})'); pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=95)
    b.close()
