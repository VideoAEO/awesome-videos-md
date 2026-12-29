# Kit

| File | What it is |
|------|------------|
| `pd.py` | The whole film, 1920x1080. The numbers and colours are in `ROWS`, scene lengths in `TIME`, words in each scene |
| `paint.py` | Paints the watercolour colours and the paper from random noise. Colours are in `P`; change a number at the end of a row for a new pattern |
| `icons.py` | Draws the small ink icons in Chrome |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Montserrat (Open Font License, text included) |

The paint files are about 45 MB, so we don't include them. Make them first (a minute or two), then render from the folder that holds `kit/`:

```
pip install numpy scipy opencv-python-headless pillow playwright
python3 kit/paint.py kit/tex
python3 kit/icons.py kit/tex
python3 kit/pd.py frames wash flood horizon rank grow inside scene grey end
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/pd.py test rank:60`. To use four cores, add `:0/4`, `:1/4`, `:2/4` and `:3/4` after a scene name in four windows.
