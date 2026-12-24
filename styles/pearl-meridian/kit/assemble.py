# Pearl Meridian: join the move frames into loops, the joined film (with music) and key frames.
# python3 assemble.py <frames dir, one folder per move> <music file> <out dir>
import sys, os, subprocess, glob
FR, MUS, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
B = 60 / 130                                   # one beat at 130 BPM: every scene lasts a whole number of beats
HERO = [('lens', 9), ('gather', 9), ('brief', 10), ('wall', 9), ('hello', 8), ('rings', 8), ('night', 10), ('close', 15)]
LOOPS = {'rings': 88, 'gather': 62, 'lens': 66, 'brief': 125, 'wall': 88, 'night': 62}          # poster frame of each loop
KEYS = [('rings', 88), ('gather', 118), ('lens', 66), ('brief', 130), ('wall', 88), ('night', 62)]
MUSIC_START = 0                                # sounds/music.ogg already starts on a downbeat
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
X = ['-c:v', 'libx264', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart']
for m, k in LOOPS.items():
    ff('-framerate', 30, '-i', f'{FR}/{m}/%04d.jpg', '-vf', 'scale=960:540:flags=lanczos', '-crf', 23, *X, '-an', f'{OUT}/{m}.mp4')
    ff('-i', f'{FR}/{m}/{k:04d}.jpg', '-vf', 'scale=960:540:flags=lanczos', '-q:v', 3, f'{OUT}/{m}.jpg')
for i, (m, k) in enumerate(KEYS, 1):
    ff('-i', f'{FR}/{m}/{k:04d}.jpg', '-vf', 'scale=960:540:flags=lanczos', '-q:v', 3, f'{OUT}/kf-{i:02d}.jpg')
seq, beat = [], 0
for m, n in HERO:
    a, b = round(beat * B * 30), round((beat + n) * B * 30); f = sorted(glob.glob(f'{FR}/{m}/*.jpg'))
    seq += [f[min(i, len(f) - 1)] for i in range(b - a)]; print(f'{a/30:6.2f} s', m); beat += n
dur = len(seq) / 30; lst = f'{OUT}/seq.txt'
open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\nduration {1/30:.6f}\n" for p in seq))
ff('-r', 30, '-f', 'concat', '-safe', 0, '-i', lst, '-ss', MUSIC_START, '-i', MUS, '-filter_complex',
   f'[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={dur-1.7:.3f}:d=1.7,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]',
   '-map', '0:v', '-map', '[a]', '-r', 30, '-frames:v', len(seq), '-crf', 25, *X, '-c:a', 'aac', '-b:a', '160k', '-t', f'{dur:.3f}', f'{OUT}/hero.mp4')
os.remove(lst); ff('-i', seq[0], '-vf', 'scale=1280:720:flags=lanczos', '-q:v', 3, f'{OUT}/hero.jpg'); print('film', round(dur, 2), 's')
