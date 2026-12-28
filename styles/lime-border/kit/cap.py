"""python3 cap.py <scene[,scene]> <outdir> [frame,list]: films the canvas to JPEG frames."""
import sys,os,base64
from playwright.sync_api import sync_playwright
sc,out=sys.argv[1].split(','),sys.argv[2]; only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+os.path.abspath(os.path.dirname(__file__))+'/film.html'); g.evaluate('document.fonts.ready')
    for s in sc:
        os.makedirs(f'{out}/{s}',exist_ok=True); n=g.evaluate(f'S.{s}.n')
        for f in range(n):
            if only and f not in only: continue
            open(f'{out}/{s}/{f:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f"shot('{s}',{f})").split(',')[1]))
