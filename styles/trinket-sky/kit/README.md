# Kit

| File | What it is |
|------|------------|
| `obj.py` | Every object and the helper, modelled and rendered in Blender through Python |
| `post.py` | Trims the renders in `raw/` and saves them to `tr/` with a size list |
| `ts.js`, `film.html` | Every scene. `render(t)` draws the frame at time `t`. Open `film.html` in a browser to watch it |
| `cap.py` | Films the page to JPEG frames, four at a time |
| `finish.sh` | Joins the frames and the music |
| `tr/`, `fonts/` | Our finished objects and the free fonts |

```
python obj.py test 256 24 key box lamp      # quick look: folder, size, quality, objects
python obj.py raw 460 40 key:24 box:24      # final: 24 frames of a slow rock
python obj.py raw 640 40 birdbox:16         # the helper hopping, one hop
python obj.py raw 1000 40 bigvan            # the large van, one picture
python3 post.py raw                         # trim, save to tr/ and update the size list
python3 cap.py out 1.5,7,12                 # three test frames
python3 cap.py frames                       # the whole film
sh finish.sh frames ../sounds/music.ogg film.mp4
```

Run `obj.py` with the Python that has `bpy` installed. `cap.py` expects Chrome at `/usr/bin/google-chrome`; on a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
