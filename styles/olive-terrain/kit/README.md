# Kit

| File | What it is |
|------|------------|
| `tools/fetch.py`, `fetch8.py` | Download the height data into `data/` (about 2,700 small tiles) |
| `tools/world.py` | Bends and mixes the real heights into our invented world. For real places, replace this file |
| `tools/bake.py` | Paints the map: colours, light and coast edges |
| `tools/oldmap.py` | The same world as an old printed chart |
| `tools/lighthouse.py` | The lighthouse, made in Blender (`pip install bpy`) |
| `tools/ot.py` | The drawing kit: camera, names, bars, pins, lines, lights, wedge, captions |
| `tools/film.py` | Every scene of the example |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Archivo, Barlow Semi Condensed and IM Fell English SC (Open Font License, texts included) |

We don't include our speaker footage. Put about 10 seconds of yours (1920x1080) in `data/`, then run this in the `kit/` folder:

```
mkdir -p data z fr
ffmpeg -i you.mp4 -vf fps=30 -start_number 0 -q:v 2 data/face_%04d.jpg
python3 tools/fetch.py && python3 tools/fetch8.py
python3 tools/bake.py world && python3 tools/bake.py core && python3 tools/oldmap.py
python3 tools/lighthouse.py
for i in 0 1 2 3; do python3 tools/film.py part $i 4 & done; wait
bash as.sh fr out
```

To see one frame only: `python3 tools/film.py still globe@5.0` (it lands in `z/`).

## Credit for the height data

Terrain Tiles come from Mapzen and AWS open data. The example uses the global ETOPO1 data from the U.S. National Oceanic and Atmospheric Administration, GMTED2010 and SRTM data courtesy of the U.S. Geological Survey, ArcticDEM, EU-DEM produced using Copernicus data and information funded by the European Union, and UK data © Environment Agency copyright and/or database right 2015. The full list of sources and the wording they ask for: https://github.com/tilezen/joerd/blob/master/docs/attribution.md
