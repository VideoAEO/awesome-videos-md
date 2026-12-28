"""Films the page and makes the clips. Run it from this folder, after prep.py.

    python3 film.py still intro 1.0,2.1,3.4     pictures at those seconds, in stills/
    python3 film.py intro                       out/intro.mp4
    python3 film.py outro                       out/outro.mp4
"""
import http.server, json, os, subprocess, sys, threading
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright

PLAN = json.load(open('film.json'))
FPS = PLAN['fps']
CHROME = os.environ.get('CHROME')  # a path to your own Chrome, if Playwright's is not installed


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def shoot(job):
    part, times, names = job
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--hide-scrollbars'])
        page = b.new_page(viewport={'width': 1920, 'height': 1080})
        page.on('pageerror', lambda e: print('page error:', e))
        page.goto(f'http://127.0.0.1:{srv.server_port}/page.html')
        page.evaluate('window.ready')
        for t, n in zip(times, names):
            page.evaluate('([p,t])=>frame(p,t)', [part, t])
            page.screenshot(path=n, type='jpeg', quality=94)
        b.close()
    srv.shutdown()


def film(part):
    d, n, k = f'frames/{part}', round(PLAN[part]['seconds'] * FPS), max(1, os.cpu_count() or 1)
    os.makedirs(d, exist_ok=True)
    os.makedirs('out', exist_ok=True)
    with ProcessPoolExecutor(k) as ex:
        list(ex.map(shoot, [(part, [i / FPS for i in range(w, n, k)], [f'{d}/{i:04d}.jpg' for i in range(w, n, k)]) for w in range(k)]))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/%04d.jpg', '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-aq-mode', '3',
                    '-pix_fmt', 'yuv420p', '-vf', 'scale=in_range=pc:out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-movflags', '+faststart', f'out/{part}.mp4'], check=True)
    print(f'out/{part}.mp4')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'still':
        os.makedirs('stills', exist_ok=True)
        ts = [float(x) for x in a[2].split(',')]
        shoot((a[1], ts, [f'stills/{a[1]}-{t:.2f}.jpg' for t in ts]))
    else:
        film(a[0])
