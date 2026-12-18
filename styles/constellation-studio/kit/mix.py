"""Mix a Constellation Studio video: voice, music bed and sound effects, with ffmpeg.

    python3 mix.py voice.wav cues.json out.wav [--length SECONDS]

cues.json is a list of {"t": seconds, "sound": "sweep" | "orb" | "pop" | "tick", "gain_db": optional}.
Put each cue on the frame where the thing lands (the cut to the stage, the sphere lighting, the card
settling, the square lighting), not where it starts moving.

Levels (see VIDEO.md "Sound"):
  voice   normalised to -16 LUFS
  music   18 LU under the voice (-34 LUFS); lifted 5 dB in any gap of 1.2 s or more with no speech
  effects set by peak against the voice's peak: sweep 18 dB under, orb 18, pop 20, tick 24
  final   -14 LUFS integrated, true peak -1.5 dBTP
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.join(HERE, "..", "sounds")
UNDER = {"sweep": 18, "orb": 18, "pop": 20, "tick": 24}


def run(cmd):
    subprocess.run(cmd, check=True)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def peak(path):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(r.stderr.split("max_volume:")[1].split("dB")[0])


def gaps(voice, min_len=1.2):
    """Speech gaps (start, end) from ffmpeg silencedetect."""
    r = subprocess.run(["ffmpeg", "-i", voice, "-af", f"silencedetect=noise=-40dB:d={min_len}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts, out = None, []
    for line in r.stderr.splitlines():
        if "silence_start" in line:
            starts = float(line.split("silence_start:")[1].split()[0])
        elif "silence_end" in line and starts is not None:
            out.append((starts, float(line.split("silence_end:")[1].split()[0])))
            starts = None
    return out


def main():
    voice, cues_path, out = sys.argv[1:4]
    length = float(sys.argv[sys.argv.index("--length") + 1]) if "--length" in sys.argv else duration(voice) + 1.0
    cues = json.load(open(cues_path))
    tmp = tempfile.mkdtemp()
    v = os.path.join(tmp, "voice.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-af", "loudnorm=I=-16:TP=-2:LRA=7", "-ar", "48000", "-ac", "2", v])

    # music: loop to length, set to -34 LUFS, then lift in speech gaps
    m = os.path.join(tmp, "music.wav")
    lift = "+".join(f"between(t,{a + 0.3:.2f},{b - 0.2:.2f})" for a, b in gaps(v)) or "0"
    run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", os.path.join(SOUNDS, "music.ogg"), "-t", f"{length:.2f}",
         "-af", f"loudnorm=I=-34:TP=-9,volume='if({lift},1.78,1)':eval=frame,afade=t=out:st={max(0, length - 3):.2f}:d=3",
         "-ar", "48000", "-ac", "2", m])

    # effects: each placed by adelay at its level under the voice
    inputs, chains = ["-i", v, "-i", m], []
    for i, c in enumerate(cues):
        f = os.path.join(SOUNDS, c["sound"] + ".ogg")
        inputs += ["-i", f]
        # short effects: set by peak. A voice at -16 LUFS peaks near -4 dBFS, so the effect's peak
        # sits UNDER dB below that (clips are too short for a loudness reading).
        gain = (-4 - UNDER[c["sound"]] + c.get("gain_db", 0)) - peak(f)
        ms = int(c["t"] * 1000)
        chains.append(f"[{i + 2}]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,adelay={ms}|{ms}[e{i}]")
    mix_in = "[0][1]" + "".join(f"[e{i}]" for i in range(len(cues)))
    graph = ";".join(chains + [f"{mix_in}amix=inputs={len(cues) + 2}:normalize=0:duration=longest[mx]",
                               "[mx]loudnorm=I=-14:TP=-1.5:LRA=9[o]"])
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[o]", "-ar", "48000", "-t", f"{length:.2f}", out])
    print("wrote", out)


if __name__ == "__main__":
    main()
