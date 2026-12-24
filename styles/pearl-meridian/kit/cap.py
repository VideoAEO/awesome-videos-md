# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 30 fps
import sys, os
from playwright.sync_api import sync_playwright
m, d, o = sys.argv[1], float(sys.argv[2]), sys.argv[3]; os.makedirs(o, exist_ok=True)
only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(round(d*30))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--allow-file-access-from-files', '--force-color-profile=srgb', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 1920, 'height': 1080})
    g.on('pageerror', lambda e: print('ERR', m, e)); g.on('console', lambda e: print('LOG', e.text))
    g.goto('file://'+os.path.abspath(f'{m}.html'))
    g.evaluate("Promise.all(['400 20px Hg','400 20px Sr','400 20px Mn'].map(w=>document.fonts.load(w))).then(()=>1)")
    g.evaluate("Promise.resolve(READY()).then(()=>1)")
    for i in only:
        g.evaluate(f'render({i/30})'); g.screenshot(path=f'{o}/{i:04d}.jpg', type='jpeg', quality=94)
    b.close()
