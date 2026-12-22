# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `md.js` | Shared parts: easing, icon tiles, glass, landing words, the ring of dots, and `film()` for playing a clip frame by frame |
| `dawn.html` | Light opens on the sky, words land, the boat sails, the words blow away |
| `becalm.html` | Three good numbers on glass turn cold and become problems |
| `flip.html` | The tilted app panel, the dark room and the fix |
| `frame.html` | The name lands, the sky shrinks to a shape and pours into the name |
| `switch.html` | The 3D switch and the ring of dots |
| `tiles.html` | The wheel of icons |
| `close.html` | The line, the name, the web address and the fleet |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `place.py` | Sits a cut-out vehicle in the clouds: the still a video clip starts from |
| `img/` | Our skies, close-ups and boat cut-out, made in OpenArt |
| `clips/` | Our two boat clips, made in Kling 3.0 from stills built with `place.py` |
| `fonts/` | Plus Jakarta Sans, with its Open Font License |

First, turn the clips into 30 fps frames (two or three minutes each; `dawn` starts one second in):

```
mkdir -p img/v-dawn img/v-fleet
F="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
ffmpeg -ss 1.0 -i clips/boat.mp4 -vf "$F" -q:v 2 -start_number 0 img/v-dawn/%04d.jpg
ffmpeg -i clips/fleet.mp4 -vf "$F" -q:v 2 -start_number 0 img/v-fleet/%04d.jpg
```

`CLIP` at the top of `dawn.html` and `close.html` is the number of frames; change it if yours differs. `CLIP0`, the second the clip starts, must be a whole number of frames (a multiple of 1/30), or frames repeat and jump.

Then render and join:

```
python3 cap.py dawn 4.4 check 30,60,90        # a quick look at three frames
for m in "dawn 4.4" "becalm 4.6" "flip 5.5" "frame 4.4" "switch 3" "tiles 3.2" "close 5"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out/analysis out/card
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
