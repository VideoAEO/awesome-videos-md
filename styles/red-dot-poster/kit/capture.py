# Render a move page to PNG frames: python3 capture.py <move> <seconds> <outdir> [frame,list]
# Run from the folder holding <move>.html. The page must define render(t) (t in seconds) and draw that moment exactly.
import sys, os, asyncio
from playwright.async_api import async_playwright
move, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
FPS = 30
async def main():
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files','--force-color-profile=srgb'])
        pg = await b.new_page(viewport={'width':720,'height':1280})
        await pg.goto('file://' + os.path.abspath(f'{move}.html'))
        await pg.evaluate('document.fonts.ready')
        await pg.evaluate('render(0)')
        await pg.evaluate('Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=r;i.onerror=r})))')
        await pg.evaluate('document.fonts.ready')
        await pg.evaluate('window.__stacks&&window.__stacks.forEach(s=>s.place())')
        n = int(round(dur * FPS))
        only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
        for i in range(n):
            if only and i not in only: continue
            await pg.evaluate(f'render({i / FPS})')
            await pg.screenshot(path=f'{out}/{i:04d}.png')
        await b.close()
asyncio.run(main())
