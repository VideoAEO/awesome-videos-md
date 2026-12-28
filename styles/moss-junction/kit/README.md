# Kit

| File | What it is |
|------|------------|
| `lib.py` | The model shop: paints, track, trees, houses, engine, wagons, people, the glowing backdrop, light and camera |
| `sets.py` | The ground, the water and the layout of the track |
| `scenes.py` | The seven scenes. Each one is a function of time, so any second can be rendered alone |
| `ink.py`, `glyphs.js` | The marker drawing, stroke by stroke, and the printed chart card |
| `trace_font.py` | Turns a font into pen strokes (this made `glyphs.js` from Patrick Hand) |
| `compose.py` | Finishes each frame and adds the captions |
| `assemble.py` | Joins the scenes and adds the music. Also makes the loops, stills and preview GIF |
| `fonts/` | Urbanist and Patrick Hand (Open Font License) |

Set up once, in its own Python 3.13 environment:

```
pip install bpy numpy pillow      # Blender as a Python module. Also needs ffmpeg
```

Run it:

```
python scenes.py town stills 80 24 960                  # one still: scene, folder, frame, quality, width
for m in town passby turn route stacks board wide; do python scenes.py $m frames/$m : 14 1280; done
python compose.py frames
python assemble.py out music.mp3
```

- `:` means every frame. Finished frames are skipped, so you can stop and start again.
- `music.mp3` is any track you may use. Ours is "Champ de tournesol" by Komiku (CC0), from OpenGameArt.
- Change the words in `compose.py`, `ink.py` and the signs and cards in `scenes.py`.
