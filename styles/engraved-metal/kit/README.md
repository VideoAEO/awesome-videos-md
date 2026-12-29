# Kit

`intro/` makes the speaker intro. The other files make the full-screen outro.

| File | What it is |
|------|------------|
| `intro/brand.js` | The speaker's name, the subtitles, which part of your footage to use, and where the logo sits |
| `intro/move.js` | The small logo move beside the speaker |
| `intro/intro.js` | The rest of the intro: your footage, the name card, the subtitles, motion blur |
| `intro/film.py` | Films the intro |
| `brand.js` | Your logo, name, address and colours, for both clips. Start here |
| `common.js` | Shared parts of the outro: timing curves, the logo drawing, the name and address lines |
| `scene.js` | Adds the background, the flat logo and the words around the metal plate. It needs the pictures from `plate.py` |
| `page.html` | The page the outro is drawn on. Fonts are set here |
| `film.py` | Films the outro frame by frame and adds the sounds |
| `film.json` | Lengths, and the time and level of each sound |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `plate.py` | The metal plate, the light and the camera in Blender |
| `shapes.py` | Turns the logo in `brand.js` into solid shapes |

Our footage is not included. Bring your own clip. Set the tools up first: the steps are in `../tools.md`. Then run this from this folder.

```
python3 intro/film.py footage my-clip.mp4   # cuts your clip into frames, once per clip
python3 intro/film.py still 1,5.62,7.2      # pictures at those seconds, in stills/
python3 intro/film.py                       # out/intro.mp4

# the metal plate of the outro, with the Python that has bpy (Blender)
python shapes.py                            # checks the logo's shapes
SC=40 SPP=16 python plate.py outro 0,30,60  # small test pictures. Delete the plate folder after
python plate.py outro                       # every frame of the metal

# then, with the Python that has playwright
python3 film.py outro                       # out/outro.mp4
```

The `clip` numbers in `intro/brand.js` belong to our footage. Change them to fit yours before you film.

**Nobody on camera?** `python3 film.py intro` makes a short logo-only intro with the full-screen move instead.

For the outro: add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js` and in `plate.py`, the canvas size in `page.html` and the viewport in `film.py`. Delete `plate/`, film the metal again, then move the name and address so they fit.
