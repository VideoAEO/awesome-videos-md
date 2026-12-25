# python3 cap.py <move> <outdir> [t,t,...]   1920x1080 JPEG frames, 30 fps (serve this folder on 127.0.0.1:8099 first)
import sys,os,base64
from playwright.sync_api import sync_playwright
m,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1280,'height':720}); g.on('pageerror',lambda e:print('ERR',m,e))
    g.goto(f'http://127.0.0.1:8099/{m}.html'); d=g.evaluate('INIT()')
    fr=[round(float(x)*30) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(round(d*30))
    for i in fr: open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f'shot({i/30})')))
    b.close()
