# Kit

Working code for every graphic move in Constellation Studio. Python 3 with Pillow and NumPy, plus ffmpeg. Fonts: Poppins and Inter (Google Fonts) installed, or in `kit/fonts/`, or in a folder named by `CS_FONTS`.

| File | What it is |
|---|---|
| `constellation.py` | The drawing kit. `stage` (near-black with a violet corner glow), `sphere` (glass ball, violet-to-pink inner glow, star mesh that turns with `t`), `chapter_card`, `link_line`, `avatar_badge`, `branch` + `label_chip` + `dashed_box` (sphere to chips to a zone), `square_grid` + `stat_label` + `topic_card` (audiences), `step_panel`, `block_list` (with the lilac recap blocks), `tip_cards` + `face_card` ("5 things" with the face small), `question_card` and `caption_line` (over the face), `chapter_menu` (recap), `chip` (frosted chip on the sphere), `screen_card` (a real screenshot on white), `lower_third` (name pill), `hook_title` (title between the set and a cut-out presenter), `camera` (slow push), `placeholder_face` (storyboard stand-in), and the timing helpers `prog`, `ease`, `ease_out`. Every size scales from the frame width. Run it on its own for a smoke test: one still per move in `/tmp/cs-smoke/` |
| `demo.py` | A 14 second motion test built from the kit: chapter card rising, sphere with badge, link and topic cards, grid lighting in a wave, a list building and turning into lilac blocks, with slow pushes. The pattern for timing builds to words. `python3 demo.py frames/` then encode with ffmpeg |
| `mix.py` | Voice to -16 LUFS, the music bed looped at -34 LUFS and lifted in speech gaps, each effect placed on its cue time at its level, then -14 LUFS and true peak -1.5 dB. `python3 mix.py voice.wav cues.json mix.wav` |
| `stills/` | What the smoke test draws, with made-up words: sphere, chapter card, grid, step panel, block list, tip cards with face card, question card, recap menu, chip on the sphere, branch diagram |

How a beat is built: call the functions once per frame at 30 fps, and drive every build with `prog(t, word_time, 0.5)` so it lands on the spoken word. Pass `t` to `sphere()` so the stars keep turning, and wrap the frame in `camera(img, p, 0.02 to 0.03)` for the slow push. Settled text stays pixel-identical between frames (checked: 0 difference 0.4 s apart on a held chapter card).

Speed at 1920x1080 on one core: about 0.8 s a frame for a sphere beat, 0.25 s for a list or grid beat. Split long beats over processes with `demo.py --start/--end`, then:

```
ffmpeg -framerate 30 -i frames/%04d.png -i mix.wav -c:v libx264 -pix_fmt yuv420p -crf 16 -c:a aac -b:a 192k -shortest video.mp4
```

Face shots come from HeyGen. For `face_card()` and the step panel, read the HeyGen clip frame by frame with ffmpeg and pass each frame in. For `hook_title()`, render the hook spot on green, key it (`ffmpeg ... -vf chromakey=0x00FF00:0.12:0.05`) and pass the keyed frame as the cut-out.
