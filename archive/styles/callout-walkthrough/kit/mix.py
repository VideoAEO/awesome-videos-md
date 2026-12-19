"""Sound for the kit demo (and the pattern for a real video).

Music bed from ../sounds/music.ogg, each effect on its cue time from
demo.py, then the full mix to -14 LUFS, true peak -1.5 dB.
With a voice-over, add it as the first input at about -16 LUFS and keep the
music about 24 LU under it (see "Sound" in ../VIDEO.md).

  python3 mix.py out.wav 14.0
"""
import json
import subprocess
import sys

import demo

out, dur = sys.argv[1], float(sys.argv[2])
S = "../sounds/"
# dB applied to each file (no-voice demo: effects sit about 20 to 26 dB
# under the music's peak; with a voice, see the table in VIDEO.md)
GAIN = {"click": -16, "highlight": -14, "pill": -15, "card": -13, "tick": -20}
inputs = ["-i", S + "music.ogg"]
chains = [f"[0:a]atrim=0:{dur},volume=-8dB,afade=t=out:st={dur - 1.2}:d=1.2[m]"]
labels = ["[m]"]
k = 1
for name, times in demo.CUES.items():
    for t in times:
        inputs += ["-i", S + name + ".ogg"]
        chains.append(f"[{k}:a]volume={GAIN[name]}dB,adelay={int(t * 1000)}:all=1[e{k}]")
        labels.append(f"[e{k}]")
        k += 1
chains.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,atrim=0:{dur},"
              "loudnorm=I=-14:TP=-1.5:LRA=11[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(chains),
                "-map", "[o]", "-ar", "48000", out], check=True)
print(json.dumps({"effects": k - 1, "out": out}))
