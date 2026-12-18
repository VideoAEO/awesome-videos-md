"""Mix the preview's sound: music bed + a few quiet effects, no voice.
Effects peak about 26 dB under the music's peak; then -14 LUFS, TP -1.5."""
import numpy as np, wave, subprocess, os
SR, DUR = 48000, 15.8
HERE = os.path.dirname(os.path.abspath(__file__))
def rd(name):
    p = f"/tmp/dd-{name}.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(HERE, "..", "sounds", name + ".ogg"),
                    "-ac", "2", "-ar", str(SR), p], check=True)
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, 2)
def db(x): return 20 * np.log10(np.max(np.abs(x)) + 1e-9)
n = int(SR * DUR)
music = rd("music")[:n].copy()
fade = int(SR * .6); music[-fade:] *= np.linspace(1, 0, fade)[:, None]
music *= 10 ** ((-6 - db(music)) / 20)
mp = db(music)
CUES = [("whoosh", 1.58), ("click", 5.35), ("click", 7.9), ("click", 8.8), ("pop", 9.82),
        ("pop", 10.55), ("click", 11.45), ("click", 12.45), ("pop", 14.32)]
TYPING = [(2.2, 3.4), (5.5, 6.8)]          # typing runs: start, end (s)
under = {"whoosh": 27, "click": 25, "pop": 26, "typing": 24}
out = music.copy()
for name, t in CUES:
    s = rd(name)
    s = s * 10 ** ((mp - under[name] - db(s)) / 20)
    pk = int(np.argmax(np.abs(s).sum(1)))           # land the loudest point on the cue
    i = int(t * SR) - pk
    a, b = max(i, 0), min(i + len(s), n)
    out[a:b] += s[a - i:b - i]
ty = rd("typing")
ty = ty * 10 ** ((mp - under["typing"] - db(ty)) / 20)
for a0, a1 in TYPING:
    L = int((a1 - a0) * SR)
    seg_ = ty[:L].copy()
    f = int(.05 * SR); seg_[-f:] *= np.linspace(1, 0, f)[:, None]
    i = int(a0 * SR); out[i:i + L] += seg_
with wave.open("/tmp/premix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/premix.wav", "-af",
                "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "/tmp/dd-mix.wav"], check=True)
print("music peak", round(mp, 1), "cues", len(CUES))
