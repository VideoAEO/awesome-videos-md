# python3 cap.py <out dir> all|f0,f1,...  [worker k/n]   frames as JPEG
import sys,os,base64
from playwright.sync_api import sync_playwright
out,sel=sys.argv[1:3]; k,n=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/')); H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--no-sandbox']); g=b.new_page()
    g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'file://{H}/index.html'); T=g.evaluate('INIT()')
    if k==0 and sel!='all': print(T,g.evaluate('({m:MATCH,b50:B50,r2:reads(1),r10:reads(9),r50:reads(49),r60:reads(59),r80:reads(79),r90:reads(89),r99:reads(98),r100:reads(99),sum:REAL.reduce((a,b)=>a+b),book:BOOK.length,hope:HOPE[0],guess:GUESS[0]})'))
    for i in (range(k,T,n) if sel=='all' else [int(float(x)*30) for x in sel.split(',')][k::n]):
        f=f'{out}/{i:05d}.jpg'
        if sel=='all' and os.path.exists(f): continue
        open(f,'wb').write(base64.b64decode(g.evaluate(f'(draw({i}),cv.toDataURL("image/jpeg",.94))').split(',')[1]))
    b.close()
