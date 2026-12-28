# Kit

Two parts. Blender builds the place and the close-ups. One web page draws everything else on a 1080x1920 canvas. `draw(scene, frame)` paints that frame exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `film.js` | All eight scenes: caption, stepped label, arrow, map, newspaper page, card, markers. Colours are at the top; words and timings are in each scene |
| `film.html`, `uk.js`, `town.js` | The page that loads it, the map outline (Natural Earth, public domain) and the camera track for the town |
| `cap.py` | Films scenes: `python3 kit/cap.py map fr` (add `20,60` for just those two frames) |
| `assemble.sh` | Joins the scenes and makes the loops |
| `blender/` | `lib.py` (materials and helpers), `street.py` (the building), `things.py` (beans, cup, carton), `town.py` (the rise over the town) |
| `fonts/` | Inter, Playfair Display and Source Serif 4 (Open Font License) |

Set up: `pip install bpy numpy pillow playwright` (bpy needs Python 3.13), plus Google Chrome and ffmpeg. Run everything from the folder that holds `kit/`:

```
# 1. the place and the close-ups (Blender, about 2 hours on 4 cores)
python3 kit/blender/street.py wide 1 110
python3 kit/blender/street.py door 1 110
python3 kit/blender/things.py beans .8 22 0 26
python3 kit/blender/things.py cup .8 22 0 17
python3 kit/blender/things.py carton .8 28 0 12
python3 kit/blender/town.py 0 84 1 .8 14
(printf 'const TOWN='; cat out/town.json) > kit/town.js
# 2. the presenter, at 25 fps
mkdir -p ff && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 -start_number 0 ff/%04d.jpg
# 3. film the scenes, then join them
python3 kit/cap.py burst,place,face,map,press,town,face2,close fr
bash kit/assemble.sh fr out
```

For the street, the numbers are size and samples. For the objects they are size, samples, first frame and end frame. For the town they are first frame, end frame, step, size and samples. Use a small size such as .3 for a quick test. The renders land in `out/`, which the page reads.

Using phone footage instead: export your clips as frames in the same folders and skip Blender.
