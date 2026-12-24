# python3 assemble.py <framesroot> <soundsdir> <out.mp4>
# Joins the move renders into the hero film with soft crossfades, then lays the music bed (and any effects) on top.
import sys, os, glob, subprocess
import numpy as np
from PIL import Image
root, snd, out = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
# (move, crossfade into the next one in frames); orbit -> wash is a straight match cut (same orb, same place)
ORDER = [('line', 12), ('cloud', 12), ('meter', 9), ('slider', 9), ('orbit', 0), ('wash', 0)]
# Effects, in seconds from each move's own start: (move, t, sound file in the sounds folder without .ogg, gain dB).
# Our example is music only, so the list is empty. To add one: FX = [('line', 2.35, 'pop', -6)] with sounds/pop.ogg in place.
FX = []
starts, frames, pos = {}, [], 0
for i, (m, xf) in enumerate(ORDER):
    fs = sorted(glob.glob(f'{root}/{m}/*.jpg'))
    prev_xf = ORDER[i - 1][1] if i else 0
    starts[m] = (pos - prev_xf) / 30
    for k, f in enumerate(fs):
        if k < prev_xf:  # blend into the tail of the previous move
            frames[pos - prev_xf + k] = ('mix', frames[pos - prev_xf + k], f, (k + 1) / (prev_xf + 1))
        else:
            frames.append(f)
    pos = len(frames)
n = len(frames); dur = n / 30
tmp = out + '.video.mp4'
SKIP = os.path.exists(tmp) and os.environ.get('REUSE')
p = None if SKIP else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
                      '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
def load(x):
    if isinstance(x, tuple):
        a = load(x[1]).astype(np.uint16); b = np.asarray(Image.open(x[2]).convert('RGB'), np.uint16); w = int(x[3] * 256)
        return ((a * (256 - w) + b * w) >> 8).astype(np.uint8)
    return np.asarray(Image.open(x).convert('RGB'))
if p:
    for x in frames: p.stdin.write(load(x).tobytes())
    p.stdin.close(); p.wait()

# audio
ins, flt = ['-i', f'{snd}/music.ogg'], [f'[1:a]atrim=0:{dur:.3f},afade=t=in:d=0.6,afade=t=out:st={dur-1.6:.3f}:d=1.6,volume=-3dB[m]']
labels = ['[m]']
for j, (m, t, s, db) in enumerate(FX):
    ins += ['-i', f'{snd}/{s}.ogg']; ms = int((starts[m] + t) * 1000)
    flt.append(f'[{j+2}:a]adelay={ms}|{ms},volume={db}dB[f{j}]'); labels.append(f'[f{j}]')
flt.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp] + ins + ['-filter_complex', ';'.join(flt), '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)
os.remove(tmp)
print(f'{out}: {dur:.2f} s; starts', {k: round(v, 2) for k, v in starts.items()})
