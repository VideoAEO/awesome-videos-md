# python3 cap.py <move|film> <outdir> [t,t,...]  : 1920x1080 JPEG frames at 30 fps (4 pages in parallel)
import sys,os,asyncio
from playwright.async_api import async_playwright
mv,out=sys.argv[1:3];ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
u='file://'+os.path.abspath('pp.html')+('' if mv=='film' else '?m='+mv)
async def main():
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
        async def work(k,n):
            pg=await b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('ERR',e));await pg.goto(u,wait_until='networkidle')
            await pg.evaluate('Promise.all([...document.fonts].map(f=>f.load()))')
            D=await pg.evaluate('DUR');L=ts or [i/30 for i in range(round(D*30))]
            if k==0: print(mv,D)
            blk=(len(L)+n-1)//n
            for i in range(k*blk,min(len(L),(k+1)*blk)):
                await pg.evaluate(f'render({L[i]}),Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))');await pg.screenshot(path=f'{out}/{i:04d}.jpg',quality=95,type='jpeg')
        n=1 if ts else 4
        await asyncio.gather(*[work(k,n) for k in range(n)]);await b.close()
asyncio.run(main())
