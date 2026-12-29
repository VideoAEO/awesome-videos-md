# python3 cap.py <outdir> <first> <last> [step]   films frames of film.html in Chrome
import sys,os,asyncio,base64
from playwright.async_api import async_playwright
out=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]) if len(sys.argv)>4 else 1
async def main():
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
        pg=await br.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); await pg.goto('file://'+os.path.abspath('film.html')); await pg.evaluate('boot()')
        for f in range(a,b,st):
            d=await pg.evaluate(f"render({f}).then(()=>document.getElementById('c').toDataURL('image/jpeg',.95))"); open(f'{out}/{f:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        await br.close()
asyncio.run(main())
