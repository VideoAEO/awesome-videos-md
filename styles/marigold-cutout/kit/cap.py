# python3 cap.py <scene> <outdir> [frame,frame,...]   12 drawings a second, 1920x1080 JPEG
import sys,os,base64
from playwright.sync_api import sync_playwright
m,o=sys.argv[1:3];os.makedirs(o,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',m,e));g.on('console',lambda e:print(e.text) if e.type=='error' else 0)
    g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'moves/index.html?m='+m));g.evaluate('READY()')
    n=round(g.evaluate('DUR[M]')*12);F=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(n)
    for i in F:
        s=g.evaluate(f"render({(i+.01)/12}).then(()=>main.toDataURL('image/jpeg',.94))");open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(s.split(',')[1]))
    b.close()
