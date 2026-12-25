"""python3 cap.py <out dir> <move> [frame,frame,...]   films a move from film.html, 1920x1080, 25 fps. Run from the folder above kit/."""
import sys,os,base64,functools,threading,http.server
from playwright.sync_api import sync_playwright
o,m=sys.argv[1:3];os.makedirs(f'{o}/{m}',exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--force-color-profile=srgb']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto(f'http://127.0.0.1:{S.server_port}/kit/film.html');d=g.evaluate('moves()')[m]
    for i in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(round(d*25))):
        open(f'{o}/{m}/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate(f"frame('{m}',{i})").split(',')[1]))
    b.close()
