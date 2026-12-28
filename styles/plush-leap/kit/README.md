# Kit

| File | What it is |
|------|------------|
| `plush.py` | The character: fuzzy tubes and felt patches posed from numbers (`lean`, `hyaw`, `lhx`, `mouth`, `sq`...), the spring ears, the lights and the camera |
| `scenes.py` | The seven scenes: `bench`, `beads`, `packs`, `bars`, `pair`, `lawn`, `dance`. Key poses and landing times are at the top of each |
| `screens.html` | Draws the phone screens, the sky and the end title |
| `shot.py`, `tex.py` | Save those drawings as pictures |
| `assemble.py` | Puts the layers together and adds the music |
| `fonts/` | Nunito (Open Font License) |

Run it from this folder. `BLENDER_PY` is the Python that has `bpy`; `python3` is one that has Playwright, NumPy and Pillow.

```
export BLENDER_PY=/path/to/blender-venv/bin/python   # any Python with `pip install bpy`
mkdir -p work/tx
for s in bench packs bars pair lawn; do $BLENDER_PY scenes.py $s --shots; done    # list the screens each scene needs
python3 tex.py bench packs bars pair lawn                                          # draw them
$BLENDER_PY scenes.py packs --draft --every 4                                     # quick look, in work/d
for s in bench beads packs bars pair lawn dance; do $BLENDER_PY scenes.py $s; done # full frames, in work/r
mkdir -p out; python3 assemble.py hero out ../sounds/music.mp3 1.66
```

The `1.66` is how far into the track the film starts, in seconds, so that the cuts land on the beat. For another track, find its beat and change `BEAT` too.

A full render skips frames that are already there, so you can stop and start it. Scene lengths in beats are in `ORDER` in `assemble.py`, and in frames in `NF` in `scenes.py`. Everything is 1280x720. For another size of the same shape, pass `--size 1920x1080` to `scenes.py` and change the 1280 and 720 in `assemble.py`, `shot.py` and the sky and title in `screens.html`. `assemble.py still <scene> <frame> out.jpg` makes one finished picture, once that frame is rendered in full size.

`shot.py` expects Chrome at `/usr/bin/google-chrome`; change the path if yours is elsewhere.
