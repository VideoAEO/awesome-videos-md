"""Films a scene and joins it with its sounds. Run it from this folder.

    python3 film.py still intro 0.3,1.1,2.6     pictures at those seconds, in stills/
    python3 film.py intro                        out/intro.mp4
    python3 film.py outro                        out/outro.mp4
    python3 film.py join                         out/preview.mp4, the intro then the outro

Add --silent to leave the sounds out, or --keep to join the frames you already have (after changing a sound).
"""
import base64, functools, http.server, json, os, subprocess, sys, threading
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright

PLAN = json.load(open('film.json'))
FPS, SUB = 60, PLAN.get('blur', 8)
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def shoot(job):
    scene, times, names = job
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS)
        page = b.new_page(viewport={'width': 1920, 'height': 1080})
        page.on('pageerror', lambda e: print('page error:', e))
        page.goto(f'http://127.0.0.1:{srv.server_port}/page.html')
        page.wait_for_function('window.ready', timeout=120000)
        page.evaluate('window.ready')
        for t, n in zip(times, names):
            d = page.evaluate('([n,t,s,f])=>window.frame(n,t,s,f)', [scene, t, SUB, FPS])
            open(n, 'wb').write(base64.b64decode(d[23:]))
        b.close()
    srv.shutdown()


def film(scene, silent):
    c = PLAN[scene]
    d = f'frames/{scene}'
    os.makedirs(d, exist_ok=True)
    os.makedirs('out', exist_ok=True)
    n, k = round(c['seconds'] * FPS), max(1, os.cpu_count() or 1)
    if '--keep' not in sys.argv:
      with ProcessPoolExecutor(k) as ex:
        list(ex.map(shoot, [(scene, [i / FPS for i in range(w, n, k)], [f'{d}/{i:04d}.jpg' for i in range(w, n, k)]) for w in range(k)]))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/%04d.jpg']
    s = [] if silent else c['sounds']
    if s:
        f = []
        for i, (snd, at, db) in enumerate(s):  # the files peak at -1 dB, so +1 makes db the real peak
            cmd += ['-i', f'../sounds/{snd}.wav']
            f.append(f'[{i + 1}:a]volume={db + 1}dB,adelay={int(at * 1000)}:all=1[a{i}]')
        f.append(''.join(f'[a{i}]' for i in range(len(s))) + f"amix=inputs={len(s)}:normalize=0,apad,atrim=0:{c['seconds']}[a]")
        cmd += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '256k']
    # a faint fixed noise, 10-bit colour conversion and aq-mode 3 stop soft gradients from showing rings after encoding
    fine = 'flags=bicubic+accurate_rnd+full_chroma_int'
    look = (f"format=gbrp,noise=alls={PLAN.get('noise', 7)},scale=in_range=pc:out_color_matrix=bt709:out_range=tv:{fine},format=yuv420p10le,"
            f"scale={fine}:sws_dither=ed,format=yuv420p")
    cmd += ['-t', str(c['seconds']), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-aq-mode', '3', '-pix_fmt', 'yuv420p',
            '-x264-params', 'chroma-qp-offset=-4', '-vf', look, '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
            '-movflags', '+faststart', f'out/{scene}.mp4']
    subprocess.run(cmd, check=True)
    print(f'out/{scene}.mp4')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    silent = '--silent' in sys.argv
    if a[0] == 'still':
        os.makedirs('stills', exist_ok=True)
        ts = [float(x) for x in a[2].split(',')]
        shoot((a[1], ts, [f'stills/{a[1]}-{t:.2f}.jpg' for t in ts]))
    elif a[0] == 'join':
        m = '[0:v][1:v]concat=n=2:v=1[v]' if silent else '[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/intro.mp4', '-i', 'out/outro.mp4', '-filter_complex', m, '-map', '[v]']
                       + ([] if silent else ['-map', '[a]', '-c:a', 'aac', '-b:a', '256k'])
                       + ['-c:v', 'libx264', '-crf', '18', '-aq-mode', '3', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'out/preview.mp4'], check=True)
        print('out/preview.mp4')
    else:
        film(a[0], silent)
