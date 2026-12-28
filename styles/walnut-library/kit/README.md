# Kit

The library is a Blender scene. Everything else is one web page, where `draw(scene, frame)` paints that exact frame, so every render comes out the same.

| File | What it is |
|------|------------|
| `blender/room.py` | The library: walls, books, chair, lamps, clock and desk, and six cameras (wide, wall, near, clock, desk, chair) |
| `blender/light.py` | Turns a render into a finished picture (film-like contrast, colours) |
| `room_pictures.py` | Makes the pictures the page uses, with the lamps switching on as the words appear |
| `room/` | Our finished pictures, so you can film the scenes without rendering first |
| `wl.js`, `page.html` | The scenes. Words, numbers and timings are in each scene |
| `cap.py` | Films the scenes frame by frame in Chrome |
| `assemble.sh` | Joins the scenes into one film, and makes short loops of each |
| `dust.jpg` | The dusty page behind the notice card, made in code |
| `*.ttf` | Newsreader and Instrument Sans (Open Font License) |

## Make the video

```
pip install playwright
python cap.py face room out all      # films all eight scenes (one scene: open, two frames: open:20,60)
bash assemble.sh out film            # joins them: film/analysis/hero.mp4
```

No speaker? Use `none` in place of `face`. The two speaker scenes are left out and the rest is joined.

The result is silent. Add your voice and music like this:

```
ffmpeg -i film/analysis/hero.mp4 -i voice.wav -i music.mp3 -filter_complex "[2:a]volume=-17dB[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -shortest final.mp4
```

This assumes the voice and the music start about equally loud. Listen, and change `-17dB` if you need to.

## Render the room

Use a Python 3.13 environment with `pip install bpy OpenEXR numpy opencv-python-headless playwright`.

```
cd kit
python blender/room.py wide exr 28 100 base,desk,shelf,lamp,top,mask
for s in wall near clock desk chair; do python blender/room.py $s exr 40 75 all; done
python room_pictures.py exr room
```

After the script name come: camera, output folder, samples, size in percent, and which lights (`all` for everything in one picture). On four processor cores with no graphics card, each picture takes a few minutes. For a quick look, use 16 samples at 50 percent.

## Add your speaker

The page starts at second 14 of a clip in the example. Cut your own clip so the first word is at the start of the frames:

```
mkdir -p face && ffmpeg -i speaker.mp4 -vf fps=25,scale=1920:-2 -q:v 2 face/%04d.jpg
```

Then change `from` in the `presenter(...)` calls in `wl.js`: 14 means the first frame. The close shot in the example starts at 20.2, so it needs at least 9 seconds of footage.

Scenes: open 4.4 s, words 4.4, pics 2.8, lines 4, app 7, near 2.6, notice 4.2, close 2.2.
