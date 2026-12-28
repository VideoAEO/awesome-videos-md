# python3 cap.py <page> <seconds> <outdir> [frame,list | a:b]   1920x1080 JPEG frames at 24 fps from <page>.html
import sys,os,base64
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(o,exist_ok=True);n=round(d*24);F=range(n)
if len(sys.argv)>4:
    a=sys.argv[4];F=range(*[int(x) for x in a.split(':')]) if ':' in a else [int(x) for x in a.split(',')]
page,_,q=m.partition('?')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',m,e))
    g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),page+'.html')+('?'+q if q else ''));g.evaluate('READY()')
    for i in F:
        if i>=n:break
        s=g.evaluate(f"render({i/24}).then(()=>main.toDataURL('image/jpeg',.95))");open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(s.split(',')[1]))
    b.close()
