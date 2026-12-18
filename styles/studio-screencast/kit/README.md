# Kit

| File | What it is |
|------|------------|
| `screencast.py` | Draws every piece the style adds, with Pillow and NumPy: `full_bleed` (the recording as the frame, never zoomed), `cursor_spot` (soft yellow disc under the cursor, click pulse), `flyin` (a file window swinging in from the right in 3D, settling flat with a big soft shadow, swinging out down-left), `montage` (cold-open preview clip at 90% on the grey mat with the repeated name strip), `wordmark` (logo and name, big and white, over the presenter), `lower_third` (the red-slashed follow strip). For general vibe: `generic_app` (unbranded light-mode assistant with a prompt box on a pale blue glow), `generic_doc` (a document window for fly-ins), `studio_plate` (dark warm studio stand-in, for tests only) |
| `mix.py` | Voice-led mix: voice to -16 LUFS, music only under the cold open and the close (about 20 LU under), click, swish and open on their cue times at their levels, then -14 LUFS and true peak -1.5 dB. `python3 mix.py voice.wav cues.json mix.wav` (the cue file format is at the top of the script) |

Smoke test, 10 seconds of every piece (presenter + wordmark, three preview clips, a screen take with typing, a click and a file fly-in, the follow strip):

```
python3 screencast.py demo /tmp/ss-demo        # frames + demo.mp4 (about a minute)
python3 screencast.py still 6.9 /tmp/ss.png    # one frame
```

Call the drawing functions once per frame at 30 fps, animating their times. A screen recording is read frame by frame with ffmpeg, passed through `full_bleed()`, then `cursor_spot()` at the cursor position for that frame (from a cursor log, or found by template matching), then `flyin()` if a file is up. The recording itself is never scaled or moved, so its text never shimmers.
