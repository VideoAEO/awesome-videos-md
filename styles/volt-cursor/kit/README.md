# Kit

| File | What it is |
|------|------------|
| `film/lib.js` | The drawing kit: colours, easing, text, slanted tags, `fly()` (a cursor on a path), `node()`, `slot()`, `wire()`, `mark()`, `send()`, `say()` |
| `film/scenes.js` | The twelve scenes. Each is one function of time, with its length in beats |
| `film/film.html` | Loads the fonts, the kit and the pictures |
| `film/cap.py` | Films the page: one 1920x1080 frame at a time, 30 a second |
| `board.py` | The skateboard scenes in Blender (needs a Python with `bpy`) |
| `render.sh` | Renders every picture and clip the film uses into `px/` |
| `assemble.py` | Joins the frames at full size (`film.mp4`), adds the music, cuts a loop per move. Edit the block at its top for your own film |
| `fonts/` | The fonts (Open Font License) |

Run it from inside this folder:

```
BLENDER_PY=/path/to/python-with-bpy bash render.sh     # about an hour on four cores; skip it if you use your own pictures
python3 film/cap.py frames 0 99                        # needs Playwright and Chrome
python3 assemble.py frames ../sounds/music.ogg out
```

To use your own pictures, save them in `px/` as `<name>-white.png` (the grey version) and `<name>-colour.png`, and clips as numbered frames in a folder, then change the names at the top of `scenes.js`.

To look at one moment, film a single frame: `python3 film/cap.py test 9.4 9.44`.
