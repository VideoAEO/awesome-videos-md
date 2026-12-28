# Kit

| File | What it is |
|------|------------|
| `brand.js` | Your name, logo, colours, words, cards, and which part of your footage to use. Start here |
| `prep.py` | Cuts the speaker out of the footage and paints the room in your colour |
| `scene.js` | The moves: the intro and the outro |
| `page.html` | The page they are drawn on. Fonts and sizes are set here |
| `film.py`, `film.json` | Films the page frame by frame. Lengths are in the .json |
| `logo.svg` | The example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |

Our footage is not included. Bring your own clip. Then run this from the folder:

```
python3 prep.py my-clip.mp4                     # work/, once per clip and once more if your colour changes
python3 film.py still intro 1.74,3.3,6.9,10.7   # pictures at those seconds, in stills/
python3 film.py intro                           # out/intro.mp4
python3 film.py outro                           # out/outro.mp4
```

The `clip` numbers in `brand.js` belong to our footage. Change them to fit yours before you film.
