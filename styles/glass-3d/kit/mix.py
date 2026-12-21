# Sound mix: voice, music bed ducked under the voice, a few quiet effects. Usage: python3 mix.py in.mp4 out.mp4
import subprocess, sys
sys.path.insert(0, '/home/claude/v/edit')
from comp import V, END, LEAD
S = '/home/claude/v/sound'
EV = [  # (file, video time, gain dB)
    ('click', V(4.0) - 0.05, 10),        # submit
    ('shimmer', 6.9, 2),                 # chips dissolve over the empty tray
    ('hit', V(33.3) - 0.05, -14),        # "automated screening" -> Cut early.
    ('hit', V(48.35) - 0.05, -7),        # "conversation": the line the hook lands on
    ('tap', V(64.2), -2),                # Overqualified
    ('tap', V(65.5), -2),                # Under-experienced
    ('tap', V(69.6), -5),                # three moves
]
vin, out = sys.argv[1], sys.argv[2]
ins = ['-i', vin, '-i', f'{S}/../vo.mp3', '-i', f'{S}/music.mp3'] + sum([['-i', f'{S}/{n}.mp3'] for n, _, _ in EV], [])
d0 = int(LEAD * 1000)
f = [f'[1:a]highpass=f=80,acompressor=ratio=2.5:attack=10:release=120:threshold=-20dB,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,'
     f'aformat=channel_layouts=stereo,adelay={d0}|{d0},apad=whole_dur={END:.2f},asplit=2[v][vk]',
     f'[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{END:.2f},volume=-13dB,afade=t=in:d=1.2,afade=t=out:st={END - 2.2:.2f}:d=2.2[m0]',
     '[m0][vk]sidechaincompress=threshold=0.04:ratio=3:attack=30:release=400:makeup=1[m]']
labs = ['[v]', '[m]']
for k, (n, t, g) in enumerate(EV):
    d = int(max(t, 0) * 1000)
    f.append(f'[{k + 3}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={d}|{d}[s{k}]'); labs.append(f'[s{k}]')
f.append(''.join(labs) + f'amix=inputs={len(labs)}:duration=longest:normalize=0,atrim=0:{END:.2f},loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', out], check=True)
print('mixed', out)
