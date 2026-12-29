# Kit

`intro/` makes the speaker intro. The other files make the full-screen outro.

| File | What it is |
|------|------------|
| `intro/brand.js` | The speaker's name, the subtitles, which part of your footage to use, and where the logo sits |
| `intro/move.js` | The small logo move beside the speaker |
| `intro/intro.js` | The rest of the intro: your footage, the name card, the subtitles, motion blur |
| `intro/film.py` | Films the intro |
| `brand.js` | Your logo, name, address and colours, for both clips. Start here |
| `common.js` | Shared helpers for the finish |
| `scene.js` | The finish: flat logo and words |
| `page.html` | The page the finish is drawn on |
| `film.py` | Joins everything into a video |
| `film.json` | Lengths, and the time and level of each sound |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `scene3d.py` | The 3D scene |
| `lib.py` | Shared Blender helpers |

Our footage is not included. Bring your own clip. Set the tools up first: the steps are in `../tools.md`. Then run this from this folder.

```
python3 intro/film.py footage my-clip.mp4   # cuts your clip into frames, once per clip
python3 intro/film.py still 1,5.65,7.2      # pictures at those seconds, in stills/
python3 intro/film.py                       # out/intro.mp4
python3 film.py still outro 0.6,1.05,5.8    # pictures of the outro
python3 film.py outro                       # out/outro.mp4
```

The `clip` numbers in `intro/brand.js` belong to our footage. Change them to fit yours before you film.

**Nobody on camera?** `python3 film.py intro` makes a short logo-only intro with the full-screen move instead.

For the outro: the 3D frames can stop and start again: finished ones are kept. Add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js`, the canvas in `page.html`, the viewport in `film.py` and `reset()` in `scene3d.py`.
