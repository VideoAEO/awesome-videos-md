"""Film the page frame by frame. python shoot.py <outdir> <first> <last> [step]   (run it several times side by side for speed)"""
import sys,os,json
from playwright.sync_api import sync_playwright
out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]) if len(sys.argv)>4 else 1; here=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb']); pg=br.new_page(viewport={'width':1280,'height':720}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'file://{here}/film.html'); pg.evaluate('p=>boot(p)',json.load(open(f'{here}/path.json'))[0])
    for f in range(a,b,st): pg.evaluate(f'render({f})'); pg.screenshot(path=f'{out}/{f:04d}.png')
    br.close()
