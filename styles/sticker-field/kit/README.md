# Kit

| File | What it is |
|------|------------|
| `brand.js` | Your logo, name, address and colours. Start here. VIDEO.md says if the scene needs a change too |
| `common.js` | Timing curves, the logo drawing, the name and address lines, film grain, motion blur |
| `scene.js` | The move itself: the intro and the outro |
| `page.html` | The page the scene is drawn on. Fonts are set here |
| `film.py` | Films the page frame by frame and adds the sounds |
| `film.json` | Lengths, and the time and level of each sound |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `stickers/` | The 50 finished stickers, 17 pictures of each one turning |
| `tools/objects.py` | Builds and films the objects in Blender. Add your own here |
| `tools/sticker.py` | Adds the white edge and packs the pictures |

Set it up first: the steps are in `../tools.md`. Then run it from this folder.

```
python3 film.py still intro 0.3,1.3,2.6    # pictures at those seconds, in stills/
python3 film.py intro                      # out/intro.mp4
python3 film.py outro                      # out/outro.mp4
python3 film.py join                       # out/preview.mp4, the two joined

# only for new stickers
python tools/objects.py turns 17 mug,rocket   # films those objects turning, into turns/
python3 tools/sticker.py turns stickers rocket # white edge and packing. The last list is for the ones seen up close (NEAR in scene.js)
```

Add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js`, the canvas size in `page.html` and the viewport in `film.py`, then move the name and address so they fit.
