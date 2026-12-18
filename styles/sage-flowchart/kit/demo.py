"""A 14 second demo of every Sage Flowchart beat, built only from sage.py:
presenter with a bar -> section title -> flowchart building -> cards on the
sage stage -> chart page -> presenter with pills. Use it to check the kit
works and as the pattern for a real render script.

    python3 demo.py frames/ [face.mp4]       # 420 PNG frames at 1920x1080, 30 fps
    python3 demo.py still 6.5 out.png [face.mp4]

Without face.mp4 the presenter shots use placeholder_room(). With a HeyGen
clip, its frames are read with ffmpeg and the overlays drawn on top.
Then:  python3 mix.py demo-cues.json /tmp/sage-mix.wav
       ffmpeg -framerate 30 -i frames/%04d.png -i /tmp/sage-mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -shortest demo.mp4
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

import sage as K

W, H, FPS, DUR = 1920, 1080, 30, 14.0
HERE = os.path.dirname(os.path.abspath(__file__))

# beat list: (start, end, kind). Crossfade 0.4 s between presenter and graphic pages,
# hard cut between two graphic pages, as the style does.
BEATS = [(0.0, 3.2, "face_bar"), (3.2, 5.0, "title"), (5.0, 8.6, "flow"),
         (8.6, 11.0, "cards"), (11.0, 12.6, "chart"), (12.6, 14.0, "face_pills")]
FACE = {"face_bar", "face_pills"}

NODES, EDGES = K.demo_flow()
S = K.scale_of(W, H)
CARD1 = K.card_layer(980 * S, "settings.json",
                     ['{', '  "mode": "review",', '  "allow": ["read", "draft"],',
                      '  "ask": ["send"],  // a person signs off', '  "deny": ["delete"]', '}'], S)
CARD2 = K.card_layer(640 * S, "Terminal", ["$ run check", "  3 items waiting", "", "Send all three?", "> 1. Yes", "  2. No"],
                     S, kind="terminal")

_face_frames = None


def face_frame(t, face_path):
    global _face_frames
    if not face_path:
        return K.placeholder_room(W, H)
    if _face_frames is None:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", face_path, "-vf", f"fps={FPS},scale={W}:{H}",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _face_frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    i = min(int(t * FPS), len(_face_frames) - 1)
    return Image.fromarray(_face_frames[i])


def beat_frame(kind, lt, t, face_path):
    if kind == "face_bar":
        return K.side_bars(face_frame(t, face_path), lt, [("Before", 22, False), ("After", 88, True)],
                           start=0.4, title="Sent right first time")
    if kind == "title":
        return K.title_page(W, H, "How the check works", lt, start=0.3)
    if kind == "flow":
        return K.flowchart(W, H, NODES, EDGES, lt - 0.2)
    if kind == "cards":
        return K.card_stage(W, H, [dict(layer=CARD1, x=300, y=230, at=0.1), dict(layer=CARD2, x=1000, y=430, at=0.8)], lt)
    if kind == "chart":
        return K.chart_page(W, H, "Errors caught before sending", "Share of test runs, by setup",
                            [("Manual", 31, False), ("Rules", 54, False), ("Check", 88, True)], lt, start=0.2)
    if kind == "face_pills":
        return K.pills(face_frame(t, face_path), ["Request", "Check", "Send"], lt, [0.1, 0.45, 0.8])


def frame(t, face_path=None):
    for i, (a, b, kind) in enumerate(BEATS):
        if a <= t < b or (i == len(BEATS) - 1 and t >= a):
            im = beat_frame(kind, t - a, t, face_path)
            # crossfade in from the previous beat if one side is the presenter
            if i > 0 and t - a < 0.4 and (kind in FACE) != (BEATS[i - 1][2] in FACE):
                pa, pb, pk = BEATS[i - 1]
                prev = beat_frame(pk, t - pa, t, face_path)
                im = K.crossfade(prev, im, (t - a) / 0.4)
            return im


CUES = {"duration": DUR, "cues": [["bar", 0.5], ["bar", 0.8], ["node", 5.2], ["draw", 5.55], ["node", 5.8],
                                   ["draw", 6.15], ["node", 6.4], ["node", 6.6], ["node", 8.7], ["node", 9.4],
                                   ["bar", 11.2], ["click", 12.7], ["click", 13.05], ["click", 13.4]]}

if __name__ == "__main__":
    json.dump(CUES, open(os.path.join(HERE, "demo-cues.json"), "w"))
    if sys.argv[1] == "still":
        frame(float(sys.argv[2]), sys.argv[4] if len(sys.argv) > 4 else None).save(sys.argv[3])
    else:
        out = sys.argv[1]
        face = sys.argv[2] if len(sys.argv) > 2 else None
        os.makedirs(out, exist_ok=True)
        lo, hi = (int(x) for x in os.environ.get("RANGE", f"0 {int(DUR * FPS)}").split())
        for f in range(lo, hi):
            frame(f / FPS, face).save(os.path.join(out, f"{f:04d}.png"), compress_level=1)
