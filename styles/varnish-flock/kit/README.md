# Kit

| File | What it is |
|------|------------|
| `film.py` | The whole film. Scene start times are at the top, one function per scene |
| `vf.py` | The drawing tools: layers with depth, torn paper, labels, word pictures, marker, birds |
| `prep.py` | Cuts the pictures in `art/` into the layers in `layers/` |
| `as.sh` | Makes a loop per move, key frames and small copies |
| `art/` | The museum pictures, all open access (CC0). See `CREDITS.md` |
| `fonts/` | Sometype Mono, Hanken Grotesk and Source Serif 4 (Open Font License, texts included) |

Run from this folder:

```
mkdir -p layers && python3 prep.py
python3 film.py film.mp4
bash as.sh film.mp4 out
```

One moment only: `mkdir -p stills && python3 film.py still 'stills/%05.2f.png' 3 15.9 28`. Part of the film: `python3 film.py part.mp4 17 23`.
