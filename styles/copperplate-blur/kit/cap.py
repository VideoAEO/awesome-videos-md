# python3 cap.py <outdir> [t,t,..|a-b]  JPEG frames, 30 fps, 4 browsers side by side
import sys,os,asyncio,base64
from playwright.async_api import async_playwright
out=sys.argv[1];a=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        async def work(k,n):
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--no-sandbox','--disable-web-security'])
            g=await b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:k or print(m.text))
            await g.goto('file://'+os.path.abspath('film.html'));await g.evaluate('ready');D=await g.evaluate('DUR')
            if '-' in a: s,e=[round(float(v)*30) for v in a.split('-')];F=[(i,i/30) for i in range(s,e)]
            elif a: F=[(round(float(v)*30),float(v)) for v in a.split(',')]
            else: F=[(i,i/30) for i in range(round(D*30))]
            if not k: print('DUR',D,len(F))
            for i,t in F[k::n]:
                d=await g.evaluate(f"render({t}),c.toDataURL('image/jpeg',.95)");open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d[23:]))
            await b.close()
        await asyncio.gather(*[work(k,4) for k in range(4)])
asyncio.run(main())
