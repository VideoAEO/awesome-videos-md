"""Studio Screencast mix: voice-led, music only at the two ends.

  python3 mix.py voice.wav cues.json out.wav

cues.json:
  {
    "duration": 540.0,            # length of the video in seconds
    "open_end": 22.0,             # music plays under the cold open and fades out by here
    "outro_start": 525.0,         # music fades back in under the follow strip
    "click": [31.2, 44.8],        # cursor presses the voice points at (not every click)
    "swish": [176.3, 178.0],      # file fly-in arrives / leaves
    "open":  [3.1, 9.0]           # wordmark lands, cold-open montage starts
  }

Levels (see ../sounds/README.md): voice normalised to -16 LUFS; music about 20 LU under the
voice in the cold open and outro and silent in between; click about 24 dB, swish about 22 dB,
open about 20 dB under the voice (effect peak against the voice peak). Final mix -14 LUFS integrated, true peak -1.5 dB.
Needs ffmpeg.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SND = os.path.join(HERE, "..", "sounds")
GAIN = {"click": -24, "swish": -22, "open": -20}   # dB relative to the voice


def peak_db(path):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(r.split("max_volume:")[1].split("dB")[0])


def main(voice, cues_path, out):
    c = json.load(open(cues_path))
    dur, oe, os_ = c["duration"], c["open_end"], c["outro_start"]
    inputs = ["-i", voice, "-stream_loop", "-1", "-i", os.path.join(SND, "music.ogg")]
    parts = ["[0:a]aresample=48000,loudnorm=I=-16:TP=-2:LRA=11[v]"]
    # music: about 20 LU under the voice; on only in the cold open and the outro
    parts.append(
        f"[1:a]aresample=48000,atrim=0:{dur},loudnorm=I=-16:TP=-2,volume=-20dB,"
        f"volume='if(lt(t,{oe - 2}),1,if(lt(t,{oe}),({oe}-t)/2,if(lt(t,{os_}),0,min(1,(t-{os_})/1.5))))':eval=frame[m]")
    labels = ["[v]", "[m]"]
    n = 2
    for role, times in c.items():
        if role not in GAIN:
            continue
        for t in times:
            inputs += ["-i", os.path.join(SND, f"{role}.ogg")]
            ms = int(t * 1000)
            g = -2 + GAIN[role] - peak_db(os.path.join(SND, f"{role}.ogg"))  # effect peak vs voice peak
            parts.append(f"[{n}:a]aresample=48000,volume={g:.1f}dB,"
                         f"adelay={ms}|{ms}[e{n}]")
            labels.append(f"[e{n}]")
            n += 1
    parts.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=first,"
                 f"atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(parts),
                                                      "-map", "[out]", "-ar", "48000", out]
    subprocess.run(cmd, check=True)
    print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
