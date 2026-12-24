# python3 assemble.py <frames root> <sounds dir> <out.mp4>
# Joins the moves (frames from cap.py in <root>/<move>/) with a soft blur dissolve, then lays the music and the soft effects.
# Needs: pip install opencv-python-headless numpy, and ffmpeg.
import subprocess, os, sys, shutil, tempfile, cv2
FR, SND, OUT = sys.argv[1:4]
ORDER = ['name', 'sources', 'prompt', 'draft', 'metrics', 'cycle', 'close']   # our example's order; use the moves your script needs
OV = 6                                                                        # dissolve length in frames (0.2 s)
def sh(c): subprocess.run(c, shell=True, check=True)
H = tempfile.mkdtemp(); n = 0; S = {}
F = {m: [f'{FR}/{m}/{f}' for f in sorted(os.listdir(f'{FR}/{m}'))] for m in ORDER}
for j, m in enumerate(ORDER):
    fs = F[m]
    if j:   # the old scene softens away while the next sharpens in
        n -= OV; S[m] = n / 30
        for k in range(OV):
            p = (k + 1) / (OV + 1)
            A = cv2.GaussianBlur(cv2.imread(F[ORDER[j-1]][k-OV]), (0, 0), 8 * p); B = cv2.imread(fs[k])
            if p < .95: B = cv2.GaussianBlur(B, (0, 0), 8 * (1 - p))
            q = f'{H}/{n:05d}.jpg'
            if os.path.lexists(q): os.unlink(q)
            cv2.imwrite(q, cv2.addWeighted(A, 1 - p, B, p, 0), [1, 95]); n += 1
        fs = fs[OV:]
    else: S[m] = 0
    for f in fs: os.symlink(os.path.abspath(f), f'{H}/{n:05d}.jpg'); n += 1
T = n / 30; s = lambda m, t: S[m] + t if m in S else None
# Effects: (sound file in the sounds folder without .ogg, time in seconds, gain dB). Times are from each move's own start.
cue = [('drift', s('name', 0), -22), ('drift', s('name', 1.0), -25),
       *[('pip', s('sources', .55 + i * .36), -21) for i in range(4)],
       ('pip', s('prompt', .35), -23), *[('keytap', s('prompt', 1.1 + i * .2), -25) for i in range(6)], ('spark', s('prompt', 2.75), -15), ('drift', s('prompt', 3.25), -25),
       ('pip', s('draft', .1), -23), *[('pip', s('draft', .55 + i * .12), -27) for i in range(3)], ('drift', s('draft', 1.25), -25), ('pip', s('draft', 1.85), -22), *[('keytap', s('draft', 2.3 + i * .22), -27) for i in range(7)],
       *[('pip', s('metrics', .35 + i * .14), -22) for i in range(3)],
       ('drift', s('cycle', .5), -18), *[('pip', s('cycle', .95 + 1.6 * f), -24) for f in (.29, .5, .71)], ('drift', s('cycle', 2.55), -24),
       ('drift', s('close', 0), -22), ('spark', s('close', .6), -22)]
cue = [c for c in cue if c[1] is not None]
inp = f'-i {SND}/music.ogg ' + ' '.join(f'-i {SND}/{c[0]}.ogg' for c in cue)
fl = [f'[0:a]atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1.6}:d=1.6,volume=-8dB[m]']
for i, (f, t, g) in enumerate(cue, 1): fl.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g+18}dB[s{i}]')
fl.append('[m]' + ''.join(f'[s{i}]' for i in range(1, len(cue) + 1)) + f'amix=inputs={len(cue)+1}:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5:LRA=11[a]')
sh(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fl)}" -map "[a]" -ar 48000 {H}/mix.wav')
sh(f'ffmpeg -v error -y -framerate 30 -i {H}/%05d.jpg -i {H}/mix.wav -vf scale=out_range=tv -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {OUT}')
shutil.rmtree(H); print('wrote', OUT, round(T, 2), 's; move starts', {k: round(v, 2) for k, v in S.items()})
