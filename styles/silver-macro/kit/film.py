# python film.py <scene> <outdir> [frame,list]    1920x1080 JPEG frames at 30 fps, one exact frame at a time
import sys,os,base64
from playwright.sync_api import sync_playwright
s,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); CH='/usr/bin/google-chrome'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH if os.path.exists(CH) else None,args=['--allow-file-access-from-files','--force-color-profile=srgb']); g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+os.path.abspath('film.html')); g.evaluate("Promise.all(['O2','O6','O7','JB'].map(f=>document.fonts.load('40px '+f))).then(()=>1)")
    g.evaluate(f"window.ROOT='{os.environ.get('ROOT','r')}'")
    fr=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(g.evaluate(f"LEN['{s}']"))
    for i in fr: open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f"render('{s}',{i})").split(',')[1]))
    b.close()
