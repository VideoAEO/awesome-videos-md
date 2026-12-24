# Film a scene of film.html frame by frame: python cap.py <scene> <outdir> [workers] [t1,t2,... (stills only)]
import sys,os,asyncio
from playwright.async_api import async_playwright
m,out=sys.argv[1:3]; W=int(sys.argv[3]) if len(sys.argv)>3 else 3; only=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
async def main():
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--allow-file-access-from-files','--force-color-profile=srgb','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        async def work(k):
            c=await b.new_context(viewport={'width':1280,'height':720},device_scale_factor=1.5); pg=await c.new_page(); pg.on('console',lambda x:print('LOG',x.text) if x.type=='error' else None); pg.on('pageerror',lambda e:print('ERR',e))
            await pg.goto('file://'+os.path.abspath('film.html')+'?m='+m); await pg.wait_for_function('window.ready'); d=await pg.evaluate('dur')
            ts=[(int(round(t*30)),t) for t in only] if only else [(i,i/30) for i in range(int(round(d*30)))]
            for i,t in ts[k::W]:
                if not only and os.path.exists(f'{out}/{i:04d}.jpg'): continue
                await pg.evaluate(f'render({t+1e-4})'); await pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=96)
        await asyncio.gather(*[work(k) for k in range(W)]); await b.close()
asyncio.run(main())
