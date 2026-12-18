"""Build the face track render.py expects: your HeyGen clips placed at their start times on one
timeline the length of the voice-over, black where there is no face (only the face spots get rendered).

    python3 facetrack.py spans.json voice.wav face.mp4

spans.json: [{"file": "heygen/01.mp4", "start": 0.0}, {"file": "heygen/02.mp4", "start": 41.2}, ...]
Each clip is a HeyGen render of exactly the voice between its start and end (cut the voice-over at
those times, send each piece to HeyGen with 0.3 s of handle each side, then trim the handles off).
"""
import json, subprocess, sys

spans, voice, out = sys.argv[1], sys.argv[2], sys.argv[3]
S = json.load(open(spans))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", voice],
                           capture_output=True, text=True).stdout)
ins = ["-f", "lavfi", "-i", f"color=black:s=1920x1080:r=30:d={dur:.3f}"]
fc, last = [], "[0:v]"
for i, sp in enumerate(S, 1):
    ins += ["-i", sp["file"]]
    fc.append(f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setpts=PTS-STARTPTS+{sp['start']}/TB[f{i}]")
    fc.append(f"{last}[f{i}]overlay=0:0:eof_action=pass[v{i}]")
    last = f"[v{i}]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", last,
                "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
print("wrote", out, f"{dur:.1f} s with", len(S), "face spots")
