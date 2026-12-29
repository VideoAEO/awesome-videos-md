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
| `scene.js` | The outro |
| `page.html` | The page the outro is drawn on. Fonts are set here |
| `film.py` | Films the outro frame by frame and adds the sounds |
| `film.json` | Lengths, and the time and level of each sound |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `stickers/` | The 50 finished stickers, 17 pictures of each one turning |
| `tools/objects.py` | Builds and films the objects in Blender. Add your own here |
| `tools/sticker.py` | Adds the white edge and packs the pictures |

Our footage is not included. Bring your own clip. Set the tools up first: the steps are in `../tools.md`. Then run this from this folder.

```
python3 intro/film.py footage my-clip.mp4   # cuts your clip into frames, once per clip
python3 intro/film.py still 1,5.6,7.2       # pictures at those seconds, in stills/
python3 intro/film.py                       # out/intro.mp4
python3 film.py still outro 0.7,1.5,5       # pictures of the outro
python3 film.py outro                       # out/outro.mp4

# only for new stickers
python tools/objects.py turns 17 mug,rocket   # films those objects turning, into turns/
python3 tools/sticker.py turns stickers rocket # white edge and packing. The last list is for the ones seen up close (NEAR in scene.js)
```

The `clip` numbers in `intro/brand.js` belong to our footage. Change them to fit yours before you film.

**Nobody on camera?** `python3 film.py intro` makes a short logo-only intro with the full-screen move instead.

For the outro: add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js`, the canvas size in `page.html` and the viewport in `film.py`, then move the name and address so they fit.
