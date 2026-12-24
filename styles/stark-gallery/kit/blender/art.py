# Draws the flat art the Blender scenes use: four labels, the cat badge, a lime slice.  python3 art.py
import os
from playwright.sync_api import sync_playwright
import os; CH='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
F=dict(red=('FFD9C2','2B0A12','FF5A3C','RED CLAW'),green=('E9FF6B','0B3B22','3FD06B','GREEN HISS'),mango=('FFE45C','4A1500','FF9A1F','MANGO PURR'),pink=('FFC4E6','3A0838','FF4FA8','PINK POUNCE'))
LIME='''<body style="margin:0"><svg width="800" height="800" viewBox="-400 -400 800 800"><circle r="396" fill="#4FA81E"/><circle r="372" fill="#F4F9CF"/>%s<circle r="22" fill="#F4F9CF"/></svg>'''%''.join(f'<path transform="rotate({k*36})" d="M0 -34 L88 -304 Q92 -334 60 -338 Q0 -352 -60 -338 Q-92 -334 -88 -304Z" fill="#B9DE4A"/><g transform="rotate({k*36})" stroke="#D9F08A" stroke-width="5" opacity=".7"><path d="M0 -90V-320M-22 -140L-52 -318M22 -140L52 -318"/></g>' for k in range(10))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':2816,'height':1280})
    u='file://'+os.path.abspath('label.html')
    for k,(c,i,a,n) in F.items():
        g.goto(f'{u}?c={c}&i={i}&a={a}&n={n}'.replace(' ','%20')); g.evaluate("document.fonts.load('20px DG').then(()=>1)"); g.wait_for_timeout(150); g.screenshot(path=f'L-{k}.png')
    g.set_viewport_size({'width':800,'height':800}); g.set_content(LIME); g.screenshot(path='lime.png',omit_background=True); b.close()
