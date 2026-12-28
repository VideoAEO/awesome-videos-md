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

Set it up first: the steps are in `../tools.md`. Then run it from this folder.

```
python3 film.py still intro 0.3,1.3,2.8    # pictures at those seconds, in stills/
python3 film.py intro                      # out/intro.mp4
python3 film.py outro                      # out/outro.mp4
python3 film.py join                       # out/preview.mp4, the two joined
```

Run `npm install three` in this folder first (we used version 0.188.0). Add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js`, the canvas size in `page.html` and the viewport in `film.py`, then move the name and address so they fit.
