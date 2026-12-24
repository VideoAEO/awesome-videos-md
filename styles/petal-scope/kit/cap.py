# SIZE=1920x1080 changes the size (default 1280x720). CHROME=/path/to/chrome if Chrome is not found.
# python3 cap.py <move> <seconds> <outdir> [every N | f1,f2,...]  JPEG frames at 30 fps from headless Chrome (software WebGL)
import sys, os, asyncio, base64
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
PX, PY = os.environ.get('SIZE', '1280x720').split('x'); move, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]; sel = sys.argv[4] if len(sys.argv) > 4 else '1'
async def main():
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': os.environ['CHROME']} if 'CHROME' in os.environ else {'channel': 'chrome'}), args=['--allow-file-access-from-files', '--force-color-profile=srgb', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        pg = await b.new_page(); pg.on('pageerror', lambda e: print('ERR', e)); await pg.goto(f'file://{HERE}/moves/{move}.html?w={PX}&h={PY}')
        await pg.evaluate('document.fonts.load(\'430 54px "Source Serif 4"\')')
        for i in ([int(x) for x in sel.split(',')] if ',' in sel else range(0, round(dur * 30), int(sel))):
            d = await pg.evaluate(f'render({i / 30})'); open(f'{out}/{i:04d}.jpg', 'wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(main())
