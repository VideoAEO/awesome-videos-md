"""make_sounds.py <outdir>: the default Glass 3D sound set, made entirely in code.
No samples and no outside library, so the files are free to use and share (MIT, like the rest of the repo).
Run it again to get the same files, or change the numbers to tune a sound.
Needs: numpy, scipy, and ffmpeg (only to turn the music bed into an MP3)."""
import sys, os, subprocess, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(11)
OUT = sys.argv[1] if len(sys.argv) > 1 else "."; os.makedirs(OUT, exist_ok=True)

def t(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def env(n, a, d):
    k = np.arange(n) / SR
    return np.where(k < a, k / max(a, 1e-4), np.exp(-(k - a) / d))
def noise(d): return rng.standard_normal(int(d * SR))
def pink(d):
    n = int(d * SR); w = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); f[0] = 1
    return np.fft.irfft(w / np.sqrt(f), n)
def save(name, x, peak_db=-1.0, tail_ms=15):
    x = np.asarray(x, float).copy(); n = int(tail_ms / 1000 * SR); x[-n:] *= np.linspace(1, 0, n)
    x = x / np.max(np.abs(x)) * 10 ** (peak_db / 20)
    wavfile.write(os.path.join(OUT, name + ".wav"), SR, (np.stack([x, x], 1) * 32767).astype(np.int16))

# click: a soft, dry two-part press. For a button being pressed.
d = 0.12; n = int(d * SR)
c = bp(noise(d), 1200, 3500) * env(n, 0.0008, 0.004)
save("click", lp(c + 0.6 * np.roll(c, int(0.045 * SR)), 5000))

# tap: a light tap on thick glass. For a label or chip landing.
d = 0.22; n = int(d * SR); k = t(d)
x = sum(a * np.sin(2 * np.pi * f * k) * np.exp(-k / dc) for f, a, dc in
        [(1180, 1.0, 0.030), (2130, 0.45, 0.020), (3050, 0.2, 0.012)])
x += 0.5 * bp(noise(d), 800, 3000) * env(n, 0.0008, 0.005)
save("tap", lp(x, 4500))

# shimmer: airy glass dust that fades out. For things dissolving or fading away.
d = 1.3; n = int(d * SR); k = t(d)
e = np.minimum(1, k / 0.08) * np.exp(-k / 0.42)
x = bp(pink(d), 2200, 6500) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * k + 1.0)) * e
for _ in range(14):  # faint grains at random moments
    st = rng.uniform(0, 0.7); f = rng.uniform(2400, 5200); kk = np.clip(k - st, 0, None)
    x += 0.05 * (k >= st) * np.sin(2 * np.pi * f * kk) * np.minimum(1, kk / 0.004) * np.exp(-kk / 0.09)
save("shimmer", lp(x, 7000), tail_ms=60)

# hit: a soft, deep, round thud with a short tail. For the two or three most important lines.
d = 0.9; n = int(d * SR); k = t(d)
f = 52 + 45 * np.exp(-k / 0.035)
x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.20) + 0.2 * lp(noise(d), 500) * env(n, 0.002, 0.03)
save("hit", lp(x, 900), tail_ms=80)

# music: a quiet, slow pad with no melody and no beat, 64 seconds, loops cleanly.
d = 64.0; k = t(d); x = np.zeros_like(k)
for f, a, per, ph in [(73.42, 1.0, 32, 0.0), (110.0, 0.7, 16, 1.3), (174.61, 0.5, 64 / 3, 2.1),
                      (261.63, 0.35, 12.8, 0.4), (329.63, 0.28, 64 / 7, 3.0), (440.0, 0.12, 8, 5.0)]:
    lfo = 0.55 + 0.45 * np.sin(2 * np.pi * k / per + ph)          # every period divides 64 s, so the loop is seamless
    for det in (-0.12, 0.0, 0.12):                                # slight detune makes it wide and soft
        fr = round((f + det) * d) / d                             # whole cycles in 64 s
        x += a * lfo * (np.sin(2 * np.pi * fr * k) + 0.18 * np.sin(2 * np.pi * 2 * fr * k)) / 3
x = lp(x, 1400)
air = bp(pink(d), 300, 2500); xf = int(2 * SR)
air[:xf] = air[:xf] * np.linspace(0, 1, xf) + air[-xf:] * np.linspace(1, 0, xf); air[-xf:] = air[:xf][::1] * 0 + air[-xf:] * 0
x += 0.02 * air / np.max(np.abs(air)) * np.max(np.abs(x))
x = x / np.max(np.abs(x)) * 10 ** (-6 / 20)
wav = os.path.join(OUT, "music.wav")
wavfile.write(wav, SR, (np.stack([x, x], 1) * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", os.path.join(OUT, "music.mp3")], check=True)
os.remove(wav)
print("ok", sorted(f for f in os.listdir(OUT) if f.endswith((".wav", ".mp3"))))
