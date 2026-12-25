# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 25 fps
import sys,os,base64
from playwright.sync_api import sync_playwright
m,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(round(d*25))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',m,e))
    g.goto('file://'+os.path.abspath(f'{m}.html'))
    for i in only:
        u=g.evaluate(f"render({i/25});READY().then(()=>CV.toDataURL('image/jpeg',.95))")
        open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    b.close()
