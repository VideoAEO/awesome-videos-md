import sys,asyncio,base64,json,subprocess,os
# snap.py page.html out_dir t1,t2,...   (or  a:b:fps)
from playwright.sync_api import sync_playwright
pg,out,ts=sys.argv[1:4];os.makedirs(out,exist_ok=True)
if ':' in ts:
    a,b,f=map(float,ts.split(':'));T=[a+i/f for i in range(round((b-a)*f))]
else:T=[float(x) for x in ts.split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text))
    u,_,h=pg.partition('#');g.goto('file://'+os.path.abspath(u)+('#'+h if h else ''))
    for i,t in enumerate(T):
        d=g.evaluate("t=>{render(t);return cv.toDataURL('image/jpeg',.96)}",t)
        open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
