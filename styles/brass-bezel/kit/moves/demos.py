# python3 demos.py name w h secs outdir [t,t]  : renders one 3D demo to 30 fps JPEG frames
import sys,os,base64
from playwright.sync_api import sync_playwright
jobs=[a.split(',') for a in sys.argv[1:]]   # name,w,h,secs|@t,outdir
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--force-color-profile=srgb'])
    g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:m.type=='error' and print('LOG',m.text[:300]))
    g.goto('http://127.0.0.1:8099/demos.html'); g.wait_for_function('window.READY',timeout=15000)
    for n,w,h,s,o in jobs:
        os.makedirs(o,exist_ok=True)
        fr=[round(float(s[1:])*30)] if s[0]=='@' else range(round(float(s)*30))
        for i in fr: open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f'draw("{n}",{i/30},{w},{h})')))
    b.close()
