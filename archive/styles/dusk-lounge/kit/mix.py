"""Dusk Lounge sound mix: voice + soft music bed + a few sparse effects.

  python3 mix.py voice.wav cues.json out.wav

cues.json (times in seconds on the final timeline):
  {"effects": [{"sound": "whoosh", "t": 12.4}, {"sound": "tap", "t": 13.1}],
   "lifts":   [[40.0, 46.5]],          # stock-clip montages: music comes up 6 dB here
   "length":  95.0}                    # optional; defaults to the voice length + 1.5 s

Levels (the style's mix, measured against the source and kept quiet on purpose):
  voice   normalised to -16 LUFS
  music   -34 LUFS (18 LU under the voice), +6 dB in lifts, 1.5 s fade at the end
  effects each effect's peak sits under the voice's peak by:
          whoosh 18 dB, rise 20 dB, tap 22 dB, word 24 dB
          the loudest point of each effect lands exactly on its cue time
  master  -14 LUFS integrated, true peak -1.5 dB
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import wave

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.join(HERE, "..", "sounds")
UNDER = {"whoosh": 18, "rise": 20, "tap": 22, "word": 24}
TMP = tempfile.mkdtemp(prefix="dusk-mix-")


def read(path, lufs=None):
    """Decode any audio to 48 kHz stereo float; optionally loudness-normalise first."""
    out = os.path.join(TMP, os.path.basename(path) + ".wav")
    af = ["-af", f"loudnorm=I={lufs}:TP=-2:LRA=11"] if lufs is not None else []
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, *af, "-ac", "2", "-ar", str(SR), out], check=True)
    w = wave.open(out)
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, 2)


def peak_db(x):
    return 20 * np.log10(np.max(np.abs(x)) + 1e-9)


def main(voice_path, cues_path, out_path):
    cues = json.load(open(cues_path))
    voice = read(voice_path, lufs=-16)
    n = int(SR * cues.get("length", len(voice) / SR + 1.5))
    mix = np.zeros((n, 2), np.float32)
    mix[:min(n, len(voice))] += voice[:n]
    vp = peak_db(voice)

    music = read(os.path.join(SOUNDS, "music.ogg"), lufs=-34)
    while len(music) < n:                       # loop the bed if the video is longer
        music = np.concatenate([music, music])
    music = music[:n].copy()
    gain = np.ones(n, np.float32)
    for a, b in cues.get("lifts", []):           # 6 dB up, with 0.8 s ramps
        a, b, r = int(a * SR), int(b * SR), int(.8 * SR)
        g = np.ones(n, np.float32)
        g[a:b] = 2.0
        g[max(a - r, 0):a] = np.linspace(1, 2, min(r, a))
        g[b:b + r] = np.linspace(2, 1, len(g[b:b + r]))
        gain = np.maximum(gain, g)
    music *= gain[:, None]
    f = int(1.5 * SR)
    music[-f:] *= np.linspace(1, 0, f)[:, None]
    mix += music

    cache = {}
    for c in cues.get("effects", []):
        name = c["sound"]
        if name not in cache:
            s = read(os.path.join(SOUNDS, name + ".ogg"))
            cache[name] = s * 10 ** ((vp - UNDER[name] - peak_db(s)) / 20)
        s = cache[name]
        pk = int(np.argmax(np.abs(s).sum(1)))
        i = int(c["t"] * SR) - pk
        a, b = max(i, 0), min(i + len(s), n)
        if b > a:
            mix[a:b] += s[a - i:b - i]

    pre = os.path.join(TMP, "premix.wav")
    with wave.open(pre, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", pre, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), out_path], check=True)
    print(f"wrote {out_path}: {n / SR:.1f} s, {len(cues.get('effects', []))} effects")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
