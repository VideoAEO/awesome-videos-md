# python3 cap.py <outdir> <start_s> <end_s> [step_frames]   writes 1920x1080 jpg frames of the film, 30 fps
import sys,os,base64,shutil
from playwright.sync_api import sync_playwright
o,a,z=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;os.makedirs(o,exist_ok=True)
CH=shutil.which('google-chrome') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--force-color-profile=srgb','--font-render-hinting=none']);g=b.new_page()
    g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.html'))
    g.evaluate("Promise.all(['20px Hub','20px Tag','20px Mark'].map(w=>document.fonts.load(w))).then(()=>1)")
    T=g.evaluate('TOTAL');z=min(z,T)
    if a==0 and st>1: print(T,g.evaluate('STARTS'))
    for i in range(round(a*30),round(z*30),st):
        d=g.evaluate(f'go({i/30})'); open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
