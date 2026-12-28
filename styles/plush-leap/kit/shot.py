"""draws lists of canvas states to files: shot.run([(kind,params,path),...])"""
import sys,json,base64,os
from playwright.sync_api import sync_playwright
def run(jobs,png=True):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); pg=b.new_page(); pg.goto('file://'+os.path.abspath('screens.html'))
        pg.evaluate("Promise.all(['900 20px Nun','800 20px Nun','italic 1000 20px Nun'].map(f=>document.fonts.load(f)))")
        for k,q,path in jobs:
            d=pg.evaluate("([k,q,m])=>{draw(k,q);return cv.toDataURL(m,.95)}",[k,q,'image/png' if path.endswith('png') else 'image/jpeg']); open(path,'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
