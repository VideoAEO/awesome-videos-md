# Vellum Desk: join the move frames into loops, the hero film (with sound) and key frames.
# python3 assemble.py <frames dir with one folder per move> <sounds dir> <out dir>
import sys, os, subprocess, glob
import numpy as np
from PIL import Image
FR, SND, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
FPS = 30
MOVES = ['ask', 'status', 'jobs', 'connect', 'answer', 'verbs', 'close']
LOOPS = ['ask', 'status', 'jobs', 'connect', 'answer', 'verbs']
POSTER = {'ask': 130, 'status': 50, 'jobs': 95, 'connect': 115, 'answer': 120, 'verbs': 60}
HERO = ['verbs', 'ask', 'status', 'jobs', 'connect', 'answer', 'close']   # our own order
FADE = {('verbs', 'ask'): 9, ('jobs', 'connect'): 9, ('connect', 'answer'): 9, ('answer', 'close'): 9}
# sound cues per move, seconds from the move's start: (file, t, gain dB)
CUES = {'ask': [('pop', .02, -22), ('click', 4.3, -8)],
        'status': [],
        'jobs': [('tick', .15, -9), ('tick', .51, -9), ('tick', .87, -9), ('done', 3.25, -15)],
        'connect': [('click', 1.42, -8), ('done', 1.7, -14), ('pop', 2.45, -18), ('pop', 2.9, -20)],
        'answer': [('tick', 1.75, -9), ('tick', 1.91, -10), ('tick', 2.07, -11), ('done', 3.45, -14)],
        'verbs': [('tick', 1.5, -19), ('tick', 3.0, -15), ('tick', 4.5, -15)],
        'close': [('pop', 1.5, -17)]}

def frames(m): return sorted(glob.glob(f'{FR}/{m}/*.jpg'))


def write_video(paths, out, crf, w, h, xf=None, audio=None):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-']
    if audio: cmd += ['-i', audio, '-c:a', 'aac', '-b:a', '160k', '-shortest']
    cmd += ['-c:v', 'libx264', '-crf', str(crf), '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart']
    if not audio: cmd += ['-an']
    p = subprocess.Popen(cmd + [out], stdin=subprocess.PIPE)
    for item in paths:
        if isinstance(item, tuple):
            a, b, k = item
            A = np.asarray(Image.open(a).convert('RGB').resize((w, h), Image.LANCZOS), np.uint16)
            B = np.asarray(Image.open(b).convert('RGB').resize((w, h), Image.LANCZOS), np.uint16)
            fr = ((A * (256 - k) + B * k) >> 8).astype(np.uint8)
        else:
            fr = np.asarray(Image.open(item).convert('RGB').resize((w, h), Image.LANCZOS))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

# loops + posters
for m in LOOPS:
    f = frames(m)
    write_video(f, f'{OUT}/{m}.mp4', 23, 960, 540)
    Image.open(f[POSTER[m]]).convert('RGB').resize((960, 540), Image.LANCZOS).save(f'{OUT}/{m}.jpg', quality=88)
# key frames
for i, (m, k) in enumerate([('ask', 125), ('jobs', 95), ('answer', 125), ('connect', 112), ('verbs', 60), ('close', 100)], 1):
    Image.open(frames(m)[k]).convert('RGB').resize((960, 540), Image.LANCZOS).save(f'{OUT}/kf-{i:02d}.jpg', quality=88)

# hero
seq, starts, t = [], {}, 0
for i, m in enumerate(HERO):
    f = frames(m)
    n = FADE.get((HERO[i - 1], m), 0) if i else 0
    if n:  # blend the last n frames of the previous move with the first n of this one
        prev = seq[-n:]; del seq[-n:]
        for j in range(n):
            seq.append((prev[j] if isinstance(prev[j], str) else prev[j][1], f[j], int(256 * (j + 1) / (n + 1))))
        starts[m] = (len(seq) - n) / FPS; seq += f[n:]
    else:
        starts[m] = len(seq) / FPS; seq += f
dur = len(seq) / FPS
# sound mix: music bed + cues
inputs, filt, k = ['-i', f'{SND}/music.ogg'], [f'[0:a]atrim=0:{dur:.3f},afade=t=in:d=0.6,afade=t=out:st={dur-1.6:.3f}:d=1.6,volume=-3dB[m]'], 1
labels = ['[m]']
for m in HERO:
    for s, ct, g in CUES[m]:
        inputs += ['-i', f'{SND}/{s}.ogg']
        ms = int((starts[m] + ct) * 1000)
        filt.append(f'[{k}:a]volume={g}dB,adelay={ms}|{ms}[c{k}]'); labels.append(f'[c{k}]'); k += 1
filt.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,loudnorm=I=-15:TP=-2:LRA=11[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(filt), '-map', '[o]', '-ar', '48000', '-t', f'{dur:.3f}', f'{OUT}/hero.wav'], check=True)
write_video(seq, f'{OUT}/hero.mp4', 22, 1920, 1080, audio=f'{OUT}/hero.wav')
Image.open(seq[0] if isinstance(seq[0], str) else seq[0][0]).convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'{OUT}/hero.jpg', quality=88)
os.remove(f'{OUT}/hero.wav')
print('hero', round(dur, 2), 's', {m: round(v, 2) for m, v in starts.items()})
