# python3 cap.py <move> <seconds> <outdir> [frame,list]   1920x1080 JPEG frames, 30 fps
# Example: python3 cap.py name 4.0 frames/name        or a quick look: python3 cap.py name 4.0 check 30,90
import sys, os
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__))
m, d, o = sys.argv[1], float(sys.argv[2]), sys.argv[3]; os.makedirs(o, exist_ok=True)
only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(round(d * 30))
chrome = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=['--allow-file-access-from-files', '--force-color-profile=srgb'])
    g = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1.5)
    g.on('pageerror', lambda e: print('ERR', m, e))
    g.goto('file://' + os.path.join(here, f'{m}.html'))
    g.evaluate("Promise.all([document.fonts.load('300 40px Outfit'),document.fonts.load('400 20px \"DM Mono\"'),document.fonts.load('500 20px \"DM Mono\"')]).then(()=>document.fonts.ready).then(()=>1)")
    g.evaluate("window.INIT&&INIT()")
    for i in only:
        g.evaluate(f'render({i/30});Promise.resolve(READY()).then(()=>1)')
        g.screenshot(path=f'{o}/{i:04d}.jpg', type='jpeg', quality=95)
    b.close()
