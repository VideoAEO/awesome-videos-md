# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 30 fps
import sys, os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
m, d, o = sys.argv[1], float(sys.argv[2]), sys.argv[3]; os.makedirs(o, exist_ok=True)
only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(round(d * 30))
CHROME = '/usr/bin/google-chrome'
with sync_playwright() as p:
    kw = dict(args=['--allow-file-access-from-files', '--force-color-profile=srgb'])
    if os.path.exists(CHROME): kw['executable_path'] = CHROME
    b = p.chromium.launch(**kw)
    g = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1.5)
    g.on('pageerror', lambda e: print('ERR', m, e))
    g.goto('file://' + os.path.join(HERE, f'{m}.html'))
    g.evaluate("Promise.all(['400 20px Gs','600 20px Gs','400 20px Nr','italic 400 20px Nr'].map(w=>document.fonts.load(w))).then(()=>document.fonts.ready).then(()=>1)")
    g.evaluate("window.INIT&&INIT()")
    for i in only:
        g.evaluate(f'render({i/30});Promise.resolve(window.READY?READY():1).then(()=>1)')
        g.screenshot(path=f'{o}/{i:04d}.jpg', type='jpeg', quality=93)
    b.close()
