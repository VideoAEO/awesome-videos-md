"""Mix a Wallpaper Split video's sound with ffmpeg: voice, the style's effects on their cue times,
the optional music bed, then the whole mix to -14 LUFS, true peak -1.5 dB.

    python3 mix.py voice.wav cues.json out.wav [--music] [--length SECONDS]

cues.json is a list of [seconds, "pop" | "click" | "fly" | "slide"], one per graphic moment, with the
loudest point of the sound on the frame where the icon lands, the tick appears or the layout move
starts. Example: [[1.62, "pop"], [1.90, "pop"], [2.80, "fly"], [4.20, "fly"], [4.72, "slide"]]

Levels (set as peak gain relative to the voice; see VIDEO.md "Sound"):
    voice      normalised to -16 LUFS first
    pop        about 22 dB under the voice peak
    click      about 24 dB under
    fly        about 20 dB under
    slide      about 22 dB under
    music      about 26 LU under the voice (the source runs with no music at all; leave it off
               unless I ask for it), lifted 6 dB on the opening split and the end
Effects closer than 0.12 s to the last one of the same kind are dropped, so a fast run of icons
gives a light patter, never a machine-gun.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.normpath(os.path.join(HERE, "..", "sounds"))
UNDER = {"pop": 22, "click": 24, "fly": 20, "slide": 22}
VOICE_PEAK_DB = -3.0  # a -16 LUFS voice peaks near here


def peak_db(path):
    out = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "max_volume" in line:
            return float(line.split(":")[1].split()[0])
    return 0.0


def main():
    args = sys.argv[1:]
    music = "--music" in args
    length = None
    if "--length" in args:
        i = args.index("--length")
        length = float(args[i + 1])
        del args[i:i + 2]
    args = [a for a in args if a != "--music"]
    if len(args) != 3:
        print(__doc__)
        sys.exit(1)
    voice, cues_path, out = args
    cues = sorted(json.load(open(cues_path)))
    kept, last = [], {}
    for t, kind in cues:
        if kind in UNDER and t - last.get(kind, -9) >= 0.12:
            kept.append((t, kind))
            last[kind] = t

    inputs = ["-i", voice]
    filters = ["[0:a]loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[v]"]
    mixins = ["[v]"]
    for n, (t, kind) in enumerate(kept, start=1):
        f = os.path.join(SOUNDS, f"{kind}.ogg")
        gain = VOICE_PEAK_DB - UNDER[kind] - peak_db(f)
        inputs += ["-i", f]
        ms = int(t * 1000)
        filters.append(f"[{n}:a]aresample=48000,volume={gain:.1f}dB,adelay={ms}|{ms}[e{n}]")
        mixins.append(f"[e{n}]")
    if music:
        n = len(kept) + 1  # music.ogg sits near -17 LUFS, so -25 dB puts it about 26 LU under the voice
        inputs += ["-stream_loop", "-1", "-i", os.path.join(SOUNDS, "music.ogg")]
        filters.append(f"[{n}:a]aresample=48000,volume=-25dB,volume='if(lt(t,8),2,1)':eval=frame[m]")
        mixins.append("[m]")
    filters.append(f"{''.join(mixins)}amix=inputs={len(mixins)}:normalize=0:duration=first[mx]")
    filters.append("[mx]loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[out]",
           "-ar", "48000"]
    if length:
        cmd += ["-t", str(length)]
    subprocess.run(cmd + [out], check=True)
    print(f"{out}: {len(kept)} effects{' + music' if music else ''}")


if __name__ == "__main__":
    main()
