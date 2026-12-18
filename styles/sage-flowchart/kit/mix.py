"""Mix a Sage Flowchart video: voice on top, a very quiet music bed, and a
few soft effects landed on the frames where graphics arrive.

    python3 mix.py cues.json out.wav [voice.wav]

cues.json: {"duration": 14.0, "cues": [["node", 5.2], ["draw", 5.6], ...]}
(times in seconds; the effect's loudest point lands on the time).

Levels (the source this style comes from is voice only, with clean silent
pauses, so everything under the voice stays small):
  voice   about -16 LUFS
  music   about 26 LU under the voice; ducks a further 4 dB while the voice speaks
  click   about 24 dB under the voice's peak    (a pill or label landing)
  node    about 24 dB under                     (a node or card appearing)
  draw    about 26 dB under                     (an arrow or code block drawing on)
  bar     about 22 dB under                     (a bar growing, a figure counting)
Then the whole mix to -14 LUFS, true peak -1.5 dB.
Without a voice (a demo), the music sits at -20 dBFS peak and effects 22-26 dB under it.
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
SND = os.path.join(HERE, "..", "sounds")
UNDER = {"click": 24, "node": 24, "draw": 26, "bar": 22}


def read(path):
    tmp = "/tmp/sage-mix-in.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "2", "-ar", str(SR), tmp], check=True)
    w = wave.open(tmp)
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, 2)


def peak_db(x):
    return 20 * np.log10(np.max(np.abs(x)) + 1e-9)


def env(x, win=0.3):
    """rough speech envelope (0..1) for ducking the music"""
    m = np.abs(x).mean(1)
    k = int(SR * win)
    e = np.convolve(m, np.ones(k) / k, mode="same")
    return np.clip(e / (e.max() + 1e-9) * 4, 0, 1)


def main(cue_path, out_path, voice_path=None):
    spec = json.load(open(cue_path))
    n = int(spec["duration"] * SR)
    out = np.zeros((n, 2), np.float32)
    ref = -20.0
    if voice_path:
        v = read(voice_path)[:n]
        out[:len(v)] += v
        ref = peak_db(v)
    music = read(os.path.join(SND, "music.ogg"))
    reps = int(np.ceil(n / len(music)))
    music = np.tile(music, (reps, 1))[:n].copy()
    f = int(SR * 1.5)
    music[:f] *= np.linspace(0, 1, f)[:, None]
    music[-f:] *= np.linspace(1, 0, f)[:, None]
    if voice_path:
        music *= 10 ** ((ref - 26 - peak_db(music)) / 20)
        duck = 1 - 0.37 * env(out)  # about -4 dB while speaking
        music *= duck[:, None]
    else:
        music *= 10 ** ((ref - peak_db(music)) / 20)
    out += music
    cache = {}
    for name, t in spec["cues"]:
        if name not in cache:
            cache[name] = read(os.path.join(SND, name + ".ogg"))
        s = cache[name]
        s = s * 10 ** ((ref - UNDER[name] - peak_db(s)) / 20)
        pk = int(np.argmax(np.abs(s).sum(1)))
        i = int(t * SR) - pk
        a, b = max(i, 0), min(i + len(s), n)
        if b > a:
            out[a:b] += s[a - i:b - i]
    tmp = "/tmp/sage-premix.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), out_path], check=True)
    print("wrote", out_path, "cues", len(spec["cues"]))


if __name__ == "__main__":
    main(*sys.argv[1:4])
