import sys,os
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
S=dict(news=(2600,2600),arch=(2400,2900),label=(2400,1300),note=(2400,2300))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    for n in sys.argv[1:]:
        g=b.new_page(viewport=dict(width=S[n][0],height=S[n][1]));g.on('pageerror',lambda e:print(n,e));g.goto(f'file://{K}/tex/{n}.html');g.evaluate('document.fonts.ready.then(()=>1)');g.wait_for_timeout(300);g.screenshot(path=f'{K}/art/{n}-raw.png')
        if n=='arch':print(g.evaluate('JSON.stringify(PTS)'))
    b.close()
