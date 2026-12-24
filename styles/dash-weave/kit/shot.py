"""python3 shot.py <times|all> <outdir>   films film.html by stepping its clock, as JPEG frames. PART=0/2 films every second frame."""
import sys,os,base64
from playwright.sync_api import sync_playwright
ts,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); part=[int(v) for v in os.environ.get('PART','0/1').split('/')]; lo,hi=[int(v) for v in os.environ.get('RANGE','0,99999').split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.on('pageerror',lambda e:print('ERR',e)); pg.goto('file://'+os.path.abspath('film.html')); pg.evaluate('ready.then(()=>1)')
    fr=[(i,i/30) for i in range(round(pg.evaluate('DUR')*30))] if ts=='all' else [(i,float(v)) for i,v in enumerate(ts.split(','))]
    for i,t in fr:
        if i%part[1]!=part[0] or not lo<=i<hi: continue
        d=pg.evaluate(f"(render({t}),c.canvas.toDataURL('image/jpeg',.95))"); open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
