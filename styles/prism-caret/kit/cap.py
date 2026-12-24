# python3 cap.py <move> <outdir> [f1,f2,...]   1920x1080 JPEG frames, 180-degree shutter where the page's BLUR(t) says so
import sys,os,io,asyncio,numpy as np
from PIL import Image
from playwright.async_api import async_playwright
mv,out=sys.argv[1:3]; only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None; FPS=30; SUB=5
os.makedirs(out,exist_ok=True)
async def work(p,ids):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c=await b.new_context(viewport={'width':1280,'height':720},device_scale_factor=1.5); pg=await c.new_page()
    pg.on('pageerror',lambda e:print('ERR',mv,e)); pg.on('console',lambda m:m.type=='error' and print('CON',m.text[:300]))
    await pg.goto('file://'+os.path.abspath(f'{mv}.html')); await pg.evaluate('document.fonts.ready'); await pg.wait_for_function('window.READY!==false')
    cv=await pg.evaluate('typeof CANVAS!=="undefined"&&CANVAS')
    async def shot(t):
        await pg.evaluate(f'render({t})'); return await pg.screenshot(type='jpeg',quality=96)
    while ids:
        i=ids.pop(0); t=i/FPS; bl=await pg.evaluate(f'typeof BLUR!=="undefined"?+BLUR({t}):0')
        if not bl: open(f'{out}/{i:04d}.jpg','wb').write(await shot(t)); continue
        a=np.zeros((1080,1920,3),np.uint16)
        n=SUB if bl==1 else int(bl)
        for k in range(n): a+=np.asarray(Image.open(io.BytesIO(await shot(t+k/n*.5/FPS))))
        Image.fromarray((a//n).astype(np.uint8)).save(f'{out}/{i:04d}.jpg',quality=95)
    await b.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); pg=await b.new_page(); await pg.goto('file://'+os.path.abspath(f'{mv}.html')); dur=await pg.evaluate('DUR'); await b.close()
        n=int(round(dur*FPS)); ids=[i for i in range(n) if not only or i in only]; await asyncio.gather(*[work(p,ids) for _ in range(min(4,len(ids)))]); print(mv,n,'frames')
asyncio.run(main())
