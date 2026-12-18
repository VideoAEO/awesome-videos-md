"""Mix a Peach Panel video's sound and put it on the picture.

    python3 mix.py out/ --voice voice.wav     # voice + effects on every cue + quiet music
    python3 mix.py out/                       # no voice (kit demo): music a little higher

Reads out/cues.json (written by render.py) and out/video.mp4, and the sounds in ../sounds/.
Levels follow VIDEO.md "Sound": voice at -16 LUFS; pop and turn about 20 dB under the voice,
item about 22 dB under, fill about 24 dB under; music about 26 LU under the voice and gone
in the gaps; the full mix to -14 LUFS, true peak -1.5 dB. Writes out/final.mp4.
"""
import argparse, json, os, subprocess, wave
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.join(HERE, "..", "sounds")
UNDER = {"pop": 20, "turn": 20, "item": 22, "fill": 24}   # dB under the voice's peak level
MIN_GAP = 0.35                                            # never two effects closer than this

def read(path):
    tmp = "/tmp/pp-read.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "2", "-ar", str(SR), tmp], check=True)
    w = wave.open(tmp)
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768

def peak_db(x):
    return 20 * np.log10(np.max(np.abs(x)) + 1e-9)

def loudnorm(src, dst, target):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-af", f"loudnorm=I={target}:TP=-1.5:LRA=11",
                    "-ar", str(SR), dst], check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--voice")
    a = ap.parse_args()
    video = os.path.join(a.out, "video.mp4")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True).stdout)
    n = int(dur * SR)
    if a.voice:
        loudnorm(a.voice, "/tmp/pp-voice.wav", -16)
        voice = np.zeros((n, 2), np.float32); v = read("/tmp/pp-voice.wav")[:n]; voice[:len(v)] = v
        ref = peak_db(voice)
    else:
        voice = np.zeros((n, 2), np.float32); ref = -3.0          # pretend a voice peaking at -3 dBFS

    out = voice.copy()
    music = read(os.path.join(SOUNDS, "music.ogg"))
    while len(music) < n:
        music = np.concatenate([music, music])
    music = music[:n].copy()
    music *= 10 ** ((ref - (26 if a.voice else 14) - peak_db(music) + 8) / 20)  # music peaks ~8 dB over its average
    if a.voice:  # duck the music further while the voice talks, let it breathe a little in the gaps
        env = np.abs(voice).mean(1)
        k = int(.2 * SR); env = np.convolve(env, np.ones(k) / k, "same")
        talk = (env > 10 ** (-40 / 20)).astype(np.float32)
        talk = np.convolve(talk, np.ones(k) / k, "same")
        music *= (1 - .5 * talk)[:, None]
    f = int(1.5 * SR); music[-f:] *= np.linspace(1, 0, f)[:, None]
    out += music

    cues = sorted(json.load(open(os.path.join(a.out, "cues.json"))), key=lambda c: c["t"])
    last = -9; placed = 0
    cache = {}
    for c in cues:
        if c["t"] - last < MIN_GAP:
            continue
        s = cache.get(c["sound"])
        if s is None:
            s = cache[c["sound"]] = read(os.path.join(SOUNDS, c["sound"] + ".ogg"))
        g = s * 10 ** ((ref - UNDER[c["sound"]] - peak_db(s)) / 20)
        pk = int(np.argmax(np.abs(g).sum(1)))          # land the loudest point on the cue
        i = int(c["t"] * SR) - pk
        lo, hi = max(i, 0), min(i + len(g), n)
        if hi > lo:
            out[lo:hi] += g[lo - i:hi - i]; placed += 1; last = c["t"]

    with wave.open("/tmp/pp-premix.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    loudnorm("/tmp/pp-premix.wav", "/tmp/pp-mix.wav", -14)
    final = os.path.join(a.out, "final.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-i", "/tmp/pp-mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
    print("wrote", final, f"{dur:.1f} s,", placed, "effects placed")

if __name__ == "__main__":
    main()
