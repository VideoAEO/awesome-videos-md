# python3 cap.py <move> <seconds> <outdir> [frame,list]   films <move>.html at 1920x1080, 24 fps
import sys,os,base64,shutil
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(o,exist_ok=True);n=round(d*24)
F=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(n)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',m,e));g.on('console',lambda e:print(m,e.text))
    g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),m+'.html'));g.evaluate('READY()');ones=g.evaluate("typeof ONES!='undefined'&&ONES")
    for i in F:
        f=f'{o}/{i:04d}.jpg'
        if i%2 and not ones and len(sys.argv)<=4: shutil.copy(f'{o}/{i-1:04d}.jpg',f);continue
        s=g.evaluate(f"(render({i}/24),main.toDataURL('image/jpeg',.95))");open(f,'wb').write(base64.b64decode(s.split(',')[1]))
    b.close()
