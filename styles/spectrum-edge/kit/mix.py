"""Mix a Spectrum Edge video's sound: voice (optional), music bed and the effects in ../sounds/.

  python3 mix.py cues.json out.wav [voice.wav]

cues.json:  {"length": 15.0, "cues": [["shimmer", 0.8], ["whoosh", 1.8], ["rise", 7.4], ["click", 12.8]]}
Each effect's loudest point lands exactly on its cue time. Levels (from sounds/README.md):
  with voice:    voice -16 LUFS, music 12 LU under it, shimmer -20 dB, whoosh -16 dB, rise -18 dB, click -22 dB
                 (effect peaks relative to the voice's peak)
  without voice: music peaks at -6 dBFS, effects 10 to 16 dB under the music's peak
Then the whole mix goes to -14 LUFS, true peak -1.5 dB. Needs ffmpeg and numpy."""
import sys, os, json, wave, subprocess
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
UNDER_VOICE = {"shimmer": 20, "whoosh": 16, "rise": 18, "click": 22}
UNDER_MUSIC = {"shimmer": 12, "whoosh": 10, "rise": 12, "click": 16}


def load(path):
    tmp = f"/tmp/se-mix-{os.getpid()}-{os.path.basename(path)}.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "2", "-ar", str(SR), tmp], check=True)
    w = wave.open(tmp); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return a.reshape(-1, 2)


def peak_db(x): return 20 * np.log10(np.max(np.abs(x)) + 1e-9)


def main():
    cfg = json.load(open(sys.argv[1])); out_path = sys.argv[2]; voice = sys.argv[3] if len(sys.argv) > 3 else None
    n = int(SR * cfg["length"])
    music = load(os.path.join(HERE, "..", "sounds", "music.ogg"))
    music = np.pad(music, ((0, max(0, n - len(music))), (0, 0)))[:n].copy()
    fade = int(SR * 0.8); music[-fade:] *= np.linspace(1, 0, fade)[:, None]
    mix = np.zeros((n, 2), np.float32)
    if voice:
        v = load(voice)[:n]; vp = peak_db(v); mix[:len(v)] += v
        # voice is normalised to -16 LUFS at the end; music about 12 LU under it, set here by peak as a start
        music *= 10 ** ((vp - 14 - peak_db(music)) / 20); ref, under = vp, UNDER_VOICE
    else:
        music *= 10 ** ((-6 - peak_db(music)) / 20); ref, under = peak_db(music), UNDER_MUSIC
    mix += music
    for name, t in cfg["cues"]:
        s = load(os.path.join(HERE, "..", "sounds", name + ".ogg"))
        s *= 10 ** ((ref - under[name] - peak_db(s)) / 20)
        pk = int(np.argmax(np.abs(s).sum(1))); i = int(t * SR) - pk
        a, b = max(i, 0), min(i + len(s), n)
        if b > a: mix[a:b] += s[a - i:b - i]
    tmp = f"/tmp/se-premix-{os.getpid()}.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", str(SR), out_path], check=True)
    os.remove(tmp); print("wrote", out_path)


if __name__ == "__main__":
    if len(sys.argv) < 3: print(__doc__); sys.exit(0)
    main()
