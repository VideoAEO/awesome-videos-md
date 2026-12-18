# Kit

| File | What it is |
|------|------------|
| `draw.py` | Draws one frame of any shot type (`init`, `word`, `primitives`, `particles`, `carousel`, `stats`, `blobs`, `marquee`, `screen`, `end`) at any size, plus the HUD that sits on top. Each scene takes its progress `p` from 0 to 1, so the same call makes a still or every frame of a shot |
| `storyboard.py` | Takes a JSON list of shots and draws one still per shot and the storyboard sheet: `python storyboard.py shots.json out/ 1080 1920` |
| `render.py` | Takes `timeline.json` (shots on the beat, voice, music, effects) and renders the final MP4 at 30 fps with the hard cuts and shape wipes (tear, grow, card, steps, bars), glitches, the HUD and the mix: `python render.py timeline.json out.mp4` |
| `inspiration.mp4` | The inspiration video this style was drawn from, kept beside the code so the build can be compared with it frame by frame. Copy its look, never its brand, words, footage or sounds |

Needs Python 3 with Pillow and NumPy, ffmpeg, and the fonts Archivo Black, Instrument Serif Italic and JetBrains Mono (variable) in `kit/fonts/` or the folder named by `FONT_DIR`. Adapt the code to the script; don't start from scratch.
