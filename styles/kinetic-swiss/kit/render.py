"""Render a Kinetic Swiss video from a timeline, then mix the sound.

    python render.py timeline.json out.mp4

timeline.json:
{
  "size": [1080, 1920],
  "bpm": 120,
  "series": "BRAND '27",
  "voice": "voice.mp3",               # optional
  "music": "../sounds/music.ogg",
  "music_start": 0.0,                 # seconds into the music file
  "shots": [
    {"scene": "word", "start": 0.0, "end": 2.0, "label": "Type",
     "args": {"words": ["MOVE", "SHAPE"]}},
    ...
  ],
  "sfx": [ {"file": "../sounds/swipe.ogg", "at": 2.0, "db": -14}, ... ]
}

Shot starts and ends should sit on beats (60 / bpm seconds apart).
Each shot is drawn by draw.SCENES with p running 0 to 1 across the shot,
then draw.hud() goes on top. A 2-frame red flash and a 3-frame slide mark
every cut. Frames are piped straight into ffmpeg.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import DARK, RED, SCENES, Frame, hud  # noqa: E402

FPS = 30


def frame_at(tl, fr, t, total):
    shots = tl["shots"]
    i = next((k for k, s in enumerate(shots) if s["start"] <= t < s["end"]), len(shots) - 1)
    s = shots[i]
    p = (t - s["start"]) / max(1e-6, s["end"] - s["start"])
    img = SCENES[s["scene"]](fr, p, **s.get("args", {}))
    since = t - s["start"]
    if i > 0 and since < 3 / FPS:
        # the cut: a short push from the side, and a red flash on the first two frames
        shift = int(fr.w * 0.06 * (1 - since * FPS / 3))
        img = Image.fromarray(np.roll(np.asarray(img), -shift, axis=1))
        if since < 2 / FPS and s["scene"] not in ("word", "marquee"):
            img = Image.blend(img, Image.new("RGB", img.size, RED), 0.35)
    return hud(img, fr, series=tl.get("series", "SERIES"), t=t, total=total, chapter=i,
               chapters=len(shots) - 1, label=s.get("label", s["scene"]), bpm=tl.get("bpm", 120),
               dark=s["scene"] in DARK)


def render(tl, out):
    w, h = tl.get("size", [1080, 1920])
    fr = Frame(w, h)
    total = tl["shots"][-1]["end"]
    silent = out + ".video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", silent],
                          stdin=subprocess.PIPE)
    for n in range(int(round(total * FPS))):
        ff.stdin.write(frame_at(tl, fr, n / FPS, total).tobytes())
    ff.stdin.close()
    ff.wait()
    mix(tl, silent, out, total)
    os.remove(silent)


def mix(tl, video, out, total):
    base = os.path.dirname(os.path.abspath(out))
    ins, filt, labels = ["-i", video], [], []
    k = 1
    if tl.get("voice"):
        ins += ["-i", tl["voice"]]
        filt.append(f"[{k}:a]loudnorm=I=-15:TP=-1.5,asplit=2[vo][vk]")
        labels.append("[vo]")
        k += 1
    if tl.get("music"):
        ins += ["-ss", str(tl.get("music_start", 0)), "-i", tl["music"]]
        m = f"[{k}:a]atrim=0:{total},afade=t=in:d=0.3,afade=t=out:st={total - 1.2}:d=1.2,volume=-12dB"
        if tl.get("voice"):
            filt.append(m + "[mraw]")
            filt.append("[mraw][vk]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[mus]")
        else:
            filt.append(m + "[mus]")
        labels.append("[mus]")
        k += 1
    for fx in tl.get("sfx", []):
        ins += ["-i", fx["file"]]
        ms = int(fx["at"] * 1000)
        filt.append(f"[{k}:a]volume={fx.get('db', -14)}dB,adelay={ms}|{ms}[s{k}]")
        labels.append(f"[s{k}]")
        k += 1
    if not labels:
        os.replace(video, out)
        return
    filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,loudnorm=I=-15:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(total), out], check=True, cwd=base)


if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])
