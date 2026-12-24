# python3 cap.py <move> <seconds> <outdir> [frame,list]  -> 1920x1080 JPEG frames at 30 fps, read straight from the canvas
import sys, os, base64
from playwright.sync_api import sync_playwright
m, d, o = sys.argv[1], float(sys.argv[2]), sys.argv[3]; os.makedirs(o, exist_ok=True)
only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(round(d * 30))
here = os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    b = p.chromium.launch(executable_path=exe, args=['--allow-file-access-from-files', '--force-color-profile=srgb'])
    pg = b.new_page(viewport={'width': 960, 'height': 540})
    pg.on('pageerror', lambda e: print('ERR', m, e))
    pg.goto('file://' + os.path.join(here, f'{m}.html'))
    pg.evaluate("document.fonts.load('400 20px Inter').then(()=>document.fonts.load('600 20px Inter')).then(()=>document.fonts.ready).then(()=>1)")
    for i in only:
        u = pg.evaluate(f"render({i/30}); document.querySelector('canvas').toDataURL('image/jpeg',0.93)")
        open(f'{o}/{i:04d}.jpg', 'wb').write(base64.b64decode(u.split(',', 1)[1]))
    b.close()
