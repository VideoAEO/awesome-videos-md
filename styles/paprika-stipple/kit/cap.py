# python3 cap.py <scene> <start> <end> <outdir> [every_nth]   one JPEG per drawing (12 a second)
import sys,os,base64
from playwright.sync_api import sync_playwright
s,a,b,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];st=int(sys.argv[5]) if len(sys.argv)>5 else 1;os.makedirs(o,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb']);g=br.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',s,e))
    g.goto('file://'+os.path.dirname(os.path.abspath(__file__))+'/scenes.html');g.evaluate('READY()')
    for i in range(round(a*12),round(b*12),st):
        d=g.evaluate(f"render({(i+.01)/12},'{s}').then(()=>main.toDataURL('image/jpeg',.95))");open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    br.close()
