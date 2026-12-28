"""Film the scenes. python3 cap.py <outdir> [scene[:frame,frame,...]] ...   (no scene = all of them)"""
import sys, os, base64, asyncio, threading, functools, http.server
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__))); out=os.path.abspath(sys.argv[1]); args=sys.argv[2:]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--force-color-profile=srgb'])
        async def page():
            pg=await b.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); await pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); await pg.evaluate('init()'); return pg
        first=await page(); dur=await first.evaluate('DUR'); jobs=[]
        for a in args or list(dur):
            n,_,f=a.partition(':'); fr=[int(x) for x in f.split(',')] if f else range(round(dur[n]*30)); os.makedirs(f'{out}/{n}',exist_ok=True); jobs+=[(n,i) for i in fr]
        N=min(4,len(jobs)); pages=[first]+[await page() for _ in range(N-1)]
        async def run(k):
            for n,i in jobs[k::N]:
                d=await pages[k].evaluate(f'shot("{n}",{i})'); open(f'{out}/{n}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        await asyncio.gather(*[run(k) for k in range(N)]); await b.close()
asyncio.run(main())
