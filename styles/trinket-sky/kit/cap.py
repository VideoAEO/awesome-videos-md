# python3 cap.py <outdir> [t,t,...]   film frames at 30 fps, 1920x1080 JPEG
import sys,os,asyncio,base64
from playwright.async_api import async_playwright
out=sys.argv[1];ts=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None;os.makedirs(out,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--disable-web-security','--force-color-profile=srgb'])
        async def work(k,n):
            pg=await b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('ERR',e));await pg.goto('file://'+os.path.abspath('film.html'));await pg.wait_for_function('window.ok',timeout=60000)
            L=ts or [i/30 for i in range(round(await pg.evaluate('DUR')*30))]
            for i in range(k,len(L),n):
                d=await pg.evaluate(f"(render({L[i]}),document.getElementById('c').toDataURL('image/jpeg',.95))");open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        n=4;await asyncio.gather(*[work(k,n) for k in range(n)]);await b.close()
asyncio.run(main())
