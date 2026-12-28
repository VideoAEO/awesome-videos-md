"""Gets your footage ready: cuts the speaker out of every frame and paints an empty room in your brand colour.

    python3 prep.py footage.mp4

Your footage: one person talking to a camera that does not move, 1920x1080, one unbroken take.
Writes work/src (the frames), work/cut (the speaker on a see-through background) and work/room.jpg.

Something in front of the speaker, such as a microphone, may get lost in the cut-out. Paint it white on a
black 1920x1080 picture, save that as keep.png in this folder and run this again.
"""
import os, re, subprocess, sys, urllib.request
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

MODEL = 'rvm_resnet50_fp32.onnx'  # Robust Video Matting, free
URL = 'https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/' + MODEL
SIZE = (1920, 1080)
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
resize = lambda a, s, how: np.asarray(Image.fromarray(a.astype(np.float32)).resize(s, how))


def cut_out(names, keep):
    o = ort.SessionOptions()
    o.intra_op_num_threads = os.cpu_count() or 1
    net = ort.InferenceSession(MODEL, o)
    state = [np.zeros((1, 1, 1, 1), np.float32)] * 4  # the model remembers the frames before
    total, seen = np.zeros((SIZE[1], SIZE[0], 3), np.float32), np.zeros((SIZE[1], SIZE[0], 1), np.float32)
    for i, n in enumerate(names):
        src = np.asarray(Image.open(f'work/src/{n}').convert('RGB'))
        fg, a, *state = net.run(None, {'src': src.astype(np.float32).transpose(2, 0, 1)[None] / 255, 'r1i': state[0], 'r2i': state[1],
                                       'r3i': state[2], 'r4i': state[3], 'downsample_ratio': np.array([.3], np.float32)})
        a = a[0, 0] * 255
        if i % 12 == 0:  # collect the bits of wall nobody is in front of
            free = (np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.MaxFilter(15))) < 3) & (keep < 3)
            total += src * free[..., None]
            seen += free[..., None]
        a = np.clip((a - 14) * 255 / 235, 0, 255)
        colour = np.where(((a > 250) | (keep > 200))[..., None], src, (fg[0].transpose(1, 2, 0) * 255).clip(0, 255).astype(np.uint8))
        Image.fromarray(np.dstack([colour, np.maximum(a.astype(np.uint8), keep)])).save(f'work/cut/{n[:-3]}webp', quality=92, method=2)
        if i % 50 == 0:
            print(f'{i} of {len(names)} frames', flush=True)
    return total, seen[..., 0]


def room(total, seen, brand, dark):
    ok = seen > 0
    base = np.where(ok[..., None], total / np.maximum(seen, 1)[..., None], 0)
    out, hole = base.copy(), ~ok
    for s in (8, 16, 32, 64, 128, 256, 512):  # fill the space behind the speaker from what is around it
        small = (SIZE[0] // s, max(1, SIZE[1] // s))
        w = resize(ok, small, Image.BOX)
        up = np.dstack([resize(resize(base[..., c], small, Image.BOX) / np.maximum(w, 1e-4), SIZE, Image.BICUBIC) for c in range(3)])
        now = hole & (resize(w > .05, SIZE, Image.BILINEAR) > .5)
        out[now] = up[now]
        hole &= ~now
    x = np.asarray(Image.fromarray(out.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)), float)
    light = x @ [.3, .59, .11] / 255
    steps = [(0, dark * .6), (.17, dark), (.42, brand * .5 + dark * .2), (.7, brand * .9), (1, brand * .5 + 127)]
    two = np.dstack([np.interp(light * .86, [s[0] for s in steps], [s[1][c] for s in steps]) for c in range(3)])
    Image.fromarray((two * .94 + x * .06).clip(0, 255).astype(np.uint8)).save('work/room.jpg', quality=95)


if __name__ == '__main__':
    os.makedirs('work/src', exist_ok=True)
    os.makedirs('work/cut', exist_ok=True)
    if not os.path.exists(MODEL):
        urllib.request.urlretrieve(URL, MODEL)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-vf', 'fps=25,scale=1920:1080', '-q:v', '2', 'work/src/%04d.jpg'], check=True)
    keep = np.asarray(Image.open('keep.png').convert('L').resize(SIZE)) if os.path.exists('keep.png') else np.zeros(SIZE[::-1], np.uint8)
    b = open('brand.js', encoding='utf-8').read()
    colour = lambda k: hexa(re.search(k + r":\s*'(#[0-9a-fA-F]{6})'", b)[1])
    room(*cut_out(sorted(f for f in os.listdir('work/src') if f.endswith('.jpg')), keep), colour('color'), colour('dark'))
    print('done. Now: python3 film.py still intro 1.0,2.1,3.4')
