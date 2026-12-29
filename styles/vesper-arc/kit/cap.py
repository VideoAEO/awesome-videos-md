# python3 cap.py <out dir> <start frame> <end frame> [step]   or   cap.py <out dir> at 1.5 9 12.2 ...     1920x1080 JPEG frames, 30 fps
import sys,os,base64,shutil
from playwright.sync_api import sync_playwright
o=sys.argv[1];os.makedirs(o,exist_ok=True);H=os.path.dirname(os.path.abspath(__file__))
a=sys.argv[2:];F=[round(float(v)*30) for v in a[1:]] if a[0]=='at' else range(int(a[0]),int(a[1]),int(a[2]) if len(a)>2 else 1)
CH=next((c for c in(os.environ.get('CHROME'),shutil.which('google-chrome'),shutil.which('chromium'),'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome') if c and os.path.exists(c)),None)   # None = Playwright's own Chromium
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--no-sandbox','--allow-file-access-from-files','--force-color-profile=srgb','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file://{H}/index.html');r=g.evaluate('INIT()')
    if F[0]<2 or a[0]=='at':print('hub, person:',r)
    for i in F:
        f=f'{o}/{i:05d}.jpg'
        if os.path.exists(f) and a[0]!='at':continue
        d=g.evaluate(f'(frame({i}/30),cv.toDataURL("image/jpeg",.95))');open(f,'wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
