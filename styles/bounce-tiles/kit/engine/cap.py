# python3 cap.py <move> <outdir> [frames comma list | start:end seconds]
# Serves this folder over http (ES modules), renders bt.html#move with WebGL (SwiftShader), 30 fps PNGs.
import sys, os, asyncio, threading, http.server, functools, socketserver
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
move, out = sys.argv[1], sys.argv[2]
sel = sys.argv[3] if len(sys.argv) > 3 else None
FPS = 30
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(Q, directory=HERE))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main():
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome',
            args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--force-color-profile=srgb'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        msgs = []
        pg.on('console', lambda m: msgs.append(m.text))
        pg.on('pageerror', lambda e: msgs.append('ERR ' + str(e)))
        await pg.goto(f'http://127.0.0.1:{port}/bt.html#{move}')
        try:
            await pg.wait_for_function('window.READY === true', timeout=60000)
        except Exception:
            print('\n'.join(msgs)); raise
        await pg.evaluate('document.fonts.ready')
        dur = await pg.evaluate('window.DUR')
        n = int(round(dur * FPS))
        frames = range(n)
        if sel and ':' in sel:
            a, z = [float(x) for x in sel.split(':')]; frames = range(int(a * FPS), min(n, int(z * FPS)))
        elif sel:
            frames = [int(x) for x in sel.split(',')]
        for i in frames:
            await pg.evaluate(f'render({i / FPS})')
            await pg.screenshot(path=f'{out}/{i:04d}.png')
        if msgs: print('\n'.join(msgs[:10]))
        await b.close()
asyncio.run(main())
