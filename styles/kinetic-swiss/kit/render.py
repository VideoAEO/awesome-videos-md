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
    {"scene": "word", "start": 1.5, "end": 3.5, "label": "Type", "in": "cut",
     "args": {"words": ["MOVE", "SHAPE", "bend", "BREAK"]}},
    {"scene": "primitives", "start": 3.5, "end": 5.0, "label": "Form", "in": "tear"},
    ...
  ],
  "sfx": [ {"file": "../sounds/swipe.ogg", "at": 2.0, "db": -14}, ... ]
}

Shot starts and ends sit on beats (60 / bpm seconds apart). Each shot is
drawn by draw.SCENES with p running 0 to 1 across the shot, then draw.hud()
goes on top; the HUD label scrambles and settles at each new shot.

Each shot may name how it comes in with "in":
  "cut"   hard cut with a 2-frame shove (use it into a red shot)
  "tear"  jagged rising line, bottom left to top right
  "grow"  a circle grows out of the old shot's main shape and fills the frame
  "card"  one card grows from the middle into the whole frame
  "steps" a staircase of blocks climbs in from the right
  "bars"  staggered horizontal bars slide in from the left
Every transition but "cut" takes the last 5 frames of the outgoing shot and
lands its last frame on the beat. "glitch": [seconds] adds band-shift glitches.
Frames are piped straight into ffmpeg.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import DARK, RED, SCENES, Frame, hud  # noqa: E402

FPS = 30


TRANS_FRAMES = 5  # every transition takes 5 frames (about 0.17 s) and ends exactly on the beat


def wipe_mask(kind, q, w, h, u):
    """White where the incoming shot shows, at transition progress q (0 to 1)."""
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    if kind == "tear":      # a jagged rising line sweeps up from the bottom left
        base = h * (1.25 - 1.6 * q)
        pts = [(x, base - x * 0.55 + (40 * u if (x // int(70 * u)) % 2 else -40 * u)) for x in range(0, w + int(70 * u), int(70 * u))]
        d.polygon(pts + [(w, h), (0, h)], fill=255)
    elif kind == "grow":    # a circle grows from the shot's main shape until it fills the frame
        r = (math.hypot(w, h) * 0.6) * q ** 1.6
        d.ellipse([w * 0.5 - r, h * 0.42 - r, w * 0.5 + r, h * 0.42 + r], fill=255)
    elif kind == "card":    # one card grows from the middle into the whole frame
        cw, ch = w * (0.2 + 0.8 * q), h * (0.16 + 0.84 * q)
        d.rounded_rectangle([w / 2 - cw / 2, h * 0.45 - ch / 2, w / 2 + cw / 2, h * 0.45 + ch / 2], radius=30 * u * (1 - q) + 1, fill=255)
    elif kind == "steps":   # a staircase of blocks climbs in from the right
        n = 6
        for i in range(n):
            reach = min(1.0, max(0.0, q * 1.6 - i * 0.12))
            d.rectangle([w - w * reach, h * i / n, w, h * (i + 1) / n], fill=255)
    elif kind == "bars":    # horizontal bars slide in from the left, staggered
        n = 9
        for i in range(n):
            reach = min(1.0, max(0.0, q * 1.5 - (i % 3) * 0.2))
            d.rectangle([0, h * i / n, w * reach, h * (i + 1) / n], fill=255)
    else:                   # "cut"
        if q >= 1:
            d.rectangle([0, 0, w, h], fill=255)
    return m


def shot_frame(tl, fr, i, t):
    s = tl["shots"][i]
    p = min(1.0, max(0.0, (t - s["start"]) / max(1e-6, s["end"] - s["start"])))
    return SCENES[s["scene"]](fr, p, **s.get("args", {}))


def frame_at(tl, fr, t, total):
    shots = tl["shots"]
    i = next((k for k, s in enumerate(shots) if s["start"] <= t < s["end"]), len(shots) - 1)
    s = shots[i]
    img = shot_frame(tl, fr, i, t)
    # the incoming shot's transition runs over the last frames of this shot
    if i + 1 < len(shots):
        kind = shots[i + 1].get("in", "cut")
        left = s["end"] - t
        if kind != "cut" and left < TRANS_FRAMES / FPS:
            q = 1 - left / (TRANS_FRAMES / FPS)
            nxt = shot_frame(tl, fr, i + 1, shots[i + 1]["start"])
            img = Image.composite(nxt, img, wipe_mask(kind, q, fr.w, fr.h, fr.u))
    since = t - s["start"]
    if i > 0 and s.get("in", "cut") == "cut" and since < 2 / FPS:
        # a hard cut gets a 2-frame sideways shove
        img = Image.fromarray(np.roll(np.asarray(img), -int(fr.w * 0.05 * (1 - since * FPS / 2)), axis=1))
    if s.get("glitch") and any(abs(t - g) < 2.5 / FPS for g in s["glitch"]):
        # glitch: slice the frame into bands and shift alternate bands
        a = np.asarray(img).copy()
        band = max(8, fr.h // 24)
        for y in range(0, fr.h, band * 2):
            a[y:y + band] = np.roll(a[y:y + band], int(fr.w * 0.04), axis=1)
        img = Image.fromarray(a)
    return hud(img, fr, series=tl.get("series", "SERIES"), t=t, total=total, chapter=i,
               chapters=len(shots) - 1, label=s.get("label", s["scene"]), bpm=tl.get("bpm", 120),
               dark=s["scene"] in DARK, since=since)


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
