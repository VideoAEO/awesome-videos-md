"""Films the speaker intro. Run it from the kit folder, one level up.

    python3 intro/film.py footage my-clip.mp4   cuts your clip into frames, in footage/. Once per clip
    python3 intro/film.py still 1.0,5.9,7.5     pictures at those seconds, in stills/
    python3 intro/film.py                       out/intro.mp4

Your footage: one person talking to a camera that does not move, 16:9, one unbroken take.
"""
import base64, http.server, os, subprocess, sys, threading
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright

SECONDS, FPS, BLUR = 12.2, 50, 5
CHROME = os.environ.get('CHROME')  # a path to your own Chrome, if Playwright's is not installed
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def shoot(job):
    times, names = job
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=ARGS)
        page = b.new_page(viewport={'width': 1920, 'height': 1080})
        page.on('pageerror', lambda e: print('page error:', e))
        page.goto(f'http://127.0.0.1:{srv.server_port}/intro/page.html')
        page.wait_for_function('window.ready')
        page.evaluate('window.ready')
        for t, n in zip(times, names):
            open(n, 'wb').write(base64.b64decode(page.evaluate('([t,s,f])=>window.frame(t,s,f)', [t, BLUR, FPS])[23:]))
        b.close()
    srv.shutdown()


if __name__ == '__main__':
    a = sys.argv[1:] or ['film']
    if a[0] == 'footage':
        os.makedirs('footage', exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a[1], '-vf', 'fps=25,scale=1920:1080', '-q:v', '2', 'footage/%04d.jpg'], check=True)
    elif a[0] == 'still':
        os.makedirs('stills', exist_ok=True)
        ts = [float(x) for x in a[1].split(',')]
        shoot((ts, [f'stills/intro-{t:.2f}.jpg' for t in ts]))
    else:
        os.makedirs('frames/intro', exist_ok=True)
        os.makedirs('out', exist_ok=True)
        n, k = round(SECONDS * FPS), max(1, os.cpu_count() or 1)
        with ProcessPoolExecutor(k) as ex:
            list(ex.map(shoot, [([i / FPS for i in range(w, n, k)], [f'frames/intro/{i:04d}.jpg' for i in range(w, n, k)]) for w in range(k)]))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', 'frames/intro/%04d.jpg', '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-aq-mode', '3',
                        '-pix_fmt', 'yuv420p', '-vf', 'scale=in_range=pc:out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                        '-movflags', '+faststart', 'out/intro.mp4'], check=True)
        print('out/intro.mp4')
