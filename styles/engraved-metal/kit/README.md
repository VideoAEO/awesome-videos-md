# Kit

| File | What it is |
|------|------------|
| `brand.js` | Your logo, name, address and colours. Start here. VIDEO.md says if the scene needs a change too |
| `common.js` | Timing curves, the logo drawing, the name and address lines, film grain, motion blur |
| `scene.js` | Adds the background, the flat logo and the words around the metal plate. It needs the pictures from `plate.py` |
| `page.html` | The page the scene is drawn on. Fonts are set here |
| `film.py` | Films the page frame by frame and adds the sounds |
| `film.json` | Lengths, and the time and level of each sound |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `plate.py` | The metal plate, the light and the camera in Blender |
| `shapes.py` | Turns the logo in `brand.js` into solid shapes |

Run it from this folder.

```
# with the Python that has bpy (Blender)
python shapes.py                           # checks the logo's shapes
SC=40 SPP=16 python plate.py intro 0,30,60,90,120   # small test pictures, in plate/intro/. Delete the plate folder after
python plate.py intro                      # every frame of the metal, then the same for outro
python plate.py outro

# with the Python that has playwright, once the metal is there
python3 film.py intro                      # out/intro.mp4
python3 film.py outro                      # out/outro.mp4
python3 film.py join                       # out/preview.mp4, the two joined
```

Add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js` and in `plate.py`, the canvas size in `page.html` and the viewport in `film.py`. Delete `plate/`, film the metal again, then move the name and address so they fit.
