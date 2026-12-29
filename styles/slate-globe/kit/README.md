# Kit

| File | What it is |
|------|------------|
| `places.js` | The list: one row for each customer, with place, longitude, latitude, type and date. **Replace this first** |
| `sg.js` | The drawing kit: globe, camera flight, colours, icons and text |
| `film.js` | The example: stop times, camera path, numbers, cards, ranking, timeline and rows |
| `film.html` | The page that draws it. `render(t)` draws second `t` |
| `capture.py` | Saves frames from the page |
| `as.sh` | Joins the frames, adds the music, and makes the loops and stills. Its frame numbers fit our example, so change them for yours |
| `pics.py` | The three card pictures, made in Blender |
| `mkworld.py` | Packs the map files into `data/world.js` |
| `lib/` | D3 7 and TopoJSON client 3 (ISC licence) |
| `fonts/` | JetBrains Mono (Open Font License, text included) |

Run it in this folder:

```
pip install playwright                  # uses the Google Chrome on your computer
python3 mkworld.py                      # once: downloads the map shapes
python3 capture.py fr 0 1230            # all frames. Use "z 380 381" for one still
bash as.sh fr music.mp3 out
```

- `capture.py` looks for Chrome at `/usr/bin/google-chrome`. Set `CHROME` to its path on your computer.
- Render faster by running several ranges at once, for example `0 615` and `615 1230`.
- The count, the list, the bars, the timeline columns and the final rows all come from `places.js`.

## What to change in film.js for a new list

| Part | What it sets |
|------|--------------|
| `LD`, `YR` and the line after them | When each stop lands, and which date the film shows at each second |
| `NAME` | The entries that get a card: name, place, sentence, picture and two facts. The key is the place name in `places.js` |
| `IM` | The card pictures to load |
| `camera` | Where the camera is at each second: the stops `A`, `B` and `C`, and the turning globe |
| `hud` | The headings, and the second number. Ours is an estimate: 480 invoices a year for each customer |
| `ERA` and the years in `strip` (2009, 2027 and 18) | The timeline's first and last year and its chapter names |
| The title and closing lines in `render` | All the words at the start and the end |
| `RX`, `RY`, `CW` and `RH` | Spacing of the final rows. The longest row holds 28 |

## Credit

Made with Natural Earth, free vector map data from naturalearthdata.com (public domain), partly through the world-atlas package.
